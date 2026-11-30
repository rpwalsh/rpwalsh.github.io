"""RiskLab UI orthographic figures, with exact source-backed state and geometry.

Only the two UI figures are generated here. SVG is the editable original;
Inkscape creates the vector PDF and the full-width PNG inspection copy.
"""

from html import escape
from pathlib import Path
import subprocess


OUT = Path(__file__).resolve().parent
INK = "#2D3043"
SLATE = "#626879"
PAPER = "#FCFBF8"
INDIGO = "#526A9C"
BERRY = "#A44C70"
GRID = "#D9DCE3"
TINT = "#EEF1F7"
WARM = "#F6EEF1"


class Plate:
    def __init__(self, title, desc, height=460):
        self.height = height
        self.parts = [
            f'<svg xmlns="http://www.w3.org/2000/svg" width="1064" height="{height}" viewBox="0 0 1064 {height}">',
            f"<title>{escape(title)}</title><desc>{escape(desc)}</desc>",
            f'<rect width="1064" height="{height}" fill="{PAPER}"/>',
            '<defs><pattern id="row-hatch" width="8" height="8" patternUnits="userSpaceOnUse">',
            f'<path d="M0 4H8" stroke="{GRID}" stroke-width="0.8"/></pattern></defs>',
        ]

    def rect(self, x, y, w, h, fill="none", stroke=INK, width=1.4):
        self.parts.append(f'<rect x="{x}" y="{y}" width="{w}" height="{h}" fill="{fill}" stroke="{stroke}" stroke-width="{width}"/>')

    def line(self, x1, y1, x2, y2, color=INK, width=1.2, dash=None):
        dashed = f' stroke-dasharray="{dash}"' if dash else ""
        self.parts.append(f'<path d="M{x1} {y1}L{x2} {y2}" fill="none" stroke="{color}" stroke-width="{width}" stroke-linecap="square"{dashed}/>')

    def path(self, commands, fill="none", stroke=INK, width=1.2):
        self.parts.append(f'<path d="{commands}" fill="{fill}" stroke="{stroke}" stroke-width="{width}" stroke-linejoin="miter"/>')

    def text(self, x, y, text, size=20, color=INK, weight=400, anchor="start", mono=False):
        if size < 20:
            raise ValueError("Every figure label must be at least 20 px.")
        font = "Liberation Mono,monospace" if mono else "Open Sans,sans-serif"
        self.parts.append(f'<text x="{x}" y="{y}" font-family="{font}" font-size="{size}" font-weight="{weight}" fill="{color}" text-anchor="{anchor}">{escape(str(text))}</text>')

    def dot(self, x, y, r=2.5, color=INDIGO):
        self.parts.append(f'<circle cx="{x}" cy="{y}" r="{r}" fill="{color}"/>')

    def tick(self, x, y, color=SLATE):
        self.line(x - 4, y + 4, x + 4, y - 4, color, 1.0)

    def bracket_v(self, x, y1, y2, color=INDIGO):
        self.line(x, y1, x, y2, color, 1.2)
        self.line(x - 5, y1, x + 5, y1, color, 1.2)
        self.line(x - 5, y2, x + 5, y2, color, 1.2)

    def save(self, name):
        svg = OUT / f"{name}.svg"
        svg.write_text("\n".join(self.parts) + "\n</svg>\n", encoding="utf-8")
        for extension in ("pdf", "png"):
            subprocess.run(
                ["inkscape", str(svg), f"--export-type={extension}", f"--export-filename={OUT / (name + '.' + extension)}"],
                check=True, stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL,
            )
        return svg


def workbench_plan():
    p = Plate(
        "Workbench plan and saved view",
        "An orthographic interface plan distinguishes global query, time and severity from the alerts panel's local owner filter. The inspector reads selection.entityId. A version 1 saved-view specimen records the same state. Selector subscriptions isolate unrelated consumers.",
    )
    p.text(24, 29, "WORKBENCH PLAN", 24, weight=600)
    p.text(714, 29, "SAVED VIEW · v1", 24, weight=600)
    p.line(24, 44, 674, 44, GRID, .9)
    p.line(714, 44, 1040, 44, GRID, .9)

    # One screen, drawn in plan. These are interface regions, not service boxes.
    p.rect(24, 66, 650, 286, PAPER)
    p.rect(24, 66, 86, 286, "#F1F2F5", stroke="none", width=0)
    p.line(110, 66, 110, 352, SLATE, 1.1)
    p.line(110, 169, 674, 169, SLATE, 1.1)
    p.line(454, 169, 454, 352, SLATE, 1.1)
    p.text(42, 100, "Ops", 22, weight=600)
    for y, w in ((129, 48), (147, 37), (190, 48), (208, 37), (251, 48), (269, 37)):
        p.line(42, y, 42 + w, y, GRID, 2)
    p.line(24, 112, 28, 112, INDIGO, 3)
    p.line(24, 112, 24, 166, INDIGO, 3)

    # Shared scope controls: normal label/value hierarchy, no ungrounded metrics.
    p.text(126, 92, "Query", 20, SLATE)
    p.text(126, 120, "service:payments", 22)
    p.text(539, 92, "Time", 20, SLATE)
    p.text(539, 120, "24h", 22)
    p.line(126, 131, 658, 131, GRID, .9)
    p.line(119, 140, 119, 159, INDIGO, 2)
    p.text(126, 156, "severity = critical", 20, INDIGO)
    p.text(658, 156, "GLOBAL", 20, INDIGO, 600, anchor="end")

    # A panel's collapse and filter data belong to its panel identity.
    p.rect(126, 185, 312, 61, PAPER, GRID, 1)
    p.text(140, 212, "Latency", 22, weight=600)
    p.text(140, 236, "collapse state", 20, SLATE)
    p.rect(400, 198, 25, 25, PAPER, GRID, 1)
    p.line(406, 210.5, 419, 210.5, SLATE, 1.5)

    p.rect(126, 257, 312, 78, PAPER, GRID, 1)
    p.text(140, 284, "Alerts", 22, weight=600)
    p.text(424, 284, "PANEL", 20, BERRY, 600, anchor="end")
    p.line(134, 301, 134, 320, BERRY, 2)
    p.text(140, 316, "owner = platform", 20, BERRY)

    p.text(470, 198, "Inspector", 22, weight=600)
    p.line(470, 210, 658, 210, GRID, .9)
    p.text(470, 241, "Server 42", 24)
    p.text(470, 271, "srv-42", 21, INDIGO, mono=True)
    p.text(470, 306, "selection.entityId", 20, SLATE)
    p.line(470, 319, 658, 319, INDIGO, 1)
    p.dot(470, 319, 2.2)

    # A restrained dimension-style leader identifies the shared control span.
    p.line(110, 357, 110, 373, GRID, .9)
    p.line(674, 357, 674, 373, GRID, .9)
    p.line(110, 367, 674, 367, SLATE, .9)
    p.tick(110, 367)
    p.tick(674, 367)
    p.text(392, 392, "Query, global filters and time share the workspace", 20, SLATE, anchor="middle")
    p.text(24, 418, "React selectors subscribe to specific state values.", 20)
    p.text(24, 444, "A selection change leaves the query consumer alone.", 20, SLATE)

    # A readable saved-state record, rather than a tiny code screenshot.
    p.line(714, 66, 714, 359, GRID, 1.1)
    x = 730
    p.text(x, 89, "query", 20, SLATE)
    p.text(x, 116, "service:payments", 22)
    p.line(x, 128, 1040, 128, GRID, .8)
    p.text(x, 153, "filters.severity", 20, INDIGO)
    p.text(x, 180, "critical", 22)
    p.line(x, 192, 1040, 192, GRID, .8)
    p.text(x, 219, "timeWindow.preset", 20, SLATE)
    p.text(1040, 219, "24h", 20, anchor="end")
    p.text(x, 250, "selection.entityId", 20, SLATE)
    p.text(1040, 250, "srv-42", 20, INDIGO, anchor="end")
    p.line(x, 263, 1040, 263, GRID, .8)
    p.text(x, 289, "panels.alerts.filters.owner", 20, BERRY)
    p.text(x, 316, "platform", 22)
    p.text(x, 347, "panels.latency.collapsed", 20, SLATE)
    p.text(x, 374, "false", 22)
    p.line(714, 394, 1040, 394, GRID, .9)
    p.text(714, 421, "Restore the same investigation.", 20)
    p.text(714, 447, "One state; one restore action.", 20, SLATE)
    return p.save("workbench-plan")


def grid_window():
    p = Plate(
        "Vanilla advanced-grid row window",
        "Illustrative calculation for 500 rows at 40 pixels each, viewport height 240 pixels, scroll offset 16800 pixels. Four preceding and four following rows surround six visible rows. Mounted zero-based rows 416 through 429 occupy the interval with exclusive end 430. Top spacer is 16640 pixels and bottom spacer is 2800 pixels. Spacer lengths are shown with compression breaks.",
    )
    p.text(24, 29, "VANILLA ADVANCED GRID", 22, weight=600)
    p.text(24, 59, "Compressed scroll extent", 20, SLATE)
    p.text(344, 29, "14 MOUNTED ROWS", 22, weight=600)
    p.text(344, 59, "Zero-based indices", 20, SLATE)
    p.text(730, 29, "WINDOW CALCULATION", 22, weight=600)
    p.text(730, 59, "Illustrative example", 20, SLATE)
    p.line(24, 73, 300, 73, GRID, .9)
    p.line(344, 73, 710, 73, GRID, .9)
    p.line(730, 73, 1040, 73, GRID, .9)

    # A compressed full extent, with clear breaks in each spacer. The middle
    # band uses a 2 px per mounted row scale solely to locate its visible subset.
    p.text(34, 101, "N = 500", 20, SLATE)
    p.rect(34, 115, 76, 292, "url(#row-hatch)", SLATE, 1.2)
    p.rect(34, 237, 76, 28, TINT, INDIGO, 1.5)
    p.rect(34, 245, 76, 12, INDIGO, INDIGO, 1.2)
    # A broken-section convention makes both spacer compressions explicit.
    for y in (181, 342):
        p.path(f"M30 {y-6} L53 {y+1} L76 {y-6} L114 {y+1} L114 {y+13} L76 {y+6} L53 {y+13} L30 {y+6} Z", PAPER, "none", 0)
        p.path(f"M34 {y-5} L53 {y+1} L76 {y-5} L110 {y+1}", stroke=SLATE, width=1.2)
        p.path(f"M34 {y+6} L53 {y+12} L76 {y+6} L110 {y+12}", stroke=SLATE, width=1.2)

    p.line(110, 148, 124, 148, SLATE, 1)
    p.text(132, 139, "Top spacer", 20, SLATE)
    p.text(132, 168, "16,640 px", 22)
    p.line(110, 251, 124, 251, INDIGO, 1)
    p.text(132, 247, "416-429", 22, INDIGO)
    p.text(132, 276, "14 mounted", 20, SLATE)
    p.line(110, 380, 124, 380, SLATE, 1)
    p.text(132, 369, "Bottom spacer", 20, SLATE)
    p.text(132, 398, "2,800 px", 22)

    # A literal enlarged mounted strip. No invented data measurements.
    table_x, table_y, row_h = 344, 100, 22
    table_w, table_h = 240, 14 * row_h
    p.text(354, 94, "Index", 20, SLATE)
    p.text(430, 94, "Track", 20, SLATE)
    p.rect(table_x, table_y, table_w, table_h, PAPER, INK, 1.2)
    p.rect(table_x, table_y + 4 * row_h, table_w, 6 * row_h, TINT, "none", 0)
    p.line(414, table_y, 414, table_y + table_h, GRID, .9)
    for i in range(14):
        y = table_y + i * row_h
        row_id = 416 + i
        if i:
            p.line(table_x, y, table_x + table_w, y, GRID, .8)
        color = INDIGO if 420 <= row_id <= 425 else SLATE
        p.text(378, y + 17, row_id, 20, color, anchor="middle")
        p.text(430, y + 17, f"TRK-{row_id}", 20, color)
    p.rect(table_x, table_y + 4 * row_h, table_w, 6 * row_h, "none", INDIGO, 2)
    p.bracket_v(604, table_y + 4 * row_h, table_y + 10 * row_h)
    p.text(620, 236, "6 visible", 22, INDIGO, 600)
    p.text(620, 265, "240 px", 20, INDIGO)
    p.text(620, 294, "420-425", 20, INDIGO)

    # Formula order matches the implemented calculation, with explicit bounds.
    p.text(730, 106, "N = 500 · H = 240 px", 20)
    p.text(730, 136, "h = 40 px · S = 16,800 px", 20)
    p.line(730, 153, 1040, 153, GRID, .9)
    p.text(730, 185, "start = max(0, floor(S/h) - 4)", 20)
    p.text(730, 216, "        = 420 - 4 = 416", 20, INDIGO)
    p.text(730, 256, "end = min(N, start + ceil(H/h) + 8)", 20)
    p.text(730, 287, "      = 416 + 6 + 8 = 430", 20, INDIGO)
    p.line(730, 309, 1040, 309, GRID, .9)
    p.text(730, 341, "Top: 416 × 40 = 16,640 px", 20)
    p.text(730, 372, "Bottom: 70 × 40 = 2,800 px", 20)
    p.text(730, 403, "end = 430 is exclusive", 20, SLATE)

    p.line(24, 425, 1040, 425, GRID, .9)
    p.text(24, 451, "Defaults: h 38 px, H 420 px. Row windowing requires virtualized and pageSize 0.", 20, SLATE)
    return p.save("grid-window")


if __name__ == "__main__":
    for make in (workbench_plan, grid_window):
        print(make())
