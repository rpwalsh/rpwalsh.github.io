#!/usr/bin/env python3
"""Reproduce the two RiskLab Charts geometry figures and vector PDF exports.

Source studied at c83e59739c07346d7e63ae5e2c4243f1dbc3c6a0:
  src/charts/advanced/ContourChart.ts:89-144
  src/scenes/Terrain3DScene.ts:588-600,670-731,889-941

Contour cells reproduce exact threshold crossings and mask-5 branches. The SVG
uses mathematical y-up coordinates; source edge names t/b are flipped by its
toPixel mapping. These are two interior cells, not adjacent cells.

Terrain uses a deterministic scalar field sampled on a 129-by-129 global grid.
The four source tile origins are (0,0), (0,64), (64,0), (64,64), with 65 vertices
per edge and a shared sample at row/column 64. This publication view draws each
fourth sample in the filled surface and each eighth grid line for legibility.
The detail shows the source's actual (a,c,b), (b,c,d) split and the shared normal.
No culling, streaming, extrusion slab, or analytics model is implied.

Requires Inkscape on PATH. No Python packages are required.
"""

from __future__ import annotations

import html
import math
from pathlib import Path
import subprocess


OUT = Path(__file__).resolve().parent
WIDTH = 1064
INK = "#2D3043"
SLATE = "#626879"
PAPER = "#FCFBF8"
INDIGO = "#526A9C"
BERRY = "#A44C70"
GRID = "#D9DCE3"


def f(value: float) -> str:
    return f"{value:.3f}".rstrip("0").rstrip(".")


def point(p: tuple[float, float]) -> str:
    return f"{f(p[0])},{f(p[1])}"


class Plate:
    def __init__(self, height: int, title: str, description: str):
        self.height = height
        self.parts = [
            f'<svg xmlns="http://www.w3.org/2000/svg" width="{WIDTH}" height="{height}" '
            f'viewBox="0 0 {WIDTH} {height}" role="img" aria-labelledby="title desc">',
            f'<title id="title">{html.escape(title)}</title>',
            f'<desc id="desc">{html.escape(description)}</desc>',
            '<style>text{font-family:"DejaVu Sans",sans-serif;font-size:20px;'
            'font-weight:400;font-variant-numeric:tabular-nums;}</style>',
            f'<rect width="{WIDTH}" height="{height}" fill="{PAPER}"/>',
        ]

    def text(self, x, y, value, *, size=20, fill=INK, anchor="start", weight=400,
             spacing=None, italic=False):
        if size < 20:
            raise ValueError("Publication labels must be at least 20 px")
        attrs = (f'x="{f(x)}" y="{f(y)}" fill="{fill}" text-anchor="{anchor}" '
                 f'style="font-size:{size}px;font-weight:{weight};'
                 f'{"font-style:italic;" if italic else ""}'
                 f'{f"letter-spacing:{spacing}px;" if spacing is not None else ""}"')
        self.parts.append(f'<text {attrs}>{html.escape(str(value))}</text>')

    def path(self, pts, *, stroke=INK, width=1.5, fill="none", opacity=None,
             close=False, dash=None):
        if not pts:
            return
        d = "M " + " L ".join(point(p) for p in pts) + (" Z" if close else "")
        attrs = f'd="{d}" fill="{fill}" stroke="{stroke}" stroke-width="{width}"'
        if opacity is not None:
            attrs += f' opacity="{opacity}"'
        if dash:
            attrs += f' stroke-dasharray="{dash}"'
        self.parts.append(f'<path {attrs} stroke-linejoin="round" stroke-linecap="round"/>')

    def circle(self, x, y, r, *, fill=PAPER, stroke=INK, width=1.5):
        self.parts.append(f'<circle cx="{f(x)}" cy="{f(y)}" r="{r}" '
                          f'fill="{fill}" stroke="{stroke}" stroke-width="{width}"/>')

    def finish(self):
        return "\n".join([*self.parts, "</svg>", ""])


def contour_cells() -> str:
    p = Plate(440, "Contour saddle cells at threshold four",
              "Two unit cells have the same high-corner mask. Edge crossings are "
              "linearly interpolated. The cell mean below or above four changes "
              "the two straight contour segments selected by marching squares.")
    p.text(532, 28, "THRESHOLD  T = 4", size=20, fill=SLATE, anchor="middle", spacing=1.2)
    cells = [
        dict(x=158, vals=(0, 8, 6, 1), mean="3.75 < 4", name="A",
             crossings={"bottom": (1/2, 0), "right": (1, 4/7),
                        "top": (2/5, 1), "left": (0, 2/3)},
             labels={"bottom": "(1/2, 0)", "right": "(1, 4/7)",
                     "top": "(2/5, 1)", "left": "(0, 2/3)"},
             segments=(("bottom", "left"), ("top", "right"))),
        dict(x=690, vals=(3, 8, 6, 2), mean="4.75 ≥ 4", name="B",
             crossings={"bottom": (1/5, 0), "right": (1, 2/3),
                        "top": (1/2, 1), "left": (0, 1/3)},
             labels={"bottom": "(1/5, 0)", "right": "(1, 2/3)",
                     "top": "(1/2, 1)", "left": "(0, 1/3)"},
             segments=(("bottom", "right"), ("top", "left"))),
    ]
    top, side = 117, 202
    for c in cells:
        left = c["x"]
        p.text(left + side/2, 65, f'{c["name"]} · Mean {c["mean"]}', size=22,
               anchor="middle", weight=600)
        xy = lambda uv: (left + uv[0]*side, top + (1-uv[1])*side)
        p.path([xy((0, 0)), xy((1, 0)), xy((1, 1)), xy((0, 1))],
               stroke=GRID, width=2, close=True)
        # Restrained centre construction guides; these are not extra contour lines.
        p.path([xy((0.5, 0)), xy((0.5, 1))], stroke=GRID, width=1, dash="3 7")
        p.path([xy((0, 0.5)), xy((1, 0.5))], stroke=GRID, width=1, dash="3 7")
        for a, b in c["segments"]:
            p.path([xy(c["crossings"][a]), xy(c["crossings"][b])], stroke=INDIGO, width=4)
        corners = [((0, 0), c["vals"][0]), ((1, 0), c["vals"][1]),
                   ((0, 1), c["vals"][2]), ((1, 1), c["vals"][3])]
        for (u, v), value in corners:
            x, y = xy((u, v))
            color = BERRY if value >= 4 else INK
            p.circle(x, y, 5.5, fill=color, stroke=color, width=1)
            p.text(x + (-13 if u == 0 else 13), y + (-12 if v else 27), value,
                   size=24, anchor="end" if u == 0 else "start", fill=color, weight=600)
        for edge, uv in c["crossings"].items():
            x, y = xy(uv)
            p.circle(x, y, 4.8, fill=PAPER, stroke=INDIGO, width=2.3)
            if edge == "bottom":
                p.text(x, y + 35, c["labels"][edge], anchor="middle", fill=SLATE)
            elif edge == "top":
                p.text(x, y - 19, c["labels"][edge], anchor="middle", fill=SLATE)
            elif edge == "left":
                p.text(x - 18, y + 7, c["labels"][edge], anchor="end", fill=SLATE)
            else:
                p.text(x + 18, y + 7, c["labels"][edge], fill=SLATE)
    p.path([(54, 383), (1010, 383)], stroke=GRID, width=1.2)
    p.text(532, 419, "u = (T − v₀) / (v₁ − v₀)    ·    P = A + u(B − A)",
           size=22, anchor="middle")
    return p.finish()


def blend(color: str, weight: float) -> str:
    # A shallow palette tint over the publication paper, not transparency stacked
    # over neighboring polygons. This keeps vector-export seams unobtrusive.
    a = tuple(int(color[i:i+2], 16) for i in (1, 3, 5))
    b = tuple(int(PAPER[i:i+2], 16) for i in (1, 3, 5))
    rgb = [round(x*weight + y*(1-weight)) for x, y in zip(a, b)]
    return "#" + "".join(f"{v:02X}" for v in rgb)


def terrain_seam() -> str:
    p = Plate(460, "Shared terrain mesh seam and triangle topology",
              "A continuous 129 by 129 elevation grid is divided into four 65 by "
              "65 vertex tiles with a 64-cell stride. Adjacent tile buffers copy "
              "the same global edge positions and normals. The enlarged cell "
              "uses triangles a-c-b and b-c-d, sharing diagonal b-c.")
    p.text(52, 32, "GLOBAL GRID  ·  129 × 129", size=20, fill=SLATE, spacing=1)
    p.text(840, 32, "SHARED-EDGE DETAIL", size=20, fill=SLATE, anchor="middle", spacing=1)

    def height(u, v):
        return (0.18 + 0.91*math.exp(-((u-.30)**2/.060 + (v-.31)**2/.115))
                + .68*math.exp(-((u-.78)**2/.075 + (v-.77)**2/.055))
                + .085*math.sin(7*u + 2*v))

    grid = [[height(c/128, r/128) for c in range(129)] for r in range(129)]
    minimum = min(map(min, grid))
    span = max(map(max, grid)) - minimum
    world_elevation = [[(v-minimum)/span for v in row] for row in grid]

    def xy(r, c):
        u, v = c/128, r/128
        return (53 + 425*u + 119*v, 208 + 110*v - 24*u - 121*grid[r][c])

    # Continuous, two-sided surface. Drawing back to front supplies a clear
    # orthographic publication view without walls or extruded tile boxes.
    for r in range(0, 128, 4):
        for c in range(0, 128, 4):
            patch = (r >= 64, c >= 64)
            color = BERRY if patch in {(False, True), (True, False)} else INDIGO
            shade = .115 + .115*(grid[r][c] / 1.2)
            fill = blend(color, shade)
            a, b, c0, d = xy(r, c), xy(r, c+4), xy(r+4, c), xy(r+4, c+4)
            p.path([a, c0, b], stroke=fill, fill=fill, width=.55, close=True)
            p.path([b, c0, d], stroke=fill, fill=fill, width=.55, close=True)
    for r in range(0, 129, 8):
        p.path([xy(r, c) for c in range(129)], stroke=GRID, width=1)
    for c in range(0, 129, 8):
        p.path([xy(r, c) for r in range(129)], stroke=GRID, width=1)
    for r in (0, 128):
        p.path([xy(r, c) for c in range(129)], stroke=SLATE, width=1.5)
    for c in (0, 128):
        p.path([xy(r, c) for r in range(129)], stroke=SLATE, width=1.5)
    p.path([xy(64, c) for c in range(129)], stroke=INDIGO, width=2.5)
    p.path([xy(r, 64) for r in range(129)], stroke=BERRY, width=2.5)

    # Place quiet tile-origin labels outside the actual surface, retaining the
    # global grid index rather than implying four independent height fields.
    p.text(52, 74, "Tile boundaries at row and column 64", size=22, weight=600)
    sample_row, sample_col = 80, 64
    seam_x, seam_y = xy(sample_row, sample_col)
    p.circle(seam_x, seam_y, 5.2, fill=PAPER, stroke=BERRY, width=2.2)
    p.path([(seam_x, seam_y+8), (seam_x, 345)], stroke=BERRY, width=1.3)
    p.text(seam_x, 371, "column 64", size=20, fill=BERRY, anchor="middle")

    # A shared edge with a neighboring partial cell and a complete split quad.
    # a,c lie on the common tile edge, and are copied into both tile buffers.
    # Magnify one actual global grid cell. Projected basis vectors correspond to
    # one grid step in world X, world Z, and world Y respectively. All four
    # vertex heights come from the same world_elevation array used for normals.
    step = 2/128
    basis_x, basis_z, basis_y = (183, 37), (-35, 124), (0, -166)
    anchor = (823, 145)
    def detail_xy(r, col):
        dc, dr = col-sample_col, r-sample_row
        dy = (world_elevation[r][col]-world_elevation[sample_row][sample_col])/step
        return (anchor[0] + dc*basis_x[0] + dr*basis_z[0] + dy*basis_y[0],
                anchor[1] + dc*basis_x[1] + dr*basis_z[1] + dy*basis_y[1])
    a = detail_xy(sample_row, sample_col)
    b = detail_xy(sample_row, sample_col+1)
    c = detail_xy(sample_row+1, sample_col)
    d = detail_xy(sample_row+1, sample_col+1)
    full_previous_a = detail_xy(sample_row, sample_col-1)
    full_previous_c = detail_xy(sample_row+1, sample_col-1)
    # Crop the neighboring cell to 62% of its width for a compact seam detail.
    previous_a = tuple(a[i]+.62*(full_previous_a[i]-a[i]) for i in (0, 1))
    previous_c = tuple(c[i]+.62*(full_previous_c[i]-c[i]) for i in (0, 1))
    p.path([previous_a, previous_c, c, a], fill=blend(INDIGO, .14), stroke=GRID, width=1.3, close=True)
    p.path([a, c, b], fill=blend(BERRY, .14), stroke="none", width=0, close=True)
    p.path([b, c, d], fill=blend(BERRY, .22), stroke="none", width=0, close=True)
    p.path([a, b, d, c], stroke=SLATE, width=1.6, close=True)
    p.path([b, c], stroke=INDIGO, width=2.5)
    p.path([a, c], stroke=BERRY, width=3.1)
    for q in (a, b, c, d):
        p.circle(*q, 4.7, fill=PAPER, stroke=INK, width=1.8)
    p.text(a[0]+11, a[1]-12, "a", size=24, italic=True)
    p.text(b[0]+12, b[1]+5, "b", size=24, italic=True)
    p.text(c[0]-18, c[1]+24, "c", size=24, anchor="end", italic=True)
    p.text(d[0]+12, d[1]+16, "d", size=24, italic=True)

    # A single shared normal, not two inconsistent vectors from separate tiles.
    origin = a
    nx = -(world_elevation[sample_row][sample_col+1]-world_elevation[sample_row][sample_col-1])/step
    nz = -(world_elevation[sample_row+1][sample_col]-world_elevation[sample_row-1][sample_col])/step
    length = math.sqrt(nx*nx+1+nz*nz)
    normal = (nx/length, 1/length, nz/length)
    screen_n = (normal[0]*basis_x[0] + normal[1]*basis_y[0] + normal[2]*basis_z[0],
                normal[0]*basis_x[1] + normal[1]*basis_y[1] + normal[2]*basis_z[1])
    screen_length = math.hypot(*screen_n)
    tip = tuple(origin[i]+76*screen_n[i]/screen_length for i in (0, 1))
    p.path([origin, tip], stroke=INK, width=2)
    angle = math.atan2(tip[1]-origin[1], tip[0]-origin[0])
    size = 10
    wing1 = (tip[0]-size*math.cos(angle-.43), tip[1]-size*math.sin(angle-.43))
    wing2 = (tip[0]-size*math.cos(angle+.43), tip[1]-size*math.sin(angle+.43))
    p.path([wing1, tip, wing2], stroke=INK, width=2)
    p.text(tip[0]-15, tip[1]+2, "n", size=25, anchor="end", italic=True)
    p.text(843, 375, "Shared position and normal", size=20, anchor="middle")

    p.path([(52, 397), (1012, 397)], stroke=GRID, width=1.2)
    p.text(52, 432, "65 × 65 vertices per tile  ·  64-cell stride", size=20)
    p.text(844, 432, "(a, c, b)  ·  (b, c, d)", size=21, anchor="middle")
    return p.finish()


def export(name: str, svg: str):
    source = OUT / f"{name}.svg"
    source.write_text(svg, encoding="utf-8")
    subprocess.run([
        "inkscape", str(source), "--export-type=pdf", "--export-text-to-path",
        f"--export-filename={OUT / (name + '.pdf')}",
    ], check=True)
    subprocess.run([
        "inkscape", str(source), "--export-type=png", f"--export-width={WIDTH}",
        f"--export-filename={OUT / (name + '.png')}",
    ], check=True)


def main():
    OUT.mkdir(parents=True, exist_ok=True)
    export("contour-cells", contour_cells())
    export("terrain-seam", terrain_seam())


if __name__ == "__main__":
    main()
