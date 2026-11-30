"""LaplacianOS graphics plates: SVG, vector PDF and inspection PNGs.

1064 x 460 source units, placed at 528 pt wide. Labels are at least 20 units.
Triangle and point sample masks were reproduced by the real GL SDK through
laplacianos-sdk-capture/examples/shader_fixture.rs, using existing test inputs.
Palette fill marks sample coverage; it is not a screenshot of shader color.
"""

from __future__ import annotations

from dataclasses import dataclass
from html import escape
from pathlib import Path
import math

import fitz
from reportlab.lib.colors import HexColor
from reportlab.pdfbase import pdfmetrics
from reportlab.pdfbase.ttfonts import TTFont
from reportlab.pdfgen import canvas

ROOT = Path(__file__).resolve().parent
W, H = 1064, 460
PRINT_W = 528
SCALE = PRINT_W / W
PAPER = "#fcfbf8"
INK = "#263944"
TEAL = "#426b71"
ROSE = "#b87585"
BRASS = "#a98c57"
RULE = "#d9dce0"
PALE_TEAL = "#e8efed"
PALE_ROSE = "#f2e8e8"
PALE_BRASS = "#f1ecdf"
MUTED = "#66777c"

FONT_DIR = Path("/usr/share/fonts/truetype/dejavu")
for name, filename in (
    ("Graphics-Sans", "DejaVuSans.ttf"),
    ("Graphics-Bold", "DejaVuSans-Bold.ttf"),
    ("Graphics-Mono", "DejaVuSansMono.ttf"),
):
    if name not in pdfmetrics.getRegisteredFontNames():
        pdfmetrics.registerFont(TTFont(name, str(FONT_DIR / filename)))


@dataclass
class Element:
    kind: str
    args: dict


class Plate:
    def __init__(self, title: str, description: str):
        self.title = title
        self.description = description
        self.elements: list[Element] = []
        self.rect(0, 0, W, H, PAPER)

    def rect(self, x, y, w, h, fill=PAPER, stroke=None, sw=1):
        self.elements.append(Element("rect", dict(x=x, y=y, w=w, h=h,
            fill=fill, stroke=stroke, sw=sw)))

    def line(self, x1, y1, x2, y2, color=RULE, sw=1.5):
        self.elements.append(Element("line", dict(x1=x1, y1=y1, x2=x2,
            y2=y2, color=color, sw=sw)))

    def poly(self, points, fill=None, stroke=None, sw=1.5):
        self.elements.append(Element("poly", dict(points=points, fill=fill,
            stroke=stroke, sw=sw)))

    def circle(self, x, y, r, fill, stroke=None, sw=1):
        self.elements.append(Element("circle", dict(x=x, y=y, r=r,
            fill=fill, stroke=stroke, sw=sw)))

    def arrow(self, x1, y1, x2, y2, color=INK, sw=1.8, head=7):
        self.line(x1, y1, x2, y2, color, sw)
        angle = math.atan2(y2-y1, x2-x1)
        points = [(x2,y2),
            (x2-head*math.cos(angle)+head*.55*math.sin(angle), y2-head*math.sin(angle)-head*.55*math.cos(angle)),
            (x2-head*math.cos(angle)-head*.55*math.sin(angle), y2-head*math.sin(angle)+head*.55*math.cos(angle))]
        self.poly(points, fill=color)

    def text(self, x, y, value, size=20, color=INK, bold=False,
             mono=False, anchor="start", max_width=None):
        assert size >= 20, (self.title, "label too small", value)
        font = "Graphics-Mono" if mono else "Graphics-Bold" if bold else "Graphics-Sans"
        width = pdfmetrics.stringWidth(value, font, size)
        left = x - width/2 if anchor == "middle" else x-width if anchor == "end" else x
        assert left >= 0 and left+width <= W, (self.title, value, left, width)
        assert size <= y <= H-6, (self.title, value, y)
        if max_width is not None:
            assert width <= max_width, (self.title, value, width, max_width)
        self.elements.append(Element("text", dict(x=x,y=y,text=value,size=size,
            color=color,bold=bold,mono=mono,anchor=anchor,font=font)))
        return width

    def header(self, value):
        self.text(26,35,value,22,bold=True,max_width=1012)
        self.line(26,54,1038,54)

    def save(self, slug):
        svg = [f'<svg xmlns="http://www.w3.org/2000/svg" width="{W}" height="{H}" viewBox="0 0 {W} {H}" role="img" aria-labelledby="title desc">',
            f'<title id="title">{escape(self.title)}</title>',
            f'<desc id="desc">{escape(self.description)}</desc>']
        path = ROOT / f"{slug}.pdf"
        pdf = canvas.Canvas(str(path),pagesize=(PRINT_W,H*SCALE),pageCompression=1)
        pdf.setTitle(self.title)
        pdf.setAuthor("Sarah Mackenzie Walsh")
        pdf.scale(SCALE,SCALE)
        for e in self.elements:
            a=e.args
            if e.kind in ("rect","poly","circle"):
                pdf.setFillColor(HexColor(a.get("fill") or PAPER))
                if a.get("stroke"):
                    pdf.setStrokeColor(HexColor(a["stroke"]))
                    pdf.setLineWidth(a["sw"])
                stroke = int(a.get("stroke") is not None)
                fill = int(a.get("fill") is not None)
            if e.kind == "rect":
                svg.append(f'<rect x="{a["x"]}" y="{a["y"]}" width="{a["w"]}" height="{a["h"]}" fill="{a["fill"] or "none"}" stroke="{a["stroke"] or "none"}" stroke-width="{a["sw"]}"/>')
                pdf.rect(a["x"],H-a["y"]-a["h"],a["w"],a["h"],stroke=stroke,fill=fill)
            elif e.kind == "line":
                svg.append(f'<line x1="{a["x1"]}" y1="{a["y1"]}" x2="{a["x2"]}" y2="{a["y2"]}" stroke="{a["color"]}" stroke-width="{a["sw"]}"/>')
                pdf.setStrokeColor(HexColor(a["color"]))
                pdf.setLineWidth(a["sw"])
                pdf.line(a["x1"],H-a["y1"],a["x2"],H-a["y2"])
            elif e.kind == "poly":
                pts=" ".join(f"{x},{y}" for x,y in a["points"])
                svg.append(f'<polygon points="{pts}" fill="{a["fill"] or "none"}" stroke="{a["stroke"] or "none"}" stroke-width="{a["sw"]}" stroke-linejoin="round"/>')
                p=pdf.beginPath()
                x,y=a["points"][0]
                p.moveTo(x,H-y)
                for x,y in a["points"][1:]:
                    p.lineTo(x,H-y)
                p.close()
                pdf.drawPath(p,stroke=stroke,fill=fill)
            elif e.kind == "circle":
                svg.append(f'<circle cx="{a["x"]}" cy="{a["y"]}" r="{a["r"]}" fill="{a["fill"] or "none"}" stroke="{a["stroke"] or "none"}" stroke-width="{a["sw"]}"/>')
                pdf.circle(a["x"],H-a["y"],a["r"],stroke=stroke,fill=fill)
            elif e.kind == "text":
                family="DejaVu Sans Mono" if a["mono"] else "DejaVu Sans"
                weight=700 if a["bold"] else 400
                svg.append(f'<text x="{a["x"]}" y="{a["y"]}" fill="{a["color"]}" font-family="{family}" font-size="{a["size"]}" font-weight="{weight}" text-anchor="{a["anchor"]}" xml:space="preserve">{escape(a["text"])}</text>')
                pdf.setFillColor(HexColor(a["color"]))
                pdf.setFont(a["font"],a["size"])
                draw=pdf.drawCentredString if a["anchor"]=="middle" else pdf.drawRightString if a["anchor"]=="end" else pdf.drawString
                draw(a["x"],H-a["y"],a["text"])
        svg.append("</svg>")
        (ROOT/f"{slug}.svg").write_text("\n".join(svg),encoding="utf-8")
        pdf.showPage()
        pdf.save()
        with fitz.open(path) as doc:
            page=doc[0]
            assert not page.get_images(), "The publication figure must remain vector."
            assert len(page.get_text().strip())>150
            page.get_pixmap(matrix=fitz.Matrix(2,2),alpha=False).save(ROOT/f"{slug}.png")
            page.get_pixmap(matrix=fitz.Matrix(1,1),alpha=False).save(ROOT/f"{slug}-final-scale.png")
        print(f"Created {slug}: SVG, vector PDF, review PNG, final-scale PNG")


def surface_ownership():
    d=Plate("LaplacianOS surface ownership and shared pixel storage",
        "The owner writes an address-space mapping of shared physical pixel pages. The kernel retains the owner and frame list, checks commits, coalesces pending surface identifiers, and composites pixels to virtio scanout. Display claim requires the registered compositor and its own surface.")
    d.header("ONE SURFACE, TWO ADDRESS-SPACE VIEWS")
    d.text(26,84,"OWNER TASK",20,TEAL,bold=True)
    d.text(370,84,"SHARED PHYSICAL PAGES",20,bold=True)
    d.text(716,84,"KERNEL PRESENTER",20,BRASS,bold=True)

    d.rect(26,105,294,155,PALE_TEAL)
    d.rect(26,105,5,155,TEAL)
    d.text(44,135,"Canvas or desktop painter",20,max_width=265)
    d.text(44,173,"mapped pixel address",20)
    d.text(44,209,"surface_id + dimensions",20)
    d.text(44,243,"writes pixels",20,TEAL,bold=True)

    for i in range(3):
        x=370+i*97
        d.rect(x,112,86,126,PAPER,TEAL,1.5)
        d.rect(x,112,86,29,PALE_TEAL)
        for j in range(4):
            d.line(x+12,153+j*16,x+74,153+j*16,RULE,3)
        d.text(x+43,135,"4 KiB",20,TEAL,anchor="middle")
    d.text(370,264,"BGRA32 pixel storage",20)
    d.arrow(323,181,365,181,TEAL)
    d.arrow(654,181,704,181,BRASS)

    d.text(716,131,"SurfaceRecord",22,mono=True)
    d.text(716,171,"owner_task · surface_id",20)
    d.text(716,207,"width · height · stride",20)
    d.text(716,243,"physical frame list",20,BRASS,bold=True)

    d.line(26,286,1038,286)
    d.text(26,317,"surface_commit(id)",20,TEAL,mono=True)
    d.text(373,317,"caller = owner",20,mono=True)
    d.text(716,317,"128-slot pending queue",20,BRASS)
    d.arrow(26,341,1038,341,INK,1.8)
    for x in (26,373,716):
        d.circle(x,341,4,INK)
    d.text(716,368,"Repeated IDs coalesce",20)

    d.text(26,397,"DISPLAY CLAIM",20,ROSE,bold=True)
    d.text(242,397,"registered compositor + its owned surface",20,max_width=796)
    d.line(26,413,1038,413)
    d.text(26,444,"Frame tick: drain commits → layered CPU blits → virtio transfer and flush",20,max_width=1012)
    d.save("graphics-surface-ownership")


def raster_coverage():
    d=Plate("LaplacianOS software rasterization of an indexed triangle",
        "Exact 4 by 4 coverage of the existing indexed-triangle input: eight sample centers are written. Vertex positions are (-0.9,-0.9), (0.9,-0.9), (0,0.9), all z=0 and w=1. The palette marks coverage; the actual shader outputs blue. Six-plane clipping, perspective divide, coverage, varying interpolation and fragment operations are implemented in the GL SDK.")
    d.header("AN INDEXED TRIANGLE BECOMES COVERED SAMPLES")
    d.text(26,84,"4 × 4 target",22,bold=True)
    d.line(368,73,368,444)
    gx,gy,cell=70,117,56
    covered={(1,1),(2,1),(1,2),(2,2),(0,3),(1,3),(2,3),(3,3)}
    for y in range(4):
        for x in range(4):
            d.rect(gx+x*cell,gy+y*cell,cell,cell,PALE_TEAL if (x,y) in covered else PAPER)
    for i in range(5):
        d.line(gx+i*cell,gy,gx+i*cell,gy+4*cell,RULE)
        d.line(gx,gy+i*cell,gx+4*cell,gy+i*cell,RULE)
    for x in range(4):
        d.text(gx+(x+.5)*cell,108,str(x),20,MUTED,anchor="middle")
    for y in range(4):
        d.text(52,gy+(y+.5)*cell+7,str(y),20,MUTED,anchor="end")
    triangle=[(gx+.2*cell,gy+3.8*cell),(gx+3.8*cell,gy+3.8*cell),(gx+2*cell,gy+.2*cell)]
    d.poly(triangle,stroke=ROSE,sw=2.5)
    for x,y in triangle:
        d.circle(x,y,4,ROSE)
    for y in range(4):
        for x in range(4):
            d.circle(gx+(x+.5)*cell,gy+(y+.5)*cell,5 if (x,y) in covered else 3,TEAL if (x,y) in covered else RULE)
    d.rect(26,372,16,16,PALE_TEAL,TEAL)
    d.text(54,388,"Eight covered centers",20,TEAL)
    d.text(26,421,"Shader output: blue, alpha 1",20,max_width=326)

    d.text(403,84,"THE SOFTWARE RASTERIZER",20,bold=True)
    rows=[
        (126,"01","Clip against six homogeneous planes"),
        (177,"02","Divide by w; map into the viewport"),
        (228,"03","Test centers; resolve shared edges"),
        (279,"04","Interpolate varyings with reciprocal w"),
        (330,"05","Scissor · stencil · depth → fragment"),
        (381,"06","Depth write · blend · channel mask"),
    ]
    for y,n,label in rows:
        d.text(403,y,n,20,BRASS,bold=True)
        d.text(445,y,label,20,max_width=593)
    d.line(403,402,1038,402)
    d.text(403,427,"Input xy: (-0.9,-0.9), (0.9,-0.9), (0,0.9)",20,mono=True,max_width=635)
    d.text(403,451,"All three vertices: z = 0, w = 1",20,max_width=635)
    d.save("graphics-raster-coverage")


def shader_execution():
    d=Plate("LaplacianOS GLSL assignment and uniform value execution",
        "Literal fragment source from the existing green uniform test, its assignment syntax tree, and the Context uniform value supplied to the interpreter. A center point writes exactly coordinate (2,2) in the 4 by 4 target. The diagram shows the actual variable read and target binding, not compilation to device instructions.")
    d.header("A UNIFORM READ BECOMES A FRAGMENT OUTPUT")
    d.text(26,84,"FRAGMENT SOURCE",20,TEAL,bold=True)
    d.text(502,84,"ASSIGNMENT SYNTAX",20,BRASS,bold=True)
    d.rect(26,105,418,153,PALE_TEAL)
    source=["uniform vec4 u_color;","void main() {","  gl_FragColor = u_color;","}"]
    for i,line in enumerate(source):
        d.text(43,135+i*32,line,20,mono=True,max_width=384)
    d.text(26,286,"Vertex: gl_Position = a_pos",20,mono=True,max_width=418)

    d.text(767,127,"Expr::Assign",22,mono=True,anchor="middle")
    d.line(727,140,607,178,BRASS,1.7)
    d.line(807,140,923,178,BRASS,1.7)
    d.text(607,198,"target",20,MUTED,anchor="middle")
    d.text(923,198,"value",20,MUTED,anchor="middle")
    d.text(607,233,'Var("gl_FragColor")',20,mono=True,anchor="middle")
    d.text(923,233,'Var("u_color")',20,mono=True,anchor="middle")
    d.text(766,278,"Read uniform; assign output",20,anchor="middle")

    d.line(26,307,1038,307)
    d.text(26,340,"INVOCATION VALUE",20,TEAL,bold=True)
    d.text(26,378,"u_color = Vec4([0,1,0,1])",22,mono=True,max_width=725)
    d.text(26,416,"gl_FragColor receives the same value",20,max_width=725)
    d.text(26,445,"RGBA green → BGRA32 0xff00ff00",20,mono=True,max_width=725)

    d.text(894,340,"4 × 4 target",20,anchor="middle")
    gx,gy,cell=850,353,20
    for y in range(4):
        for x in range(4):
            d.rect(gx+x*cell,gy+y*cell,cell,cell,TEAL if (x,y)==(2,2) else PAPER,RULE,1)
    d.text(894,451,"pixel (2, 2)",20,anchor="middle")
    d.save("graphics-shader-execution")


if __name__ == "__main__":
    surface_ownership()
    raster_coverage()
    shader_execution()
