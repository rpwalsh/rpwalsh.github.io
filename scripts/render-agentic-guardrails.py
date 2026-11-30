#!/usr/bin/env python3
"""Compose the Agentic Guardrails case study from its manuscript and architectural plates.

Dependencies: reportlab, PyMuPDF. Diagrams are embedded as vector PDF.
Run from any directory: python scripts/render-guardrails.py
"""
from __future__ import annotations

import copy
import json
from pathlib import Path
from xml.sax.saxutils import escape

import fitz
from reportlab import rl_config
from reportlab.lib import colors
from reportlab.lib.enums import TA_LEFT
from reportlab.lib.styles import ParagraphStyle
from reportlab.lib.utils import ImageReader
from reportlab.pdfbase import pdfmetrics
from reportlab.pdfbase.ttfonts import TTFont
from reportlab.pdfgen import canvas
from reportlab.platypus import Paragraph

rl_config.useA85 = False

ROOT = Path(__file__).resolve().parents[1]
SOURCE = ROOT / 'case-studies/source/guardrails'
PLATES = SOURCE / 'plates'
ART = SOURCE / 'art'
OUTPUT = ROOT / 'case-studies/slot.pdf'
TMP = ROOT.parent / 'tmp/pdfs/guardrails'
TMP.mkdir(parents=True, exist_ok=True)

FONT_ROOT = Path('/usr/share/fonts/truetype')
for name, file in {
    'Text': 'noto/NotoSerif-Regular.ttf',
    'Text-Bold': 'noto/NotoSerif-Bold.ttf',
    'Text-Italic': 'noto/NotoSerif-Italic.ttf',
    'Body': 'liberation/LiberationSerif-Regular.ttf',
    'Body-Bold': 'liberation/LiberationSerif-Bold.ttf',
    'Body-Italic': 'liberation/LiberationSerif-Italic.ttf',
    'Sans': 'open-sans/OpenSans-Regular.ttf',
    'Sans-Bold': 'open-sans/OpenSans-Semibold.ttf',
    'Mono': 'dejavu/DejaVuSansMono.ttf',
}.items():
    pdfmetrics.registerFont(TTFont(name, str(FONT_ROOT / file)))
pdfmetrics.registerFontFamily('Text', normal='Text', bold='Text-Bold', italic='Text-Italic', boldItalic='Text-Bold')
pdfmetrics.registerFontFamily('Body', normal='Body', bold='Body-Bold', italic='Body-Italic', boldItalic='Body-Bold')
pdfmetrics.registerFontFamily('Sans', normal='Sans', bold='Sans-Bold', italic='Sans', boldItalic='Sans-Bold')

W, H = 612, 792
M, CW, GAP = 42, 528, 24
COL = (CW - GAP) / 2
INK = colors.HexColor('#263944')
TEAL = colors.HexColor('#675064')
MUTED = colors.HexColor('#63737b')
RULE = colors.HexColor('#d9dce3')
PAPER = colors.HexColor('#fcfbf8')

styles = {
    'body': ParagraphStyle('body', fontName='Body', fontSize=11, leading=15, textColor=INK,
        alignment=TA_LEFT, firstLineIndent=36, spaceBefore=0, spaceAfter=0,
        allowWidows=0, allowOrphans=0, splitLongWords=False, hyphenationLang=None),
    'deck': ParagraphStyle('deck', fontName='Sans', fontSize=11.6, leading=16.2, textColor=MUTED),
    'caption': ParagraphStyle('caption', fontName='Sans', fontSize=9, leading=12.5, textColor=MUTED),
    'table': ParagraphStyle('table', fontName='Sans', fontSize=9.1, leading=12.5, textColor=INK),
    'tablehead': ParagraphStyle('tablehead', fontName='Sans-Bold', fontSize=8.1, leading=11, textColor=TEAL),
}

def plain(text):
    return text.replace('\u2014', '. ').replace('\u2013', '-').replace('\u2011', '-')

def markup(text):
    """Escape text without forcing words or line endings to stay together."""
    return escape(plain(text))

def pdraw(c, text, x, top, width, style='body'):
    p = Paragraph(markup(text), styles[style])
    _, h = p.wrap(width, 2000)
    p.drawOn(c, x, H-top-h)
    return top+h

def small(c, text, x, top, size=8, color=TEAL, font='Sans-Bold', tracking=0):
    c.saveState()
    c.setFillColor(color)
    t=c.beginText(x,H-top-size)
    t.setFont(font,size)
    if tracking: t.setCharSpace(tracking)
    t.textOut(text)
    c.drawText(t)
    c.restoreState()

def line(c,x1,y1,x2,y2,color=RULE,width=.5):
    c.setStrokeColor(color);c.setLineWidth(width)
    c.line(x1,H-y1,x2,H-y2)

def header(c, number, kicker):
    c.setFillColor(PAPER);c.rect(0,0,W,H,fill=1,stroke=0)
    small(c,'SARAH MACKENZIE WALSH',M,25,7.5,INK,tracking=.8)
    small(c,'AGENTIC GUARDRAILS',W-M-130,25,7.5,TEAL,tracking=.65)
    line(c,M,45,W-M,45)
    small(c,kicker.upper(),M,61,8,TEAL,tracking=1)
    line(c,M,750,W-M,750)
    small(c,'ENGINEERING CASE STUDY',M,761,7.2,MUTED,tracking=.5)
    small(c,'NOVEMBER 2026',258,761,7.2,MUTED,tracking=.5)
    small(c,str(number).zfill(2),W-M-14,758,10.5,INK)

def title(c, text, top=82, cover=False):
    size=31 if cover else 24.5
    st=ParagraphStyle('title',fontName='Text',fontSize=size,leading=size*1.16,textColor=INK)
    p=Paragraph(markup(text).replace('\n','<br/>'),st)
    _,height=p.wrap(CW,2000)
    p.drawOn(c,M,H-top-height)
    return top+height

def flow(texts, top, height, draw=None):
    st=copy.copy(styles['body'])
    work=[Paragraph(markup(t),st) for t in texts]
    bottoms=[]
    for x in [M,M+COL+GAP]:
        y=top
        while work:
            p=work[0]
            _,ph=p.wrap(COL,2000)
            if ph <= top+height-y+.05:
                if draw:p.drawOn(draw,x,H-y-ph)
                y+=ph+st.spaceAfter
                work.pop(0)
            else:
                parts=p.split(COL,top+height-y)
                if len(parts)>1:
                    part=parts[0];_,ph=part.wrap(COL,2000)
                    if draw:part.drawOn(draw,x,H-y-ph)
                    y+=ph
                    work=parts[1:]+work[1:]
                break
        bottoms.append(y)
    return work,bottoms

def columns(c,texts,top,bottom=732):
    available=bottom-top
    remaining,_=flow(texts,top,available)
    if remaining:
        raise ValueError(f'Page {CURRENT_PAGE}: text overflow: {len(remaining)} paragraphs remain at top {top:.1f}; first: {remaining[0].getPlainText()[:70]}')
    lo,hi=30,available
    for _ in range(18):
        mid=(lo+hi)/2
        left,_=flow(texts,top,mid)
        if left:lo=mid
        else:hi=mid
    _,bottoms=flow(texts,top,hi+.15,draw=c)
    return max(bottoms)

overlays=[]
def plate(page,path,top):
    path=PLATES/path
    if not path.exists():
        raise FileNotFoundError(path)
    with fitz.open(path) as figure:
        height=CW*figure[0].rect.height/figure[0].rect.width
    overlays.append({'page':page,'rect':[M,top,M+CW,top+height],'file':str(path)})
    return top+height

def table(c,top,headers,rows,widths=None,row_padding=26):
    widths=widths or [CW*.32,CW*.68]
    xs=[M]
    for w in widths:xs.append(xs[-1]+w)
    if c:
        for i,head in enumerate(headers):pdraw(c,head.upper(),xs[i]+7,top+7,widths[i]-14,'tablehead')
    y=top+28
    if c:line(c,M,y,W-M,y,TEAL,.8)
    for row in rows:
        pars=[Paragraph(markup(t),styles['table']) for t in row]
        hs=[p.wrap(widths[i]-14,2000)[1] for i,p in enumerate(pars)]
        rh=max(hs)+row_padding
        if c:
            for i,p in enumerate(pars):p.drawOn(c,xs[i]+7,H-y-row_padding/2-hs[i])
        y+=rh
        if c:line(c,M,y,W-M,y)
    return y

def product_image(c,path,top,crop=None):
    artwork=ImageReader(str(ROOT/path))
    iw,ih=artwork.getSize()
    if crop:
        x,y,width,height=crop
        if min(x,y)<0 or x+width>iw or y+height>ih:
            raise ValueError(f'Image crop exceeds source: {path}')
        scale=CW/width
        height*=scale
        c.saveState()
        clip=c.beginPath();clip.rect(M,H-top-height,CW,height)
        c.clipPath(clip,stroke=0,fill=0)
        c.drawImage(artwork,M-x*scale,H-top+y*scale-ih*scale,width=iw*scale,height=ih*scale)
        c.restoreState()
    else:
        height=CW*ih/iw
        c.drawImage(artwork,M,H-top-height,width=CW,height=height)
    return top+height

def placed_capture(c,path,x,top,width,crop):
    artwork=ImageReader(str(ROOT/path))
    iw,ih=artwork.getSize()
    cx,cy,sw,sh=crop
    if min(cx,cy)<0 or cx+sw>iw or cy+sh>ih:
        raise ValueError(f'Capture crop exceeds source: {path}')
    scale=width/sw
    height=sh*scale
    c.saveState()
    clip=c.beginPath();clip.rect(x,H-top-height,width,height)
    c.clipPath(clip,stroke=0,fill=0)
    c.drawImage(artwork,x-cx*scale,H-top+cy*scale-ih*scale,width=iw*scale,height=ih*scale)
    c.restoreState()
    return top+height

def screen_panels(c,specs,top):
    gap=13
    width=(CW-gap*(len(specs)-1))/len(specs)
    ends=[]
    for i,spec in enumerate(specs):
        x=M+i*(width+gap)
        bottom=placed_capture(c,spec['path'],x,top,width,spec['crop'])
        small(c,spec['label'],x,bottom+9,9.2,TEAL)
        ends.append(pdraw(c,spec['detail'],x,bottom+24,width,'caption'))
    return max(ends)+5

def feature_image(c,spec,top):
    crop=spec['crop']
    height=spec['height']
    width=height*crop[2]/crop[3]
    placed_capture(c,spec['path'],M,top,width,crop)
    x=M+width+24
    available=CW-width-24
    feature_style=ParagraphStyle('feature',parent=styles['deck'],fontSize=10.5,leading=14.5)
    y=top+3
    for heading,body in spec['items']:
        small(c,heading,x,y,10,TEAL)
        p=Paragraph(markup(body),feature_style)
        _,ph=p.wrap(available,1000)
        p.drawOn(c,x,H-y-19-ph)
        y+=max(60,ph+31)
    return top+height

def closing_art(c,top,bottom=736):
    artwork=ImageReader(str(ART/'agentic-system-exploded.jpg'))
    iw,ih=artwork.getSize()
    scale=min(CW/iw,(bottom-top)/ih)
    width,height=iw*scale,ih*scale
    c.drawImage(artwork,M+(CW-width)/2,H-bottom,width=width,height=height)
    return bottom

def grouped_columns(c,texts,top,break_after,bottom=732):
    ends=[]
    for x,group in [(M,texts[:break_after]),(M+COL+GAP,texts[break_after:])]:
        y=top
        for text in group:
            y=pdraw(c,text,x,y,COL)
        ends.append(y)
    if max(ends)>bottom:
        raise ValueError('Grouped columns exceed their content boundary')
    return max(ends)

def compose():
    global CURRENT_PAGE
    data=json.loads((SOURCE/'manuscript.json').read_text())
    overlays.clear()
    c=canvas.Canvas(str(TMP/'typeset.pdf'),pagesize=(W,H),pageCompression=1,invariant=1)
    pdf_title='Agentic Guardrails - Engineering coherent systems with coding agents'
    c.setTitle(pdf_title)
    c.setAuthor('Sarah Mackenzie Walsh')
    c.setSubject('Agentic software engineering, executable architecture, typed process boundaries, accessible interaction, themes and procedural audio')
    c.setCreator('Agentic Guardrails')
    report=[]
    for i,page in enumerate(data['pages']):
        CURRENT_PAGE=i+1
        header(c,i+1,page['kicker'])
        t=title(c,page['title'],cover=i==0)
        t=pdraw(c,page['deck'],M,t+11,CW,'deck')+(12 if page.get('plate') else 17)
        figure_top=None
        if page.get('body_first'):
            table_spec=page['table']
            args=(table_spec['headers'],table_spec['rows'],table_spec.get('widths'),table_spec.get('row_padding',26))
            table_height=table(None,0,*args)
            text_top=t
            body_bottom=columns(c,page['paragraphs'],t,bottom=732-table_height-22)
            figure_top=body_bottom+22
            end=table(c,figure_top,*args)
        else:
            if page.get('plate'):
                figure_top=t
                t=plate(i,page['plate'],t)
            elif page.get('image'):
                figure_top=t
                t=product_image(c,page['image'],t,page.get('image_crop'))
            elif page.get('screen_panels'):
                figure_top=t
                t=screen_panels(c,page['screen_panels'],t)
            elif page.get('feature_image'):
                figure_top=t
                t=feature_image(c,page['feature_image'],t)
            elif page.get('table'):
                figure_top=t
                spec=page['table']
                t=table(c,t,spec['headers'],spec['rows'],spec.get('widths'),spec.get('row_padding',26))
            if page.get('caption'):
                t=pdraw(c,page['caption'],M,t+(6 if page.get('plate') else 7),CW,'caption')+(6 if page.get('plate') else 13)
            elif not page.get('closing_art'):
                t+=18
            if page.get('extra_table'):
                spec=page['extra_table']
                t=table(c,t+2,spec['headers'],spec['rows'],spec.get('widths'),spec.get('row_padding',18))+16
            text_top=t
            if page.get('closing_art'):
                body_bottom=grouped_columns(c,page['paragraphs'],t,2,bottom=472)
                figure_top=body_bottom+14
                end=closing_art(c,figure_top)
            else:
                if page.get('column_break_after'):
                    end=grouped_columns(c,page['paragraphs'],t,page['column_break_after'])
                else:
                    end=columns(c,page['paragraphs'],t)
        if end>740:
            raise ValueError(f'Page {i+1} ends below its content boundary: {end:.1f}')
        report.append({'page':i+1,'title':page['title'],'figure_top':round(figure_top,1) if figure_top else None,'text_top':round(text_top,1),'content_bottom':round(end,1),'words':len(' '.join(page['paragraphs']).split())})
        c.bookmarkPage(f'section-{i+1}')
        c.addOutlineEntry(page['title'],f'section-{i+1}',level=0,closed=False)
        c.showPage()
    c.save()
    doc=fitz.open(TMP/'typeset.pdf')
    for o in overlays:
        with fitz.open(o['file']) as fig:
            doc[o['page']].show_pdf_page(fitz.Rect(o['rect']),fig,0,keep_proportion=True,overlay=True)
    metadata=doc.metadata
    metadata.update({'title':pdf_title,'author':'Sarah Mackenzie Walsh','creator':'Agentic Guardrails','producer':'Agentic Guardrails','creationDate':'','modDate':''})
    doc.set_metadata(metadata)
    if len(doc)>20:
        raise ValueError('Agentic Guardrails study must not exceed 20 pages')
    doc.save(OUTPUT,garbage=4,deflate=True)
    (TMP/'layout.json').write_text(json.dumps(report,indent=2))
    print(json.dumps({'output':str(OUTPUT),'pages':len(doc),'layout':report},indent=2))

if __name__=='__main__':compose()
