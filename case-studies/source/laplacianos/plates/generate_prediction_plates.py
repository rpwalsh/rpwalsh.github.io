#!/usr/bin/env python3
"""Rebuild the LaplacianOS prediction plates as SVG, vector PDF and inspection PNG.

All sequences and graphs are explicitly worked inputs, not measured performance.
The forecast specimen reproduces the documented integer arithmetic. Dependencies:
Inkscape and Poppler. Artwork is generated directly as vector SVG.
"""

from pathlib import Path
import html
import math
import shutil
import subprocess

HERE = Path(__file__).resolve().parent
W, H = 1064, 450
PAPER = "#fcfbf8"
INK = "#263944"
TEAL = "#426b71"
ROSE = "#b87585"
BRASS = "#a98c57"
RULE = "#d8dfdf"
SANS = "DejaVu Sans"
MONO = "DejaVu Sans Mono"
Q = 65536


class Plate:
    def __init__(self, title, desc):
        self.parts = [
            f'<svg xmlns="http://www.w3.org/2000/svg" width="{W}" height="{H}" viewBox="0 0 {W} {H}" role="img">',
            f'<title>{html.escape(title)}</title><desc>{html.escape(desc)}</desc>',
            f'<rect width="{W}" height="{H}" fill="{PAPER}"/>',
        ]

    def text(self, x, y, value, size=22, color=INK, weight=400, anchor="start", mono=False, opacity=1):
        assert size >= 20, (value, size)
        self.parts.append(
            f'<text x="{x}" y="{y}" font-family="{MONO if mono else SANS}" font-size="{size}" '
            f'font-weight="{weight}" text-anchor="{anchor}" fill="{color}" opacity="{opacity}">{html.escape(str(value))}</text>'
        )

    def line(self, x1, y1, x2, y2, color=RULE, width=1.4, dash=None):
        extra = f' stroke-dasharray="{dash}"' if dash else ""
        self.parts.append(f'<line x1="{x1}" y1="{y1}" x2="{x2}" y2="{y2}" stroke="{color}" stroke-width="{width}"{extra}/>')

    def rect(self, x, y, width, height, fill=RULE, opacity=1, radius=0):
        self.parts.append(f'<rect x="{x}" y="{y}" width="{width}" height="{height}" rx="{radius}" fill="{fill}" opacity="{opacity}"/>')

    def path(self, d, stroke=INK, width=1.7, fill="none", opacity=1, dash=None):
        extra = f' stroke-dasharray="{dash}"' if dash else ""
        self.parts.append(f'<path d="{d}" stroke="{stroke}" stroke-width="{width}" fill="{fill}" opacity="{opacity}"{extra}/>')

    def circle(self, x, y, radius=4, fill=INK, stroke="none", width=1):
        self.parts.append(f'<circle cx="{x}" cy="{y}" r="{radius}" fill="{fill}" stroke="{stroke}" stroke-width="{width}"/>')

    def polygon(self, points, fill, opacity=1, stroke="none"):
        point_text = " ".join(f"{x:.3f},{y:.3f}" for x, y in points)
        self.parts.append(f'<polygon points="{point_text}" fill="{fill}" opacity="{opacity}" stroke="{stroke}"/>')

    def matrix(self, x, y, rows, cw=67, ch=38, size=23, labels=None, highlight=None):
        highlight = highlight or set()
        if labels:
            for j, value in enumerate(labels):
                self.text(x+(j+.5)*cw, y-17, value, 21, TEAL, 600, "middle")
            for i, value in enumerate(labels):
                self.text(x-25, y+(i+.5)*ch+8, value, 21, TEAL, 600, "middle")
        for i, row in enumerate(rows):
            for j, value in enumerate(row):
                if (i, j) in highlight:
                    self.rect(x+j*cw+3, y+i*ch+3, cw-6, ch-6, TEAL, .14, 3)
                self.text(x+(j+.5)*cw, y+(i+.5)*ch+8, value, size, INK, 500 if str(value) != "0" else 400, "middle", True)
        left, right, bottom = x-8, x+len(rows[0])*cw+8, y+len(rows)*ch
        self.path(f'M{left+7},{y} H{left} V{bottom} H{left+7}')
        self.path(f'M{right-7},{y} H{right} V{bottom} H{right-7}')

    def save(self, stem):
        target = HERE / f"{stem}.svg"
        target.write_text("\n".join(self.parts+["</svg>\n"]), encoding="utf-8")
        return target


def typed_graph():
    p = Plate("Typed records and directed adjacency", "A 64-byte kernel node groups identity, classification, provenance and adjacency. A worked boot specimen retains Owns and Contains relations and a directed adjacency row from the kernel to three objects.")
    p.text(34, 38, "System relations fit a bounded record", 27, weight=600)
    p.text(34, 78, "KERNEL NODE · 64 BYTES", 20, TEAL, 600)
    x = 34
    for count, label, color in [(24,"ID + UUID · 24 B",TEAL),(8,"Type · 8 B",BRASS),(16,"Origin · 16 B",ROSE),(16,"Adjacency · 16 B",TEAL)]:
        width = 996*count/64
        p.rect(x, 95, width-2, 43, color, .15)
        p.text(x+width/2, 123, label, 20, INK, 500, "middle")
        x += width
    p.text(34, 182, "BOOT RELATION SPECIMEN", 20, TEAL, 600)
    for x, label in [(34,"FROM"),(160,"RELATION"),(340,"TO")]:
        p.text(x, 218, label, 20, weight=600)
    for i, (relation, target) in enumerate([("Owns","C · CPU core"),("Owns","D · Display"),("Contains","R · Reserved range")]):
        y = 257 + 43*i
        p.text(34, y, "K", 23, mono=True)
        p.text(160, y, relation, 22)
        p.text(340, y, target, 21)
        if i < 2:
            p.line(34, y+13, 560, y+13)
    p.line(595, 167, 595, 367)
    p.text(824, 182, "DIRECTED ADJACENCY", 20, TEAL, 600, "middle")
    p.matrix(694, 220, [[0,1,1,1],[0,0,0,0],[0,0,0,0],[0,0,0,0]], labels=["K","C","D","R"], highlight={(0,1),(0,2),(0,3)})
    p.line(34, 394, 1030, 394)
    p.text(34, 428, "Q16 one = 65,536", 21, mono=True)
    p.text(365, 428, "3 × 65,536 = 196,608", 21, TEAL, 500, mono=True)
    p.text(820, 428, "56 B edge record", 20)
    return p.save("prediction-typed-graph")


def annulus(p, cx, cy, outer, inner, start, end, color, opacity):
    def point(r, angle):
        a=math.radians(angle)
        return cx+r*math.cos(a), cy+r*math.sin(a)
    a,b,c,d = point(outer,start),point(outer,end),point(inner,end),point(inner,start)
    path=(f'M{a[0]:.3f},{a[1]:.3f} A{outer},{outer} 0 0 1 {b[0]:.3f},{b[1]:.3f} '
          f'L{c[0]:.3f},{c[1]:.3f} A{inner},{inner} 0 0 0 {d[0]:.3f},{d[1]:.3f} Z')
    p.path(path,"none",0,color,opacity)


def observation_ring():
    p = Plate("Observations with units and bounded history", "A ring of 128 observation slots retains the latest 32 for the regression window. A worked display write over one quarter of a 1920 by 1080 surface after 16 ticks yields exact Q16 cadence, bandwidth and coverage values.")
    p.text(34, 38, "Measure first; preserve the unit", 27, weight=600)
    p.line(34, 58, 1030, 58)
    p.text(34, 91, "BOUNDED HISTORY", 20, TEAL, 600)
    p.text(190, 119, "next write", 20, anchor="middle")
    p.polygon([(185,126),(195,126),(190,136)], INK)
    for i in range(16):
        annulus(p,190,254,117,87,-90+i*22.5+1.2,-90+(i+1)*22.5-1.2,TEAL if i>=12 else BRASS,1 if i>=12 else .22)
    p.text(190, 245, "128", 46, weight=500, anchor="middle")
    p.text(190, 277, "observations", 20, anchor="middle")
    p.text(190, 308, "32 for fit", 22, TEAL, 600, "middle")
    p.text(190, 397, "16 segments × 8 slots", 20, anchor="middle")
    p.line(370, 79, 370, 405)
    p.text(410, 91, "WORKED DISPLAY INPUT", 20, TEAL, 600)
    p.text(410, 128, "1,920 × 1,080 pixels", 23)
    p.text(410, 164, "518,400 written · 16 ticks elapsed", 21)
    for x,label in [(410,"MEASUREMENT"),(665,"VALUE"),(894,"STORED Q16")]:
        p.text(x, 205, label, 20, weight=600)
    rows=[("Write cadence","62.5 / s","4,096,000"),("Write bandwidth","123.5962 MiB/s","8,100,000"),("Coverage","0.25","16,384")]
    for i,(label,value,fixed) in enumerate(rows):
        y=249+i*48
        p.text(410,y,label,21)
        p.text(665,y,value,20)
        p.text(1018,y,fixed,20,TEAL,500,"end",True)
        p.line(410,y+14,1030,y+14)
    p.text(410,397,"try_lock: admit or count contention",20)
    p.line(34, 413, 1030, 413)
    p.text(34, 441, "History wraps at 128; histogram frequencies remain cumulative.", 21)
    return p.save("prediction-observation-ring")


def trunc_div(a,b):
    return abs(a)//abs(b)*(1 if (a>=0)==(b>=0) else -1)


def forecast_specimen():
    raw_percent=[10,12,11,15,18,17,22,24,23,28,31,30,35,38,37,40]
    ticks=[16*i for i in range(len(raw_percent))]
    ema=error=0
    pending=None
    history=[]
    smooth=[]
    for tick,percent in zip(ticks,raw_percent):
        value=percent*Q//100
        if pending is not None:
            error=(13107*abs(value-pending)+(Q-13107)*error)>>16
        ema=(6554*value+(Q-6554)*ema+(1<<15))>>16
        smooth.append(ema)
        history.append((tick,ema))
        if len(history)<8:
            continue
        selected=history[-32:]
        n=len(selected)
        first=selected[0][0]
        times=[t-first for t,y in selected]
        values=[y for t,y in selected]
        mean_t=trunc_div(sum(times),n)
        mean_y=trunc_div(sum(values),n)
        covariance=sum((t-mean_t)*(y-mean_y) for t,y in zip(times,values))
        variance=sum((t-mean_t)**2 for t in times)
        def predict(t):
            return mean_y+(trunc_div(covariance*(t-mean_t),variance) if variance else 0)
        sse=sum((y-predict(t))**2 for t,y in zip(times,values)) if n>2 and variance else 0
        residual=sse//(n-2) if n>2 else 0
        step=max(1,(selected[-1][0]-first)//(n-1))
        future=[times[-1]+step*(h+1) for h in range(8)]
        predictions=[max(0,min(2**32-1,predict(t))) for t in future]
        intervals=[math.isqrt((residual*(Q+Q//n+((t-mean_t)**2<<16)//variance))>>16)*49//25 if residual and variance else 0 for t in future]
        sample=n*Q//32
        relative_error=min(Q,error)
        support=sample*(Q-relative_error)>>16
        pending=predictions[0]
    assert predictions==[15808,16806,17804,18802,19800,20798,21796,22794]
    assert intervals==[987,1007,1029,1052,1078,1105,1132,1162]
    assert error==9284 and support==28126
    return ticks,raw_percent,smooth,future,predictions,intervals,error,support


def forecast():
    p = Plate("Timestamped forecast and explicit support", "An illustrative 16-observation utilization sequence is shown raw and EMA-smoothed. Eight integer-regression horizons have residual-scaled intervals. The computed validation-support score is 28126 divided by 65536.")
    p.text(34,38,"Forecast the smoothed signal",27,weight=600)
    p.text(34,74,"Worked utilization input · 16 observations · 8 horizons",21)
    for x,label,color,kind in [(34,"Raw",ROSE,"dot"),(173,"Smoothed",TEAL,"line"),(395,"Forecast",INK,"dash"),(588,"Interval",TEAL,"fill")]:
        if kind=="dot":p.circle(x+10,105,4,color)
        elif kind=="fill":p.rect(x,96,24,16,color,.18)
        else:p.line(x,105,x+24,105,color,3,"6 4" if kind=="dash" else None)
        p.text(x+34,112,label,20)
    ticks,raw,smooth,future,predictions,intervals,error,support=forecast_specimen()
    x0,x1,y0,y1=70,750,337,142
    xp=lambda t:x0+(x1-x0)*t/368
    yp=lambda percent:y0-(y0-y1)*percent/45
    for value in [0,20,40]:
        y=yp(value)
        p.line(x0,y,x1,y)
        p.text(x0-11,y+7,f"{value}%",20,anchor="end")
    for tick in [0,120,240,368]:
        x=xp(tick)
        p.line(x,y0,x,y0+5,INK,1.2)
        p.text(x,364,str(tick),20,anchor="middle",mono=True)
    boundary=xp(240)
    p.line(boundary,137,boundary,337,BRASS,1.5,"4 5")
    p.text(boundary+12,139,"forecast",20,BRASS)
    band=[(xp(t),yp((value+half)*100/Q)) for t,value,half in zip(future,predictions,intervals)]
    band +=[(xp(t),yp((value-half)*100/Q)) for t,value,half in reversed(list(zip(future,predictions,intervals)))]
    p.polygon(band,TEAL,.17)
    def polyline(points,color,width=2.3,dash=None):
        d=" ".join(("M" if i==0 else "L")+f"{x:.3f},{y:.3f}" for i,(x,y) in enumerate(points))
        p.path(d,color,width,dash=dash)
    raw_points=[(xp(t),yp(value)) for t,value in zip(ticks,raw)]
    smooth_points=[(xp(t),yp(value*100/Q)) for t,value in zip(ticks,smooth)]
    forecast_points=[(xp(t),yp(value*100/Q)) for t,value in zip(future,predictions)]
    polyline(raw_points,ROSE,2)
    polyline(smooth_points,TEAL,3)
    polyline([smooth_points[-1]]+forecast_points,INK,2.5,"6 4")
    for x,y in raw_points:p.circle(x,y,3.4,ROSE)
    for x,y in smooth_points:p.circle(x,y,3.2,TEAL)
    for x,y in forecast_points:p.circle(x,y,3.5,INK)
    p.text(70,393,"Elapsed ticks",20)
    p.line(787,94,787,379)
    p.text(816,115,"SUPPORT",20,TEAL,600)
    for y,label,value,size in [(155,"Samples / 32","0.5000",28),(231,"Error / domain","0.1417",28),(307,"Support","0.4292",35)]:
        p.text(816,y,label,20)
        p.text(816,y+34,value,size,TEAL,500,mono=True)
    p.line(34,410,1030,410)
    p.text(34,440,"(16 / 32) × (1 − 9,284 / 65,536) = 28,126 / 65,536",21,mono=True)
    return p.save("prediction-forecast")


def laplacian():
    p=Plate("A bounded dominant-mode calculation", "The worked path A to B to C is interpreted symmetrically for the unweighted combinatorial Laplacian. Its normalized vector [one half, minus one, one half] is an exact dominant eigenvector with eigenvalue three, stored as 196608 in Q16.")
    p.text(34,38,"A bounded dominant-mode calculation",27,weight=600)
    p.text(34,77,"Stored: A→B→C · Operator: unweighted symmetric L = D − A",21)
    p.line(34,96,1030,96)
    p.text(34,132,"LAPLACIAN",20,TEAL,600)
    p.text(555,132,"FIXED-POINT ITERATION",20,TEAL,600)
    p.line(515,113,515,375)
    p.matrix(114,175,[["1","−1","0"],["−1","2","−1"],["0","−1","1"]],84,48,27,labels=["A","B","C"],highlight={(0,0),(1,1),(2,2)})
    p.text(34,354,"Trace 4 · maximum degree 2",22)
    p.text(34,383,"Q16 one = 65,536",20,mono=True)
    for y,label,values in [(183,"v0",["1","−1","1"]),(231,"Lv0",["2","−4","2"]),(279,"v",["0.5","−1","0.5"]),(327,"Lv",["1.5","−3","1.5"])]:
        p.text(555,y,label,22,TEAL,600,mono=True)
        for x,value in zip([665,790,915],values):
            p.text(x,y,value,25,INK,500,"middle",True)
        if y==231:p.line(555,246,1010,246)
    p.text(555,369,"Lv = 3v",24,TEAL,500,mono=True)
    p.line(34,400,1030,400)
    p.text(34,433,"12 iterations",23,weight=500)
    p.text(351,433,"Dominant λ = 3.0",23,TEAL,600)
    p.text(751,433,"Q16 = 196,608",22,mono=True)
    return p.save("prediction-laplacian")


def export(svg):
    pdf=svg.with_suffix(".pdf")
    subprocess.run(["inkscape",str(svg),"--export-type=pdf",f"--export-filename={pdf}"],check=True,capture_output=True)
    subprocess.run(["pdftoppm","-singlefile","-r","96","-png",str(pdf),str(svg.with_suffix(""))],check=True,capture_output=True)


def main():
    for command in ["inkscape","pdftoppm"]:
        if not shutil.which(command):raise SystemExit(f"Missing executable: {command}")
    for build in [typed_graph,observation_ring,forecast,laplacian]:
        svg=build()
        export(svg)
        print(svg.stem)


if __name__=="__main__":
    main()
