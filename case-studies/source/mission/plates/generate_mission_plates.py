#!/usr/bin/env python3
"""Create four exact Mission evidence figures as editable SVG and vector PDF.

Rebuild: python generate_mission_plates.py
Inputs: plate-evidence.json, containing only derived facts and fixture records.
No RiskLab implementation source is included or required by this generator.

Each plate is 528 points wide. Minimum label size is 20 SVG units, equivalent
to 9.92 points. SVG preserves editable text. PDF outlines the text into vector
paths to preserve glyph identity through downstream PDF composition.
The generator renders inspection PNGs with PyMuPDF and checks for raster images,
unexpected remaining PDF fonts and source labels smaller than 9.5 points.
"""
from pathlib import Path
import argparse
import html
import json
import subprocess

import fitz
from reportlab.pdfbase import pdfmetrics
from reportlab.pdfbase.ttfonts import TTFont

HERE = Path(__file__).resolve().parent
EVIDENCE = json.loads((HERE / 'plate-evidence.json').read_text())
W = 1064
WIDTH_PT = 528
SCALE = WIDTH_PT / W
PAPER = '#fcfbf8'
INK = '#263944'
PLUM = '#675064'
SAGE = '#56736c'
COPPER = '#a97d49'
MUTED = '#63737b'
RULE = '#d8dfdf'
PALE = '#f0f2ef'
PLUM_PALE = '#f2edf1'
SANS = 'Open Sans'
MONO = 'DejaVu Sans Mono'

FONT_ROOT = Path('/usr/share/fonts/truetype')
FONTS = {
    'sans': FONT_ROOT / 'open-sans/OpenSans-Regular.ttf',
    'bold': FONT_ROOT / 'open-sans/OpenSans-Semibold.ttf',
    'mono': FONT_ROOT / 'dejavu/DejaVuSansMono.ttf',
}
for name, filename in FONTS.items():
    pdfmetrics.registerFont(TTFont(name, str(filename)))


class Plate:
    def __init__(self, stem, title, description, height):
        self.stem = stem
        self.height = height
        self.label_sizes = []
        self.parts = [
            '<svg xmlns="http://www.w3.org/2000/svg" '
            f'width="{WIDTH_PT}pt" height="{height * SCALE:.6f}pt" '
            f'viewBox="0 0 {W} {height}" role="img">',
            f'<title>{html.escape(title)}</title>',
            f'<desc>{html.escape(description)}</desc>',
            '<metadata>' + html.escape(json.dumps({
                'repository': EVIDENCE['repository'],
                'revision': EVIDENCE['revision'],
                'evidence': 'plate-evidence.json',
                'minimum_font_points': 20 * SCALE,
                'scope': 'Source-derived configuration and synthetic fixture evidence',
            })) + '</metadata>',
            f'<rect width="{W}" height="{height}" fill="{PAPER}"/>',
        ]

    def text(self, x, y, value, size=20, color=INK, weight=400,
             anchor='start', mono=False, max_width=None):
        value = str(value)
        assert size >= 20, (value, size)
        self.label_sizes.append(size * SCALE)
        font_key = 'mono' if mono else ('bold' if weight >= 600 else 'sans')
        width = pdfmetrics.stringWidth(value, font_key, size)
        left = x - (width if anchor == 'end' else width / 2 if anchor == 'middle' else 0)
        assert left >= 20 and left + width <= W - 20, (value, left, width)
        assert y - size >= 7 and y + size * .25 <= self.height - 5, (value, y)
        if max_width is not None:
            assert width <= max_width, (value, width, max_width)
        self.parts.append(
            f'<text x="{x:g}" y="{y:g}" font-family="{MONO if mono else SANS}" '
            f'font-size="{size:g}" font-weight="{weight}" text-anchor="{anchor}" '
            f'fill="{color}">{html.escape(value)}</text>'
        )

    def line(self, x1, y1, x2, y2, color=RULE, width=1.2):
        self.parts.append(f'<line x1="{x1:g}" y1="{y1:g}" x2="{x2:g}" y2="{y2:g}" stroke="{color}" stroke-width="{width:g}"/>')

    def rect(self, x, y, w, h, color=PALE, opacity=1):
        self.parts.append(f'<rect x="{x:g}" y="{y:g}" width="{w:g}" height="{h:g}" fill="{color}" opacity="{opacity:g}"/>')

    def dot(self, x, y, color=SAGE, radius=5.5):
        self.parts.append(f'<circle cx="{x:g}" cy="{y:g}" r="{radius:g}" fill="{color}"/>')

    def heading(self, title, subtitle):
        self.text(34, 37, title, 27, weight=600)
        self.text(34, 72, subtitle, 20, MUTED)

    def save(self, qa_dir):
        svg = HERE / (self.stem + '.svg')
        pdf = HERE / (self.stem + '.pdf')
        svg.write_text('\n'.join(self.parts + ['</svg>\n']))
        subprocess.run(['inkscape', str(svg), '--export-type=pdf', '--export-text-to-path', f'--export-filename={pdf}'],
                       check=True, stdout=subprocess.PIPE, stderr=subprocess.PIPE)
        doc = fitz.open(pdf)
        assert len(doc) == 1
        page = doc[0]
        assert abs(page.rect.width - WIDTH_PT) < .1
        assert 190 <= page.rect.height <= 260
        assert not page.get_images(full=True), 'Unexpected raster content'
        assert not page.get_fonts(full=True), 'Expected outlined text in composed figure PDF'
        assert min(self.label_sizes) >= 9.5
        qa_dir.mkdir(parents=True, exist_ok=True)
        page.get_pixmap(matrix=fitz.Matrix(2, 2), alpha=False).save(qa_dir / (self.stem + '.png'))
        return {'stem': self.stem, 'width_pt': page.rect.width, 'height_pt': page.rect.height,
                'min_label_pt': min(self.label_sizes), 'raster_images': 0,
                'pdf_text_form': 'vector outlines; editable text retained in SVG',
                'source_label_count': len(self.label_sizes)}


def template_matrix():
    p = Plate('mission-template-priorities', 'Operational intent sets the default emphasis',
              'Ten real Mission template definitions. Each row shows its default layout emphasis '
              'and whether map, timeline, graph, replay, evidence and compare features are enabled. '
              'This is a registry-default matrix, not an assertion of adapter feature parity.', 520)
    p.heading('Operational intent sets the default emphasis',
              'Ten template definitions, each with five declared specializations')
    p.text(34, 113, 'TEMPLATE', 20, PLUM, 600)
    p.text(329, 113, 'EMPHASIS', 20, PLUM, 600)
    cols = [('Map','map',490), ('Timeline','timeline',587), ('Graph','graph',684),
            ('Replay','replay',781), ('Evidence','evidence',878), ('Compare','compare',975)]
    for label, _, cx in cols:
        p.text(cx, 113, label, 20, PLUM, 600, 'middle')
    top, rh = 128, 30
    emphasis = {'map-heavy':'Map', 'table-heavy':'Table', 'timeline-heavy':'Timeline',
                'graph-heavy':'Graph', 'balanced':'Balanced'}
    for i, row in enumerate(EVIDENCE['templates']):
        y = top + i * rh
        if i % 2 == 0:
            p.rect(28, y, 1008, rh)
        p.text(34, y+22, row['title'], 20, max_width=278)
        p.text(329, y+22, emphasis[row['emphasis']], 20, MUTED, max_width=112)
        for _, key, cx in cols:
            if row['features'][key]:
                p.dot(cx, y+15)
    p.line(28, top, 1036, top)
    p.line(28, top+10*rh, 1036, top+10*rh)
    p.dot(40, 463)
    p.text(56, 470, 'Enabled in template defaults', 20)
    p.text(380, 470, 'Blank: feature is off in that template', 20, MUTED)
    p.text(34, 502, 'These defaults describe information priority; framework runtime depth differs.', 20, MUTED)
    return p


def reference_matrix():
    p = Plate('mission-linked-records', 'One investigation retains its references',
              'Exact synthetic records emitted for mission-overview, medium scale, mixed mode, seed24. '
              'Rows are observation, event, alert, evidence and annotation records. Columns are their '
              'sensor, track, facility, event and alert reference targets. Colored dots show direct '
              'references, including the alert-event-track links retained by evidence and annotation.', 460)
    p.heading('One investigation retains its references',
              'Emitted synthetic specimen: Mission overview / medium / mixed / seed 24')
    p.text(34, 112, 'RECORD', 20, PLUM, 600)
    p.text(181, 112, 'TYPE', 20, PLUM, 600)
    p.text(366, 112, 'TIME', 20, PLUM, 600, 'middle')
    cols = [('S-01','Sensor',478),('T-101','Track',598),('F-01','Facility',718),
            ('EV-001','Event',838),('AL-001','Alert',958)]
    for ident, label, cx in cols:
        p.text(cx, 108, ident, 20, PLUM, 600, 'middle')
        p.text(cx, 134, label, 20, MUTED, anchor='middle')
    top, rh = 150, 40
    for i, row in enumerate(EVIDENCE['records']):
        y = top + i * rh
        is_evidence = row['kind'] in ('evidence', 'annotation')
        if is_evidence or i % 2 == 0:
            p.rect(28, y, 1008, rh, PLUM_PALE if is_evidence else PALE)
        p.text(34, y+27, row['id'], 20, weight=600)
        p.text(181, y+27, row['kind'].capitalize(), 20)
        p.text(366, y+27, row['time'], 20, MUTED, anchor='middle')
        for ident, _, cx in cols:
            if ident in row['references']:
                p.dot(cx, y+20, PLUM if is_evidence else SAGE, 6)
    p.line(28, top, 1036, top)
    p.line(28, top+5*rh, 1036, top+5*rh)
    p.dot(40, 383, SAGE, 6)
    p.text(57, 390, 'Direct record reference', 20)
    p.dot(419, 383, PLUM, 6)
    p.text(436, 390, 'Links preserved in evidence and annotation', 20)
    p.text(34, 433, 'The shared IDs preserve event, entity and sensor context across analytical views.', 20, MUTED)
    return p


def scenario_controls():
    p = Plate('mission-scenario-controls', 'Scale and mode control different dimensions',
              'Exact counts from the Mission scenario generator. The left table shows lightweight, '
              'medium and stress fixture populations. The right chart compares the medium-scale mixed, '
              'incident-heavy and degraded modes for anomalous tracks, error events and unhealthy sensors. '
              'These are synthetic fixture counts, not a production performance benchmark.', 520)
    p.heading('Scale and mode control different dimensions',
              'Exact synthetic fixture output / Mission overview / seed 24')
    p.text(34, 112, 'SCALE / record population', 22, PLUM, 600)
    p.text(551, 112, 'MODE / condition mix at medium scale', 22, PLUM, 600)
    p.line(520, 98, 520, 425)
    for label, cx in [('Lightweight',216),('Medium',329),('Stress',442)]:
        p.text(cx, 151, label, 20, MUTED, anchor='middle')
    counts = EVIDENCE['scaleCounts']
    colors = [SAGE, PLUM, COPPER]
    for i, (label, key) in enumerate([('Sensors','sensors'),('Tracks','tracks'),('Events','events'),
                                     ('Alerts','alerts'),('Evidence','evidence')]):
        y = 187 + i * 44
        p.text(34, y, label, 20)
        for j, cx in enumerate([216,329,442]):
            value = counts[j][key]
            p.text(cx, y, value, 22, colors[j], 600, 'middle')
            p.rect(cx-42, y+10, 84, 6, RULE)
            p.rect(cx-42, y+10, 84*value/42, 6, colors[j])
    legend = [('Mixed',SAGE,558),('Incident-heavy',PLUM,703),('Degraded',COPPER,911)]
    for label, color, x in legend:
        p.dot(x, 146, color, 4.5)
        p.text(x+12, 153, label, 20)
    by_mode = {row['mode']:row for row in EVIDENCE['modeMetrics']}
    modes = ['mixed','incident-heavy','degraded']
    metrics = [
        ('Track anomalies',12,lambda row: row['trackStatus'].get('anomalous',0)),
        ('Error events',18,lambda row: row['eventSeverity'].get('error',0)),
        ('Unhealthy sensors',18,lambda row: sum(v for k,v in row['sensorStatus'].items() if k != 'healthy')),
    ]
    for i, (label, denom, getter) in enumerate(metrics):
        top = 179 + i*82
        p.text(551, top+15, label, 20, max_width=185)
        p.text(551, top+44, f'of {denom} records', 20, MUTED)
        for j, mode in enumerate(modes):
            y = top + j*19
            count = getter(by_mode[mode])
            p.rect(753, y, 225, 9, RULE)
            p.rect(753, y, 225*count/denom, 9, colors[j])
            p.text(1027, y+11, str(count), 20, colors[j], 600, 'end')
    p.line(34, 439, 1030, 439)
    p.text(34, 469, 'Scale changes population. Mode changes the distribution of conditions.', 20)
    p.text(34, 501, 'The "stress" label names a fixture preset; these counts are not performance results.', 20, MUTED)
    return p


def framework_matrix():
    p = Plate('mission-framework-surfaces', 'Shared contracts, distinct integration surfaces',
              'The actual seven Mission framework surfaces. React and vanilla init emit full Vite app '
              'scaffolds. Vue, Svelte, Angular, Lit and Solid init emit framework slices for a host app. '
              'All generated outputs use the shared configuration and scenario boundary. The runtime form '
              'column distinguishes React Mission composition, vanilla model-based console/charts and '
              'the other five snippet integrations. This is not a feature-parity claim.', 500)
    p.heading('Shared contracts, distinct integration surfaces',
              'Generated configuration and scenario boundaries stay explicit in every framework')
    p.text(34, 121, 'FRAMEWORK', 20, PLUM, 600)
    p.text(279, 109, 'Full app', 20, PLUM, 600, 'middle')
    p.text(279, 135, 'on init', 20, MUTED, anchor='middle')
    p.text(420, 109, 'Host slice', 20, PLUM, 600, 'middle')
    p.text(420, 135, 'on init', 20, MUTED, anchor='middle')
    p.text(532, 121, 'RUNTIME / INTEGRATION FORM', 20, PLUM, 600)
    top, rh = 152, 36
    for i, row in enumerate(EVIDENCE['frameworks']):
        y = top + i*rh
        if i % 2 == 0:
            p.rect(28, y, 1008, rh)
        p.text(34, y+25, row['label'], 21)
        if row['full_app_init']:
            p.dot(279, y+18, SAGE, 6)
        if row['slice_init']:
            p.dot(420, y+18, PLUM, 6)
        p.text(532, y+25, row['runtime_form'], 20, max_width=498)
    p.line(28, top, 1036, top)
    p.line(28, top+7*rh, 1036, top+7*rh)
    p.text(34, 437, 'Full app: Vite application scaffold. Host slice: integrate into an existing app.', 20)
    p.text(34, 470, 'The contract is shared; the adapters have distinct runtime implementations.', 20, MUTED)
    return p


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument('--qa-dir', type=Path, default=HERE.parent/'plate-qa')
    args = parser.parse_args()
    result = [factory().save(args.qa_dir) for factory in
              (template_matrix,reference_matrix,scenario_controls,framework_matrix)]
    (HERE/'verification.json').write_text(json.dumps(result,indent=2)+'\n')
    print(json.dumps(result,indent=2))


if __name__ == '__main__':
    main()
