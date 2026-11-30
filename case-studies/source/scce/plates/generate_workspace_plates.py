"""Source-grounded SCCE workspace plates, exported as SVG, vector PDF and PNG.

The PDFs are sized to the publication's 528 pt figure width. SVG coordinates use
a 1064-unit width; every visible label is at least 20 units (9.92 pt in print).
"""

from __future__ import annotations

from dataclasses import dataclass
from html import escape
from math import atan2, cos, sin
from pathlib import Path

import fitz
from reportlab.pdfbase import pdfmetrics
from reportlab.pdfbase.ttfonts import TTFont
from reportlab.pdfgen import canvas
from reportlab.lib.colors import HexColor


ROOT = Path(__file__).resolve().parent
W, H = 1064, 460
PRINT_W = 528
SCALE = PRINT_W / W
INK = "#2D3043"
PAPER = "#FCFBF8"
PLUM = "#76548C"
TEAL = "#357C80"
ROSE = "#A44C70"
RULE = "#D9DCE3"
PALE_PLUM = "#F0EBF3"
PALE_TEAL = "#E9F1EF"
PALE_ROSE = "#F4EAF0"

FONT_DIR = Path("/usr/share/fonts/truetype/dejavu")
for name, file in (
    ("SCCE-Sans", "DejaVuSans.ttf"),
    ("SCCE-Bold", "DejaVuSans-Bold.ttf"),
    ("SCCE-Mono", "DejaVuSansMono.ttf"),
):
    if name not in pdfmetrics.getRegisteredFontNames():
        pdfmetrics.registerFont(TTFont(name, str(FONT_DIR / file)))


@dataclass
class Element:
    kind: str
    args: dict


class Plate:
    def __init__(self, title: str, height=H):
        self.title = title
        self.height = height
        self.elements: list[Element] = []
        self.rect(0, 0, W, self.height, PAPER)

    def rect(self, x, y, width, height, fill, stroke=None, sw=1):
        self.elements.append(Element("rect", dict(x=x, y=y, width=width, height=height,
                                                  fill=fill, stroke=stroke, sw=sw)))

    def line(self, x1, y1, x2, y2, color=RULE, width=1.4, dash=None):
        self.elements.append(Element("line", dict(x1=x1, y1=y1, x2=x2, y2=y2,
                                                  color=color, width=width, dash=dash)))

    def text(self, x, y, text, size=20, color=INK, weight=400, mono=False, anchor="start"):
        assert size >= 20, f"Under-size figure text: {text}"
        font = "SCCE-Mono" if mono else "SCCE-Bold" if weight >= 600 else "SCCE-Sans"
        width = pdfmetrics.stringWidth(text, font, size)
        left = x - width / 2 if anchor == "middle" else x - width if anchor == "end" else x
        assert left >= -0.1 and left + width <= W + 0.1, (self.title, text, left, width)
        assert y <= self.height - 6 and y >= size, (self.title, text, y)
        self.elements.append(Element("text", dict(x=x, y=y, text=text, size=size,
                                                  color=color, weight=weight, mono=mono,
                                                  anchor=anchor, font=font)))
        return width

    def arrow(self, x1, y1, x2, y2, color=PLUM, width=2):
        self.line(x1, y1, x2, y2, color, width)
        angle = atan2(y2 - y1, x2 - x1)
        for delta in (-0.45, 0.45):
            self.line(x2, y2, x2 - 9 * cos(angle + delta), y2 - 9 * sin(angle + delta), color, width)

    def header(self, label):
        self.text(26, 35, label, 22, INK, 600)
        self.line(26, 54, 1038, 54)

    def save(self, slug: str):
        height = self.height
        svg = [f'<svg xmlns="http://www.w3.org/2000/svg" width="{W}" height="{height}" viewBox="0 0 {W} {height}" role="img" aria-labelledby="title">',
               f'<title id="title">{escape(self.title)}</title>']
        pdf_path = ROOT / f"{slug}.pdf"
        pdf = canvas.Canvas(str(pdf_path), pagesize=(PRINT_W, height * SCALE), pageCompression=1)
        pdf.setTitle(self.title)
        pdf.setAuthor("Sarah Mackenzie Walsh")
        pdf.scale(SCALE, SCALE)
        for element in self.elements:
            a = element.args
            if element.kind == "rect":
                stroke = a["stroke"] or "none"
                svg.append(f'<rect x="{a["x"]}" y="{a["y"]}" width="{a["width"]}" height="{a["height"]}" fill="{a["fill"]}" stroke="{stroke}" stroke-width="{a["sw"]}"/>')
                pdf.setFillColor(HexColor(a["fill"]))
                if a["stroke"]:
                    pdf.setStrokeColor(HexColor(a["stroke"]))
                    pdf.setLineWidth(a["sw"])
                pdf.rect(a["x"], height - a["y"] - a["height"], a["width"], a["height"], stroke=int(a["stroke"] is not None), fill=1)
            elif element.kind == "line":
                dash = f' stroke-dasharray="{a["dash"]}"' if a["dash"] else ""
                svg.append(f'<line x1="{a["x1"]}" y1="{a["y1"]}" x2="{a["x2"]}" y2="{a["y2"]}" stroke="{a["color"]}" stroke-width="{a["width"]}"{dash}/>')
                pdf.setStrokeColor(HexColor(a["color"]))
                pdf.setLineWidth(a["width"])
                pdf.setDash([float(x) for x in a["dash"].split()] if a["dash"] else [])
                pdf.line(a["x1"], height - a["y1"], a["x2"], height - a["y2"])
            else:
                family = "DejaVu Sans Mono" if a["mono"] else "DejaVu Sans"
                svg.append(f'<text x="{a["x"]}" y="{a["y"]}" fill="{a["color"]}" font-family="{family}" font-size="{a["size"]}" font-weight="{a["weight"]}" text-anchor="{a["anchor"]}">{escape(a["text"])}</text>')
                pdf.setFillColor(HexColor(a["color"]))
                pdf.setFont(a["font"], a["size"])
                draw = pdf.drawCentredString if a["anchor"] == "middle" else pdf.drawRightString if a["anchor"] == "end" else pdf.drawString
                draw(a["x"], height - a["y"], a["text"])
        svg.append("</svg>")
        (ROOT / f"{slug}.svg").write_text("\n".join(svg), encoding="utf-8")
        pdf.showPage()
        pdf.save()
        doc = fitz.open(pdf_path)
        page = doc[0]
        # 144 dpi inspection is equivalent to a 2x display at final print size.
        page.get_pixmap(matrix=fitz.Matrix(2, 2), alpha=False).save(ROOT / f"{slug}.png")
        # 72 dpi is the actual 528 pt publication footprint, for scale inspection.
        page.get_pixmap(matrix=fitz.Matrix(1, 1), alpha=False).save(ROOT / f"{slug}-final-scale.png")
        assert len(page.get_text().strip()) > 100
        assert len(page.get_images()) == 0, "Figure must remain vector in PDF"
        doc.close()


def byte_ruler(d, x, top, values, color, highlight=()):
    cell = 65
    for i, value in enumerate(values):
        if i in highlight:
            d.rect(x + i * cell, top, cell, 42, PALE_TEAL)
        d.line(x + i * cell, top, x + i * cell, top + 42, color, 1.1)
        d.text(x + i * cell, top - 11, str(i), 20, color, mono=True)
        d.text(x + i * cell + cell / 2, top + 28, value, 22, INK, mono=True, anchor="middle")
    d.line(x + len(values) * cell, top, x + len(values) * cell, top + 42, color, 1.1)
    d.text(x + len(values) * cell, top - 11, str(len(values)), 20, color, mono=True)
    d.line(x, top, x + len(values) * cell, top, color, 1.4)
    d.line(x, top + 42, x + len(values) * cell, top + 42, color, 1.4)


def source_coordinates():
    d = Plate("SCCE: original and derivative source byte coordinates")
    d.header("ONE SOURCE, TWO BYTE COORDINATE SYSTEMS")
    d.text(26, 87, "Original source", 23, PLUM, 600)
    d.text(278, 87, r"Cafe\u0301\r\n", 22, INK, mono=True)
    byte_ruler(d, 26, 126, ["43", "61", "66", "65", "CC", "81", "0D", "0A"], PLUM)
    d.text(58.5, 197, "C", 21, anchor="middle")
    d.text(123.5, 197, "a", 21, anchor="middle")
    d.text(188.5, 197, "f", 21, anchor="middle")
    d.text(253.5, 197, "e", 21, anchor="middle")
    d.text(351, 197, "U+0301", 20, anchor="middle")
    d.text(448.5, 197, "CR", 20, anchor="middle")
    d.text(513.5, 197, "LF", 20, anchor="middle")
    d.arrow(578, 147, 578, 292, PLUM)
    d.text(26, 241, "NFC composition + CRLF → LF", 22, PLUM)

    d.text(26, 279, "Evidence derivative", 23, TEAL, 600)
    d.text(325, 279, r"Café\n", 22, INK, mono=True)
    byte_ruler(d, 26, 316, ["43", "61", "66", "C3", "A9", "0A"], TEAL, (3, 4))
    d.line(221, 364, 221, 374, TEAL, 1.8)
    d.line(221, 374, 351, 374, TEAL, 1.8)
    d.line(351, 364, 351, 374, TEAL, 1.8)
    d.text(26, 398, "6 UTF-8 bytes", 20, TEAL)
    d.text(221, 398, "[3,5) = é", 22, TEAL, mono=True)

    d.line(665, 76, 665, 401)
    d.text(695, 91, "LINEAGE RECORD", 22, INK, 600)
    d.text(695, 138, "Original hash + length", 22, PLUM, 600)
    d.text(695, 168, "preserve the edit target", 20)
    d.line(695, 191, 1038, 191)
    d.text(695, 226, "Derivative hash + parent", 22, TEAL, 600)
    d.text(695, 256, "identify the transformation", 20)
    d.line(695, 279, 1038, 279)
    d.text(695, 314, "Evidence span [3,5)", 22, TEAL, 600)
    d.text(695, 344, "uses the derivative ruler", 20)
    d.text(695, 390, "Same owner, URI and label", 20, INK)
    d.line(26, 416, 1038, 416)
    d.text(26, 447, "Exact UTF-8 fragment. Each version keeps its own hash, byte length and coordinate space.", 20)
    d.save("source-coordinates")


def compiler_scope():
    d = Plate("SCCE: compiler-owned diagnostic fixes and explicit file scope")
    d.header("COMPILER ACTIONS FOLLOW THE DIAGNOSTIC AND THE EDIT SCOPE")
    d.line(532, 78, 532, 401)
    d.text(26, 93, "TS2552 · SYMBOL REPAIR", 23, PLUM, 600)
    d.text(26, 128, "src/index.ts", 21, INK, mono=True)
    d.text(26, 172, "  const count = 1;", 22, INK, mono=True)
    d.rect(26, 190, 474, 36, PALE_ROSE)
    d.text(26, 216, "- export const value = coutn;", 22, ROSE, mono=True)
    d.rect(26, 235, 474, 36, PALE_TEAL)
    d.text(26, 261, "+ export const value = count;", 22, TEAL, mono=True)
    d.text(26, 304, "Unrelated type import preserved.", 20)
    d.text(26, 350, "STRUCTURED SELECTOR", 20, PLUM, 600)
    d.text(26, 382, "diagnosticCodes: [2552]", 22, INK, mono=True)

    d.text(566, 93, "TS2459 · CROSS-FILE ACTION", 23, TEAL, 600)
    d.text(566, 132, 'src/b.ts: import { hidden } from "./a";', 20, INK, mono=True)
    d.text(566, 177, "src/a.ts: const hidden = 1;", 22, INK, mono=True)
    d.rect(566, 190, 472, 36, PALE_TEAL)
    d.text(566, 216, "+ export const hidden = 1;", 22, TEAL, mono=True)
    d.text(566, 263, "Requested paths", 20, INK, 600)
    d.text(842, 263, "Decision", 20, INK, 600)
    d.line(566, 276, 1038, 276)
    d.text(566, 308, "src/b.ts", 22, INK, mono=True)
    d.text(842, 308, "Refused", 22, ROSE, 600)
    d.line(566, 321, 1038, 321)
    d.text(566, 353, "src/a.ts + src/b.ts", 20, INK, mono=True)
    d.text(842, 353, "Plan selected", 22, TEAL, 600)
    d.text(566, 391, "The changed file must be requested.", 20)
    d.line(26, 416, 1038, 416)
    d.text(26, 447, "The selected plan carries exact edits and hashes. Approval and execution are still separate.", 20)
    d.save("compiler-scope")


def patch_transaction():
    d = Plate("SCCE: hash-bound patch application, staged validation and verified rollback")
    d.header("PATCH TRANSACTION · APPROVAL, STAGE AND COMMIT")
    d.text(26, 87, "APPROVED IDENTITY", 20, PLUM, 600)
    d.text(272, 87, "workspace + plan hash + policy/provider binding", 22, INK)
    d.line(26, 108, 1038, 108, PLUM, 1.8)
    cols = [26, 185, 590, 838]
    for x, label in zip(cols, ["Phase", "Check / action", "Target state", "Record"]):
        d.text(x, 139, label, 20, INK, 600)
    d.line(26, 152, 1038, 152)
    rows = [
        ("Approved", "Bind plan, policy and provider", "Unchanged", "Approval input", PLUM),
        ("Staged", "Run policy against proposed bytes", "Unchanged", "Evidence hash", PLUM),
        ("Commit", "Recheck base before each write", "Per-path atomic", "Mutation hashes", TEAL),
        ("Verified", "Check final hashes and absences", "Committed", "Receipt hash", TEAL),
        ("Rollback", "Reverse writes; verify original bytes", "Restored / failure", "Rollback report", ROSE),
    ]
    for i, (phase, check, state, record, color) in enumerate(rows):
        top = 153 + i * 46
        if i == 4:
            d.rect(26, top, 1012, 45, PALE_ROSE)
        d.rect(26, top + 14, 4, 20, color)
        d.text(41, top + 30, phase, 21, color, 600)
        d.text(cols[1], top + 30, check, 20)
        d.text(cols[2], top + 30, state, 20, color)
        d.text(cols[3], top + 30, record, 20)
        d.line(26, top + 45, 1038, top + 45)
    d.text(26, 414, "Default validation: trusted-host process · shell:false · server process authority", 20, INK)
    d.text(26, 447, "Commit scope: atomic per file, with verified transaction rollback in reverse order.", 20, TEAL)
    d.save("patch-transaction")


def replay_identity():
    d = Plate("SCCE: canonical replay identity preserves unordered material", height=450)
    d.header("CANONICAL REPLAY · A STABLE NAME FOR THE SAME MATERIAL")
    d.text(26, 91, "MANIFEST MATERIAL", 22, PLUM, 600)
    material = [
        "Corpus manifest / code commit",
        "Normalization contract",
        "Configuration hash",
        "Random seed",
        "Surface / segmentation IDs",
        "Boundary / candidate IDs",
        "Admitted graph hash",
    ]
    for i, label in enumerate(material):
        d.text(26, 132 + i * 35, label, 20)
    d.line(384, 76, 384, 378)

    d.text(420, 91, "REORDERED RECORD FIELDS", 22, TEAL, 600)
    d.text(420, 125, "Same node.1 · all other material held fixed", 20)
    for x, label, features, evidence in [
        (420, "INPUT A", '["z", "a"]', ['"evidence.b",', '"evidence.a"']),
        (740, "INPUT B", '["a", "z"]', ['"evidence.a",', '"evidence.b"']),
    ]:
        d.text(x, 161, label, 20, PLUM, 600)
        d.text(x, 196, "features: " + features, 20, INK, mono=True)
        d.text(x, 235, "evidenceIds:", 20, INK, mono=True)
        d.text(x, 263, "[" + evidence[0], 20, INK, mono=True)
        d.text(x, 291, " " + evidence[1] + "]", 20, INK, mono=True)
    d.line(420, 309, 1038, 309, RULE, 1.4)
    d.text(729, 344, "canonical(A) = canonical(B)", 25, TEAL, mono=True, anchor="middle")
    d.text(729, 375, "Same canonical bytes, hash and manifest ID", 20, TEAL, anchor="middle")
    d.line(26, 402, 1038, 402)
    d.text(26, 435, "seed.1 → seed.2: different identity", 20, PLUM)
    d.text(611, 435, "Conflicting node.1: refused", 20, ROSE)
    d.save("replay-identity")


if __name__ == "__main__":
    ROOT.mkdir(parents=True, exist_ok=True)
    source_coordinates()
    compiler_scope()
    patch_transaction()
    replay_identity()
    print("Created four SCCE plates: SVG, vector PDF, inspection PNG and final-scale PNG.")
