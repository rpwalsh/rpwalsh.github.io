#!/usr/bin/env python3
"""Reproduce source-derived RiskLab Mission figures as SVG/PDF and PNG previews.

Input values are copied without modification from the actual public display
fixture, with provenance in command-fixture-subset.json. These plates are
analytical illustrations, not UI screenshots. No synthetic data is generated
by this script; the underlying application fixture is itself labelled synthetic.
"""
from pathlib import Path
from datetime import datetime, timezone
import hashlib
import json

from reportlab.graphics.shapes import Drawing, Rect, Line, String, PolyLine, Circle
from reportlab.graphics import renderPDF, renderSVG
from reportlab.lib.colors import HexColor
from reportlab.pdfbase.pdfmetrics import stringWidth
from reportlab.pdfbase import pdfmetrics
from reportlab.pdfbase.ttfonts import TTFont
import fitz

ROOT = Path(__file__).resolve().parent
DATA = json.loads((ROOT / 'command-fixture-subset.json').read_text())
W, H = 528, 248
IVORY = '#FAF7EF'
INK = '#292C2D'
MUTED = '#676B69'
RULE = '#D9D9D0'
TEAL = '#357A79'
PLUM = '#785B76'
STONE = '#8A7760'
PANEL = '#F1F0E8'

pdfmetrics.registerFont(TTFont('MissionSans', '/usr/share/fonts/truetype/liberation/LiberationSans-Regular.ttf'))
pdfmetrics.registerFont(TTFont('MissionSans-Bold', '/usr/share/fonts/truetype/liberation/LiberationSans-Bold.ttf'))


def rect(d, x, y, w, h, fill, stroke=None, stroke_width=0.6):
    d.add(Rect(x, y, w, h, fillColor=HexColor(fill) if fill else None,
               strokeColor=HexColor(stroke) if stroke else None, strokeWidth=stroke_width))


def line(d, x1, y1, x2, y2, color=RULE, width=0.6, dash=None):
    ln = Line(x1, y1, x2, y2, strokeColor=HexColor(color), strokeWidth=width)
    if dash:
        ln.strokeDashArray = dash
    d.add(ln)


def text(d, x, y, value, size=10, color=INK, bold=False, anchor='start'):
    assert size >= 9.5, 'All figure labels must remain readable at placed size.'
    d.add(String(x, y, str(value), fontName='MissionSans-Bold' if bold else 'MissionSans',
                 fontSize=size, fillColor=HexColor(color), textAnchor=anchor))


def base():
    d = Drawing(W, H)
    rect(d, 0, 0, W, H, IVORY)
    return d


def parse_time(t):
    return datetime.fromisoformat(t.replace('Z', '+00:00'))


def validate_fixture():
    assert DATA['version'] == 'risklab.command-display/v1'
    assert DATA['meta']['synthetic'] is True and DATA['meta']['displayOnly'] is True
    assert DATA['clock']['stepMinutes'] == 5
    for name, series in DATA['series'].items():
        values = series['values']
        assert len(values) == DATA['clock']['samples'] == 2016
        for left, right in zip(values, values[1:]):
            assert (parse_time(right['t']) - parse_time(left['t'])).total_seconds() == 300
    for event in DATA['events']:
        assert DATA['series']['readiness']['values'][event['index']]['t'] == event['t']


def cursor_plate():
    d = base()
    cursor = DATA['clock']['cutoffIndex']
    first = cursor - 432  # 36 hours at exactly five minutes per sample
    jump = next(e for e in DATA['events'] if e['id'] == 'evt-12')
    text(d, 14, 227, 'One clock aligns the operational display', 14, bold=True)
    text(d, 14, 209, 'Actual fixture values · 36-hour detail · 5-minute sample cadence', 10, MUTED)
    line(d, 14, 199, 514, 199)

    # Genuine fixture values. Every five-minute point is retained in the paths.
    px, py, pw, ph = 40, 79, 291, 104
    ymin, ymax = 60, 100
    xx = lambda idx: px + (idx - first) / (cursor - first) * pw
    yy = lambda value: py + (value - ymin) / (ymax - ymin) * ph
    for tick in [60, 70, 80, 90, 100]:
        y = yy(tick)
        line(d, px, y, px + pw, y, RULE, 0.45)
        text(d, px - 7, y - 3, str(tick), 9.5, MUTED, anchor='end')
    text(d, 40, 188, 'Percent', 9.5, MUTED)
    line(d, px, py, px + pw, py, MUTED, 0.65)

    series_specs = [
        ('readiness', 'Readiness', TEAL),
        ('coverage', 'Coverage', PLUM),
        ('routeConfidence', 'Route confidence', STONE),
    ]
    for key, label, color in series_specs:
        values = DATA['series'][key]['values']
        assert all(ymin <= p['v'] <= ymax for p in values[first:cursor+1])
        points = [coord for i in range(first, cursor + 1) for coord in (xx(i), yy(values[i]['v']))]
        d.add(PolyLine(points, strokeColor=HexColor(color), strokeWidth=1.2, fillColor=None))
        d.add(Circle(xx(cursor), yy(values[cursor]['v']), 2.25, fillColor=HexColor(color), strokeColor=HexColor(IVORY), strokeWidth=0.6))

    # An evidence target has a real sample index; the current cursor is distinct.
    line(d, xx(jump['index']), py, xx(jump['index']), py + ph, PLUM, 0.8, [2, 3])
    text(d, xx(jump['index']) - 5, py + ph + 3, 'evt-12', 9.5, PLUM, anchor='end')
    line(d, xx(cursor), py - 3, xx(cursor), py + ph, TEAL, 1.0)

    for n, index in enumerate([first, first + 144, first + 288, cursor]):
        dt = parse_time(DATA['series']['readiness']['values'][index]['t'])
        x = xx(index)
        line(d, x, py - 3, x, py, MUTED, 0.6)
        anchor = 'start' if n == 0 else 'end' if n == 3 else 'middle'
        text(d, x, 62, f'May {dt.day}', 9.5, MUTED, anchor=anchor)
        text(d, x, 49, dt.strftime('%H:%M'), 9.5, MUTED, anchor=anchor)

    # Numeric readouts mirror the application snapshot and expose raw precision.
    line(d, 349, 48, 349, 188, RULE, 0.7)
    text(d, 365, 181, f'CURSOR {cursor:,}', 10, TEAL, bold=True)
    text(d, 365, 166, 'May 20 · 14:10 UTC', 10, INK)
    for row, (key, label, color) in enumerate(series_specs):
        y = 144 - row * 20
        rect(d, 365, y, 4, 10, color)
        text(d, 375, y + 1, label, 9.5, color)
        value = DATA['series'][key]['values'][cursor]['v']
        text(d, 513, y + 1, f'{value:.2f}', 10, INK, bold=True, anchor='end')
    text(d, 365, 78, 'EVIDENCE TARGET', 9.5, PLUM, bold=True)
    text(d, 365, 64, 'evt-12 · Signal shift', 10)
    text(d, 365, 50, '1,548 · May 20, 09:00', 9.5, MUTED)

    line(d, 14, 36, 514, 36)
    text(d, 14, 20, 'Selecting evt-12 moves the shared cursor to sample 1,548.', 10, INK)
    return d


def report_plate():
    d = base()
    selected = next(x for x in DATA['advisory'] if x['id'] == 'summary')
    run = DATA['meta']['runId']
    text(d, 14, 227, 'Predictive Action Brief', 14, bold=True)
    text(d, 514, 228, 'risklab.report/v1', 10, TEAL, bold=True, anchor='end')
    text(d, 14, 209, f'generatedFrom · {run}', 10, MUTED)
    text(d, 514, 209, 'advisory · summary', 10, MUTED, anchor='end')
    line(d, 14, 199, 514, 199)
    text(d, 14, 183, 'EVIDENCE REFERENCES', 9.5, TEAL, bold=True)
    text(d, 335, 183, 'ACTION REFERENCES', 9.5, PLUM, bold=True)
    line(d, 319, 89, 319, 188, RULE)

    for row, eid in enumerate(selected['evidence']):
        event = next(e for e in DATA['events'] if e['id'] == eid)
        y = 165 - row * 32
        dt = parse_time(event['t'])
        text(d, 14, y, f'{eid} · {event["label"]}', 10.5, INK, bold=True)
        text(d, 14, y - 13, f'May {dt.day}, {dt:%H:%M} UTC · sample {event["index"]:,}', 9.5, MUTED)

    for row, aid in enumerate(selected['actions']):
        action = next(a for a in DATA['actions'] if a['id'] == aid)
        y = 165 - row * 46
        text(d, 335, y, aid, 10.5, PLUM, bold=True)
        text(d, 335, y - 14, action['title'], 10)
        text(d, 335, y - 27, action['impact'], 9.5, MUTED)

    text(d, 14, 75, 'PANEL TYPE / DATA REFERENCE', 9.5, TEAL, bold=True)
    specs = [('line', 'posture', 'Rendered chart'), ('rangeArea', 'forecast', 'Rendered chart'), ('timeline', 'events', 'Declared in specification')]
    for i, (typ, ref, status) in enumerate(specs):
        x = 14 + i * 168
        rect(d, x, 28, 160, 38, PANEL)
        text(d, x + 8, 51, f'{typ} / {ref}', 10, INK, bold=True)
        text(d, x + 8, 37, status, 9.5, MUTED)
    text(d, 14, 12, 'Synthetic display fixture; report preserves run, evidence and action identity.', 9.5, MUTED)
    return d


def export(d, stem):
    pdf = ROOT / f'{stem}.pdf'
    svg = ROOT / f'{stem}.svg'
    png = ROOT / f'{stem}.png'
    renderPDF.drawToFile(d, str(pdf), title='RiskLab Mission — source-derived product plate')
    renderSVG.drawToFile(d, str(svg))
    doc = fitz.open(pdf)
    doc[0].get_pixmap(matrix=fitz.Matrix(2, 2), alpha=False).save(png)
    doc.close()
    return {'stem':stem, 'width_pt':W, 'height_pt':H, 'minimum_label_pt':9.5,
            'files': {p.suffix[1:]: {'name':p.name, 'sha256':hashlib.sha256(p.read_bytes()).hexdigest()} for p in [pdf, svg, png]}}


if __name__ == '__main__':
    validate_fixture()
    records = [export(cursor_plate(), 'shared-clock'), export(report_plate(), 'report-contract')]
    manifest = {'source':DATA['provenance'], 'generated_by':Path(__file__).name,
                'palette':{'ivory':IVORY,'charcoal':INK,'teal':TEAL,'plum':PLUM},
                'kind':'Source-derived numerical chart and structured specimen; not screenshots',
                'notes':['Input source is explicitly synthetic/display-only.',
                         'Clock figure retains every sample in its exact 36-hour detail window.',
                         'Report figure distinguishes rendered charts from the declared timeline reference.'],
                'plates':records}
    (ROOT / 'plates-provenance.json').write_text(json.dumps(manifest, indent=2) + '\n')
    print(json.dumps({'plates':records}, indent=2))
