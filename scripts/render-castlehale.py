#!/usr/bin/env python3
"""Compose the Castlehale case study from its manuscript and architectural plates.

Dependencies: reportlab, PyMuPDF, pyphen. Diagrams are embedded as vector PDF.
Run from any directory: python scripts/render-castlehale.py
"""
from __future__ import annotations

import copy
import json
from pathlib import Path
from xml.sax.saxutils import escape

import fitz
from reportlab.lib import colors
from reportlab.lib.enums import TA_JUSTIFY
from reportlab.lib.styles import ParagraphStyle
from reportlab.pdfbase import pdfmetrics
from reportlab.pdfbase.ttfonts import TTFont
from reportlab.pdfgen import canvas
from reportlab.platypus import Paragraph

ROOT = Path(__file__).resolve().parents[1]
SOURCE = ROOT / 'case-studies/source/castlehale'
PLATES = SOURCE / 'plates'
OUTPUT = ROOT / 'case-studies/castlehale.pdf'
TMP = ROOT.parent / 'tmp/pdfs/castlehale'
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
INK = colors.HexColor('#22343b')
TEAL = colors.HexColor('#247b77')
MUTED = colors.HexColor('#596971')
RULE = colors.HexColor('#c5cfce')
PAPER = colors.HexColor('#fcfbf8')

styles = {
    'body': ParagraphStyle('body', fontName='Body', fontSize=10.6, leading=13.6, textColor=INK,
        alignment=TA_JUSTIFY, spaceAfter=8, allowWidows=0, allowOrphans=0, splitLongWords=False,
        hyphenationLang='en_US', hyphenationMinWordLength=8),
    'deck': ParagraphStyle('deck', fontName='Sans', fontSize=11.6, leading=16.2, textColor=MUTED),
    'caption': ParagraphStyle('caption', fontName='Sans', fontSize=8.15, leading=11.6, textColor=MUTED),
    'note': ParagraphStyle('note', fontName='Sans', fontSize=7.35, leading=9.6, textColor=MUTED),
    'table': ParagraphStyle('table', fontName='Sans', fontSize=9.1, leading=12.5, textColor=INK),
    'tablehead': ParagraphStyle('tablehead', fontName='Sans-Bold', fontSize=8.1, leading=11, textColor=TEAL),
}

def plain(text):
    return text.replace('\u2014', '. ').replace('\u2013', '-').replace('\u2011', '-')

def markup(text, tail=True):
    """Keep a paragraph's last four words together rather than leaving a tiny tail."""
    text = plain(text)
    text = escape(text)
    if tail and len(text.split()) > 18:
        words = text.split(' ')
        text = ' '.join(words[:-4]) + ' ' + '&nbsp;'.join(words[-4:])
    return text

def pdraw(c, text, x, top, width, style='body', tail=True):
    p = Paragraph(markup(text, tail), styles[style])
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
    small(c,'CASTLEHALE PRESS',W-M-110,25,7.5,TEAL,tracking=.65)
    line(c,M,45,W-M,45)
    small(c,kicker.upper(),M,61,8,TEAL,tracking=1)
    line(c,M,750,W-M,750)
    small(c,'ENGINEERING CASE STUDY',M,761,7.2,MUTED,tracking=.5)
    small(c,'NOVEMBER 2026',258,761,7.2,MUTED,tracking=.5)
    small(c,str(number).zfill(2),W-M-14,758,10.5,INK)

def title(c, text, top=82, cover=False):
    size=31 if cover else 24.5
    st=ParagraphStyle('title',fontName='Text',fontSize=size,leading=size*1.16,textColor=INK)
    p=Paragraph(markup(text,False).replace('\n','<br/>'),st)
    _,height=p.wrap(CW,2000)
    p.drawOn(c,M,H-top-height)
    return top+height

def source_line(c, ids):
    nums=', '.join(i[1:] for i in ids if i != 'S16')
    if nums:
        pdraw(c,'IMPLEMENTATION NOTES  '+nums+'.  References on page 10.',M,731,CW,'note',False)

def flow(texts, top, height, draw=None, font_size=10.6):
    st=copy.copy(styles['body']);st.fontSize=font_size;st.leading=font_size*1.28302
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

def columns(c,texts,top,bottom=715,font_size=10.6):
    available=bottom-top
    remaining,_=flow(texts,top,available,font_size=font_size)
    if remaining:
        raise ValueError(f'Text overflow: {len(remaining)} paragraphs remain at top {top:.1f}; first: {remaining[0].getPlainText()[:70]}')
    lo,hi=30,available
    for _ in range(18):
        mid=(lo+hi)/2
        left,_=flow(texts,top,mid,font_size=font_size)
        if left:lo=mid
        else:hi=mid
    _,bottoms=flow(texts,top,hi+.15,draw=c,font_size=font_size)
    return max(bottoms)

overlays=[]
def plate(page,path,top,height):
    path=PLATES/path
    if not path.exists():
        raise FileNotFoundError(path)
    overlays.append({'page':page,'rect':[M,top,M+CW,top+height],'file':str(path)})
    return top+height

def table(c,top,headers,rows,widths=None):
    widths=widths or [CW*.32,CW*.68]
    xs=[M]
    for w in widths:xs.append(xs[-1]+w)
    for i,head in enumerate(headers):pdraw(c,head.upper(),xs[i]+7,top+7,widths[i]-14,'tablehead',False)
    y=top+28
    line(c,M,y,W-M,y,TEAL,.8)
    for row in rows:
        pars=[Paragraph(markup(t,False),styles['table']) for t in row]
        hs=[p.wrap(widths[i]-14,2000)[1] for i,p in enumerate(pars)]
        rh=max(hs)+21
        for i,p in enumerate(pars):p.drawOn(c,xs[i]+7,H-y-10-hs[i])
        y+=rh;line(c,M,y,W-M,y)
    return y

def facts(c,top,items):
    # An editorial requirement ledger, not a process diagram.
    return table(c,top,['Publishing need','Implementation'],items)

def source_register(c,top,sources):
    short={
      'S1':'Catalog and reader-commerce schema. Migrations 0001 and 0014.',
      'S2':'Operations router. loadCatalog; loadPublicCatalog.',
      'S3':'Public request router. readPublicSnapshot; normalizedCatalog.',
      'S4':'Public request router; build-public-snapshot.mjs.',
      'S5':'publishedSnapshot.ts. loadPublishedSnapshot.',
      'S6':'stripe-commerce.ts. loadStripeLines; createStripeCheckout.',
      'S7':'stripe-commerce.ts. Payment and tax-mode validation.',
      'S8':'stripe-commerce.ts. stripeWebhook; processStripeEvent.',
      'S9':'stripe-commerce.ts; checkout-lifecycle.test.mjs.',
      'S10':'readers.ts. Sessions, orders and entitlement query.',
      'S11':'lulu-direct.ts. saveLuluProduct; README_PAYMENTS.md.',
      'S12':'Operations router. Import handlers; normalizeSalesRow.',
      'S13':'Operations router. Author scope; portal-auth.test.mjs.',
      'S14':'Operations router. Publication packages; migration 0004.',
      'S15':'RightsCatalogPage.tsx; locales.ts; rights-taxonomy.ts.',
      'S16':'Founding sprint and distribution: author’s account.',
      'S17':'README.md; check-static-covers.mjs; cover upload handler.',
    }
    for source in sources:
        if source['id'] not in short:
            short[source['id']]=source['label']+'. '+', '.join(source.get('symbols',[])[:2])+'.'
    small(c,'SOURCE REGISTER',M,top,8,TEAL,tracking=.6)
    y0=top+18
    split=(len(sources)+1)//2
    bottoms=[]
    for col,group in enumerate([sources[:split],sources[split:]]):
        x=M+col*(COL+GAP);y=y0
        for source in group:
            text=source['id'][1:]+'. '+short[source['id']]
            y=pdraw(c,text,x,y,COL,'note',False)+5
        bottoms.append(y)
    return max(bottoms)

def compose():
    data=json.loads((SOURCE/'manuscript.json').read_text())
    c=canvas.Canvas(str(TMP/'typeset.pdf'),pagesize=(W,H),pageCompression=1,invariant=1)
    c.setTitle('Castlehale Press - Five days to build a publishing house')
    c.setAuthor('Sarah Mackenzie Walsh')
    c.setSubject('An illustrated engineering case study of the Castlehale Press publishing platform')
    c.setCreator('Castlehale Press')
    report=[]
    for i,page in enumerate(data['pages']):
        header(c,i+1,page['kicker'])
        t=title(c,page['title'],cover=i==0)
        t=pdraw(c,page['deck'],M,t+11,CW,'deck',False)+17
        figure_top=t
        paragraphs=page['paragraphs'][:]
        caption=''
        if i==0:
            # The opener leads with a system section rather than decorative book props.
            t=plate(i,'operating-section.pdf',t,248)
            caption='Three interfaces share publishing records; each has its own access and delivery rules.'
        elif i==1:
            t=facts(c,t,[
              ('A coherent public catalog','Author, series, work and edition records'),
              ('Control over publication','Packages, files, channel jobs and conversations'),
              ('A reliable purchase','Priced orders, verified payments and reader access'),
              ('Ongoing operations','Scoped editing, imports and versioned assets'),
            ])
        elif i==2:
            t=table(c,t,['Surface','Responsibility','Storage'],[
              ('Public storefront','Published catalog, editions and discovery','Snapshot and static assets'),
              ('Publisher workspace','Catalog, authors, publication work and reports','D1 records; R2 files'),
              ('Reader account','Orders and purchased EPUB downloads','Reader sessions and entitlements'),
              ('External providers','Hosted checkout, print fulfillment, distribution','Provider records and imports'),
            ],[112,268,148])
        elif i==3:
            t=plate(i,'edition-anatomy.pdf',t,208)
            caption='A new cover changes the public presentation. Historical orders retain the identity of the edition sold.'
        elif i==4:
            t=plate(i,'publication-section.pdf',t,205)
            caption='Catalog edits schedule an asynchronous publication step. A failed refresh leaves the previous readable R2 revision available.'
        elif i==5:
            t=plate(i,'delivery-section.pdf',t,205)
            caption='R2 supplies bytes after the relational access check succeeds. The downloaded EPUB remains DRM-free.'
        elif i==6:
            t=table(c,t,['Record','What it retains'],[
              ('Publication package','Requesting user, allowed author association, title and requested channels'),
              ('Channel job','Package identity, destination, automation level and preparation checklist'),
              ('Imported report','File identity, submitter, source rows and normalized values'),
              ('Unresolved sale','Source identifiers remain available; a book or edition match is not invented'),
            ])
        elif i==7:
            t=table(c,t,['Access decision','Server behavior'],[
              ('Assigned author','Catalog queries bind the account’s assigned author identifiers'),
              ('No author assignment','Author-scoped queries use a predicate that matches no rows'),
              ('Publication project','Creator ownership or an allowed author assignment grants project access'),
              ('Financial records','Visibility is controlled separately from basic author access'),
            ])
        elif i==8:
            t=plate(i,'authenticated-workspaces.pdf',t,205)
            caption='Account status, role and author assignments are read again on subsequent authenticated requests.'
        if caption:
            t=pdraw(c,caption,M,t+7,CW,'caption',False)+13
        else:
            t+=18
        if i==9:
            # Keep the source method and concrete references on the same final page.
            method=paragraphs.pop() if paragraphs[-1].startswith('Source note:') else ''
            body_bottom=columns(c,paragraphs,t,bottom=493)
            refs_bottom=source_register(c,max(body_bottom+12,500),data['sources'])
            if method:
                method='Technical scope: source revision f44cb202, November 27, 2026, including development after the founding sprint. Source filenames and symbols identify the reviewed implementation. Public captures: November 29, 2026. Independently owned Castlehale Press work.'
                refs_bottom=pdraw(c,method,M,refs_bottom+7,CW,'note',False)
            if refs_bottom>731:raise ValueError(f'Source register overflow: {refs_bottom}')
            end=refs_bottom
        else:
            # Pack real prose into the available text area; never enlarge the type to manufacture pages.
            end=columns(c,paragraphs,t,bottom=719)
            source_line(c,page['source_ids'])
        report.append({'page':i+1,'title':page['title'],'figure_top':round(figure_top,1),'text_top':round(t,1),'content_bottom':round(end,1),'words':len(' '.join(paragraphs).split())})
        c.bookmarkPage(f'section-{i+1}')
        c.addOutlineEntry(page['title'],f'section-{i+1}',level=0,closed=False)
        c.showPage()
    c.save()
    doc=fitz.open(TMP/'typeset.pdf')
    for o in overlays:
        with fitz.open(o['file']) as fig:
            doc[o['page']].show_pdf_page(fitz.Rect(o['rect']),fig,0,keep_proportion=True,overlay=True)
    metadata=doc.metadata
    metadata.update({'title':'Castlehale Press - Five days to build a publishing house','author':'Sarah Mackenzie Walsh','creator':'Castlehale Press','producer':'Castlehale Press','creationDate':'','modDate':''})
    doc.set_metadata(metadata)
    doc.save(OUTPUT,garbage=4,deflate=True)
    (TMP/'layout.json').write_text(json.dumps(report,indent=2))
    print(json.dumps({'output':str(OUTPUT),'pages':len(doc),'layout':report},indent=2))

if __name__=='__main__':compose()
