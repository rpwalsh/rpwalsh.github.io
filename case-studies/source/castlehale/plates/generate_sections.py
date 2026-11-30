from generate_plates import Plate, INK, TEAL, GREY, PALE, PAPER
from html import escape

# Sectional drawings use fixed affine geometry, with a second pencil stroke only
# on structural edges. No values, identifiers or UI screens are invented.
def P(origin,u,v):
 x,y=origin
 return (x+u+v*.66,y+u*.18-v*.36)
def slab(p,origin,w,d,t=17,fill=PAPER,rows=0,cols=0):
 a=P(origin,0,0);b=P(origin,w,0);c=P(origin,w,d);e=P(origin,0,d)
 p.poly([a,b,c,e],fill,INK,1.9)
 p.poly([a,b,(b[0],b[1]+t),(a[0],a[1]+t)],'url(#hatch)',INK,1.4)
 p.poly([b,c,(c[0],c[1]+t),(b[0],b[1]+t)],'#eef0e9',INK,1.2)
 for v in [0,d]:
  q=P(origin,-9,v);r=P(origin,w+9,v);p.line(*q,*r,GREY,.5)
 for u in [0,w]:
  q=P(origin,u,-13);r=P(origin,u,d+13);p.line(*q,*r,GREY,.5)
 for i in range(1,rows):
  q=P(origin,10,d*i/rows);r=P(origin,w-10,d*i/rows);p.line(*q,*r,GREY,.6)
 for i in range(1,cols):
  q=P(origin,w*i/cols,6);r=P(origin,w*i/cols,d-6);p.line(*q,*r,GREY,.6)
 return [a,b,c,e]
def call(p,n,pts,x,y,title,lines):
 p.lead(pts)
 p.parts.append(f'<circle cx="{x}" cy="{y-6}" r="11" fill="{PAPER}" stroke="{TEAL}" stroke-width="1.4"/>')
 p.text(x,y,n,17,TEAL,'600',anchor='middle')
 p.text(x+22,y,title,20,INK,'600')
 p.multi(x+22,y+27,lines,18,24,GREY)

def plane_label(p,x,y,label,size=18,color=INK):
 # Paper-coloured knockout keeps labels clear over drafted grid and datum lines.
 p.parts.append(f'<text x="{x}" y="{y}" font-family="Open Sans,sans-serif" font-size="{size}" font-weight="600" fill="{color}" stroke="{PAPER}" stroke-width="4" stroke-linejoin="round" paint-order="stroke">{escape(label)}</text>')

def publication():
 p=Plate('Public catalog: exploded publication section')
 p.text(28,29,'PUBLIC CATALOG · EXPLODED SECTION',20,INK,'600')
 base=slab(p,(64,293),338,202,26,rows=7,cols=5)
 upper=slab(p,(64,138),338,202,12,fill='#e8f0eb',rows=4,cols=3)
 # Shared construction datums show selection between the record plane and release plane.
 for i in [0,1,2,3]:
  p.line(*base[i],*upper[i],GREY,.65,dash='5 7',pencil=False)
 # A deliberately open cut in the working plane exposes private record material.
 for k in range(9):
  q=P((64,293),36+k*25,24);r=P((64,293),36+k*25,148)
  p.line(*q,*r,GREY,.5,pencil=False)
 plane_label(p,136,109,'book · edition · price')
 plane_label(p,252,158,'public settings')
 plane_label(p,141,259,'catalog')
 plane_label(p,249,300,'orders')
 plane_label(p,361,327,'accounts')
 p.text(28,173,'R2',22,TEAL,'600')
 p.text(28,333,'D1',22,INK,'600')
 # Committed fallback has a separate physical release section, not a live replica.
 fallback=slab(p,(395,269),193,115,12,fill='#f4f3ec',rows=4,cols=2)
 p.line(379,226,381,262,GREY,.8,dash='3 5',pencil=False)
 plane_label(p,453,280,'release copy',17)
 call(p,'1',[(429,98),(623,98),(650,60)],675,62,'Publish selected fields',['Books, editions and public settings.','Private operating records stay in D1.'])
 call(p,'2',[(330,143),(602,143),(650,160)],675,163,'Read the preferred snapshot',['Anonymous browsing reads R2.','No reader or publisher cookie required.'])
 call(p,'3',[(600,253),(640,253),(650,267)],675,269,'Fall back to the release artifact',['If R2 cannot supply a valid snapshot,','serve the committed deployment copy.'])
 p.text(28,405,'Publisher mutations schedule a new snapshot. Anonymous catalog reads never query D1.',18,GREY)
 p.save('publication-section')

def rib(p,x,y,labelnum):
 # Vertical cut face across a logical request channel.
 pts=[(x,y),(x+78,y-43),(x+78,y+90),(x,y+133)]
 p.poly(pts,'#f1f4ee',INK,1.6)
 p.poly([(x+78,y-43),(x+87,y-41),(x+87,y+92),(x+78,y+90)],'url(#hatch)',INK,1.1)
 p.line(x-5,y-9,x+83,y-57,GREY,.55)
 p.line(x-5,y+145,x+83,y+97,GREY,.55)
 # aperture is an open passage, precise source semantics are in external annotations.
 p.poly([(x+16,y+39),(x+61,y+14),(x+61,y+63),(x+16,y+88)],PAPER,TEAL,1.4)
 p.text(x+35,y-2,labelnum,17,TEAL,'600',anchor='middle')

def delivery():
 p=Plate('Private delivery: joined authorization section')
 p.text(28,29,'PRIVATE EPUB DELIVERY · JOINED AUTHORIZATION SECTION',20,INK,'600')
 # Four inspection ribs are joined conditions, not four network services.
 p.line(66,255,631,357,INK,1.9);p.line(145,212,710,314,INK,1.9)
 p.line(66,263,631,365,GREY,.6);p.line(145,220,710,322,GREY,.6)
 for x in [135,265,395,525]:
  yy=118+(x-135)*.18
  rib(p,x,yy,str(int((x-135)/130)+1))
 # Request axis: a single joined lookup passing through the four conditions.
 p.line(56,182,655,290,TEAL,1.3,dash='10 5',pencil=False)
 p.line(83,166,681,274,GREY,.6,dash='3 7',pencil=False)
 # Exit section, unexposed object store content.
 p.poly([(626,284),(704,241),(742,248),(664,291)],'#e8f0eb',INK,1.6)
 p.poly([(664,291),(742,248),(742,304),(664,347)],'url(#hatch)',INK,1.3)
 p.line(747,270,776,270,TEAL,2)
 p.line(747,278,776,278,GREY,.75);p.line(747,286,776,286,GREY,.75)
 p.lead([(167,130),(137,76),(28,76)])
 p.text(28,65,'1  Reader owns entitlement',18,INK,'600')
 p.lead([(298,154),(344,89),(382,89)])
 p.text(382,78,'2  Entitlement is active',18,INK,'600')
 p.lead([(439,254),(457,352),(260,352)])
 p.text(260,378,'3  Order is paid and live',18,INK,'600')
 p.lead([(570,214),(660,169),(716,169)])
 p.text(716,159,'4  Edition file is available',18,INK,'600')
 p.text(800,246,'R2 EPUB STREAM',19,TEAL,'600')
 p.multi(800,278,['Attachment response','private, no-store','nosniff'],18,27)
 p.text(28,408,'One joined database query rechecks all four conditions before retrieving the private object.',18,GREY)
 p.save('delivery-section')

def auth():
 p=Plate('Authenticated publishing workspaces')
 p.text(28,29,'AUTHENTICATED WORKSPACES · AUTHORIZATION SECTION',20,INK,'600')
 # Three separated strata: external identity, publisher session, scoped records.
 bottom=slab(p,(62,295),325,176,23,fill='#f3f4ee',rows=6,cols=4)
 middle=slab(p,(62,200),325,176,16,rows=3,cols=3)
 top=slab(p,(62,102),325,176,12,fill='#e8f0eb',rows=2,cols=3)
 for i in [0,1,2,3]:
  p.line(*bottom[i],*top[i],GREY,.6,dash='5 7',pencil=False)
 # A narrow sectioned wall isolates reader accounts from the publisher stack.
 wall=[(524,93),(549,79),(549,338),(524,352)]
 p.poly(wall,'url(#hatch)',INK,1.7)
 p.line(515,86,558,62,GREY,.65);p.line(515,368,558,343,GREY,.65)
 plane_label(p,144,92,'provider + subject')
 plane_label(p,143,183,'token_hash · expires_at')
 plane_label(p,135,276,'role · author_id scope')
 plane_label(p,231,323,'financial permission',17)
 p.text(580,353,'Reader identity remains separate.',18,TEAL,'600')
 call(p,'1',[(375,78),(575,78),(621,59)],648,62,'OAuth identity',['Provider and subject identify the account.','Invitation and account status are checked.'])
 call(p,'2',[(383,187),(576,187),(621,160)],648,163,'Publisher session',['The browser holds a random token.','The database stores its hash.'])
 call(p,'3',[(393,276),(578,276),(621,259)],648,262,'Role and author scope',['Role gates protect administrative actions.','Assigned author IDs constrain catalog queries.'])
 p.text(28,405,'Unassigned non-staff author scope becomes 1 = 0. Financial access has its own permission.',18,GREY)
 p.save('authenticated-workspaces')



def operating():
 p=Plate('Castlehale Press operating section',height=500)
 p.text(28,29,'CASTLEHALE PRESS · LOGICAL OPERATING SECTION',21,INK,'600')
 # A continuous cutaway floor with separate publicly readable and authenticated bays.
 # Section hatching denotes responsibility boundaries, not physical deployed hardware.
 p.line(35,100,1024,100,GREY,.55)
 p.poly([(35,113),(1024,113),(1041,97),(52,97)],'#f2f4ee',INK,1.5)
 for x in [35,350,684,1024]:
  p.poly([(x,113),(x+12,101),(x+12,324),(x,336)],'url(#hatch)',INK,1.6)
  p.line(x-5,91,x+17,91,GREY,.6)
 p.line(35,336,1024,336,INK,2)
 p.line(35,345,1024,345,GREY,.65)
 # Workspace names live in the architecture itself, with real responsibilities.
 p.text(55,79,'PUBLIC STOREFRONT',21,TEAL,'600')
 p.text(374,79,'PUBLISHER WORKSPACE',21,TEAL,'600')
 p.text(708,79,'READER ACCOUNT',21,TEAL,'600')
 p.multi(55,150,['Catalog, editions and rights','Public descriptions and covers'],18,29)
 p.multi(374,150,['OAuth and invited accounts','Role and author assignments'],18,29)
 p.multi(708,150,['Reader sign-in','Orders and download library'],18,29)
 # Drafted source specimens are integral to each bay, rather than captions outside boxes.
 for x,w in [(55,270),(374,280),(708,286)]:
  p.line(x,204,x+w,204,GREY,.7)
  p.line(x,291,x+w,291,GREY,.7)
 p.text(55,231,'title · author · edition · price',17,INK)
 p.text(55,260,'Selected published data',18,INK,'600')
 p.text(55,318,'Anonymous snapshot reads',18,TEAL,'600')
 p.text(374,231,'Catalog · files · channel jobs',18,INK)
 p.text(374,260,'Server-scoped management',18,INK,'600')
 p.text(374,318,'Authorized operational writes',18,TEAL,'600')
 p.text(708,231,'reader_id · order · entitlement',17,INK)
 p.text(708,260,'Paid access checked per file',18,INK,'600')
 p.text(708,318,'Authorized private downloads',18,TEAL,'600')
 # Public storage is isolated from the operating ledger.
 p.poly([(35,359),(332,359),(349,343),(52,343)],'#e6eeea',INK,1.5)
 p.rect(35,359,297,64,PAPER)
 p.text(51,384,'R2 public snapshot',19,TEAL,'600')
 p.text(51,411,'Committed fallback available',17,INK)
 # The shared operational record is separated into actual record families.
 p.poly([(365,359),(1024,359),(1041,343),(382,343)],'#f1f3ed',INK,1.5)
 p.rect(365,359,659,64,PAPER)
 p.text(381,384,'D1  ·  catalog, accounts, orders, entitlements',19,INK,'600')
 p.text(381,411,'R2  ·  publishing files and private EPUBs',18,INK)
 # The published projection is a controlled crossing, not a public live database query.
 p.line(381,441,181,441,TEAL,1.3)
 p.line(381,441,381,429,TEAL,1.3);p.line(181,441,181,429,TEAL,1.3)
 p.dot(381,441,2.6);p.dot(181,441,2.6)
 p.text(28,478,'Publication copies selected catalog fields outward; reader and publisher identities stay separate.',18,GREY)
 p.text(469,445,'The EPUB response streams from private R2 after verification.',17,GREY)
 p.save('operating-section')

if __name__=='__main__':
 publication();delivery();auth();operating()
