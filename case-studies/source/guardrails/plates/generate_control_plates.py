#!/usr/bin/env python3
"""Generate exact Agentic Guardrails control plates as vector SVG and PDF.

The source specimens are inert strings. This generator never executes them,
imports the application, or modifies its controls. SVG geometry uses a
1064 by 450 viewBox placed at 528 pt wide (223.31 pt high). The smallest
label is 20 viewBox units, or 9.92 pt in the final plate.

Rebuild: python generate_control_plates.py
Dependencies: Python, Inkscape, PyMuPDF. Inspection PNGs are written outside
the portfolio by default; --qa-dir can choose another temporary directory.
"""

from pathlib import Path
import argparse
import html
import json
import shutil
import subprocess

import fitz


HERE = Path(__file__).resolve().parent
W, H = 1064, 450
WIDTH_PT = 528
HEIGHT_PT = H * WIDTH_PT / W
PAPER = "#fcfbf8"
INK = "#263944"
PLUM = "#675064"
SAGE = "#56736c"
COPPER = "#a97d49"
BLUSH = "#b17d86"
RULE = "#d8dfdf"
SANS = "DejaVu Sans"
MONO = "DejaVu Sans Mono"


class Plate:
    def __init__(self, title, description):
        self.parts = [
            '<svg xmlns="http://www.w3.org/2000/svg" '
            f'width="{WIDTH_PT}pt" height="{HEIGHT_PT:.6f}pt" '
            f'viewBox="0 0 {W} {H}" role="img">',
            f'<title>{html.escape(title)}</title>',
            f'<desc>{html.escape(description)}</desc>',
            f'<rect width="{W}" height="{H}" fill="{PAPER}"/>',
        ]

    def text(self, x, y, value, size=21, color=INK, weight=400,
             anchor="start", mono=False):
        assert size >= 20, (value, size)
        self.parts.append(
            f'<text x="{x:.3f}" y="{y:.3f}" '
            f'font-family="{MONO if mono else SANS}" font-size="{size}" '
            f'font-weight="{weight}" text-anchor="{anchor}" '
            f'fill="{color}">{html.escape(str(value))}</text>'
        )

    def line(self, x1, y1, x2, y2, color=RULE, width=1.5):
        self.parts.append(
            f'<line x1="{x1:.3f}" y1="{y1:.3f}" '
            f'x2="{x2:.3f}" y2="{y2:.3f}" '
            f'stroke="{color}" stroke-width="{width}"/>'
        )

    def rect(self, x, y, width, height, fill=RULE, opacity=1):
        self.parts.append(
            f'<rect x="{x:.3f}" y="{y:.3f}" '
            f'width="{width:.3f}" height="{height:.3f}" '
            f'fill="{fill}" opacity="{opacity}"/>'
        )

    def circle(self, x, y, radius=7, fill=SAGE):
        self.parts.append(
            f'<circle cx="{x:.3f}" cy="{y:.3f}" '
            f'r="{radius}" fill="{fill}"/>'
        )

    def cross(self, x, y, radius=6, color=PLUM):
        self.line(x-radius, y-radius, x+radius, y+radius, color, 2.8)
        self.line(x-radius, y+radius, x+radius, y-radius, color, 2.8)

    def heading(self, title, subtitle):
        self.text(34, 37, title, 27, weight=600)
        self.text(34, 72, subtitle, 20)

    def save(self, stem):
        target = HERE / f"{stem}.svg"
        target.write_text("\n".join(self.parts + ["</svg>\n"]), encoding="utf-8")
        return target


def import_boundaries():
    p = Plate(
        "Cross-layer imports preserve ownership",
        "An adjacency matrix distinguishes actual direct cross-layer source "
        "imports from path crossings rejected by the shared AST policy. Rows "
        "are importers; columns are targets. R is the React renderer, P the "
        "preload bridge, M main-process IPC wiring, D the pure domain, S SQLite "
        "repositories, and T the shared contract. Empty cells assert no edge. "
        "Renderer calls use window.api; main wiring injects a persistence port.",
    )
    p.heading(
        "Cross-layer imports preserve ownership",
        "Actual source imports and AST-rejected path crossings",
    )
    p.text(34, 113, "IMPORTER", 20, PLUM, 600)
    p.text(370, 113, "TARGET", 20, PLUM, 600)

    keys = ["R", "P", "M", "D", "S", "T"]
    labels = [
        "React renderer", "Preload bridge", "Main IPC wiring",
        "Pure domain", "SQLite repositories", "Shared contract",
    ]
    mx, top, cw, rh = 430, 128, 100, 40
    for i, key in enumerate(keys):
        p.text(mx + cw*(i+.5), 113, key, 23, PLUM, 600, "middle")
    for i in range(7):
        p.line(mx, top+i*rh, mx+6*cw, top+i*rh)
        p.line(mx+i*cw, top, mx+i*cw, top+6*rh)
    actual = {
        ("R", "T"), ("P", "T"),
        ("M", "D"), ("M", "S"), ("M", "T"),
        ("D", "T"), ("S", "T"),
    }
    forbidden = {
        ("R", "P"), ("R", "M"), ("R", "D"), ("R", "S"),
        ("P", "R"), ("P", "M"), ("P", "D"), ("P", "S"),
        ("D", "R"), ("D", "M"), ("D", "S"),
    }
    assert not actual.intersection(forbidden)
    for i, (key, label) in enumerate(zip(keys, labels)):
        y = top+(i+.5)*rh
        p.text(34, y+7, key, 22, PLUM, 600)
        p.text(76, y+7, label, 22)
        for j, target in enumerate(keys):
            x = mx+(j+.5)*cw
            if (key, target) in actual:
                p.circle(x, y, 7, SAGE)
            elif (key, target) in forbidden:
                p.cross(x, y, 6, PLUM)

    p.circle(42, 399, 7, SAGE)
    p.text(61, 406, "Direct source import", 20)
    p.cross(340, 399, 6, PLUM)
    p.text(359, 406, "AST-rejected import", 20)
    p.text(690, 406, "Blank: no edge asserted", 20)
    p.line(34, 420, 1030, 420)
    p.text(
        34, 444,
        "Renderer uses window.api; main IPC wiring injects a persistence port.",
        20,
    )
    return p.save("control-import-boundaries")


def shell_parsing():
    p = Plate(
        "Separate executable syntax from quoted data",
        "Inert command-text specimens show the classifier's interpretation. "
        "The sudo wrapper is removed from sudo -u root rm -Rf scratch, and "
        "grouped flags expose recursive deletion, yielding an ask decision. "
        "A quoted heredoc body is data and yields no finding. An unquoted "
        "heredoc command substitution and a command after the terminator "
        "remain visible and yield ask decisions. No shown command is executed.",
    )
    p.heading(
        "Separate executable syntax from quoted data",
        "Inert command-text specimens · no command is executed",
    )
    p.text(34, 111, "INPUT TEXT", 20, PLUM, 600)
    p.text(621, 111, "MATCHED SEGMENT", 20, PLUM, 600)
    advance = 25 * .60205
    p.rect(29, 119, 13*advance+8, 34, PLUM, .12)
    p.rect(34+16*advance-3, 119, 3*advance+6, 34, COPPER, .20)
    p.text(34, 145, "sudo -u root rm -Rf scratch", 25, mono=True)
    p.text(621, 145, "rm -Rf scratch", 25, PLUM, mono=True)
    p.text(34, 182, "Wrapper removed · flags -R and -f retained", 20)
    p.text(621, 182, "ASK · recursive delete", 22, COPPER, 600)
    p.line(34, 202, 1030, 202)

    columns = [
        (34, "LITERAL BODY", ["cat <<'EOF'", "rm -rf scratch", "EOF"],
         1, SAGE, "NO FINDING"),
        (380, "EXPANDING BODY", ["cat <<EOF", "$(rm -rf scratch)", "EOF"],
         1, COPPER, "ASK"),
        (726, "AFTER TERMINATOR", ["cat <<'EOF'", "notes", "EOF", "rm -rf scratch"],
         3, COPPER, "ASK"),
    ]
    for x, label, lines, emphasized, color, result in columns:
        p.text(x, 234, label, 20, PLUM, 600)
        for i, text in enumerate(lines):
            y = 271+i*30
            if i == emphasized:
                p.rect(x-5, y-22, len(text)*20*.60205+10, 30, color, .14)
            p.text(x, y, text, 20, mono=True)
        p.text(x, 397, result, 22, color, 600)
    p.line(34, 412, 1030, 412)
    p.text(
        34, 440,
        "Literal bodies stay data; expansion and later commands remain visible.",
        20,
    )
    return p.save("control-shell-parsing")


def authority():
    p = Plate(
        "Permissions and hooks carry different authority",
        "Selected configured native permission rules are shown separately "
        "from observed hook outputs. Typed-any edits are denied by the edit "
        "hook. Editing a named mechanics file yields a notice. Editing the "
        "settings file has a native ask rule and a governance notice. Recursive "
        "deletion is classified as ask. Force-push has a native ask rule but "
        "no classifier finding. Hard reset has a native deny rule and a "
        "classifier ask finding. Git status has a native allow rule and no "
        "classifier finding. A dash does not mean permission is granted.",
    )
    p.heading(
        "Permissions and hooks carry different authority",
        "Configured native rules and independently exercised hook responses",
    )
    p.text(34, 117, "REQUEST SPECIMEN", 20, PLUM, 600)
    p.text(567, 117, "NATIVE RULE", 20, PLUM, 600)
    p.text(810, 117, "HOOK OUTPUT", 20, PLUM, 600)
    p.line(34, 133, 1030, 133, INK)
    rows = [
        ("TS: const value: any = input;", "—", "DENY"),
        ("Edit: src/main/game/rules.ts", "—", "NOTICE"),
        ("Edit: .claude/settings.json", "ASK", "NOTICE"),
        ("Bash: rm -rf scratch", "—", "ASK"),
        ("Bash: git push --force", "ASK", "—"),
        ("Bash: git reset --hard", "DENY", "ASK"),
        ("Bash: git status --short", "ALLOW", "—"),
    ]
    colors = {"DENY": PLUM, "ASK": COPPER, "ALLOW": SAGE, "NOTICE": INK, "—": INK}
    for i, (label, native, hook) in enumerate(rows):
        y = 161+i*34
        p.text(34, y, label, 20, mono=True)
        p.text(567, y, native, 21, colors[native], 600 if native != "—" else 400)
        p.text(810, y, hook, 21, colors[hook], 600 if hook != "—" else 400)
        p.line(34, y+12, 1030, y+12)
    p.text(34, 410, "A notice adds review requirements without issuing a permission decision.", 20)
    p.text(34, 441, "— = no specific native rule or no hook finding shown in this specimen.", 20)
    return p.save("control-authority")


def verification():
    p = Plate(
        "A check keeps the state it actually reached",
        "Original verification-runner fixtures use harmless test commands. "
        "The agent-check command is invoked directly; other named steps "
        "resolve package scripts. PASS means a child ran and exited zero. "
        "FAIL means a launched command exited nonzero. NOT AVAILABLE means "
        "the package script is absent. NOT RUN can mean an intentional skip "
        "or a launch failure. Only failures and launch failures make the "
        "aggregate runner exit one; other outcomes preserve distinct statuses.",
    )
    p.heading(
        "A check keeps the state it actually reached",
        "Runner fixtures · original orchestrator with harmless test commands",
    )
    p.text(34, 111, "DIRECT", 20, PLUM, 600)
    p.text(210, 111, "node scripts/agent/check.mjs", 22, mono=True)
    p.text(34, 144, "PACKAGE", 20, PLUM, 600)
    p.text(210, 144, "npm run --silent <script>", 22, mono=True)
    p.text(34, 177, "Package scripts: typecheck · test · test:e2e · lint · build", 20)
    p.line(34, 194, 1030, 194, INK)

    for x in (272, 528, 784):
        p.line(x, 213, x, 367)
    headers = [(34, "PASS", SAGE), (290, "FAIL", PLUM),
               (546, "NOT AVAILABLE", INK), (802, "NOT RUN", COPPER)]
    for x, title, color in headers:
        p.text(x, 231, title, 24, color, 600)

    p.text(34, 267, "command ran", 21)
    p.text(34, 309, "exit 0", 30, SAGE, 600, mono=True)
    p.text(34, 345, "adds no failure", 20)

    p.text(290, 267, "command ran", 21)
    p.text(290, 309, "exit 7", 30, PLUM, 600, mono=True)
    p.text(290, 345, "adds a failure", 20)

    p.text(546, 267, "script absent", 21)
    p.text(546, 309, "no child", 28, INK, 500)
    p.text(546, 345, "adds no failure", 20)

    p.text(802, 267, "intentional skip", 21)
    p.text(802, 294, "adds no failure", 20)
    p.line(802, 307, 1030, 307)
    p.text(802, 339, "launch failed", 21)
    p.text(802, 367, "ENOENT → failure", 20, PLUM)

    p.line(34, 388, 1030, 388)
    p.text(34, 421, "Runner exits 1 if a step fails or cannot launch; otherwise 0.", 22, weight=500)
    return p.save("control-verification")


def export(svg, qa_dir):
    pdf = svg.with_suffix(".pdf")
    exe = shutil.which("inkscape")
    if exe is None:
        raise RuntimeError("Inkscape is required for vector PDF export")
    subprocess.run(
        [exe, str(svg), "--export-type=pdf", f"--export-filename={pdf}"],
        check=True, stdout=subprocess.PIPE, stderr=subprocess.PIPE, text=True,
        timeout=30,
    )
    with fitz.open(pdf) as doc:
        assert len(doc) == 1
        page = doc[0]
        assert abs(page.rect.width-WIDTH_PT) < .1
        assert abs(page.rect.height-HEIGHT_PT) < .1
        assert not page.get_images(full=True), f"Unexpected raster in {pdf.name}"
        spans = [span for block in page.get_text("dict")["blocks"]
                 for line in block.get("lines", []) for span in line["spans"]]
        assert spans and min(s["size"] for s in spans) >= 9.5
        outside = [s["text"] for s in spans
                   if not page.rect.contains(fitz.Rect(s["bbox"]))]
        assert not outside, (pdf.name, "Text outside plate", outside)
        png = qa_dir / f"{svg.stem}.png"
        page.get_pixmap(matrix=fitz.Matrix(120/72, 120/72), alpha=False).save(png)
        return {
            "stem": svg.stem,
            "width_pt": round(page.rect.width, 3),
            "height_pt": round(page.rect.height, 3),
            "min_font_pt": round(min(s["size"] for s in spans), 3),
            "raster_images": 0,
            "inspection_png": str(png),
        }


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument(
        "--qa-dir", type=Path,
        default=HERE.parents[4] / "tmp" / "guardrails-control-qa",
        help="Temporary location for inspection PNGs and validation metadata",
    )
    args = parser.parse_args()
    args.qa_dir.mkdir(parents=True, exist_ok=True)
    svgs = [import_boundaries(), shell_parsing(), authority(), verification()]
    results = [export(svg, args.qa_dir) for svg in svgs]
    (args.qa_dir / "validation.json").write_text(json.dumps(results, indent=2)+"\n")
    print(json.dumps(results, indent=2))


if __name__ == "__main__":
    main()
