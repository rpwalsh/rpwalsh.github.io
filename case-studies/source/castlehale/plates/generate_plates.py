from pathlib import Path
from html import escape
import random, subprocess
OUT=Path(__file__).parent
INK='#263740'; TEAL='#247b77'; GREY='#718087'; PALE='#e7efec'; PAPER='#fcfbf8'
class Plate:
 def __init__(self,title,height=420):
  self.h=height;self.rng=random.Random(title);self.parts=[f'<svg xmlns="http://www.w3.org/2000/svg" width="1064" height="{height}" viewBox="0 0 1064 {height}"><title>{escape(title)}</title><desc>Source-grounded engineering plate. Record names and checks reflect Castlehale Press implementation revision f44cb202.</desc>',f'<rect width="1064" height="{height}" fill="{PAPER}"/>','<defs><pattern id="hatch" width="8" height="8" patternUnits="userSpaceOnUse" patternTransform="rotate(35)"><path d="M0 0V8" stroke="#718087" stroke-width=".65" opacity=".35"/></pattern></defs>']
 def line(self,x1,y1,x2,y2,color=INK,width=1.45,dash=None,pencil=True):
  ext=f' stroke-dasharray="{dash}"' if dash else ''
  self.parts.append(f'<path d="M{x1} {y1}L{x2} {y2}" fill="none" stroke="{color}" stroke-width="{width}" stroke-linecap="round"{ext}/>')
  if pencil and not dash:
   dx=self.rng.uniform(-1.5,1.5);dy=self.rng.uniform(-1.1,1.1)
   self.parts.append(f'<path d="M{x1+dx:.2f} {y1+dy:.2f}L{x2+dx:.2f} {y2+dy:.2f}" fill="none" stroke="{color}" stroke-width=".65" opacity=".25"/>')
 def poly(self,pts,fill='none',stroke=INK,width=1.45):
  points=' '.join(f'{x},{y}' for x,y in pts)
  self.parts.append(f'<polygon points="{points}" fill="{fill}" stroke="{stroke}" stroke-width="{width}" stroke-linejoin="round"/>')
 def rect(self,x,y,w,h,fill='none',stroke=INK): self.parts.append(f'<rect x="{x}" y="{y}" width="{w}" height="{h}" fill="{fill}" stroke="{stroke}" stroke-width="1.3"/>')
 def text(self,x,y,text,size=19,color=INK,weight='400',anchor='start',mono=False):
  font='DejaVu Sans Mono' if mono else 'Open Sans'
  self.parts.append(f'<text x="{x}" y="{y}" font-family="{font},sans-serif" font-size="{size}" font-weight="{weight}" fill="{color}" text-anchor="{anchor}">{escape(text)}</text>')
 def multi(self,x,y,lines,size=18,leading=25,color=INK,weight='400'):
  for i,t in enumerate(lines):self.text(x,y+i*leading,t,size,color,weight)
 def dot(self,x,y,r=3,color=TEAL):self.parts.append(f'<circle cx="{x}" cy="{y}" r="{r}" fill="{color}"/>')
 def lead(self,pts):
  for a,b in zip(pts,pts[1:]):self.line(*a,*b,color=GREY,width=1.0)
  self.dot(*pts[0],r=2.7)
 def dim(self,x,y1,y2,text):
  self.line(x,y1,x,y2,GREY,.8)
  for y in [y1,y2]:self.line(x-5,y+4,x+5,y-4,GREY,1)
  self.text(x-10,(y1+y2)/2,text,17,GREY,anchor='end')
 def sheet(self,x,y,w,h,title,rows,accent=True,depth=11):
  self.poly([(x,y),(x+w,y),(x+w+depth,y-depth),(x+depth,y-depth)],fill='#f3f4ee')
  self.poly([(x+w,y),(x+w+depth,y-depth),(x+w+depth,y+h-depth),(x+w,y+h)],fill='url(#hatch)')
  self.rect(x,y,w,h,PAPER)
  self.line(x-5,y-4,x+w+15,y-4,GREY,.55,pencil=False)
  if accent:self.line(x,y+37,x+w,y+37,TEAL,2)
  self.text(x+15,y+26,title,21,TEAL,'600')
  for i,row in enumerate(rows):
   self.text(x+15,y+64+i*27,row,18,INK)
   if i<len(rows)-1:self.line(x+12,y+73+i*27,x+w-12,y+73+i*27,GREY,.4,pencil=False)
 def save(self,name):
  path=OUT/(name+'.svg');path.write_text(''.join(self.parts)+'</svg>')
  subprocess.run(['inkscape',str(path),'--export-type=png','--export-filename='+str(OUT/(name+'.png'))],check=True,stdout=subprocess.DEVNULL,stderr=subprocess.DEVNULL)
  subprocess.run(['inkscape',str(path),'--export-type=pdf','--export-filename='+str(OUT/(name+'.pdf'))],check=True,stdout=subprocess.DEVNULL,stderr=subprocess.DEVNULL)
  print(path)

def edition():
 p=Plate('Edition anatomy')
 p.text(28,29,'ONE LITERARY WORK',20,INK,'600')
 p.text(414,29,'SEPARATE COMMERCIAL EDITIONS',20,INK,'600')
 p.text(808,29,'ASSOCIATED RECORDS',18,INK,'600')
 p.sheet(28,126,290,203,'books',['id  ·  stable work identity','author_id','title  ·  slug','publication_status'])
 p.sheet(414,66,303,132,'editions  ·  EPUB',['id  ·  book_id','format  ·  list_price  ·  status','currency  ·  publication_date'])
 p.sheet(414,246,303,132,'editions  ·  Paperback',['id  ·  book_id','page_count  ·  trim_size','list_price  ·  currency  ·  status'])
 # The shared key is a drafting datum, not an implied processing sequence.
 p.line(340,85,340,349,TEAL,1.5)
 p.line(319,166,340,166,TEAL,1.5)
 p.line(340,106,414,106,TEAL,1.5)
 p.line(340,286,414,286,TEAL,1.5)
 p.dot(340,166);p.dot(414,106);p.dot(414,286)
 p.text(350,222,'book_id',17,TEAL)
 p.lead([(729,126),(776,126),(795,92)])
 p.multi(808,84,['ISBNs and ASINs','may identify a','specific edition.'],18,25)
 p.lead([(729,302),(774,302),(796,248)])
 p.multi(808,237,['Buy links retain','channel and','edition references.'],18,25)
 p.multi(28,365,['Artwork and rights stay','attached to the work.'],18,25,GREY)
 p.save('edition-anatomy')


if __name__=='__main__':
 edition()
 from generate_sections import publication, delivery, auth, operating
 publication();delivery();auth();operating()
