#!/usr/bin/env python3
"""Generate exact DispatchLayer decision plates as vector SVG/PDF and final-scale PNG.

The plates are worked arithmetic specimens, not measured forecast performance or
realized financial returns. Constants and specimens were checked against the
source implementations. All SVG text is at least 20 px, or 9.92 pt when the plate
is placed at 528 pt wide. Rebuild: python generate_decision_plates.py

Dependencies: Python, Inkscape and PyMuPDF. No network, image assets or source
repository imports are required.
"""

from pathlib import Path
import html
import math
import shutil
import subprocess
import fitz


HERE = Path(__file__).resolve().parent
W, H = 1064, 450
PAPER = "#fcfbf8"
INK = "#263944"
BLUE = "#285A70"
MULBERRY = "#7C4A64"
COPPER = "#B7893F"
RULE = "#d8dfdf"
SANS = "DejaVu Sans"
MONO = "DejaVu Sans Mono"


class Plate:
    def __init__(self, title, desc):
        self.parts = [
            f'<svg xmlns="http://www.w3.org/2000/svg" width="{W}" height="{H}" viewBox="0 0 {W} {H}" role="img">',
            f'<title>{html.escape(title)}</title><desc>{html.escape(desc)}</desc>',
            f'<rect width="{W}" height="{H}" fill="{PAPER}"/>',
        ]

    def text(self, x, y, value, size=21, color=INK, weight=400, anchor="start", mono=False):
        assert size >= 20, (value, size)
        self.parts.append(
            f'<text x="{x:.3f}" y="{y:.3f}" font-family="{MONO if mono else SANS}" font-size="{size}" '
            f'font-weight="{weight}" text-anchor="{anchor}" fill="{color}">{html.escape(str(value))}</text>'
        )

    def line(self, x1, y1, x2, y2, color=RULE, width=1.5, dash=None):
        extra = f' stroke-dasharray="{dash}"' if dash else ""
        self.parts.append(f'<line x1="{x1:.3f}" y1="{y1:.3f}" x2="{x2:.3f}" y2="{y2:.3f}" stroke="{color}" stroke-width="{width}"{extra}/>')

    def rect(self, x, y, width, height, fill=RULE, opacity=1):
        self.parts.append(f'<rect x="{x:.3f}" y="{y:.3f}" width="{width:.3f}" height="{height:.3f}" fill="{fill}" opacity="{opacity}"/>')

    def path(self, d, color=INK, width=2, fill="none", dash=None):
        extra = f' stroke-dasharray="{dash}"' if dash else ""
        self.parts.append(f'<path d="{d}" stroke="{color}" stroke-width="{width}" fill="{fill}"{extra}/>')

    def circle(self, x, y, radius=5, fill=INK, stroke="none", width=1):
        self.parts.append(f'<circle cx="{x:.3f}" cy="{y:.3f}" r="{radius}" fill="{fill}" stroke="{stroke}" stroke-width="{width}"/>')

    def polyline(self, points, color=INK, width=2.5):
        d = " ".join(("M" if i == 0 else "L") + f"{x:.3f},{y:.3f}" for i, (x, y) in enumerate(points))
        self.path(d, color, width)

    def heading(self, title, subtitle):
        self.text(34, 37, title, 27, weight=600)
        self.text(34, 72, subtitle, 20)

    def save(self, stem):
        target = HERE / f"{stem}.svg"
        target.write_text("\n".join(self.parts + ["</svg>\n"]), encoding="utf-8")
        return target


def typed_decay():
    p = Plate(
        "Typed temporal interaction scoring",
        "Worked scoring primitive with feature and quality both one. Three exact exponential curves use the implemented weather, market and maintenance weights and decay rates. The horizontal coordinate is age in hours; score is dimensionless.",
    )
    p.heading("Operational memory follows the interaction", "Worked primitive · feature = 1 · quality = 1")
    x0, x1, y0, y1 = 92, 681, 347, 111
    xp = lambda h: x0 + (x1-x0)*h/12
    yp = lambda s: y0 - (y0-y1)*s
    for score in [0, .25, .5, .75, 1]:
        y = yp(score)
        p.line(x0, y, x1, y)
        p.text(x0-14, y+7, f"{score:.2f}" if score not in [0, 1] else str(score), 20, anchor="end")
    for age in [0, 3, 6, 9, 12]:
        x = xp(age)
        p.line(x, y0, x, y0+7, INK)
        p.text(x, y0+31, age, 20, anchor="middle")
    p.text(92, 100, "Score", 20)
    p.text((x0+x1)/2, 407, "Age of observation (hours)", 20, anchor="middle")
    curves = [
        ("Weather to site", .80, .20, BLUE, 121),
        ("Market to dispatch", .85, .35, MULBERRY, 216),
        ("Maintenance context", .70, .005, COPPER, 311),
    ]
    for label, weight, rate, color, top in curves:
        points = [(xp(i/20), yp(weight*math.exp(-rate*i/20))) for i in range(241)]
        p.polyline(points, color, 3)
        for age in [0, 6, 12]:
            p.circle(xp(age), yp(weight*math.exp(-rate*age)), 4.5, color)
        p.line(732, top-7, 759, top-7, color, 4)
        p.text(771, top, label, 20, color, 600)
        p.text(732, top+30, f"W = {weight:.2f} · λ = {rate:g} h⁻¹", 20)
        p.text(732, top+59, f"12 h score = {weight*math.exp(-rate*12):.4f}", 20, color, mono=True)
    p.line(34, 419, 1030, 419)
    p.text(34, 445, "score = W × feature × exp(−λ × age) × quality", 21, mono=False)
    return p.save("decision-typed-decay")


def compact_state():
    p = Plate(
        "Compact site state, uncertainty budget and forecast",
        "A worked six-hour solar input yields weather score 0.64, disagreement 0.475, effective capacity factor 0.14 and 42 MWh. Named uncertainty terms 0.190, 0.120 and 0.006 sum to 0.316; trust is 0.684. The returned energy bounds are 33.51 and 50.49 MWh.",
    )
    p.heading("A compact state carries the forecast", "Worked solar input · 50 MW · 800 W/m² · 40°C · 6 h · residual −25%")
    p.text(34, 111, "RETAINED STATE", 20, BLUE, 600)
    rows = [("Weather score", ".640"), ("Disagreement", ".475"), ("CF estimate", ".160"), ("Derating risk", ".250"), ("Effective CF", ".140")]
    for i, (label, value) in enumerate(rows):
        y = 151 + i*36
        p.text(34, y, label, 21)
        p.text(350, y, value, 23, BLUE, 500, "end", True)
        if i < 4:
            p.line(34, y+11, 350, y+11)
    p.line(385, 98, 385, 379)
    p.text(420, 111, "ENERGY ENVELOPE · MWh", 20, BLUE, 600)
    x0, x1 = 436, 1012
    xp = lambda mwh: x0+(x1-x0)*(mwh-30)/24
    low, mid, high = 33.51, 42.00, 50.49
    p.rect(xp(low), 180, xp(high)-xp(low), 26, BLUE, .15)
    p.line(xp(low), 193, xp(high), 193, BLUE, 3)
    for val, label in [(low, "p10"), (mid, "p50"), (high, "p90")]:
        x = xp(val)
        p.line(x, 174, x, 212, BLUE, 2)
        p.text(x, 157, f"{val:.2f}", 27 if val == mid else 23, BLUE, 600 if val == mid else 400, "middle", True)
        p.text(x, 241, label, 20, anchor="middle")
    p.circle(xp(mid), 193, 7, BLUE)
    p.line(x0, 260, x1, 260)
    for value in [30, 36, 42, 48, 54]:
        x = xp(value)
        p.line(x, 260, x, 266, INK)
        p.text(x, 290, value, 20, anchor="middle")
    p.text(34, 344, "50 × .140 × 6", 24, mono=True)
    p.text(34, 378, "42.00 MWh", 30, BLUE, 600)
    p.text(420, 325, "UNCERTAINTY TERMS", 20, BLUE, 600)
    p.text(1030, 325, "Trust .684", 22, BLUE, 600, "end")
    bx, bw, by, bh = 420, 610, 343, 28
    p.rect(bx, by, bw, bh, RULE, .6)
    pos = bx
    for value, color in [(.190, BLUE), (.120, MULBERRY), (.006, COPPER)]:
        p.rect(pos, by, value*bw, bh, color)
        pos += value*bw
    for x, label, color in [(420,"State .190",BLUE),(621,"Horizon .120",MULBERRY),(842,"Noise .006",COPPER)]:
        p.circle(x+5, 393, 4, color)
        p.text(x+17, 400, label, 20)
    p.line(34, 414, 1030, 414)
    p.text(34, 443, "Error = .190 + .120 + .006 = .316", 20, mono=True)
    p.text(1030, 443, "Trust = 1 − .316 = .684", 20, BLUE, anchor="end", mono=True)
    return p.save("decision-compact-state")


def residual_shift():
    p = Plate(
        "Residual mean shift and forecast correction",
        "Two separate worked computations. Baseline residuals -2,-1,0,1,2 percent and recent residuals 3,4,5 percent yield a 2.5298 standard deviation mean shift, medium risk and magnitude 0.843. Separately, a 100 MWh forecast receives -5 MWh historical and -10 MWh telemetry adjustments to become 85 MWh.",
    )
    p.heading("Separate correction from a regime shift", "Two worked calculations · residual percentages and forecast energy")
    p.text(34, 111, "MEAN-SHIFT DIAGNOSTIC", 20, BLUE, 600)
    p.line(677, 98, 677, 431)
    x0, x1 = 167, 632
    xp = lambda value: x0+(x1-x0)*(value+3)/9
    for label, values, mean, y, color in [("Baseline",[-2,-1,0,1,2],0,165,BLUE),("Recent",[3,4,5],4,227,MULBERRY)]:
        p.text(34, y+7, label, 21)
        p.line(x0, y, x1, y)
        for val in values:
            p.circle(xp(val), y, 6, color)
        p.line(xp(mean), y-21, xp(mean), y+21, color, 2)
        p.text(xp(mean), y-28, f"mean {mean}", 20, color, 600, "middle")
    p.line(x0, 269, x1, 269, INK)
    for value in [-2, 0, 2, 4, 6]:
        x = xp(value)
        p.line(x, 269, x, 275, INK)
        p.text(x, 301, f"{value}%", 20, anchor="middle")
    p.text(34, 331, "Δμ = 4.0 pp · baseline SD = 1.5811 pp", 20)
    barx, barw, bary = 34, 600, 351
    for a, b, label, color, opacity in [(0,1,"NONE",BLUE,.12),(1,1.5,"LOW",BLUE,.24),(1.5,3,"MEDIUM",COPPER,.30),(3,4,"HIGH",MULBERRY,.24)]:
        p.rect(barx+barw*a/4, bary, barw*(b-a)/4-1, 30, color, opacity)
        p.text(barx+barw*(a+b)/8, bary+22, label, 20, anchor="middle")
    z = 4/math.sqrt(2.5)
    zx = barx+barw*z/4
    p.line(zx, bary+31, zx, bary+43, INK, 2)
    p.circle(zx, bary+31, 4, INK)
    for boundary in [0, 1, 1.5, 3, 4]:
        bx = barx + barw*boundary/4
        p.line(bx, bary+30, bx, bary+35, INK)
        p.text(bx, 413, f"{boundary:g}", 20, anchor="middle")
    p.text(34, 443, f"{z:.4f} SD · medium · magnitude .843", 21, BLUE, 600)
    p.text(713, 111, "ENERGY CORRECTION", 20, BLUE, 600)
    p.text(713, 153, "Raw forecast", 21)
    p.text(1030, 153, "100 MWh", 23, anchor="end", mono=True)
    p.line(713, 168, 1030, 168)
    p.text(713, 200, "Historical mean", 21)
    p.text(1030, 200, "−5", 24, MULBERRY, anchor="end", mono=True)
    p.text(713, 228, "−mean(4, 5, 6) MWh", 20)
    p.text(713, 270, "Telemetry term", 21)
    p.text(1030, 270, "−10", 24, MULBERRY, anchor="end", mono=True)
    p.text(713, 298, "100 × (−20%) × .5", 20)
    p.line(713, 316, 1030, 316, INK)
    p.text(713, 358, "85.00 MWh", 33, BLUE, 600, mono=True)
    p.text(713, 395, "3 basis entries", 20)
    p.text(713, 424, "Reconciliation confidence .80", 20)
    return p.save("decision-residual-shift")


def ranking_factors():
    p = Plate(
        "Recommendation score factorization",
        "Worked inspection recommendation: evidence 0.50, confidence factor 0.82, urgency 0.75, normalized impact factor 0.70 and constraint factor 1 multiply to 0.21525, returned as 0.2152. The independent window exposure estimate is 0.25 times 42 MWh times 45 dollars per MWh, or 472.50 dollars.",
    )
    p.heading("Priority is a product of named factors", "Worked inspection · residual −25% · forecast 42 MWh · price $45/MWh")
    p.text(34, 113, "POLICY FACTOR", 20, BLUE, 600)
    p.text(362, 113, "FACTOR VALUE", 20, BLUE, 600)
    p.text(1030, 113, "PRODUCT", 20, BLUE, 600, "end")
    x0, bw = 362, 360
    p.text(x0, 142, "0", 20, anchor="middle")
    p.text(x0+bw, 142, "1", 20, anchor="middle")
    factors = [
        ("Evidence · |residual| ÷ 50", .50, BLUE),
        ("Confidence factor", .82, MULBERRY),
        ("Urgency factor", .75, COPPER),
        ("Normalized impact", .70, BLUE),
        ("Constraint validity", 1.00, MULBERRY),
    ]
    product = 1.0
    for i, (label, value, color) in enumerate(factors):
        y = 170+i*42
        product *= value
        p.text(34, y+7, label, 21)
        p.rect(x0, y-11, bw, 18, RULE, .65)
        p.rect(x0, y-11, bw*value, 18, color)
        p.text(804, y+7, f"{value:.2f}", 22, color, 500, "end", True)
        p.text(1030, y+7, f"{product:.5f}".rstrip("0").ljust(6,"0"), 22, anchor="end", mono=True)
    assert round(product, 4) == .2152
    p.line(34, 369, 1030, 369)
    p.text(34, 407, "Returned score .2152", 29, BLUE, 600)
    p.text(1030, 407, "Estimated exposure $472.50", 23, MULBERRY, 600, "end")
    p.text(34, 442, "Exposure = .25 × 42 MWh × $45/MWh; the .70 impact factor is a policy weight.", 20)
    return p.save("decision-ranking-factors")


def battery_balance():
    p = Plate(
        "Two battery decisions from one energy state",
        "Worked 4000 kWh battery starting at 60 percent SoC with 500 kW generation, 300 kW demand and a four-hour window. At 85 dollars per MWh, discharge 1200 kWh to 30 percent SoC and deliver 1104 kWh. At 25 dollars, charge 744 kWh from 800 kWh surplus to 78.6 percent SoC. Separate gross and cycling-cost estimates show 87.84 and 37.20 dollars net.",
    )
    p.heading("The same energy state reaches two decisions", "Worked store · 4,000 kWh · start 60% · (500 − 300) kW × 4 h = 800 kWh surplus")
    p.line(532, 98, 532, 433)
    cases = [
        (34, "HIGH PRICE · $85/MWh", BLUE, 30.0, 1200, "DISCHARGE", "1,200 kWh withdrawn", "× .92 = 1,104 kWh delivered", "Gross revenue", 93.84, 6.00, 87.84),
        (564, "LOW PRICE · $25/MWh", MULBERRY, 78.6, 3144, "CHARGE", "800 kWh available surplus", "× .93 = 744 kWh stored", "Future spread value", 40.92, 3.72, 37.20),
    ]
    for x, title, color, target, target_kwh, action, balance1, balance2, gross_label, gross, cost, net in cases:
        width = 466
        p.text(x, 112, title, 21, color, 600)
        p.text(x, 147, "START · 60.0%", 20)
        p.text(x+width, 147, "2,400 kWh", 20, anchor="end", mono=True)
        p.rect(x, 160, width, 18, RULE, .45)
        p.rect(x, 160, width*.60, 18, INK, .5)
        p.text(x, 211, f"{action} · {target:.1f}%", 20, color, 600)
        p.text(x+width, 211, f"{target_kwh:,} kWh", 20, color, anchor="end", mono=True)
        p.rect(x, 224, width, 18, RULE, .45)
        p.rect(x, 224, width*target/100, 18, color)
        for fraction, label, anchor in [(.10,"10% reserve","start"),(.90,"90% ceiling","end")]:
            xx = x+width*fraction
            p.line(xx, 156, xx, 183, INK, 1.2, "3 4")
            p.line(xx, 220, xx, 248, INK, 1.2, "3 4")
            p.text(xx, 275, label, 20, anchor=anchor)
        p.text(x, 308, balance1, 22, color, 600)
        p.text(x, 337, balance2, 21)
        p.line(x, 352, x+width, 352)
        for label, amount, yy, bold in [(gross_label,gross,380,False),("Cycle allowance",-cost,410,False)]:
            p.text(x, yy, label, 20)
            p.text(x+width, yy, f"{'−' if amount<0 else ''}${abs(amount):.2f}", 21, anchor="end", mono=True)
        p.text(x, 443, "ESTIMATED NET", 20, color, 600)
        p.text(x+width, 443, f"${net:.2f}", 25, color, 600, "end", True)
    return p.save("decision-battery-balance")


def evidence_support():
    p = Plate(
        "Named evidence and hypothesis support",
        "Worked wind input: 12 metres per second, zero degrees Celsius, minus 25 percent residual and no curtailment. Icing support averages 0.8 temperature evidence and 0.6 output evidence to 0.700. Pitch drift averages 0.65 wind evidence and 0.7 output evidence to 0.675. Yaw misalignment averages 0.7 wind evidence and 0.6 output evidence to 0.650. Circles are constituent weights and diamonds are arithmetic means; support is not probability.",
    )
    p.heading("Named evidence remains attached to support", "Worked wind input · 12 m/s · 0°C · residual −25% · curtailment off")
    cases = [
        (34, "ICING RISK", "Temperature in −5…2°C", "Residual below −10%", "Temperature", .80, .60, BLUE),
        (375, "PITCH DRIFT", "Wind in 10–14 m/s range", "Residual below −20%", "Wind", .65, .70, MULBERRY),
        (716, "YAW MISALIGNMENT", "Wind in 6–18 m/s range", "Residual below −15%", "Wind", .70, .60, COPPER),
    ]
    for divider in [359, 700]:
        p.line(divider, 96, divider, 434)
    for x, title, fact1, fact2, source, first, second, color in cases:
        p.text(x, 112, title, 21, color, 600)
        p.text(x, 145, fact1, 20)
        p.text(x, 174, fact2, 20)
        p.text(x, 198, "Weight", 20)
        yp = lambda value: 338-(value-.5)*248
        for val in [.5, .75, 1.0]:
            yy = yp(val)
            p.line(x+58, yy, x+296, yy)
            p.text(x+48, yy+7, f"{val:.2f}", 20, anchor="end")
        xa, xb = x+96, x+264
        mean = (first+second)/2
        xm, ym = (xa+xb)/2, yp(mean)
        p.line(xa, yp(first), xb, yp(second), color, 2.2)
        p.circle(xa, yp(first), 6, color)
        p.circle(xb, yp(second), 6, color)
        p.path(f"M{xm},{ym-7} L{xm+7},{ym} L{xm},{ym+7} L{xm-7},{ym} Z", color, 2, PAPER)
        p.text(xa, yp(first)-15, f"{first:.2f}", 22, color, 600, "middle", True)
        p.text(xb, yp(second)-15, f"{second:.2f}", 22, color, 600, "middle", True)
        p.text(xa, 371, source, 20, anchor="middle")
        p.text(xb, 371, "Output", 20, anchor="middle")
        p.text(x, 411, f"Support {mean:.3f}", 26, color, 600)
        p.text(x, 442, f"({first:.2f} + {second:.2f}) ÷ 2", 21, mono=True)
    return p.save("decision-evidence-support")


def render(svg):
    inkscape = shutil.which("inkscape")
    if not inkscape:
        raise RuntimeError("Inkscape is required for vector PDF export")
    pdf = svg.with_suffix(".pdf")
    subprocess.run([inkscape, str(svg), "--export-type=pdf", f"--export-filename={pdf}"], check=True, capture_output=True)
    doc = fitz.open(pdf)
    page = doc[0]
    # 528 pt placement, inspected at 120 dpi: 880 pixels wide.
    pix = page.get_pixmap(matrix=fitz.Matrix(880/page.rect.width, 880/page.rect.width), alpha=False)
    pix.save(svg.with_suffix(".png"))
    assert not page.get_images(), f"Unexpected raster image in {pdf.name}"
    blocks = page.get_text("dict")["blocks"]
    sizes = [span["size"]*528/page.rect.width for block in blocks if "lines" in block for line in block["lines"] for span in line["spans"]]
    assert min(sizes) >= 9.5, (pdf.name, min(sizes))
    for block in blocks:
        if "lines" not in block:
            continue
        for line in block["lines"]:
            for span in line["spans"]:
                x0,y0,x1,y1 = span["bbox"]
                assert x0 >= 0 and y0 >= 0 and x1 <= page.rect.width+.5 and y1 <= page.rect.height+.5, (pdf.name,span)
    print(f"{pdf.name}: vector; placed label minimum {min(sizes):.2f} pt; {pix.width}×{pix.height} PNG")


if __name__ == "__main__":
    HERE.mkdir(parents=True, exist_ok=True)
    for svg in [typed_decay(), compact_state(), residual_shift(), ranking_factors(), battery_balance(), evidence_support()]:
        render(svg)
