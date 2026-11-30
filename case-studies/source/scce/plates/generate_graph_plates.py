#!/usr/bin/env python3
"""Rebuild the four SCCE graph plates as SVG, vector PDF, and PDF inspection PNG.

No source repository state is changed. All numerical specimens are explanatory
operators or record layouts derived from the checked-in kernel contracts.
Dependencies: Inkscape and Poppler (pdftoppm); the drawing itself is stdlib SVG.
"""

from pathlib import Path
import html
import math
import shutil
import subprocess


HERE = Path(__file__).resolve().parent
W, H = 1064, 450
INK = "#2D3043"
PAPER = "#FCFBF8"
PLUM = "#76548C"
TEAL = "#357C80"
ROSE = "#A44C70"
RULE = "#D9DCE3"
SANS = "DejaVu Sans"
MONO = "DejaVu Sans Mono"


class Plate:
    def __init__(self, title, description):
        self.items = [
            f'<svg xmlns="http://www.w3.org/2000/svg" width="{W}" height="{H}" viewBox="0 0 {W} {H}" role="img">',
            f"<title>{html.escape(title)}</title>",
            f"<desc>{html.escape(description)}</desc>",
            f'<rect width="{W}" height="{H}" fill="{PAPER}"/>',
        ]

    def text(self, x, y, s, size=22, color=INK, weight=400, anchor="start", mono=False, opacity=1):
        assert size >= 20, (s, size)
        self.items.append(
            f'<text x="{x}" y="{y}" font-family="{MONO if mono else SANS}" font-size="{size}" '
            f'font-weight="{weight}" text-anchor="{anchor}" fill="{color}" opacity="{opacity}">{html.escape(s)}</text>'
        )

    def line(self, x1, y1, x2, y2, color=RULE, width=1.5, dash=None):
        dash = f' stroke-dasharray="{dash}"' if dash else ""
        self.items.append(f'<line x1="{x1}" y1="{y1}" x2="{x2}" y2="{y2}" stroke="{color}" stroke-width="{width}"{dash}/>')

    def rect(self, x, y, w, h, fill=RULE, opacity=1, rx=0, stroke=None):
        stroke = f' stroke="{stroke}" stroke-width="1.5"' if stroke else ""
        self.items.append(f'<rect x="{x}" y="{y}" width="{w}" height="{h}" rx="{rx}" fill="{fill}" opacity="{opacity}"{stroke}/>')

    def circle(self, x, y, r, fill=PAPER, stroke=INK, width=2):
        self.items.append(f'<circle cx="{x}" cy="{y}" r="{r}" fill="{fill}" stroke="{stroke}" stroke-width="{width}"/>')

    def path(self, d, color=INK, width=1.7, fill="none"):
        self.items.append(f'<path d="{d}" stroke="{color}" stroke-width="{width}" fill="{fill}"/>')

    def arrow(self, x1, y, x2, color=INK):
        self.line(x1, y, x2-8, y, color, 2)
        self.path(f"M {x2-10} {y-5} L {x2} {y} L {x2-10} {y+5}", color, 1.5, color)

    def matrix(self, x, y, rows, cell_w=55, cell_h=43, font_size=23, highlight=None, labels=None, rowlabels=None):
        """x,y are the top-left of the first cell; text is centered in cells."""
        nrows, ncols = len(rows), len(rows[0])
        highlight = highlight or {}
        if labels:
            for j, label in enumerate(labels):
                self.text(x+(j+.5)*cell_w, y-17, label, 21, PLUM if label == "R" else INK, 600, "middle")
        if rowlabels:
            for i, label in enumerate(rowlabels):
                self.text(x-27, y+(i+.5)*cell_h+8, label, 21, PLUM if label == "R" else INK, 600, "middle")
        for i, row in enumerate(rows):
            for j, value in enumerate(row):
                if (i,j) in highlight:
                    self.rect(x+j*cell_w+4, y+i*cell_h+3, cell_w-8, cell_h-6, highlight[(i,j)], .13, 4)
                is_zero = str(value) in ("0", "0.0")
                self.text(x+(j+.5)*cell_w, y+(i+.5)*cell_h+8, str(value), font_size, INK,
                          500 if not is_zero else 400, "middle", True, .48 if is_zero else 1)
        left, right = x-8, x+ncols*cell_w+8
        bottom = y+nrows*cell_h
        self.path(f"M {left+7} {y} H {left} V {bottom} H {left+7}")
        self.path(f"M {right-7} {y} H {right} V {bottom} H {right-7}")

    def save(self, stem):
        path = HERE / f"{stem}.svg"
        path.write_text("\n".join(self.items + ["</svg>\n"]), encoding="utf-8")
        return path


def relation_incidence():
    p = Plate(
        "One relation, four typed ports",
        "A typed port ledger retains an omitted participant. The reversible activation projection contains actor A, theme T, time D, and relation node R. Four ports produce four incidence records and three activation edges."
    )
    p.text(34, 38, "One relation, four typed ports", 27, weight=600)
    p.text(34, 73, "Qualifiers, modality and evidence remain attached to the relation", 21)
    p.line(34, 91, 1030, 91)
    columns = [(34, "PORT"), (191, "ROLE"), (338, "STATE"), (493, "NODE")]
    for x, label in columns:
        p.text(x, 124, label, 20, PLUM, 600)
    rows = [
        ("actor", "actor", "observed", "A"),
        ("theme", "theme", "observed", "T"),
        ("time", "time", "observed", "D"),
        ("implicit", "implicit", "omitted", "null"),
    ]
    for i, row in enumerate(rows):
        y = 166 + 49*i
        if i == 3:
            p.rect(27, y-28, 541, 41, ROSE, .08, 3)
        for (x, _), value in zip(columns, row):
            p.text(x, y, value, 22, ROSE if i == 3 and value in ("omitted", "null") else INK, mono=value == "null")
        if i < 3:
            p.line(34, y+17, 562, y+17, RULE, 1)
    p.line(601, 110, 601, 376)
    p.text(816, 123, "ACTIVATION PROJECTION", 20, PLUM, 600, "middle")
    matrix = [[0,0,0,1],[0,0,0,1],[0,0,0,1],[1,1,1,0]]
    highlights = {(i,j): TEAL for i in range(4) for j in range(4) if matrix[i][j]}
    p.matrix(700, 171, matrix, 70, 43, 23, highlights, ["A","T","D","R"], ["A","T","D","R"])
    p.text(34, 363, "Derived members: [A, T, D]", 22, mono=True)
    p.text(697, 377, "R preserves the event identity", 20)
    p.line(34, 398, 1030, 398)
    p.text(34, 432, "4 ports", 23, PLUM, 600)
    p.text(263, 432, "4 incidence records", 23, weight=500)
    p.text(662, 432, "3 activation edges", 23, TEAL, 600)
    return p.save("relation-incidence")


def field_computation():
    p = Plate(
        "Directed activation and symmetric potential",
        "The left operator performs personalized random-walk activation on directed A to B to C, returning dangling C mass to seed A. The right operator is a distinct symmetric damped-Laplacian potential calculation with conductance 0.8 and damping 0.08."
    )
    p.text(34, 38, "Local computation over an admitted neighborhood", 27, weight=600)
    p.line(34, 56, 1030, 56)
    p.text(34, 90, "Directed query activation", 24, PLUM, 600)
    p.text(555, 90, "Symmetric potential", 24, TEAL, 600)
    p.line(526, 75, 526, 430)

    # Real directed graph glyph; the dangling policy is recorded separately.
    for x, letter in [(75,"A"),(192,"B"),(309,"C")]:
        p.circle(x, 135, 18, PAPER, PLUM if letter == "A" else INK)
        p.text(x, 143, letter, 21, PLUM if letter == "A" else INK, 600, "middle")
    p.arrow(96, 135, 168, INK)
    p.arrow(213, 135, 285, INK)
    p.text(355, 129, "Seed", 20)
    p.text(355, 157, "v = [1,0,0]", 20, mono=True)
    p.text(34, 190, "P", 23, PLUM, 600, mono=True)
    p.matrix(73, 213, [[0,1,0],[0,0,1],[1,0,0]], 52, 39, 22,
             {(0,1):PLUM,(1,2):PLUM,(2,0):ROSE})
    p.text(276, 190, "Mass at equilibrium", 20)
    mass = [1/(1+.85+.85**2), .85/(1+.85+.85**2), .85**2/(1+.85+.85**2)]
    for i, (letter, value) in enumerate(zip("ABC", mass)):
        y = 238 + i*41
        p.text(279, y, letter, 22, weight=500)
        p.rect(310, y-18, 108, 18, RULE, .6, 1)
        p.rect(310, y-18, 108*value/.4, 18, PLUM, 1, 1)
        p.text(429, y, f"{value:.4f}", 20, mono=True)
    p.text(34, 369, "r = 0.15v + 0.85Pᵀr", 23, mono=True)
    p.text(34, 410, "Dangling C returns mass to v", 20, ROSE)
    p.text(34, 437, "Stored edges remain A→B and B→C", 20)

    # Conductance glyph is symmetric; it is not a semantic inverse relation.
    for x, letter in [(606,"A"),(790,"B"),(974,"C")]:
        p.circle(x, 135, 18, PAPER, TEAL)
        p.text(x, 143, letter, 21, TEAL, 600, "middle")
    p.line(627, 135, 769, 135, TEAL, 2.4)
    p.line(811, 135, 953, 135, TEAL, 2.4)
    p.text(698, 126, "0.8", 20, TEAL, anchor="middle", mono=True)
    p.text(882, 126, "0.8", 20, TEAL, anchor="middle", mono=True)
    p.text(555, 190, "L꜀ + 0.08I", 22, TEAL, 500, mono=True)
    p.matrix(708, 207, [["0.88","−0.8","0"],["−0.8","1.68","−0.8"],["0","−0.8","0.88"]], 92, 39, 22,
             {(0,0):TEAL,(1,1):TEAL,(2,2):TEAL})
    p.text(555, 369, "(L꜀ + 0.08I)u = b", 23, mono=True)
    p.text(555, 410, "Support and contradiction solve separately", 20)
    p.text(555, 437, "96 nodes · 256 edges · 24 iterations", 20)
    return p.save("field-computation")


def active_memory():
    p = Plate(
        "Different budgets, different jobs",
        "Separate bounds govern the hydrated neighborhood, one hot query, and the shared request-slice cache. Evidence-first graph retrieval widens from 16 nodes and 32 edges to 32 and 64, then 64 and 128, only for missing evidence coverage."
    )
    p.text(34, 38, "Different budgets, different jobs", 27, weight=600)
    p.line(34, 56, 1030, 56)
    p.line(351, 77, 351, 310)
    p.line(694, 77, 694, 310)
    p.text(34, 91, "HYDRATED NEIGHBORHOOD", 20, PLUM, 600)
    p.text(381, 91, "ONE HOT QUERY", 20, TEAL, 600)
    p.text(725, 91, "SHARED SLICE CACHE", 20, PLUM, 600)
    p.text(34, 151, "16", 51, PLUM, 500)
    p.text(114, 150, "MiB", 30)
    p.text(34, 188, "640 nodes · 1,280 edges", 22)
    p.text(34, 223, "320 evidence spans", 22)
    p.text(34, 263, "Node body ≤ 32 KiB", 21)
    p.text(34, 296, "Estimated byte allowance", 20)

    p.text(381, 151, "2", 51, TEAL, 500)
    p.text(425, 150, "hops", 30)
    for y, value, label in [(188,96,"nodes"),(223,192,"edges"),(258,48,"hyperedges")]:
        p.text(381, y, f"{value} {label}", 21)
        p.rect(552, y-17, 110, 17, RULE, .6, 1)
        p.rect(552, y-17, 110*value/192, 17, TEAL, 1, 1)
    p.text(381, 296, "24 seeds · 4 + 4 branches", 20)

    p.text(725, 151, "256", 51, PLUM, 500)
    p.text(851, 150, "MiB", 30)
    # Exactly 128 entry marks; their bytes need not be equal.
    for row in range(8):
        for col in range(16):
            p.rect(725+col*18, 177+row*11.5, 13, 7.5, PLUM, .36 if (row+col)%4 else .8, 1)
    p.text(725, 296, "128 cached slices", 21)

    p.line(34, 321, 1030, 321)
    p.text(34, 356, "EVIDENCE-FIRST", 20, TEAL, 600)
    p.text(34, 390, "Widen for missing coverage", 20)
    for x, label in [(439,"16 / 32"),(661,"32 / 64"),(900,"64 / 128")]:
        p.text(x, 361, label, 30, TEAL, 500, "middle", True)
        p.text(x, 391, "nodes / edges", 20, anchor="middle")
    p.arrow(526, 349, 564, TEAL)
    p.arrow(755, 349, 794, TEAL)
    p.text(34, 437, "The query frontier stays bounded as the shared cache grows.", 22)
    return p.save("active-memory")


def evidence_ownership():
    p = Plate(
        "Append support, preserve the graph object",
        "A graph edge holds compact intrinsic fields while a normalized association ledger holds its supporting evidence. A bounded page explicitly reports partial coverage; a direct authorized membership lookup establishes the missing membership."
    )
    p.text(34, 38, "Append support, preserve the graph object", 27, weight=600)
    p.line(34, 56, 1030, 56)
    p.text(34, 93, "INTRINSIC EDGE", 20, PLUM, 600)
    p.text(553, 93, "EVIDENCE ASSOCIATIONS", 20, TEAL, 600)
    p.line(518, 77, 518, 302)
    p.text(34, 143, "E   A → B   relation.r", 24, mono=True)
    p.text(34, 185, "alpha 0.8 · weight 0.7", 23)
    p.text(34, 229, "evidence_ids = []", 25, PLUM, 500, mono=True)
    p.text(34, 270, "Evidence and source labels", 21)
    p.text(34, 300, "join into the graph owner.", 21)

    cols = [(553,"ORDER"),(654,"KIND"),(755,"OWNER"),(869,"EVIDENCE")]
    for x, label in cols:
        p.text(x, 130, label, 20, weight=600)
    for i in range(3):
        y = 173 + i*42
        if i == 2:
            p.rect(541, y-27, 489, 37, TEAL, .12, 3)
        for (x,_), value in zip(cols,[str(i+1),"edge","E",f"evidence.{i+1}"]):
            p.text(x, y, value, 21, TEAL if i == 2 else INK, 500 if i == 2 else 400, mono=True)
        if i < 2:
            p.line(553, y+13, 1030, y+13, RULE, 1)
    p.text(553, 299, "A duplicate inserts no new membership.", 20)
    p.line(34, 321, 1030, 321)
    p.text(34, 357, "Page: [evidence.1, evidence.2]", 21, mono=True)
    p.text(34, 391, "coverage: partial · cursor: 2", 21, ROSE)
    p.line(518, 340, 518, 402)
    p.text(553, 357, "Lookup: (E, evidence.3)", 21, mono=True)
    p.text(553, 391, "present: true · coverage: complete", 21, TEAL)
    p.text(34, 437, "Direct lookup establishes the required membership.", 22)
    return p.save("evidence-ownership")


def export(svg):
    pdf = svg.with_suffix(".pdf")
    subprocess.run(["inkscape", str(svg), "--export-type=pdf", f"--export-filename={pdf}"], check=True, capture_output=True)
    subprocess.run(["pdftoppm", "-singlefile", "-r", "96", "-png", str(pdf), str(svg.with_suffix(""))], check=True, capture_output=True)


def main():
    for command in ("inkscape", "pdftoppm"):
        if not shutil.which(command):
            raise SystemExit(f"Required executable is missing: {command}")
    for create in (relation_incidence, field_computation, active_memory, evidence_ownership):
        svg = create()
        export(svg)
        print(svg.stem)


if __name__ == "__main__":
    main()
