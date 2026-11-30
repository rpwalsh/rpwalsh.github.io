"""Exact LaplacianOS kernel specimens, exported as SVG and vector PDF.

Canvas units are 1064 wide. PDFs use the publication's 528 pt figure width.
All visible labels are at least 20 canvas units (9.92 pt in the final PDF).
The same primitives generate both formats; PNGs are inspection artifacts.
"""

from __future__ import annotations

from dataclasses import dataclass
from html import escape
from pathlib import Path

import fitz
from reportlab.lib.colors import HexColor
from reportlab.pdfbase import pdfmetrics
from reportlab.pdfbase.ttfonts import TTFont
from reportlab.pdfgen import canvas


ROOT = Path(__file__).resolve().parent
W = 1064
PRINT_W = 528
SCALE = PRINT_W / W
PAPER = "#FCFBF8"
INK = "#263944"
TEAL = "#426B71"
ROSE = "#B87585"
BRASS = "#A98C57"
RULE = "#D9DCE3"
PALE_TEAL = "#E7EEEC"
PALE_ROSE = "#F2E7E9"
PALE_BRASS = "#F1EBDD"

FONT_DIR = Path("/usr/share/fonts/truetype/dejavu")
for name, filename in (
    ("Kernel-Sans", "DejaVuSans.ttf"),
    ("Kernel-Bold", "DejaVuSans-Bold.ttf"),
    ("Kernel-Mono", "DejaVuSansMono.ttf"),
):
    if name not in pdfmetrics.getRegisteredFontNames():
        pdfmetrics.registerFont(TTFont(name, str(FONT_DIR / filename)))


@dataclass
class Element:
    kind: str
    args: dict


class Plate:
    def __init__(self, title, height=450):
        self.title = title
        self.height = height
        self.elements = []
        self.rect(0, 0, W, height, PAPER)

    def rect(self, x, y, width, height, fill, stroke=None, sw=1):
        self.elements.append(Element("rect", dict(x=x, y=y, width=width, height=height,
                                                  fill=fill, stroke=stroke, sw=sw)))

    def line(self, x1, y1, x2, y2, color=RULE, width=1.4, dash=None):
        self.elements.append(Element("line", dict(x1=x1, y1=y1, x2=x2, y2=y2,
                                                  color=color, width=width, dash=dash)))

    def text(self, x, y, value, size=20, color=INK, bold=False, mono=False, anchor="start"):
        assert size >= 20, value
        font = "Kernel-Mono" if mono else "Kernel-Bold" if bold else "Kernel-Sans"
        width = pdfmetrics.stringWidth(value, font, size)
        left = x - width / 2 if anchor == "middle" else x - width if anchor == "end" else x
        assert left >= 0 and left + width <= W, (self.title, value, left, width)
        assert size <= y <= self.height - 6, (self.title, value, y)
        self.elements.append(Element("text", dict(x=x, y=y, value=value, size=size,
                                                  color=color, bold=bold, mono=mono,
                                                  anchor=anchor, font=font)))
        return width

    def header(self, value):
        self.text(26, 35, value, 22, bold=True)
        self.line(26, 54, 1038, 54)

    def save(self, slug):
        svg = [f'<svg xmlns="http://www.w3.org/2000/svg" width="{W}" height="{self.height}" viewBox="0 0 {W} {self.height}" role="img" aria-labelledby="title">',
               f'<title id="title">{escape(self.title)}</title>']
        pdf_path = ROOT / f"{slug}.pdf"
        pdf = canvas.Canvas(str(pdf_path), pagesize=(PRINT_W, self.height * SCALE), pageCompression=1)
        pdf.setTitle(self.title)
        pdf.setAuthor("Sarah Mackenzie Walsh")
        pdf.scale(SCALE, SCALE)
        for element in self.elements:
            a = element.args
            if element.kind == "rect":
                svg.append(f'<rect x="{a["x"]}" y="{a["y"]}" width="{a["width"]}" height="{a["height"]}" fill="{a["fill"]}" stroke="{a["stroke"] or "none"}" stroke-width="{a["sw"]}"/>')
                pdf.setFillColor(HexColor(a["fill"]))
                if a["stroke"]:
                    pdf.setStrokeColor(HexColor(a["stroke"]))
                    pdf.setLineWidth(a["sw"])
                pdf.rect(a["x"], self.height - a["y"] - a["height"], a["width"], a["height"],
                         stroke=int(a["stroke"] is not None), fill=1)
            elif element.kind == "line":
                dash = f' stroke-dasharray="{a["dash"]}"' if a["dash"] else ""
                svg.append(f'<line x1="{a["x1"]}" y1="{a["y1"]}" x2="{a["x2"]}" y2="{a["y2"]}" stroke="{a["color"]}" stroke-width="{a["width"]}"{dash}/>')
                pdf.setStrokeColor(HexColor(a["color"]))
                pdf.setLineWidth(a["width"])
                pdf.setDash([float(v) for v in a["dash"].split()] if a["dash"] else [])
                pdf.line(a["x1"], self.height - a["y1"], a["x2"], self.height - a["y2"])
            elif element.kind == "text":
                family = "DejaVu Sans Mono" if a["mono"] else "DejaVu Sans"
                weight = 700 if a["bold"] else 400
                svg.append(f'<text x="{a["x"]}" y="{a["y"]}" fill="{a["color"]}" font-family="{family}" font-size="{a["size"]}" font-weight="{weight}" text-anchor="{a["anchor"]}">{escape(a["value"])}</text>')
                pdf.setFillColor(HexColor(a["color"]))
                pdf.setFont(a["font"], a["size"])
                draw = pdf.drawCentredString if a["anchor"] == "middle" else pdf.drawRightString if a["anchor"] == "end" else pdf.drawString
                draw(a["x"], self.height - a["y"], a["value"])
        svg.append("</svg>")
        (ROOT / f"{slug}.svg").write_text("\n".join(svg), encoding="utf-8")
        pdf.showPage()
        pdf.save()
        doc = fitz.open(pdf_path)
        page = doc[0]
        assert len(page.get_images()) == 0, "Plate must remain a vector PDF"
        assert len(page.get_text().strip()) > 100
        page.get_pixmap(matrix=fitz.Matrix(2, 2), alpha=False).save(ROOT / f"{slug}.png")
        page.get_pixmap(matrix=fitz.Matrix(1, 1), alpha=False).save(ROOT / f"{slug}-final-scale.png")
        doc.close()


def boot_contract():
    d = Plate("LaplacianOS: two entry paths and the 104-byte BootInfo v5 contract")
    d.header("TWO ENTRY PATHS SHARE ONE FIXED HANDOFF LAYOUT")
    d.text(26, 88, "x86-64: UEFI", 25, TEAL, bold=True)
    d.text(26, 122, "Load kernel ELF + package image", 21)
    d.text(26, 157, "ExitBootServices; BootInfo* in RDI", 20, mono=True)
    d.line(532, 77, 532, 169)
    d.text(562, 88, "AArch64: raw Image", 25, BRASS, bold=True)
    d.text(562, 122, "Preserve x0 = DTB before clearing BSS", 21)
    d.text(562, 157, "EL2 to EL1; RAM from the device tree", 20)
    d.line(26, 185, 1038, 185)
    d.text(26, 220, "BootInfo v5", 24, bold=True)
    d.text(1038, 220, "104 bytes in C layout", 21, anchor="end")

    fields = [("ABI", 8, PALE_TEAL), ("Display", 24, PALE_TEAL),
              ("RAM", 16, PALE_BRASS), ("ACPI", 8, PALE_BRASS),
              ("Image", 16, PALE_TEAL), ("Modules", 16, PALE_BRASS),
              ("Package", 16, PALE_TEAL)]
    left, width, offset = 26, 1012, 0
    for name, length, fill in fields:
        x = left + offset / 104 * width
        cell_width = length / 104 * width
        d.text(x, 253, str(offset), 20, color=TEAL, mono=True)
        d.rect(x, 268, cell_width, 48, fill)
        d.line(x, 268, x, 316, color=PAPER, width=2)
        d.text(x + cell_width / 2, 299, name, 20, anchor="middle")
        offset += length
    d.text(1038, 253, "104", 20, color=TEAL, mono=True, anchor="end")
    d.text(26, 352, "Display: firmware GOP on x86; attached through VirtIO at runtime on ARM.", 20)
    d.text(26, 386, "Kernel and package extents become reserved physical memory.", 20)
    d.line(26, 405, 1038, 405)
    d.text(26, 436, "Entry requires version 5, 104 bytes and a memory map.", 22, TEAL, bold=True)
    d.save("kernel-boot-contract")


def address_space():
    d = Plate("LaplacianOS: private user mappings, ELF segment permissions and lazy allocation", 460)
    d.header("PRIVATE VIRTUAL MEMORY WITH PHYSICAL PAGES ON DEMAND")
    d.text(26, 85, "USER SLOT: 512 GiB", 23, TEAL, bold=True)
    d.text(66, 118, "Stack top: 0x807fffe000", 20, mono=True)
    d.rect(66, 131, 418, 43, PALE_TEAL)
    d.text(84, 159, "8 KiB initially committed", 21, TEAL, bold=True)
    d.rect(66, 177, 418, 63, PALE_BRASS)
    d.text(84, 204, "2,040 KiB demand-zero", 21, bold=True)
    d.text(84, 230, "512 pages reserved in total", 20)
    d.rect(66, 243, 418, 31, PALE_ROSE)
    d.text(84, 266, "4 KiB unmapped guard", 20)
    d.line(46, 131, 46, 240, color=TEAL, width=2)
    d.line(39, 131, 53, 131, color=TEAL, width=2)
    d.line(39, 240, 53, 240, color=TEAL, width=2)
    d.line(66, 285, 484, 285, dash="5 5")
    d.rect(66, 297, 418, 35, PALE_BRASS)
    d.text(84, 321, "File and anonymous mmap regions", 20)
    d.rect(66, 346, 418, 39, PALE_TEAL)
    d.text(84, 373, "ELF at 0x8000400000", 22, mono=True)
    d.text(66, 410, "Kernel mappings: supervisor-only", 20)

    d.line(520, 76, 520, 410)
    d.text(552, 85, "PACKAGED ELF PERMISSIONS", 22, BRASS, bold=True)
    d.text(552, 123, "PT_LOAD", 20, bold=True)
    d.text(800, 123, "Flags", 20, bold=True)
    d.text(925, 123, "Pages", 20, bold=True)
    d.line(552, 136, 1038, 136)
    d.text(552, 169, "TEXT + RODATA", 21)
    d.text(822, 169, "5", 21, mono=True)
    d.text(925, 169, "RX", 21, TEAL, bold=True)
    d.line(552, 184, 1038, 184)
    d.text(552, 217, "DATA + BSS", 21)
    d.text(822, 217, "6", 21, mono=True)
    d.text(925, 217, "RW, NX", 21, TEAL, bold=True)
    d.line(552, 232, 1038, 232)
    d.text(552, 274, "File-backed pages are copied.", 21)
    d.text(552, 309, "Pure BSS tail is demand-zero.", 21)
    d.text(552, 362, "96 MiB compositor heap", 23, BRASS, bold=True)
    d.text(552, 394, "reserves virtual memory in BSS.", 20)
    d.line(26, 427, 1038, 427)
    d.text(26, 451, "Per task: 256 VM areas; 32,768 owned 4 KiB frames, including page tables.", 20)
    d.save("kernel-address-space")


def ipc_authority():
    d = Plate("LaplacianOS: capability attenuation and bounded IPC storage")
    d.header("DELEGATE A SUBSET OF THE CHANNEL RIGHTS ALREADY HELD")
    d.text(26, 86, "Non-kernel caller; live target and channel", 20)
    columns = [(26, "Held"), (239, "Requested"), (452, "Decision")]
    for x, name in columns:
        d.text(x, 122, name, 21, bold=True)
    d.line(26, 136, 670, 136)
    for y, held, requested, decision, color in [
        (170, "S + R + M", "S", "grant", TEAL),
        (219, "S", "S", "deny: no M", ROSE),
        (268, "S + M", "R", "deny: no R", ROSE),
    ]:
        d.text(26, y, held, 23, mono=True)
        d.text(239, y, requested, 23, mono=True)
        d.text(452, y, decision, 23, color, bold=True)
        d.line(26, y + 15, 670, y + 15)
    d.line(701, 78, 701, 284)
    d.text(732, 121, "S = SEND", 23, TEAL, bold=True)
    d.text(732, 163, "R = RECV", 23, TEAL, bold=True)
    d.text(732, 205, "M = MANAGE", 23, TEAL, bold=True)
    d.text(732, 262, "Granted rights ⊆ held rights", 20)

    d.text(26, 322, "ONE CHANNEL HOLDS 16 MESSAGE SLOTS", 22, bold=True)
    for i in range(16):
        x = 26 + i * 40
        d.rect(x, 340, 38, 42, PALE_TEAL)
        d.text(x + 19, 368, str(i), 20, mono=True, anchor="middle")
    d.text(732, 317, "64 channels", 20)
    d.text(732, 349, "64 rights entries per task", 20)
    d.text(732, 381, "32 creations per user task", 20)
    d.line(26, 403, 1038, 403)
    d.text(26, 434, "Each slot: 24-byte header + up to 256 payload bytes. A full queue rejects sends.", 20)
    d.save("kernel-ipc-authority")


def task_lifetime():
    d = Plate("LaplacianOS: task state, active context and deferred memory reclamation")
    d.header("A DEAD TASK RETAINS ITS STACK UNTIL EXECUTION HAS MOVED")
    for x, label in [(400, "exit"), (650, "switch"), (850, "reap")]:
        d.text(x, 88, label, 23, TEAL, bold=True, anchor="middle")
        d.line(x, 101, x, 359, color=RULE, width=1.4, dash="4 5")
    rows = [
        (126, "CPU context", [(210, 650, "outgoing task", PALE_ROSE), (650, 1038, "successor task", PALE_TEAL)]),
        (191, "Task record", [(210, 400, "Running", PALE_TEAL), (400, 850, "Dead", PALE_ROSE), (850, 1038, "slot reusable", PALE_BRASS)]),
        (256, "Kernel stack", [(210, 650, "current kernel stack", PALE_ROSE), (650, 850, "retained", PALE_BRASS), (850, 1038, "pool", PALE_TEAL)]),
        (321, "Private frames", [(210, 850, "address space still owns its frames", PALE_BRASS), (850, 1038, "released", PALE_TEAL)]),
    ]
    for y, label, spans in rows:
        d.text(26, y + 26, label, 21, bold=True)
        for start, end, value, fill in spans:
            d.rect(start, y, end - start - 2, 38, fill)
            d.text((start + end) / 2, y + 26, value, 20, anchor="middle")
    d.line(26, 382, 1038, 382)
    d.text(26, 411, "Task exit changes state immediately. Reclamation runs after the context switch.", 20)
    d.text(26, 439, "64 task slots; 1 MiB kernel stack per task; 32 entries in the reaper queue.", 20)
    d.save("kernel-task-lifetime")


if __name__ == "__main__":
    ROOT.mkdir(parents=True, exist_ok=True)
    boot_contract()
    address_space()
    ipc_authority()
    task_lifetime()
    print("Generated four SVG/vector PDF kernel plates and inspection PNGs.")
