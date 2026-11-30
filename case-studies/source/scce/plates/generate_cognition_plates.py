"""Generate the SCCE cognition plates as SVG, vector PDF, and review PNG.

Canvas: 1064 x 460. Publication width: 528 pt. All visible labels >= 20 units.
The worked examples preserve the literal data and obligations from kernel tests.
"""

from __future__ import annotations

from dataclasses import dataclass
from html import escape
from pathlib import Path

import fitz
from reportlab.lib.colors import HexColor
from reportlab.pdfbase import pdfmetrics
from reportlab.pdfbase.ttfonts import TTFont
from reportlab.pdfgen import canvas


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
for name, filename in (
    ("Cognition-Sans", "DejaVuSans.ttf"),
    ("Cognition-Bold", "DejaVuSans-Bold.ttf"),
    ("Cognition-Mono", "DejaVuSansMono.ttf"),
):
    if name not in pdfmetrics.getRegisteredFontNames():
        pdfmetrics.registerFont(TTFont(name, str(FONT_DIR / filename)))


@dataclass
class Element:
    kind: str
    args: dict


class Plate:
    def __init__(self, title: str, description: str):
        self.title = title
        self.description = description
        self.elements: list[Element] = []
        self.rect(0, 0, W, H, PAPER)

    def rect(self, x, y, width, height, fill, stroke=None, sw=1):
        self.elements.append(Element("rect", dict(x=x, y=y, width=width,
            height=height, fill=fill, stroke=stroke, sw=sw)))

    def line(self, x1, y1, x2, y2, color=RULE, width=1.4):
        self.elements.append(Element("line", dict(x1=x1, y1=y1, x2=x2,
            y2=y2, color=color, width=width)))

    def text(self, x, y, value, size=20, color=INK, weight=400,
             mono=False, anchor="start", max_width=None):
        assert size >= 20, (self.title, "label too small", value)
        font = "Cognition-Mono" if mono else "Cognition-Bold" if weight >= 600 else "Cognition-Sans"
        width = pdfmetrics.stringWidth(value, font, size)
        left = x - width / 2 if anchor == "middle" else x - width if anchor == "end" else x
        assert left >= -0.1 and left + width <= W + 0.1, (self.title, value, left, width)
        assert size <= y <= H - 6, (self.title, value, y)
        if max_width is not None:
            assert width <= max_width, (self.title, value, width, max_width)
        self.elements.append(Element("text", dict(x=x, y=y, text=value, size=size,
            color=color, weight=weight, mono=mono, anchor=anchor, font=font)))
        return width

    def header(self, value):
        self.text(26, 35, value, 22, weight=600)
        self.line(26, 54, 1038, 54)

    def save(self, slug):
        svg = [
            f'<svg xmlns="http://www.w3.org/2000/svg" width="{W}" height="{H}" viewBox="0 0 {W} {H}" role="img" aria-labelledby="title desc">',
            f'<title id="title">{escape(self.title)}</title>',
            f'<desc id="desc">{escape(self.description)}</desc>',
        ]
        pdf_path = ROOT / f"{slug}.pdf"
        pdf = canvas.Canvas(str(pdf_path), pagesize=(PRINT_W, H * SCALE), pageCompression=1)
        pdf.setTitle(self.title)
        pdf.setAuthor("Sarah Mackenzie Walsh")
        pdf.scale(SCALE, SCALE)
        for element in self.elements:
            a = element.args
            if element.kind == "rect":
                svg.append(f'<rect x="{a["x"]}" y="{a["y"]}" width="{a["width"]}" height="{a["height"]}" fill="{a["fill"]}" stroke="{a["stroke"] or "none"}" stroke-width="{a["sw"]}"/>')
                pdf.setFillColor(HexColor(a["fill"]))
                if a["stroke"]:
                    pdf.setStrokeColor(HexColor(a["stroke"]))
                    pdf.setLineWidth(a["sw"])
                pdf.rect(a["x"], H - a["y"] - a["height"], a["width"], a["height"],
                         stroke=int(a["stroke"] is not None), fill=1)
            elif element.kind == "line":
                svg.append(f'<line x1="{a["x1"]}" y1="{a["y1"]}" x2="{a["x2"]}" y2="{a["y2"]}" stroke="{a["color"]}" stroke-width="{a["width"]}"/>')
                pdf.setStrokeColor(HexColor(a["color"]))
                pdf.setLineWidth(a["width"])
                pdf.line(a["x1"], H - a["y1"], a["x2"], H - a["y2"])
            else:
                family = "DejaVu Sans Mono" if a["mono"] else "DejaVu Sans"
                svg.append(f'<text x="{a["x"]}" y="{a["y"]}" fill="{a["color"]}" font-family="{family}" font-size="{a["size"]}" font-weight="{a["weight"]}" text-anchor="{a["anchor"]}" xml:space="preserve">{escape(a["text"])}</text>')
                pdf.setFillColor(HexColor(a["color"]))
                pdf.setFont(a["font"], a["size"])
                draw = pdf.drawCentredString if a["anchor"] == "middle" else pdf.drawRightString if a["anchor"] == "end" else pdf.drawString
                draw(a["x"], H - a["y"], a["text"])
        svg.append("</svg>")
        (ROOT / f"{slug}.svg").write_text("\n".join(svg), encoding="utf-8")
        pdf.showPage()
        pdf.save()
        with fitz.open(pdf_path) as doc:
            page = doc[0]
            assert len(page.get_images()) == 0, "PDF must remain vector"
            assert len(page.get_text().strip()) > 150
            page.get_pixmap(matrix=fitz.Matrix(2, 2), alpha=False).save(ROOT / f"{slug}.png")
            page.get_pixmap(matrix=fitz.Matrix(1, 1), alpha=False).save(ROOT / f"{slug}-final-scale.png")
            if slug == "learned-realization":
                assert "Aster  powers pump!" in page.get_text(), "Exact two-space example must survive PDF extraction"


def request_obligations():
    d = Plate("SCCE: requirements and compatible cognitive operators",
        "Sixteen continuous requirement dimensions and seventeen compatible cognitive operators, grouped by responsibility. Activation uses the complete field and current state; this is not a numeric request trace.")
    d.header("A REQUEST BECOMES EXPLICIT OBLIGATIONS")
    d.text(26, 81, "ROLE", 20, weight=600)
    d.text(186, 81, "REQUIREMENTS / 16 dimensions", 20, weight=600)
    d.text(632, 81, "OPERATORS / 17 compatible roles", 20, weight=600)
    d.line(26, 93, 1038, 93)
    for y in (219, 301, 361, 425):
        d.line(26, y, 1038, y)
    d.line(168, 93, 168, 425)
    d.line(614, 93, 614, 425)

    d.rect(26, 106, 5, 99, TEAL)
    d.text(38, 126, "Knowledge", 20, TEAL, 600, max_width=128)
    d.text(38, 150, "& reasoning", 20, TEAL, max_width=128)
    requirements = [
        "Truth authority · Source dependence",
        "Novelty demand · Inferential depth",
        "Temporal reasoning · Causal reasoning",
        "Counterfactual demand",
    ]
    operators = [
        "Evidence activation · Graph propagation",
        "Source synthesis · Relation composition",
        "Semantic proof · Temporal analysis",
        "Causal analysis · Counterfactuals",
        "Analogy · Invention",
    ]
    for i, value in enumerate(requirements):
        d.text(186, 117 + 23 * i, value, 20, max_width=423)
    for i, value in enumerate(operators):
        d.text(632, 117 + 23 * i, value, 20, max_width=406)

    d.rect(26, 231, 5, 57, PLUM)
    d.text(38, 253, "Expression", 20, PLUM, 600, max_width=128)
    for i, value in enumerate([
        "Semantic preservation",
        "Surface transformation · Format strength",
        "Audience adaptation · Brevity / detail",
    ]):
        d.text(186, 242 + 23 * i, value, 20, max_width=423)
    d.text(632, 242, "Transformation · Translation", 20, max_width=406)

    d.rect(26, 313, 5, 35, ROSE)
    d.text(38, 336, "Execution", 20, ROSE, 600, max_width=128)
    d.text(186, 327, "Executable artifact demand", 20, max_width=423)
    d.text(186, 350, "Action commitment", 20, max_width=423)
    d.text(632, 327, "Program planning · Workspace repair", 20, max_width=406)
    d.text(632, 350, "Action planning", 20, max_width=406)

    d.rect(26, 374, 5, 35, INK)
    d.text(38, 397, "Interaction", 20, INK, 600, max_width=128)
    d.text(186, 388, "Dialogue dependence", 20, max_width=423)
    d.text(186, 411, "Uncertainty tolerance", 20, max_width=423)
    d.text(632, 388, "Dialogue continuation · Clarification", 20, max_width=406)
    d.text(26, 450, "Grouped for reading; activation uses the full field and current state.", 20)
    d.save("request-obligations")


def candidate_basis():
    d = Plate("SCCE: claim basis and typed proof scope for a pump route",
        "The request asks what API route controls pump alpha. The proposed source-bound relation uses role controlled for the pump and role controller for the route. Independent reversed roles fail the role identity obligation and leave typed evidence insufficient. Its own span, unadmitted evidence, and other participant pairs do not independently prove this claim.")
    d.header("A PROPOSED CLAIM HAS A PRECISE EVIDENCE SCOPE")
    d.text(26, 87, "Request", 20, PLUM, 600)
    d.text(125, 87, "What API route controls pump alpha?", 22)
    d.text(26, 122, "Claim", 20, TEAL, 600)
    d.text(105, 122, "Pump alpha is controlled by API route POST /api/pumps/alpha/control.", 20,
           max_width=933)
    d.text(26, 167, "Source relationship", 20, weight=600)
    d.text(336, 167, "Role or participant binding", 20, weight=600)
    d.text(718, 167, "Typed proof decision", 20, weight=600)
    d.line(26, 182, 1038, 182)

    rows = [
        ("Answer span only", "controlled → controller", "No independent record", INK),
        ("Unadmitted source", "controlled → controller", "Outside admitted set", INK),
        ("Independent, same pair", "controller → controlled", "Insufficient: role mismatch", ROSE),
        ("Other pair, same span", "valve gamma / reservoir nine", "Outside this claim", INK),
    ]
    for i, (owner, roles, decision, color) in enumerate(rows):
        top = 183 + i * 47
        if i == 2:
            d.rect(26, top, 1012, 47, PALE_ROSE)
        d.text(26, top + 31, owner, 20, color, 600 if i == 2 else 400, max_width=295)
        d.text(336, top + 31, roles, 20, color, max_width=365)
        d.text(718, top + 31, decision, 20, color, max_width=320)
        d.line(26, top + 47, 1038, top + 47)
    d.line(317, 182, 317, 371)
    d.line(700, 182, 700, 371)
    d.text(26, 410, "Claim bases distinguish evidence, inference, invention and action results.", 20)
    d.text(26, 439, "Typed proof evaluates only independent admitted records that bear on this claim.", 20)
    d.save("candidate-basis")


def learned_realization():
    exact = "Aster  powers pump!"
    d = Plate("SCCE: exact source-owned learned construction realization",
        "The exact output is Aster  powers pump!, with two spaces after Aster. Semantic slots occupy code-point ranges 0:5, 7:13, and 14:18. Learned literal ranges are 5:7 for two spaces, 13:14 for one space, and 18:19 for the exclamation mark. Current fact owners bind the semantic slots.")
    d.header("MEANING SLOTS + SOURCE-OWNED LITERAL STRUCTURE")
    d.text(26, 94, "Observed source", 21, weight=600)
    char_w = pdfmetrics.stringWidth(" ", "Cognition-Mono", 32)
    d.rect(330 + 5 * char_w, 65, 2 * char_w, 37, PALE_PLUM)
    d.text(330, 94, exact, 32, mono=True)
    d.line(26, 113, 1038, 113)

    d.text(26, 162, "Stored construction", 21, weight=600)
    pieces = [
        ("subject", "[0,5)", 140, TEAL, PALE_TEAL),
        ("2 spaces", "[5,7)", 112, PLUM, PALE_PLUM),
        ("relation", "[7,13)", 170, TEAL, PALE_TEAL),
        ("space", "[13,14)", 92, PLUM, PALE_PLUM),
        ("object", "[14,18)", 130, TEAL, PALE_TEAL),
        ("!", "[18,19)", 92, PLUM, PALE_PLUM),
    ]
    d.text(26, 211, "Code-point spans", 20)
    x = 290
    centers = []
    for name, span, width, color, fill in pieces:
        d.rect(x, 134, width, 50, fill)
        d.line(x, 184, x + width, 184, color, 3)
        d.text(x + width / 2, 166, name, 20, color, 600, anchor="middle", max_width=width - 8)
        d.text(x + width / 2, 211, span, 20, color, mono=True, anchor="middle", max_width=width - 6)
        centers.append(x + width / 2)
        x += width

    d.text(26, 273, "Current meaning", 21, weight=600)
    for index, value in ((0, "Aster"), (2, "powers"), (4, "pump")):
        d.text(centers[index], 273, value, 24, TEAL, 600, anchor="middle")
        d.line(centers[index] - 48, 284, centers[index] + 48, 284, TEAL, 1.8)
    d.text(290, 312, "Current evidence must bind all three semantic roles.", 20, max_width=748)
    d.line(26, 331, 1038, 331)

    d.text(26, 376, "Emitted surface", 21, weight=600)
    d.rect(330 + 5 * char_w, 347, 2 * char_w, 37, PALE_PLUM)
    x = 330
    for text_value, color in [("Aster", TEAL), ("  ", PLUM), ("powers", TEAL), (" ", PLUM), ("pump", TEAL), ("!", PLUM)]:
        x += d.text(x, 376, text_value, 32, color, mono=True)
    d.text(26, 438, "Slots use current fact owners. Literal order, spacing and punctuation stay source-owned.", 20)
    d.save("learned-realization")


if __name__ == "__main__":
    request_obligations()
    candidate_basis()
    learned_realization()
    print("Generated request-obligations, candidate-basis and learned-realization: SVG, vector PDF, PNG, final-scale PNG.")
