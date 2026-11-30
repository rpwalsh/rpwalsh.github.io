#!/usr/bin/env python3
"""Compose the RiskLab Mission case study without rasterizing engineering figures.

Run from any directory: python scripts/render-risklab-mission.py --render
Dependencies: ReportLab and PyMuPDF. All body fonts are embedded TrueType faces.

The default input is case-studies/source/mission/manuscript.json. Each page has
title, optional kicker/deck, and paragraphs (any count). Guardrails-compatible
visual fields are plate, image/image_crop, table, screen_panels, feature_image,
caption, extra_table, body_first, and column_break_after. A chart field accepts
a PDF, SVG, or raster image. Plate/chart/image may also be an object with path,
width, height or max_height; image crops are [x, y, width, height] in pixels.
height is a maximum fitted height, never an instruction to distort an image.

Optional closing_art must name a real image (string or image-spec object).
There is no required closing illustration. Default output: case-studies/mission.pdf.
--source, --output and --tmp permit isolated verification with existing sources.
"""
from __future__ import annotations

import argparse
import copy
import json
import os
from pathlib import Path
from xml.sax.saxutils import escape

import fitz
from reportlab import rl_config
from reportlab.lib import colors
from reportlab.lib.enums import TA_LEFT
from reportlab.lib.styles import ParagraphStyle
from reportlab.lib.utils import ImageReader
from reportlab.pdfbase import pdfmetrics
from reportlab.pdfbase.ttfonts import TTFont
from reportlab.pdfgen import canvas
from reportlab.platypus import Paragraph

rl_config.useA85 = False
ROOT = Path(__file__).resolve().parents[1]
SOURCE = ROOT / "case-studies/source/mission"
OUTPUT = ROOT / "case-studies/mission.pdf"
TMP = ROOT.parent / "tmp/pdfs/mission"
AUTHOR = "Sarah Mackenzie Walsh"
W, H, M, CW, GAP = 612, 792, 42, 528, 24
COL, CONTENT_BOTTOM = (CW - GAP) / 2, 732
INK = colors.HexColor("#263944")
ACCENT = colors.HexColor("#675064")
MUTED = colors.HexColor("#63737b")
RULE = colors.HexColor("#d9dce3")
PAPER = colors.HexColor("#fcfbf8")


def register_fonts():
    """Keep the accepted faces; fall back to embedded installed equivalents."""
    roots = [Path("/usr/share/fonts/truetype"), Path("/usr/local/share/fonts")]
    runtime = os.environ.get("CODEX_PRIMARY_RUNTIME_ROOT")
    if runtime:
        roots.append(Path(runtime) / "dependencies/native/libreoffice-headless/libreoffice/share/fonts/truetype")
    indexed = {}
    for root in roots:
        if root.exists():
            for file in sorted(root.rglob("*.ttf")):
                indexed.setdefault(file.name, file)
    candidates = {
        "Text": ["NotoSerif-Regular.ttf", "DejaVuSerif.ttf"],
        "Text-Bold": ["NotoSerif-Bold.ttf", "DejaVuSerif-Bold.ttf"],
        "Text-Italic": ["NotoSerif-Italic.ttf", "DejaVuSerif-Italic.ttf"],
        "Text-BoldItalic": ["NotoSerif-BoldItalic.ttf", "DejaVuSerif-BoldItalic.ttf"],
        "Body": ["LiberationSerif-Regular.ttf", "NotoSerif-Regular.ttf", "DejaVuSerif.ttf"],
        "Body-Bold": ["LiberationSerif-Bold.ttf", "NotoSerif-Bold.ttf", "DejaVuSerif-Bold.ttf"],
        "Body-Italic": ["LiberationSerif-Italic.ttf", "NotoSerif-Italic.ttf", "DejaVuSerif-Italic.ttf"],
        "Body-BoldItalic": ["LiberationSerif-BoldItalic.ttf", "NotoSerif-BoldItalic.ttf", "DejaVuSerif-BoldItalic.ttf"],
        "Sans": ["OpenSans-Regular.ttf", "LiberationSans-Regular.ttf", "DejaVuSans.ttf"],
        "Sans-Bold": ["OpenSans-Semibold.ttf", "LiberationSans-Bold.ttf", "DejaVuSans-Bold.ttf"],
        "Mono": ["DejaVuSansMono.ttf", "LiberationMono-Regular.ttf"],
    }
    resolved = {}
    for name, choices in candidates.items():
        file = next((indexed[choice] for choice in choices if choice in indexed), None)
        if file is None:
            raise FileNotFoundError(f"No embedded face for {name}; install one of: {', '.join(choices)}")
        pdfmetrics.registerFont(TTFont(name, str(file)))
        resolved[name] = str(file)
    for family in ("Text", "Body"):
        pdfmetrics.registerFontFamily(family, normal=family, bold=family + "-Bold",
                                     italic=family + "-Italic", boldItalic=family + "-BoldItalic")
    pdfmetrics.registerFontFamily("Sans", normal="Sans", bold="Sans-Bold", italic="Sans", boldItalic="Sans-Bold")
    return resolved


STYLES = {
    "body": ParagraphStyle("body", fontName="Body", fontSize=11, leading=15,
        textColor=INK, alignment=TA_LEFT, firstLineIndent=36, spaceAfter=0,
        allowWidows=0, allowOrphans=0, splitLongWords=False, hyphenationLang=None),
    "deck": ParagraphStyle("deck", fontName="Sans", fontSize=11.6, leading=16.2, textColor=MUTED),
    "caption": ParagraphStyle("caption", fontName="Sans", fontSize=9, leading=12.5, textColor=MUTED),
    "table": ParagraphStyle("table", fontName="Sans", fontSize=9.1, leading=12.5, textColor=INK),
    "tablehead": ParagraphStyle("tablehead", fontName="Sans-Bold", fontSize=8.1, leading=11, textColor=ACCENT),
}


def text_markup(value):
    value = str(value).replace("\u2014", " - ").replace("\u2013", "-").replace("\u2011", "-")
    return escape(value)


def paragraph(c, text, x, top, width, style="body"):
    p = Paragraph(text_markup(text), STYLES[style])
    _, height = p.wrap(width, 2000)
    if c is not None:
        p.drawOn(c, x, H - top - height)
    return top + height


def small(c, text, x, top, size=8, color=ACCENT, font="Sans-Bold", tracking=0, align="left"):
    text = str(text)
    width = pdfmetrics.stringWidth(text, font, size) + max(0, len(text) - 1) * tracking
    if align == "right":
        x -= width
    elif align == "center":
        x -= width / 2
    c.saveState()
    c.setFillColor(color)
    item = c.beginText(x, H - top - size)
    item.setFont(font, size)
    item.setCharSpace(tracking)
    item.textOut(text)
    c.drawText(item)
    c.restoreState()


def rule(c, top, color=RULE, width=.5):
    if c is not None:
        c.setStrokeColor(color)
        c.setLineWidth(width)
        c.line(M, H - top, W - M, H - top)


def header(c, number, total, page, document):
    c.setFillColor(PAPER)
    c.rect(0, 0, W, H, fill=1, stroke=0)
    small(c, AUTHOR.upper(), M, 25, 7.5, INK, tracking=.8)
    small(c, document.get("running_title", "RiskLab Mission").upper(), W - M, 25,
          7.5, ACCENT, tracking=.65, align="right")
    rule(c, 45)
    small(c, page.get("kicker", "Engineering the product").upper(), M, 61, 8, tracking=1)
    rule(c, 750)
    small(c, "ENGINEERING CASE STUDY", M, 761, 7.2, MUTED, tracking=.5)
    small(c, document.get("date", "November 2026").upper(), W / 2, 761,
          7.2, MUTED, tracking=.5, align="center")
    small(c, f"{number:02d} / {total:02d}", W - M, 759, 9, INK, align="right")


def draw_title(c, page, cover):
    size = page.get("title_size", 31 if cover else 24.5)
    style = ParagraphStyle("title", fontName="Text", fontSize=size, leading=size * 1.16, textColor=INK)
    p = Paragraph(text_markup(page["title"]).replace("\n", "<br/>"), style)
    _, height = p.wrap(CW, 2000)
    p.drawOn(c, M, H - 82 - height)
    return 82 + height


def flow(texts, top, height, c=None):
    style = copy.copy(STYLES["body"])
    work = [Paragraph(text_markup(text), style) for text in texts]
    bottoms = []
    for x in (M, M + COL + GAP):
        y = top
        while work:
            p = work[0]
            _, ph = p.wrap(COL, 2000)
            available = top + height - y
            if ph <= available + .05:
                if c is not None:
                    p.drawOn(c, x, H - y - ph)
                y += ph
                work.pop(0)
            else:
                parts = p.split(COL, max(0, available))
                if len(parts) > 1:
                    first = parts[0]
                    _, ph = first.wrap(COL, 2000)
                    if c is not None:
                        first.drawOn(c, x, H - y - ph)
                    y += ph
                    work = parts[1:] + work[1:]
                break
        bottoms.append(y)
    return work, bottoms


def columns(c, texts, top, bottom=CONTENT_BOTTOM, break_after=None):
    if not texts:
        return top
    if top >= bottom:
        raise ValueError(f"No body space remains (top {top:.1f}, bottom {bottom:.1f})")
    if break_after is not None:
        if not 0 < break_after < len(texts):
            raise ValueError("column_break_after must leave at least one paragraph in each column")
        ends = []
        for x, group in ((M, texts[:break_after]), (M + COL + GAP, texts[break_after:])):
            y = top
            for text in group:
                y = paragraph(c, text, x, y, COL)
            ends.append(y)
        if max(ends) > bottom + .05:
            raise ValueError(f"Grouped columns end at {max(ends):.1f}, beyond {bottom:.1f}")
        return max(ends)
    available = bottom - top
    remaining, _ = flow(texts, top, available)
    if remaining:
        raise ValueError(f"Text overflow: {len(remaining)} paragraph fragments remain; first: {remaining[0].getPlainText()[:90]}")
    lo, hi = 0, available
    for _ in range(18):
        mid = (lo + hi) / 2
        left, _ = flow(texts, top, mid)
        if left:
            lo = mid
        else:
            hi = mid
    _, bottoms = flow(texts, top, min(available, hi + .15), c)
    return max(bottoms)


def resolve_asset(value, source, prefer_plates=False):
    path = Path(value)
    if path.is_absolute():
        candidates = [path]
    else:
        candidates = ([source / "plates" / path] if prefer_plates else []) + [source / path, ROOT / path]
    for candidate in candidates:
        if candidate.is_file():
            return candidate.resolve()
    raise FileNotFoundError(f"Asset not found: {value}; searched {', '.join(map(str, candidates))}")


def fitted_rect(iw, ih, top, spec, x=M, width=CW):
    width = min(width, float(spec.get("width", width)))
    if width <= 0 or iw <= 0 or ih <= 0:
        raise ValueError("Visual dimensions must be positive")
    limit = spec.get("max_height", spec.get("height"))
    scale = width / iw
    if limit is not None:
        if float(limit) <= 0:
            raise ValueError("Visual height must be positive")
        scale = min(scale, float(limit) / ih)
    dw, dh = iw * scale, ih * scale
    left = x + (width - dw) / 2
    return left, top, dw, dh


def image(c, spec, top, source, x=M, width=CW):
    spec = {"path": spec} if isinstance(spec, str) else spec
    path = resolve_asset(spec["path"], source)
    artwork = ImageReader(str(path))
    iw, ih = artwork.getSize()
    crop = spec.get("crop", [0, 0, iw, ih])
    cx, cy, sw, sh = crop
    if min(cx, cy) < 0 or min(sw, sh) <= 0 or cx + sw > iw or cy + sh > ih:
        raise ValueError(f"Image crop exceeds source: {path}")
    left, _, dw, dh = fitted_rect(sw, sh, top, spec, x=x, width=width)
    if c is not None:
        scale = dw / sw
        c.saveState()
        clip = c.beginPath()
        clip.rect(left, H - top - dh, dw, dh)
        c.clipPath(clip, stroke=0, fill=0)
        c.drawImage(artwork, left - cx * scale, H - top + cy * scale - ih * scale,
                    width=iw * scale, height=ih * scale, mask="auto")
        c.restoreState()
    return top + dh


def vector(c, spec, top, source, page_index, overlays):
    spec = {"path": spec} if isinstance(spec, str) else spec
    path = resolve_asset(spec["path"], source, prefer_plates=True)
    with fitz.open(path) as figure:
        figure_page = int(spec.get("page", 0))
        rect = figure[figure_page].rect
        left, _, width, height = fitted_rect(rect.width, rect.height, top, spec)
    if c is not None:
        overlays.append({"page": page_index, "rect": [left, top, left + width, top + height],
                         "file": str(path), "figure_page": figure_page})
    return top + height


def draw_table(c, spec, top):
    headers, rows = spec["headers"], spec["rows"]
    widths = spec.get("widths", [CW / len(headers)] * len(headers))
    if len(widths) != len(headers) or abs(sum(widths) - CW) > .1 or min(widths) <= 14:
        raise ValueError(f"Table widths must match headers and sum to {CW} pt")
    xs = [M]
    for width in widths:
        xs.append(xs[-1] + width)
    heads = [Paragraph(text_markup(head).upper(), STYLES["tablehead"]) for head in headers]
    head_heights = [p.wrap(widths[i] - 14, 2000)[1] for i, p in enumerate(heads)]
    head_height = max(28, max(head_heights) + 14)
    if c is not None:
        for i, p in enumerate(heads):
            p.drawOn(c, xs[i] + 7, H - top - 7 - head_heights[i])
    y = top + head_height
    rule(c, y, ACCENT, .8)
    padding = spec.get("row_padding", 20)
    for row in rows:
        if len(row) != len(headers):
            raise ValueError("Table row length differs from header count")
        pars = [Paragraph(text_markup(cell), STYLES["table"]) for cell in row]
        heights = [p.wrap(widths[i] - 14, 2000)[1] for i, p in enumerate(pars)]
        if c is not None:
            for i, p in enumerate(pars):
                p.drawOn(c, xs[i] + 7, H - y - padding / 2 - heights[i])
        y += max(heights) + padding
        rule(c, y)
    return y


def panels(c, specs, top, source):
    if not specs:
        raise ValueError("screen_panels cannot be empty")
    gap = 13
    width = (CW - gap * (len(specs) - 1)) / len(specs)
    ends = []
    for i, spec in enumerate(specs):
        x = M + i * (width + gap)
        bottom = image(c, spec, top, source, x=x, width=width)
        if spec.get("label"):
            if c is not None:
                small(c, spec["label"], x, bottom + 9, 9.2)
            bottom += 24
        if spec.get("detail"):
            bottom = paragraph(c, spec["detail"], x, bottom, width, "caption")
        ends.append(bottom)
    return max(ends) + 5


def feature(c, spec, top, source):
    path = resolve_asset(spec["path"], source)
    iw, ih = ImageReader(str(path)).getSize()
    crop = spec.get("crop", [0, 0, iw, ih])
    width = spec.get("height", 240) * crop[2] / crop[3]
    if width > CW - 144:
        raise ValueError("feature_image leaves less than 120 pt for its descriptive text")
    bottom = image(c, spec, top, source, width=width)
    x, y, available = M + width + 24, top + 3, CW - width - 24
    for heading, body in spec.get("items", []):
        y = paragraph(c, heading, x, y, available, "tablehead") + 6
        y = paragraph(c, body, x, y, available, "caption") + 14
    return max(bottom, y)


def visual_spec(page):
    keys = [key for key in ("plate", "chart", "image", "screen_panels", "feature_image", "table") if page.get(key)]
    if len(keys) > 1:
        raise ValueError(f"Choose one primary visual, got {', '.join(keys)}; use extra_table for a second table")
    if not keys:
        return None, None
    kind = keys[0]
    spec = page[kind]
    if kind in ("plate", "chart", "image"):
        spec = {"path": spec} if isinstance(spec, str) else dict(spec)
        if kind == "image" and page.get("image_crop"):
            spec.setdefault("crop", page["image_crop"])
        for name in ("width", "height", "max_height"):
            if f"{kind}_{name}" in page:
                spec.setdefault(name, page[f"{kind}_{name}"])
            elif f"figure_{name}" in page:
                spec.setdefault(name, page[f"figure_{name}"])
    return kind, spec


def visual(c, kind, spec, top, source, page_index, overlays):
    if kind is None:
        return top
    if kind == "chart":
        path = resolve_asset(spec["path"], source, prefer_plates=True)
        spec = dict(spec, path=str(path))
        kind = "plate" if path.suffix.lower() in (".pdf", ".svg") else "image"
    if kind == "plate":
        return vector(c, spec, top, source, page_index, overlays)
    if kind == "image":
        return image(c, spec, top, source)
    if kind == "table":
        return draw_table(c, spec, top)
    if kind == "screen_panels":
        return panels(c, spec, top, source)
    return feature(c, spec, top, source)


def font_audit(doc):
    findings = []
    for page_index, page in enumerate(doc):
        used = {span["font"].replace(" ", "") for block in page.get_text("dict")["blocks"]
                for line in block.get("lines", []) for span in line["spans"]}
        for entry in page.get_fonts(full=True):
            xref, _, kind, base_name = entry[:4]
            simple_name = base_name.split("+", 1)[-1].replace(" ", "")
            if simple_name not in used:
                continue
            embedded = kind == "Type3" or (xref > 0 and bool(doc.extract_font(xref)[3]))
            findings.append({"page": page_index + 1, "font": base_name, "embedded": embedded})
    return findings


def compose(source=SOURCE, output=OUTPUT, tmp=TMP, render=False, dpi=110, data=None):
    source, output, tmp = Path(source).resolve(), Path(output).resolve(), Path(tmp).resolve()
    data = data if data is not None else json.loads((source / "manuscript.json").read_text())
    pages = data["pages"]
    if not 1 <= len(pages) <= 20:
        raise ValueError("RiskLab Mission must contain between 1 and 20 manuscript pages")
    fonts = register_fonts()
    tmp.mkdir(parents=True, exist_ok=True)
    output.parent.mkdir(parents=True, exist_ok=True)
    overlays, report = [], []
    pdf_title = data.get("title", "RiskLab Mission - Engineering a mission-planning workbench").replace("\n", " ")
    subject = data.get("subject", "RiskLab Mission: mission planning, terrain, radio, simulation and engineering architecture")
    c = canvas.Canvas(str(tmp / "typeset.pdf"), pagesize=(W, H), pageCompression=1,
                      invariant=1, initialFontName="Body")
    c.setTitle(pdf_title)
    c.setAuthor(AUTHOR)
    c.setSubject(subject)
    c.setCreator("RiskLab Mission")
    for i, page in enumerate(pages):
        try:
            if page.get("page", i + 1) != i + 1:
                raise ValueError("Manuscript page numbers must follow the page order")
            header(c, i + 1, len(pages), page, data)
            top = draw_title(c, page, cover=page.get("cover", i == 0))
            if page.get("deck"):
                top = paragraph(c, page["deck"], M, top + 11, CW, "deck")
            top += 16
            kind, spec = visual_spec(page)
            texts = page.get("paragraphs", [])
            text_top, figure_top = top, None

            def draw_visual_group(target, y):
                end = visual(target, kind, spec, y, source, i, overlays)
                if page.get("caption"):
                    end = paragraph(target, page["caption"], M, end + 7, CW, "caption")
                if page.get("extra_table"):
                    end = draw_table(target, page["extra_table"], end + 14)
                return end

            if page.get("body_first") and (kind or page.get("extra_table")):
                group_height = draw_visual_group(None, 0)
                text_bottom = columns(c, texts, top, bottom=CONTENT_BOTTOM - group_height - 18,
                                      break_after=page.get("column_break_after"))
                figure_top = text_bottom + (18 if texts else 0)
                end = draw_visual_group(c, figure_top)
            else:
                if kind or page.get("extra_table"):
                    figure_top = top
                    top = draw_visual_group(c, top) + (14 if texts else 0)
                text_top = top
                closing = page.get("closing_art")
                if closing:
                    if not isinstance(closing, (str, dict)):
                        raise ValueError("closing_art must specify an actual image path or image spec")
                    closing = {"path": closing} if isinstance(closing, str) else dict(closing)
                    closing.setdefault("max_height", 235)
                    closing_height = image(None, closing, 0, source)
                    text_bottom = columns(c, texts, top, bottom=CONTENT_BOTTOM - closing_height - 18,
                                          break_after=page.get("column_break_after"))
                    figure_top = text_bottom + (18 if texts else 0)
                    end = image(c, closing, figure_top, source)
                else:
                    end = columns(c, texts, top, break_after=page.get("column_break_after"))
            if end > CONTENT_BOTTOM + .1:
                raise ValueError(f"Content ends at {end:.1f}, beyond {CONTENT_BOTTOM}")
            report.append({"page": i + 1, "title": page["title"], "figure_top": figure_top,
                           "text_top": text_top, "content_bottom": end,
                           "words": len(" ".join(texts).split())})
            c.bookmarkPage(f"section-{i + 1}")
            c.addOutlineEntry(page["title"].replace("\n", " "), f"section-{i + 1}", level=0, closed=False)
            c.showPage()
        except Exception as exc:
            raise ValueError(f"Page {i + 1} ({page.get('title', 'Untitled')}): {exc}") from exc
    c.save()
    with fitz.open(tmp / "typeset.pdf") as doc:
        for item in overlays:
            with fitz.open(item["file"]) as original:
                if original.is_pdf:
                    doc[item["page"]].show_pdf_page(fitz.Rect(item["rect"]), original,
                                                   item["figure_page"], keep_proportion=True)
                else:
                    with fitz.open("pdf", original.convert_to_pdf()) as converted:
                        doc[item["page"]].show_pdf_page(fitz.Rect(item["rect"]), converted,
                                                       item["figure_page"], keep_proportion=True)
        doc.set_metadata({"title": pdf_title, "author": AUTHOR, "subject": subject,
                          "creator": "RiskLab Mission", "producer": "RiskLab Mission",
                          "creationDate": "", "modDate": ""})
        font_report = font_audit(doc)
        unembedded = [entry for entry in font_report if not entry["embedded"]]
        if unembedded:
            raise ValueError(f"Embed fonts in the supplied figures before publication: {unembedded}")
        doc.save(output, garbage=4, deflate=True)
        if render:
            for i, page in enumerate(doc):
                page.get_pixmap(matrix=fitz.Matrix(dpi / 72, dpi / 72), alpha=False).save(tmp / f"page-{i + 1:02d}.png")
    summary = {"output": str(output), "pages": len(pages), "layout": report,
               "fonts": fonts, "embedded_fonts": font_report}
    (tmp / "layout.json").write_text(json.dumps(summary, indent=2) + "\n")
    print(json.dumps(summary, indent=2))
    return summary


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--source", type=Path, default=SOURCE)
    parser.add_argument("--output", type=Path, default=OUTPUT)
    parser.add_argument("--tmp", type=Path, default=TMP)
    parser.add_argument("--render", action="store_true", help="Render every page to the temporary directory for visual review")
    parser.add_argument("--dpi", type=int, default=110)
    args = parser.parse_args()
    compose(args.source, args.output, args.tmp, args.render, args.dpi)
