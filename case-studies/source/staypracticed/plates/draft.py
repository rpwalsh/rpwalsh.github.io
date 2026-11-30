"""Deterministic engineering-drawing primitives for the StayPracticed plates.

The drawing convention carries forward Castlehale's approved ink, graphite,
teal and paper palette. Geometry is symbolic: it depicts data responsibility
and execution boundaries, never physical hardware or fabricated values.
"""

from html import escape
from pathlib import Path
import random
import subprocess

OUT = Path(__file__).parent
INK = "#263740"
TEAL = "#247b77"
GREY = "#718087"
PALE = "#e7efec"
PAPER = "#fcfbf8"


class Draft:
    def __init__(self, title, height=420, description=""):
        self.width = 1064
        self.height = height
        self.random = random.Random(title)
        self.parts = [
            f'<svg xmlns="http://www.w3.org/2000/svg" width="1064" height="{height}" viewBox="0 0 1064 {height}">',
            f"<title>{escape(title)}</title>",
            f"<desc>{escape(description or (title + '. Logical engineering section showing data, execution and access boundaries.'))}</desc>",
            f'<rect width="1064" height="{height}" fill="{PAPER}"/>',
            '<defs><pattern id="section-hatch" width="8" height="8" patternUnits="userSpaceOnUse" patternTransform="rotate(35)">',
            '<path d="M0 0V8" stroke="#718087" stroke-width=".65" opacity=".38"/></pattern>',
            '<pattern id="fine-hatch" width="5" height="5" patternUnits="userSpaceOnUse" patternTransform="rotate(-35)">',
            '<path d="M0 0V5" stroke="#718087" stroke-width=".45" opacity=".3"/></pattern></defs>',
        ]

    def line(self, x1, y1, x2, y2, color=INK, width=1.45, dash=None, pencil=True, opacity=1):
        dashed = f' stroke-dasharray="{dash}"' if dash else ""
        self.parts.append(
            f'<path d="M{x1:g} {y1:g}L{x2:g} {y2:g}" fill="none" '
            f'stroke="{color}" stroke-width="{width:g}" stroke-linecap="round" opacity="{opacity:g}"{dashed}/>'
        )
        if pencil and not dash:
            dx = self.random.uniform(-1.15, 1.15)
            dy = self.random.uniform(-0.85, 0.85)
            self.parts.append(
                f'<path d="M{x1 + dx:.2f} {y1 + dy:.2f}L{x2 + dx:.2f} {y2 + dy:.2f}" '
                f'fill="none" stroke="{color}" stroke-width=".6" opacity=".23"/>'
            )

    def polyline(self, points, color=INK, width=1.45, dash=None, pencil=True):
        for first, second in zip(points, points[1:]):
            self.line(*first, *second, color=color, width=width, dash=dash, pencil=pencil)

    def polygon(self, points, fill="none", stroke=INK, width=1.45):
        pairs = " ".join(f"{x:g},{y:g}" for x, y in points)
        self.parts.append(
            f'<polygon points="{pairs}" fill="{fill}" stroke="{stroke}" '
            f'stroke-width="{width:g}" stroke-linejoin="round"/>'
        )

    def rect(self, x, y, width, height, fill="none", stroke=INK, line_width=1.3):
        self.parts.append(
            f'<rect x="{x:g}" y="{y:g}" width="{width:g}" height="{height:g}" '
            f'fill="{fill}" stroke="{stroke}" stroke-width="{line_width:g}"/>'
        )

    def path(self, value, fill="none", stroke=INK, width=1.45, dash=None):
        dashed = f' stroke-dasharray="{dash}"' if dash else ""
        self.parts.append(
            f'<path d="{value}" fill="{fill}" stroke="{stroke}" '
            f'stroke-width="{width:g}" stroke-linecap="round" stroke-linejoin="round"{dashed}/>'
        )

    def circle(self, x, y, radius, fill=PAPER, stroke=INK, width=1):
        self.parts.append(
            f'<circle cx="{x:g}" cy="{y:g}" r="{radius:g}" fill="{fill}" '
            f'stroke="{stroke}" stroke-width="{width:g}"/>'
        )

    def dot(self, x, y, radius=2.7, color=TEAL):
        self.circle(x, y, radius, fill=color, stroke=color, width=0)

    def text(self, x, y, value, size=18, color=INK, weight=400, anchor="start", halo=False):
        if size < 17:
            raise ValueError("Plate labels must be at least 17 px at 1064 px width")
        knockout = f' stroke="{PAPER}" stroke-width="4" paint-order="stroke" stroke-linejoin="round"' if halo else ""
        self.parts.append(
            f'<text x="{x:g}" y="{y:g}" font-family="Open Sans,sans-serif" '
            f'font-size="{size:g}" font-weight="{weight}" fill="{color}" '
            f'text-anchor="{anchor}"{knockout}>{escape(str(value))}</text>'
        )

    def lines(self, x, y, values, size=18, leading=25, color=INK, weight=400, halo=False):
        for row, value in enumerate(values):
            self.text(x, y + row * leading, value, size, color, weight, halo=halo)

    def title(self, value):
        self.text(28, 29, value, size=20, weight=600)

    def leader(self, points, color=GREY, endpoint=True):
        self.polyline(points, color=color, width=.95)
        if endpoint:
            self.dot(*points[0])

    def callout(self, number, points, x, y, heading, details):
        self.leader(points)
        self.circle(x, y - 6, 11, stroke=TEAL, width=1.3)
        self.text(x, y, number, 17, TEAL, 600, anchor="middle")
        self.text(x + 22, y, heading, 20, INK, 600)
        self.lines(x + 22, y + 27, details, 18, 25, GREY)

    def datum(self, x1, y1, x2, y2):
        self.line(x1, y1, x2, y2, GREY, .65, dash="4 7", pencil=False)

    def tick(self, x, y, color=GREY):
        self.line(x - 5, y + 4, x + 5, y - 4, color, .85)

    def bracket(self, x1, y, x2, label, below=False):
        self.line(x1, y, x2, y, GREY, .85)
        self.tick(x1, y)
        self.tick(x2, y)
        self.text((x1 + x2) / 2, y + (25 if below else -10), label, 17, GREY, anchor="middle")

    def save(self, name, export=True):
        svg = OUT / f"{name}.svg"
        svg.write_text("".join(self.parts) + "</svg>", encoding="utf-8")
        if export:
            for extension in ("png", "pdf"):
                target = OUT / f"{name}.{extension}"
                subprocess.run(
                    ["inkscape", str(svg), f"--export-type={extension}", f"--export-filename={target}"],
                    check=True, stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL,
                )
        return svg


def project(origin, u, v):
    """Shared axonometric construction grid; all actual labels remain horizontal."""
    x, y = origin
    return x + u + .66 * v, y + .18 * u - .36 * v


def plane(draft, origin, width, depth, thickness=12, fill=PAPER, rows=0, columns=0):
    """Sectioned data face. Callers must put meaningful content on the face."""
    a = project(origin, 0, 0)
    b = project(origin, width, 0)
    c = project(origin, width, depth)
    d = project(origin, 0, depth)
    draft.polygon([a, b, c, d], fill, width=1.8)
    draft.polygon([a, b, (b[0], b[1] + thickness), (a[0], a[1] + thickness)], "url(#section-hatch)", width=1.35)
    draft.polygon([b, c, (c[0], c[1] + thickness), (b[0], b[1] + thickness)], "#eef0e9", width=1.15)
    for v in (0, depth):
        draft.line(*project(origin, -10, v), *project(origin, width + 10, v), GREY, .5)
    for u in (0, width):
        draft.line(*project(origin, u, -14), *project(origin, u, depth + 14), GREY, .5)
    for row in range(1, rows):
        draft.line(*project(origin, 8, depth * row / rows), *project(origin, width - 8, depth * row / rows), GREY, .55, pencil=False)
    for column in range(1, columns):
        draft.line(*project(origin, width * column / columns, 6), *project(origin, width * column / columns, depth - 6), GREY, .55, pencil=False)
    return [a, b, c, d]


def cut_wall(draft, x, y, width, height, depth=14, fill=PAPER):
    """An orthographic boundary with a hatched cut edge, not a rounded app box."""
    draft.rect(x, y, width, height, fill)
    draft.polygon([(x, y), (x + depth, y - depth), (x + width + depth, y - depth), (x + width, y)], "#f0f2ec")
    draft.polygon([(x + width, y), (x + width + depth, y - depth), (x + width + depth, y + height - depth), (x + width, y + height)], "url(#section-hatch)")
    draft.line(x - 8, y - 5, x + width + depth + 9, y - 5, GREY, .5)
    draft.line(x - 8, y + height + 5, x + width + 9, y + height + 5, GREY, .5)


def open_channel(draft, start, end, width=34, color=INK):
    """Parallel section edges describe a typed crossing; never imply a service hop."""
    x1, y1 = start
    x2, y2 = end
    draft.line(x1, y1, x2, y2, color, 1.6)
    draft.line(x1, y1 + width, x2, y2 + width, color, 1.6)
    draft.line(x1 - 5, y1 - 5, x2 + 5, y2 - 5, GREY, .45)
    draft.line(x1 - 5, y1 + width + 5, x2 + 5, y2 + width + 5, GREY, .45)
