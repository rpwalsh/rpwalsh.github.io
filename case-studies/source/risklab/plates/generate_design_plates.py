"""Reproduce the RiskLab style proof and icon grammar figures as SVG/PDF/PNG."""

from html import escape
from pathlib import Path
import subprocess

OUT = Path(__file__).parent
INK = "#2D3043"
SLATE = "#626879"
PAPER = "#FCFBF8"
INDIGO = "#526A9C"
BERRY = "#A44C70"
GRID = "#D9DCE3"


class Drawing:
    def __init__(self, title, height):
        self.height = height
        self.parts = [
            f'<svg xmlns="http://www.w3.org/2000/svg" width="1064" height="{height}" viewBox="0 0 1064 {height}">',
            f'<title>{escape(title)}</title>',
            f'<desc>{escape(title)}. Exact implementation specimen with orthographic construction and readable type.</desc>',
            f'<rect width="1064" height="{height}" fill="{PAPER}"/>',
        ]

    def line(self, x1, y1, x2, y2, color=GRID, width=1, dash=None):
        suffix = f' stroke-dasharray="{dash}"' if dash else ""
        self.parts.append(
            f'<path d="M{x1:g} {y1:g}L{x2:g} {y2:g}" fill="none" stroke="{color}" stroke-width="{width:g}"{suffix}/>'
        )

    def polyline(self, points, color=SLATE, width=1.2):
        pairs = " ".join(f"{x:g},{y:g}" for x, y in points)
        self.parts.append(f'<polyline points="{pairs}" fill="none" stroke="{color}" stroke-width="{width:g}"/>')

    def rect(self, x, y, w, h, fill="none", stroke=GRID, width=1):
        self.parts.append(
            f'<rect x="{x:g}" y="{y:g}" width="{w:g}" height="{h:g}" fill="{fill}" stroke="{stroke}" stroke-width="{width:g}"/>'
        )

    def text(self, x, y, value, size=20, color=INK, weight=400, anchor="start", mono=False, opacity=1):
        if size < 20:
            raise ValueError("Labels must be at least 20 px")
        family = "DejaVu Sans Mono" if mono else "Open Sans"
        self.parts.append(
            f'<text x="{x:g}" y="{y:g}" font-family="{family},sans-serif" font-size="{size:g}" '
            f'font-weight="{weight}" fill="{color}" text-anchor="{anchor}" opacity="{opacity:g}">{escape(value)}</text>'
        )

    def circle(self, x, y, radius, fill="none", stroke=INK, width=1):
        self.parts.append(f'<circle cx="{x:g}" cy="{y:g}" r="{radius:g}" fill="{fill}" stroke="{stroke}" stroke-width="{width:g}"/>')

    def tick(self, x, y, color=SLATE):
        self.line(x - 4, y + 4, x + 4, y - 4, color, 1)

    def glyph(self, x, y, size, body, color=INK):
        scale = size / 24
        self.parts.append(
            f'<g transform="translate({x:g} {y:g}) scale({scale:g})" fill="none" stroke="{color}" '
            f'stroke-width="1.75" stroke-linecap="round" stroke-linejoin="round">{body}</g>'
        )

    def save(self, name):
        path = OUT / f"{name}.svg"
        path.write_text("".join(self.parts) + "</svg>", encoding="utf-8")
        for extension in ("pdf", "png"):
            subprocess.run(
                ["inkscape", str(path), f"--export-type={extension}", f"--export-filename={OUT / (name + '.' + extension)}"],
                check=True, stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL,
            )
        print(path)


def style_hydration():
    d = Drawing("Atomic style composition: hydration proof", 440)
    d.text(28, 30, "ATOMIC STYLE COMPOSITION · HYDRATION PROOF", 22, INK, 600)
    d.text(28, 73, "One element, two declarations", 22, INK, 600)
    d.text(724, 73, "CSS REGISTRY", 21, SLATE, 600)

    # This is a typesetting proof. Columns are held on typographic datums;
    # horizontal rules separate observations without inventing processing boxes.
    d.line(686, 62, 686, 374, GRID, 1)
    for y in (151, 224, 291, 371):
        d.line(28, y, 659, y, GRID, .9)
    d.line(147, 93, 147, 360, GRID, .7, "2 6")
    d.line(397, 93, 397, 360, GRID, .7, "2 6")

    red = "rs-button-lmmi21"
    padding = "rs-button-1b0d3go"
    blue = "rs-button-vdh2g"

    d.text(28, 111, "SERVER", 20, SLATE, 600)
    d.text(160, 111, red, 20, BERRY, mono=True)
    d.text(410, 111, padding, 20, INK, mono=True)
    d.text(160, 138, "color: red", 20, BERRY)
    d.text(410, 138, "padding: 8px", 20)

    d.text(28, 206, "HYDRATE", 20, SLATE, 600)
    d.text(160, 180, "conflictKey", 20, SLATE, mono=True)
    d.text(410, 180, "conflictKey", 20, SLATE, mono=True)
    d.text(160, 207, "color", 22, BERRY, 600)
    d.text(410, 207, "padding", 22, INK, 600)

    d.text(28, 254, "CLIENT", 20, SLATE, 600)
    d.text(160, 254, blue, 20, INDIGO, mono=True)
    d.text(160, 281, "color: blue", 20, INDIGO)

    # The old color is visibly struck from the element's proof, not erased
    # from the independent stylesheet register to the right.
    d.text(160, 317, red, 20, BERRY, mono=True, opacity=.8)
    d.line(157, 309, 356, 309, BERRY, 1.8)
    d.line(156, 314, 163, 303, BERRY, 1.2)
    d.text(28, 352, "RESULT", 20, SLATE, 600)
    d.text(160, 352, blue, 20, INDIGO, 600, mono=True)
    d.text(410, 352, padding, 20, INK, 600, mono=True)
    d.line(410, 360, 615, 360, INDIGO, 1.5)

    # Exact CSS bodies remain in insertion order. Wrapping after the selector
    # is ordinary CSS whitespace; this is the actual three-rule specimen.
    entries = [
        (111, red, "{ color:red }", BERRY),
        (188, padding, "{ padding:8px }", INK),
        (265, blue, "{ color:blue }", INDIGO),
    ]
    for y, name, body, color in entries:
        d.text(724, y, "." + name, 20, color, mono=True)
        d.text(746, y + 28, body, 20, color, mono=True)
    d.text(724, 336, "All three rules remain.", 20, SLATE)
    d.text(724, 364, "The element uses two.", 20, SLATE)
    d.text(28, 419, "Hydration restores conflict keys. Composition replaces color while retaining padding.", 20, SLATE)
    d.save("style-hydration")


# The actual authored database path and uniform modifier grammar. The figure
# uses the same primitive bodies as the file, sprite and typed rendering API.
DATABASE = '<path d="M5 6c0-2 14-2 14 0v12c0 2-14 2-14 0zM5 6c0 2 14 2 14 0M5 12c0 2 14 2 14 0"/>'
BADGE_CIRCLE = '<circle cx="18.5" cy="5.5" r="3.5"/>'
CHECK = '<path d="M16.8 5.5l1.2 1.2 2.2-2.4"/>'
ADD = '<path d="M18.5 3.8L18.5 7.2"/><path d="M16.8 5.5L20.2 5.5"/>'


def family():
    inner = f'<g transform="translate(2.4 2.4) scale(.8)">{DATABASE}</g>'
    return [
        ("base", DATABASE),
        ("circle", '<circle cx="12" cy="12" r="10"/>' + inner),
        ("square", '<rect x="2" y="2" width="20" height="20" rx="4"/>' + inner),
        ("add", DATABASE + BADGE_CIRCLE + ADD),
        ("check", DATABASE + BADGE_CIRCLE + CHECK),
    ]


def icon_grammar():
    d = Drawing("Icon grammar: database glyph and generated delivery forms", 460)
    d.text(28, 30, "ICON GRAMMAR · ONE DRAWING, SHARED DELIVERY", 22, INK, 600)

    x, y, step = 48, 89, 12
    extent = 24 * step
    # A genuine orthographic construction grid. Its dimensions are the actual
    # viewBox units, and the glyph's stroke scales with its geometry.
    for i in range(25):
        color = SLATE if i in (0, 24) else GRID
        weight = .8 if i in (0, 24) else .55
        d.line(x + i * step, y, x + i * step, y + extent, color, weight)
        d.line(x, y + i * step, x + extent, y + i * step, color, weight)
    d.line(x, 69, x + extent, 69, SLATE, 1)
    d.line(x, 77, x, 61, SLATE, .8)
    d.line(x + extent, 77, x + extent, 61, SLATE, .8)
    d.tick(x, 69)
    d.tick(x + extent, 69)
    d.text(x + extent / 2, 62, "24 units", 20, SLATE, anchor="middle")
    d.line(29, y, 29, y + extent, SLATE, 1)
    d.tick(29, y)
    d.tick(29, y + extent)
    # The number remains horizontal, with paper behind it for an unbroken read.
    d.rect(12, 218, 34, 31, PAPER, "none")
    d.text(29, 242, "24", 20, SLATE, anchor="middle")

    d.glyph(x, y, extent, DATABASE, INK)
    d.glyph(x, y, extent, BADGE_CIRCLE + CHECK, BERRY)
    d.text(48, 413, "database-check", 22, INK, 600)

    # Fine coordinate construction belongs to the drawing, not to the output
    # glyph. Callouts land on the badge's real circumference.
    cx, cy, radius = x + 18.5 * step, y + 5.5 * step, 3.5 * step
    d.line(cx, y - 1, cx, y + extent, INDIGO, .65, "2 5")
    d.line(x - 1, cy, x + extent, cy, INDIGO, .65, "2 5")
    d.polyline([(cx + 29.7, cy - 29.7), (349, 103), (360, 103)], SLATE, 1)
    d.text(369, 108, "Badge centre", 21, INK, 600)
    d.text(369, 136, "(18.5, 5.5)", 20, SLATE, mono=True)
    d.polyline([(cx + radius, cy), (349, 179), (360, 179)], SLATE, 1)
    d.text(369, 186, "Radius 3.5", 21, BERRY, 600)
    d.text(369, 215, "Additive overlay", 20, SLATE)

    # Enlarged horizontal stroke specimen has the same 12px-per-unit scale as
    # the main plan. This makes the 1.75-unit stroke a measurable dimension.
    d.text(369, 272, "Stroke 1.75", 21, INK, 600)
    d.parts.append(f'<path d="M386 307H500" fill="none" stroke="{INK}" stroke-width="21" stroke-linecap="round"/>')
    d.line(510, 296.5, 539, 296.5, SLATE, .8)
    d.line(510, 317.5, 539, 317.5, SLATE, .8)
    d.line(532, 296.5, 532, 317.5, SLATE, 1)
    d.tick(532, 296.5)
    d.tick(532, 317.5)
    d.text(369, 355, "Round caps", 20, SLATE)
    d.text(369, 383, "Round joins", 20, SLATE)

    d.line(570, 62, 570, 419, GRID, 1)
    d.text(598, 73, "THE FIVE-FORM FAMILY", 21, INK, 600)
    for index, (name, body) in enumerate(family()):
        left = 600 + index * 85
        d.glyph(left, 103, 61, body)
        d.text(left + 30.5, 190, name, 20, SLATE, anchor="middle")
    d.line(598, 209, 1034, 209, GRID, 1)
    d.text(598, 243, "ONE BODY · THREE OUTPUTS", 21, INK, 600)

    body = DATABASE + BADGE_CIRCLE + CHECK
    rows = [
        (266, "SVG file", "database-check.svg"),
        (321, "Sprite", "#risklab-database-check"),
        (376, "Typed API", "icon('database-check')"),
    ]
    for top, title, specimen in rows:
        d.glyph(598, top - 8, 40, body)
        d.text(654, top + 17, title, 20, INK, 600)
        d.text(774, top + 17, specimen, 20, SLATE, mono=True)
    d.text(598, 440, "105 base glyphs · 525 named assets", 20, SLATE)
    d.save("icon-grammar")


if __name__ == "__main__":
    style_hydration()
    icon_grammar()
