"""Exact DispatchLayer telemetry and trace specimens, exported as SVG and vector PDF.

Canvas units are 1064 wide. PDFs use the publication's 528 pt figure width.
All visible labels are at least 20 canvas units (9.92 pt in the final PDF).
The same primitives generate both formats; PNGs are inspection artifacts.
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
W = 1064
PRINT_W = 528
SCALE = PRINT_W / W
PAPER = "#FCFBF8"
INK = "#263944"
TEAL = "#285A70"
ROSE = "#7C4A64"
BRASS = "#B7893F"
RULE = "#D9DCE3"
PALE_TEAL = "#E7EEEC"
PALE_ROSE = "#F2E7E9"
PALE_BRASS = "#F1EBDD"

FONT_DIR = Path("/usr/share/fonts/truetype/dejavu")
for name, filename in (
    ("Dispatch-Sans", "DejaVuSans.ttf"),
    ("Dispatch-Bold", "DejaVuSans-Bold.ttf"),
    ("Dispatch-Mono", "DejaVuSansMono.ttf"),
):
    if name not in pdfmetrics.getRegisteredFontNames():
        pdfmetrics.registerFont(TTFont(name, str(FONT_DIR / filename)))


@dataclass
class Element:
    kind: str
    args: dict


class Plate:
    def __init__(self, title, height=450):
        self.title = title
        self.height = height
        self.elements = []
        self.rect(0, 0, W, height, PAPER)

    def rect(self, x, y, width, height, fill, stroke=None, sw=1):
        self.elements.append(Element("rect", dict(x=x, y=y, width=width, height=height,
                                                  fill=fill, stroke=stroke, sw=sw)))

    def line(self, x1, y1, x2, y2, color=RULE, width=1.4, dash=None):
        self.elements.append(Element("line", dict(x1=x1, y1=y1, x2=x2, y2=y2,
                                                  color=color, width=width, dash=dash)))

    def text(self, x, y, value, size=20, color=INK, bold=False, mono=False, anchor="start"):
        assert size >= 20, value
        font = "Dispatch-Mono" if mono else "Dispatch-Bold" if bold else "Dispatch-Sans"
        width = pdfmetrics.stringWidth(value, font, size)
        left = x - width / 2 if anchor == "middle" else x - width if anchor == "end" else x
        assert left >= 0 and left + width <= W, (self.title, value, left, width)
        assert size <= y <= self.height - 6, (self.title, value, y)
        self.elements.append(Element("text", dict(x=x, y=y, value=value, size=size,
                                                  color=color, bold=bold, mono=mono,
                                                  anchor=anchor, font=font)))
        return width

    def header(self, value):
        self.text(26, 35, value, 22, bold=True)
        self.line(26, 54, 1038, 54)

    def save(self, slug):
        svg = [f'<svg xmlns="http://www.w3.org/2000/svg" width="{W}" height="{self.height}" viewBox="0 0 {W} {self.height}" role="img" aria-labelledby="title">',
               f'<title id="title">{escape(self.title)}</title>']
        pdf_path = ROOT / f"{slug}.pdf"
        pdf = canvas.Canvas(str(pdf_path), pagesize=(PRINT_W, self.height * SCALE), pageCompression=1)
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
                pdf.rect(a["x"], self.height - a["y"] - a["height"], a["width"], a["height"],
                         stroke=int(a["stroke"] is not None), fill=1)
            elif element.kind == "line":
                dash = f' stroke-dasharray="{a["dash"]}"' if a["dash"] else ""
                svg.append(f'<line x1="{a["x1"]}" y1="{a["y1"]}" x2="{a["x2"]}" y2="{a["y2"]}" stroke="{a["color"]}" stroke-width="{a["width"]}"{dash}/>')
                pdf.setStrokeColor(HexColor(a["color"]))
                pdf.setLineWidth(a["width"])
                pdf.setDash([float(v) for v in a["dash"].split()] if a["dash"] else [])
                pdf.line(a["x1"], self.height - a["y1"], a["x2"], self.height - a["y2"])
            elif element.kind == "text":
                family = "DejaVu Sans Mono" if a["mono"] else "DejaVu Sans"
                weight = 700 if a["bold"] else 400
                svg.append(f'<text x="{a["x"]}" y="{a["y"]}" fill="{a["color"]}" font-family="{family}" font-size="{a["size"]}" font-weight="{weight}" text-anchor="{a["anchor"]}">{escape(a["value"])}</text>')
                pdf.setFillColor(HexColor(a["color"]))
                pdf.setFont(a["font"], a["size"])
                draw = pdf.drawCentredString if a["anchor"] == "middle" else pdf.drawRightString if a["anchor"] == "end" else pdf.drawString
                draw(a["x"], self.height - a["y"], a["value"])
        svg.append("</svg>")
        (ROOT / f"{slug}.svg").write_text("\n".join(svg), encoding="utf-8")
        pdf.showPage()
        pdf.save()
        doc = fitz.open(pdf_path)
        page = doc[0]
        assert len(page.get_images()) == 0, "Plate must remain a vector PDF"
        assert len(page.get_text().strip()) > 100
        page.get_pixmap(matrix=fitz.Matrix(2, 2), alpha=False).save(ROOT / f"{slug}.png")
        page.get_pixmap(matrix=fitz.Matrix(1, 1), alpha=False).save(ROOT / f"{slug}-final-scale.png")
        doc.close()


def tqv_contract():
    d = Plate("DispatchLayer: retained source quality and predictive numeric validation")
    d.header("SOURCE QUALITY AND NUMERIC VALIDITY ARE EXPLICIT CONTRACTS")
    d.text(26, 88, "TelemetrySample", 24, TEAL, bold=True)
    d.text(578, 88, "SignalState.normalize()", 22, ROSE, mono=True)
    d.line(548, 76, 548, 399)
    fields = [
        ("source_id", "string"),
        ("channel_id", "string"),
        ("asset_id", "string or null"),
        ("timestamp_utc", "datetime"),
        ("value", "scalar or null"),
        ("unit", "string or null"),
        ("quality", "Quality"),
        ("source_timestamp_utc", "datetime or null"),
        ("ingest_timestamp_utc", "datetime"),
        ("tags", "string map"),
        ("audit_hash", "generated if empty"),
    ]
    for i, (field, kind) in enumerate(fields):
        y = 119 + 26 * i
        d.text(26, y, field, 20, TEAL, mono=True)
        d.text(300, y, kind, 20)

    d.text(578, 121, "Registered numeric signals", 21, bold=True)
    d.text(578, 158, "None or a nonnumeric value", 20)
    d.text(578, 186, "missing = true; confidence = 0", 20, mono=True)
    d.line(578, 203, 1038, 203)
    d.text(578, 232, "Outside the registered range", 20)
    d.text(578, 260, "anomalous = true", 20, mono=True)
    d.text(578, 287, "confidence = min(current, 0.3)", 20, mono=True)
    d.line(578, 304, 1038, 304)
    d.text(578, 333, "Archive example: cloud_cover_pct", 20, ROSE, bold=True)
    d.text(578, 361, "value = null; missing = true", 20, mono=True)
    d.text(578, 389, "confidence = 0", 20, mono=True)
    d.line(26, 410, 1038, 410)
    d.text(26, 439, "Quality: GOOD · UNCERTAIN · BAD · MISSING · STALE", 22, TEAL, bold=True)
    d.save("workspace-tqv-contract")


def protocol_mapping():
    d = Plate("DispatchLayer: read-only adapter record mappings and exact hash inputs")
    d.header("READ-ONLY ADAPTERS PRESERVE CHANNEL IDENTITY AND UNITS")
    d.text(26, 87, "Recorded input mappings into the shared TelemetrySample contract", 21)
    columns = [(26, "Adapter"), (185, "source_id"), (450, "channel_id"), (760, "Value and unit")]
    for x, name in columns:
        d.text(x, 120, name, 21, TEAL, bold=True)
    d.line(26, 134, 1038, 134, TEAL, 1.6)
    rows = [
        ("OPC UA", "opcua:<endpoint>", ["node_id"], "node.value", "node.unit"),
        ("MQTT", "mqtt:<host>:<port>", ["topic"], 'payload.get("value")', 'payload.get("unit")'),
        ("SiteWise", "sitewise:<region>", ["alias, else", "asset_id/property_id"], "property.value", "property.unit"),
        ("Parquet", "uri or local_path", ["row.channel"], "row.value", "row.unit"),
        ("OTLP", "otel_collector", ["metric.name"], "metric.value", "metric.unit"),
    ]
    for i, (name, source, channels, value, unit) in enumerate(rows):
        y = 156 + i * 49
        d.text(26, y + 10, name, 22, bold=True)
        d.text(185, y + 10, source, 20, mono=True)
        if len(channels) == 1:
            d.text(450, y + 10, channels[0], 20, mono=True)
        else:
            d.text(450, y, channels[0], 20, mono=True)
            d.text(450, y + 22, channels[1], 20, mono=True)
        d.text(760, y, value, 20, mono=True)
        d.text(760, y + 22, unit, 20, mono=True)
        d.line(26, y + 29, 1038, y + 29)
    d.text(26, 407, "Hash inputs: source_id, channel_id, timestamp_utc, str(value)", 20, ROSE, mono=True)
    d.text(26, 437, "Sorted JSON → SHA-256 → first 16 hex characters; unit and quality remain separate.", 20)
    d.save("workspace-protocol-mapping")


def inline_audit():
    # Transcribed from an actual /sites/solar_albuquerque_1/pipeline response.
    # history_hours=43800, horizon_hours=168; source sample 2025-12-31T23:00.
    # The complete captured response is retained in the private research notes.
    d = Plate("DispatchLayer: six ordered steps in an actual inline archive-pipeline audit record")
    d.header("SIX RECORDED STEPS TRAVEL WITH THE PIPELINE RESPONSE")
    d.text(26, 86, "solar_albuquerque_1 · 43,800 h history · 168 h horizon", 21, TEAL, mono=True)
    for x, name in [(26, "Step"), (318, "Recorded input"), (667, "Recorded output")]:
        d.text(x, 120, name, 21, bold=True)
    d.line(26, 133, 1038, 133, TEAL, 1.6)
    rows = [
        ("1  Archive history", ["43,800 h; horizon 168 h"], ["43,800 rows", "latest: 2025-12-31T23:00"]),
        ("2  Signal normalization", ["6 signals"], ["6 normalized signals"]),
        ("3  Local scoring L", ["residual: -50.8451%"], ["3 interactions scored"]),
        ("4  Structural state G", ["solar; capacity 50 MW"], ["capacity factor: 0.0215", "data quality: 1.0000"]),
        ("5  Predictive evolution P", ["window: 168 h"], ["180.43 → 137.2536 MWh", "trust score: 0.2140"]),
        ("6  Drift and attribution", ["24 recent; 43,776 baseline"], ["drift: none; 1 hypothesis"]),
    ]
    top = 133
    for i, (name, inputs, outputs) in enumerate(rows):
        height = 52 if len(outputs) == 2 else 38
        y = top + (31 if len(outputs) == 2 else 24)
        if i == 4:
            d.rect(26, top, 1012, height, "#F3EBEF")
        d.text(26, y, name, 20, ROSE if i == 4 else INK, bold=True)
        d.text(318, y, inputs[0], 20)
        if len(outputs) == 1:
            d.text(667, y, outputs[0], 20)
        else:
            d.text(667, top + 20, outputs[0], 20)
            d.text(667, top + 42, outputs[1], 20)
        top += height
        d.line(26, top, 1038, top)
    d.text(26, 437, "Versions in the record: predictive_core 0.1.0; pipeline DPGL_archive.", 20, TEAL, mono=True)
    d.save("workspace-inline-audit")


def responsibility_ledger():
    d = Plate("DispatchLayer: four computational paths and their Python or Vue ownership")
    d.header("FOUR COMPUTATIONAL PATHS, EXPLICIT OWNERSHIP")
    for x, name in [(26, "Path and owner"), (286, "Input artifact"),
                    (526, "Computation"), (799, "Output")]:
        d.text(x, 88, name, 21, TEAL, bold=True)
    d.line(26, 104, 1038, 104, TEAL, 1.7)
    rows = [
        (["Resource conversion", "Python forecast API"],
         ["Weather values", "Capacity (kW)"],
         ["Solar or wind model", "Interval bounds"],
         ["P10 · P50 · P90", "kW"]),
        (["Seasonal validation", "Vue analysis"],
         ["Hourly archive", "Modeled generation"],
         ["2021–24 monthly profile", "2025 comparison"],
         ["Monthly error", "Hit rate + coverage"]),
        (["Site pipeline", "Python predictive core"],
         ["Archive history", "Typed current signals"],
         ["Local scores", "Compact structural state"],
         ["MWh forecast", "Hypotheses + ranks"]),
        (["Battery policy", "Python dispatch module"],
         ["kW · kWh · SoC", "Price (USD/MWh)"],
         ["Ordered threshold rules", "Energy and value math"],
         ["Target SoC", "Action + value"]),
    ]
    for i, columns in enumerate(rows):
        y = 138 + i * 75
        for j, (x, lines) in enumerate(zip([26, 286, 526, 799], columns)):
            d.text(x, y, lines[0], 20, INK, bold=j == 0)
            d.text(x, y + 27, lines[1], 20, ROSE if j == 0 else INK)
        d.line(26, y + 47, 1038, y + 47)
    d.text(26, 440, "Each path returns a distinct artifact; the dashboard brings the results into one view.", 20, TEAL)
    d.save("workspace-responsibility-ledger")


if __name__ == "__main__":
    ROOT.mkdir(parents=True, exist_ok=True)
    tqv_contract()
    protocol_mapping()
    inline_audit()
    responsibility_ledger()
    print("Generated four DispatchLayer SVG/vector PDF plates and inspection PNGs.")

