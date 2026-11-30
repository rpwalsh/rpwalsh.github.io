#!/usr/bin/env python3
"""Exact application mechanisms for the Agentic Guardrails case study.

Regenerate with Python, ReportLab, PyMuPDF and DejaVu Sans/Mono fonts.
The source specimens are embedded: no external checkout, private data or network
is required. SVG and PDF use the same vector primitives. All labels are at least
20 canvas units (9.92 pt at the publication's 528 pt width).
"""

from __future__ import annotations

from dataclasses import dataclass
from html import escape
from math import atan2, cos, sin, tanh
from pathlib import Path

import fitz
from reportlab.lib.colors import HexColor
from reportlab.pdfbase import pdfmetrics
from reportlab.pdfbase.ttfonts import TTFont
from reportlab.pdfgen import canvas


HERE = Path(__file__).resolve().parent
W, H = 1064, 450
PRINT_W = 528
SCALE = PRINT_W / W
PAPER = "#FCFBF8"
INK = "#263944"
PLUM = "#675064"
SAGE = "#56736C"
BLUSH = "#B8788C"
COPPER = "#AF865B"
RULE = "#D9DCE3"
PALE = "#EDF0EB"

FONT_DIR = Path("/usr/share/fonts/truetype/dejavu")
for name, file in (
    ("Guard-Sans", "DejaVuSans.ttf"),
    ("Guard-Bold", "DejaVuSans-Bold.ttf"),
    ("Guard-Mono", "DejaVuSansMono.ttf"),
):
    if name not in pdfmetrics.getRegisteredFontNames():
        pdfmetrics.registerFont(TTFont(name, str(FONT_DIR / file)))


@dataclass
class Element:
    kind: str
    args: dict


class Plate:
    def __init__(self, title):
        self.title = title
        self.elements = []
        self.rect(0, 0, W, H, PAPER)

    def rect(self, x, y, width, height, fill=PAPER, stroke=None, sw=1.5):
        self.elements.append(Element("rect", dict(x=x, y=y, width=width, height=height,
                                                 fill=fill, stroke=stroke, sw=sw)))

    def line(self, x1, y1, x2, y2, color=RULE, sw=1.5, dash=None):
        self.elements.append(Element("line", dict(x1=x1, y1=y1, x2=x2, y2=y2,
                                                 color=color, sw=sw, dash=dash)))

    def points(self, points, color=INK, sw=1.8, fill=None, close=False):
        self.elements.append(Element("points", dict(points=points, color=color,
                                                   sw=sw, fill=fill, close=close)))

    def circle(self, x, y, r, fill=PAPER, stroke=INK, sw=1.8):
        self.elements.append(Element("circle", dict(x=x, y=y, r=r, fill=fill,
                                                   stroke=stroke, sw=sw)))

    def arrow(self, x1, y1, x2, y2, color=INK, sw=1.8, size=8):
        self.line(x1, y1, x2, y2, color, sw)
        a = atan2(y2-y1, x2-x1)
        pts = [(x2, y2),
               (x2-size*cos(a)+size*.45*sin(a), y2-size*sin(a)-size*.45*cos(a)),
               (x2-size*cos(a)-size*.45*sin(a), y2-size*sin(a)+size*.45*cos(a))]
        self.points(pts, color, 1, color, True)

    def text(self, x, y, value, size=20, color=INK, bold=False, mono=False, anchor="start"):
        assert size >= 20, value
        font = "Guard-Mono" if mono else "Guard-Bold" if bold else "Guard-Sans"
        width = pdfmetrics.stringWidth(value, font, size)
        left = x-width if anchor == "end" else x-width/2 if anchor == "middle" else x
        assert 0 <= left and left+width <= W, (self.title, value, left, width)
        assert size <= y <= H-6, (self.title, value, y)
        self.elements.append(Element("text", dict(x=x, y=y, value=value, size=size,
                                                 color=color, font=font, bold=bold,
                                                 mono=mono, anchor=anchor)))

    def header(self, title):
        self.text(26, 35, title, 22, bold=True)
        self.line(26, 54, 1038, 54)

    def gain(self, x, y, width=40, height=40, color=SAGE):
        self.points([(x, y-height/2), (x, y+height/2), (x+width, y)],
                    color, 2, PAPER, True)

    def diamond(self, x, y, size=8, color=PLUM):
        self.points([(x, y-size), (x+size, y), (x, y+size), (x-size, y)],
                    color, 1, color, True)

    def save(self, name):
        svg = [f'<svg xmlns="http://www.w3.org/2000/svg" width="{W}" height="{H}" viewBox="0 0 {W} {H}" role="img" aria-labelledby="title">',
               f'<title id="title">{escape(self.title)}</title>']
        path = HERE / f"{name}.pdf"
        c = canvas.Canvas(str(path), pagesize=(PRINT_W, H*SCALE), pageCompression=1)
        c.setTitle(self.title)
        c.setAuthor("Sarah Mackenzie Walsh")
        c.scale(SCALE, SCALE)
        for e in self.elements:
            a = e.args
            if e.kind == "rect":
                svg.append(f'<rect x="{a["x"]}" y="{a["y"]}" width="{a["width"]}" height="{a["height"]}" fill="{a["fill"]}" stroke="{a["stroke"] or "none"}" stroke-width="{a["sw"]}"/>')
                c.setFillColor(HexColor(a['fill']))
                if a['stroke']:
                    c.setStrokeColor(HexColor(a['stroke']))
                    c.setLineWidth(a['sw'])
                c.rect(a['x'], H-a['y']-a['height'], a['width'], a['height'],
                       stroke=int(a['stroke'] is not None), fill=1)
            elif e.kind == "line":
                extra = f' stroke-dasharray="{a["dash"]}"' if a['dash'] else ''
                svg.append(f'<line x1="{a["x1"]}" y1="{a["y1"]}" x2="{a["x2"]}" y2="{a["y2"]}" stroke="{a["color"]}" stroke-width="{a["sw"]}"{extra}/>')
                c.setStrokeColor(HexColor(a['color']))
                c.setLineWidth(a['sw'])
                c.setDash([float(v) for v in a['dash'].split()] if a['dash'] else [])
                c.line(a['x1'], H-a['y1'], a['x2'], H-a['y2'])
            elif e.kind == "circle":
                svg.append(f'<circle cx="{a["x"]}" cy="{a["y"]}" r="{a["r"]}" fill="{a["fill"]}" stroke="{a["stroke"]}" stroke-width="{a["sw"]}"/>')
                c.setDash([])
                c.setStrokeColor(HexColor(a['stroke']))
                c.setFillColor(HexColor(a['fill']))
                c.setLineWidth(a['sw'])
                c.circle(a['x'], H-a['y'], a['r'], stroke=1, fill=1)
            elif e.kind == "points":
                tag = 'polygon' if a['close'] else 'polyline'
                pts = ' '.join(f'{x:.3f},{y:.3f}' for x,y in a['points'])
                svg.append(f'<{tag} points="{pts}" fill="{a["fill"] or "none"}" stroke="{a["color"]}" stroke-width="{a["sw"]}" stroke-linejoin="round"/>')
                c.setDash([])
                c.setStrokeColor(HexColor(a['color']))
                c.setLineWidth(a['sw'])
                if a['fill']: c.setFillColor(HexColor(a['fill']))
                p = c.beginPath()
                x,y = a['points'][0]
                p.moveTo(x,H-y)
                for x,y in a['points'][1:]: p.lineTo(x,H-y)
                if a['close']: p.close()
                c.drawPath(p, stroke=1, fill=int(a['fill'] is not None))
            elif e.kind == "text":
                family = 'DejaVu Sans Mono' if a['mono'] else 'DejaVu Sans'
                svg.append(f'<text x="{a["x"]}" y="{a["y"]}" fill="{a["color"]}" font-family="{family}" font-size="{a["size"]}" font-weight="{700 if a["bold"] else 400}" text-anchor="{a["anchor"]}">{escape(a["value"])}</text>')
                c.setFillColor(HexColor(a['color']))
                c.setFont(a['font'],a['size'])
                f = c.drawCentredString if a['anchor']=='middle' else c.drawRightString if a['anchor']=='end' else c.drawString
                f(a['x'],H-a['y'],a['value'])
        svg.append('</svg>')
        (HERE / f'{name}.svg').write_text('\n'.join(svg),encoding='utf-8')
        c.showPage()
        c.save()
        with fitz.open(path) as doc:
            p=doc[0]
            assert not p.get_images(), 'Vector plate must contain no raster images'
            spans=[s for b in p.get_text('dict')['blocks'] if 'lines' in b for l in b['lines'] for s in l['spans']]
            assert min(s['size'] for s in spans if s['text'].strip()) >= 9.5
            p.get_pixmap(matrix=fitz.Matrix(2,2),alpha=False).save(HERE/f'{name}.png')
            p.get_pixmap(matrix=fitz.Matrix(1,1),alpha=False).save(HERE/f'{name}-final-scale.png')
        print(name)


def transaction():
    p=Plate('Persist-before-publish state transition with an injected write failure')
    p.header('A STATE CHANGE IS PUBLISHED ONLY AFTER PERSISTENCE')
    p.text(26,89,'Candidate balance: 100 − 10 + 500 = 590',22,SAGE)
    p.text(1038,89,'Order, not elapsed time',20,anchor='end')
    stages=[(96,'Validate','session + stake'),(294,'Calculate','candidate 590'),
            (520,'Persist','spin + statistics'),(748,'Commit','memory 590'),
            (960,'Return','result + state')]
    p.arrow(96,192,1003,192,SAGE,2.3)
    for x,top,sub in stages:
        p.text(x,132,top,22,SAGE,bold=True,anchor='middle')
        p.text(x,160,sub,20,anchor='middle')
        p.line(x,172,x,184,RULE)
        p.circle(x,192,7,PAPER,SAGE,2)
    p.line(636,112,636,337,PLUM,1.5,'5 5')
    p.text(748,253,'Next state',22,PLUM,bold=True,anchor='middle')
    p.text(748,286,'coins = 590',20,mono=True,anchor='middle')
    p.text(748,316,'next bet = 10',20,mono=True,anchor='middle')
    p.text(376,253,'SQLite transaction',21,SAGE,bold=True)
    p.text(376,286,'INSERT spin row',20,mono=True)
    p.text(376,316,'UPDATE player totals',20,mono=True)
    # Failure leaves the session unpublished; its branch is distinct from
    # the SQL operation's two-statement atomicity.
    p.points([(520,199),(520,219),(80,219),(80,343)],BLUSH,2.2)
    p.arrow(80,343,80,358,BLUSH,2.2)
    p.circle(80,362,4,PAPER,BLUSH,1.7)
    p.text(26,392,'Write rejected',22,PLUM,bold=True)
    p.text(243,392,'balance 100 · recorded spins 0 · no result published',21)
    p.line(26,412,1038,412)
    p.text(26,439,'The injected failure test preserves the prior state; a later successful call can commit.',20,SAGE)
    p.save('application-transaction')


def state_identity():
    p=Plate('Authoritative next state and a complete paytable cache identity')
    p.header('RETURNED STATE AND CACHE KEYS KEEP THE UI COHERENT')
    p.text(26,87,'The completed operation and the next action describe different state.',21,SAGE)
    p.line(525,109,525,404)
    p.text(26,128,'Replace the complete state',22,PLUM,bold=True)
    for x,t in [(26,'Field'),(235,'Result'),(390,'State')]:
        p.text(x,172,t,20,SAGE,bold=True)
    p.line(26,184,496,184,SAGE)
    for i,(field,old,new) in enumerate([('coins','0','0'),('multiplier','5','1'),('bet','50','10'),('canSpin','—','false')]):
        y=217+i*36
        p.text(26,y,field,20,mono=True)
        p.text(235,y,old,21,mono=True)
        p.text(390,y,new,21,PLUM,mono=True)
        p.line(26,y+13,496,y+13)
    p.text(26,374,'Next bet and affordability arrive together.',20)
    p.text(26,402,'Second loss at 5×; balance reaches zero.',20,SAGE)
    p.text(558,128,'Name every cache dependency',22,PLUM,bold=True)
    p.text(558,171,'Before',21,BLUSH,bold=True)
    p.text(721,171,'1 → 1',22,mono=True)
    p.text(558,203,'Same multiplier, new machine.',20)
    p.line(558,220,1038,220)
    p.text(558,253,'After',21,SAGE,bold=True)
    p.text(558,286,'challenge:1 → extended:1',21,mono=True)
    p.text(558,319,'Fetch again; replace the table.',20)
    p.text(558,357,'+500 leaves · +6950 appears',21,PLUM)
    p.text(558,394,'Unchanged key: no extra fetch.',20)
    p.line(26,416,1038,416)
    p.text(26,440,'The component test changes configuration without remounting the paytable.',20,SAGE)
    p.save('application-state-identity')


def audio_routing():
    p=Plate('Web Audio signal circuit with a wet return that passes through master mute')
    p.header('DRY AND WET SOUND SHARE THE SAME MUTE CONTROL')
    # Dry route and the split into a theme-defined echo send.
    p.circle(75,315,25,PAPER,SAGE,2)
    p.points([(55,315),(60,307),(65,315),(70,323),(75,315),(80,307),(85,315),(90,323),(95,315)],SAGE,1.8)
    p.arrow(100,315,440,315,SAGE,2.1)
    p.circle(210,315,3.5,SAGE,SAGE,1)
    p.line(210,315,210,170,SAGE,2.1)
    p.arrow(210,170,240,170,SAGE,2.1)
    p.text(312,300,'dry',20,SAGE,anchor='middle')
    p.gain(240,170)
    p.text(260,134,'Theme send',20,SAGE,anchor='middle')
    p.arrow(280,170,355,170,SAGE,2.1)
    p.rect(355,143,140,54,PAPER,PLUM,2)
    p.text(425,132,'Delay',20,PLUM,anchor='middle')
    p.text(425,178,'230 ms',22,PLUM,mono=True,anchor='middle')
    p.arrow(495,170,600,170,SAGE,2.1)
    p.circle(510,170,3.5,SAGE,SAGE,1)
    p.points([(510,170),(510,105),(330,105),(330,170)],PLUM,1.8)
    p.arrow(330,170,355,170,PLUM,1.8)
    p.text(420,89,'feedback 0.32',20,PLUM,mono=True,anchor='middle')
    p.gain(600,170)
    p.text(620,134,'Wet 0.5',20,SAGE,anchor='middle')
    p.points([(640,170),(690,170),(690,252),(430,252),(430,315)],SAGE,2.1)
    p.arrow(430,315,440,315,SAGE,2.1)
    p.text(552,238,'Wet return crosses master',20,SAGE,anchor='middle')
    # Common output chain.
    p.gain(440,315)
    p.arrow(480,315,595,315,INK,2.1)
    p.rect(595,293,70,44,PAPER,INK,1.8)
    p.points([(605,309),(620,309),(630,319),(655,319)],INK,1.6)
    p.points([(605,324),(620,324),(630,304),(655,304)],SAGE,1.6)
    p.arrow(665,315,725,315,INK,2.1)
    p.rect(725,293,65,44,PAPER,INK,1.8)
    p.points([(736,327),(749,310),(780,302)],PLUM,1.8)
    p.arrow(790,315,826,315,INK,2.1)
    p.gain(826,315,34,38,INK)
    p.text(843,281,'2.1×',20,anchor='middle')
    p.arrow(860,315,900,315,INK,2.1)
    p.rect(900,293,65,44,PAPER,INK,1.8)
    curve=[]
    for i in range(31):
        x=-1+2*i/30
        curve.append((908+i*49/30,315-15*tanh(1.9*x)))
    p.points(curve,PLUM,1.8)
    p.arrow(965,315,1021,315,INK,2.1)
    p.circle(1027,315,6,PAPER,INK,1.8)
    for x,label,sub in [(75,'Voices','envelopes'),(460,'Master mute','0 or 0.9'),
                        (630,'Tone','2 shelves'),(758,'Limiter','12:1'),
                        (933,'Soft clip','4×'),(1027,'out','')]:
        p.text(x,368,label,20,anchor='middle')
        if sub: p.text(x,397,sub,20,SAGE,anchor='middle')
    p.line(26,414,1038,414)
    p.text(26,439,'Shelves: 2.4 kHz, −11 dB; 150 Hz, +6 dB. Bass and the loss resonator use the dry bus.',20,SAGE)
    p.save('application-audio-routing')


def presentation_timing():
    p=Plate('Authoritative response, staggered presentation and a separate audio clock')
    p.header('ONE OUTCOME, TWO CLOCKS OF PRESENTATION')
    p.text(26,86,'Stops are 500 ms apart; reveal follows the final stop by 350 ms.',21,SAGE)
    x=lambda ms:140+865*ms/3950
    p.line(x(0),133,x(3950),133,RULE,1.4)
    p.text(26,126,'ms',20,SAGE)
    for ms in (0,900,1400,1900,2400,2900,3250,3950):
        p.line(x(ms),129,x(ms),137,RULE,1.4)
        p.text(x(ms),121,str(ms),20,anchor='middle')
    for row,reels,reveal,cue in [(183,3,2250,2950),(260,5,3250,3950)]:
        p.text(26,row+7,f'{reels} reels',20,bold=True)
        p.line(x(0),row,x(3950),row,RULE,1.5)
        last=900+(reels-1)*500
        p.line(x(0),row,x(last),row,SAGE,5)
        p.line(x(last),row,x(reveal),row,COPPER,5)
        p.line(x(reveal),row,x(cue),row,PLUM,1.8,'5 4')
        p.circle(x(0),row,4,PAPER,SAGE,1.8)
        for i in range(reels):
            at=900+i*500
            p.circle(x(at),row,5,PAPER,SAGE,2)
            p.text(x(at),row-15,str(i+1),20,SAGE,bold=True,anchor='middle')
        p.diamond(x(reveal),row,8,PLUM)
        p.circle(x(cue),row,7,PAPER,PLUM,2)
        p.text(x(reveal),row+31,f'reveal {reveal:,}',20,PLUM,anchor='middle')
        if reels==3:
            p.text(x(cue),row+31,f'cue {cue:,}',20,PLUM,anchor='middle')
        else:
            p.text(x(cue),row+31,'+700 ms',20,PLUM,anchor='middle')
    p.text(140,158,'receipt',20,SAGE,anchor='middle')
    p.line(26,315,1038,315)
    # Magnified audio lookahead: the interval pumps scheduled work into a
    # window measured by AudioContext.currentTime.
    p.text(26,345,'Audio clock',21,PLUM,bold=True)
    p.text(26,378,'25 ms pump',20)
    p.text(238,345,'120 ms lookahead',20,SAGE)
    p.rect(238,359,300,27,PALE)
    p.line(238,386,538,386,SAGE,1.7)
    for at in (0,25,50,75,100,120):
        px=238+at*2.5
        p.line(px,359,px,389,SAGE,1.2)
        p.text(px,411,str(at),20,SAGE,anchor='middle')
    p.text(620,348,'result.kind',20,PLUM,mono=True)
    p.arrow(775,342,830,342,PLUM,1.7)
    p.text(846,348,'phrase',20)
    p.text(620,389,'theme.sound',20,PLUM,mono=True)
    p.arrow(775,383,830,383,PLUM,1.7)
    p.text(846,389,'timbre + scale',20)
    p.text(26,439,'Game-over dialog: at reveal when eligible. Its sound follows 700 ms later.',20,SAGE)
    p.save('application-presentation-timing')


if __name__=='__main__':
    HERE.mkdir(parents=True,exist_ok=True)
    transaction()
    state_identity()
    audio_routing()
    presentation_timing()
