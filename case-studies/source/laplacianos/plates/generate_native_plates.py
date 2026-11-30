"""Native LaplacianOS architecture specimens for the publication.

The boot figure transcribes selected messages from the captured native boots.
It is deliberately typeset as a transcript, never presented as a screenshot.
All figure labels are at least 20 canvas units; output is SVG and vector PDF.
"""

from generate_kernel_plates import (
    Plate, ROOT, PAPER, INK, TEAL, BRASS, RULE, PALE_TEAL, PALE_BRASS,
)


def compatibility_views():
    d = Plate("LaplacianOS: POSIX path views resolve into native kernel state")
    d.header("COMPATIBILITY VIEWS RESOLVE INTO NATIVE STATE")
    d.text(26, 88, "Familiar access path", 23, TEAL, bold=True)
    d.text(568, 88, "Native destination", 23, BRASS, bold=True)

    rows = [
        (130, "/fs/proc/self/manifest", "/graph/bootstrap/manifest",
         "Service declarations and dependency edges"),
        (220, "/fs/graph/nodes/1", "/graph/nodes/1",
         "Node kind, flags and creation generation"),
        (310, "/fs/var/lib/laplacianos/bootstrap.status", "/persist/bootstrap.status",
         "Small bootstrap metadata record"),
    ]
    for y, source, target, meaning in rows:
        d.text(26, y, source, 20, mono=True)
        d.text(535, y, "→", 24, TEAL, anchor="middle")
        d.text(568, y, target, 20, mono=True)
        d.text(568, y + 31, meaning, 20)
        d.line(26, y + 49, 1038, y + 49)

    d.text(26, 397, "The adapter changes the path. The native facility owns the state.", 22, TEAL, bold=True)
    d.text(26, 431, "LaplacianOS ABI: VFS_OPEN 0x104; REGISTRY_LOOKUP 0x308.", 20, mono=True)
    d.save("native-compatibility-views")


def boot_transcript():
    d = Plate("LaplacianOS: genuine selected x86-64 and AArch64 boot transcript")
    d.header("NATIVE BOOT ACROSS TWO PROCESSOR ARCHITECTURES")
    d.text(26, 88, "x86-64", 24, TEAL, bold=True)
    d.text(562, 88, "AArch64", 24, BRASS, bold=True)
    d.text(26, 120, "[boot] GDT loaded", 20, mono=True)
    d.text(26, 148, "[page_table] W^X remap complete", 20, mono=True)
    d.text(562, 120, "[boot] exception vectors online", 20, mono=True)
    d.text(562, 148, "[page_table] AArch64 MMU enabled", 20, mono=True)
    d.line(532, 76, 532, 153)
    d.line(26, 170, 1038, 170)

    d.text(26, 199, "COMMON SUBSTRATE BEFORE FIRST DISPATCH", 21, TEAL, bold=True)
    d.text(26, 226, "[pkgfs] catalog validated entries=25", 20, mono=True)
    d.text(26, 254, "[vfs] mounting graphfs at /graph", 20, mono=True)
    d.text(26, 282, "[graph] spectral snapshot ring initialized", 20, mono=True)
    d.line(26, 301, 1038, 301)

    d.text(26, 329, "PROTECTED SERVICE STARTUP AFTER DISPATCH", 21, BRASS, bold=True)
    d.text(26, 358, "[servicemgr] critical launch phase", 20, mono=True)
    d.text(26, 386, "[graphd] durable analytical graph service online", 20, mono=True)
    d.text(26, 414, "[init] handing off to desktop compositor", 20, mono=True)
    d.text(26, 443, "The first scheduled task starts with graph state already available.", 20, TEAL)
    d.save("native-boot-transcript")


def boot_contract():
    d = Plate("LaplacianOS: freestanding Rust targets and the typed BootInfo v5 handoff")
    d.header("FREESTANDING TARGETS, EXPLICIT MACHINE HANDOFFS")
    d.text(26, 88, "x86-64", 25, TEAL, bold=True)
    d.text(26, 119, "x86_64-unknown-none", 20, mono=True)
    d.text(26, 150, "UEFI loads the kernel and package image.", 20)
    d.text(26, 179, "ExitBootServices; BootInfo* in RDI", 20, mono=True)
    d.line(532, 77, 532, 179)
    d.text(562, 88, "AArch64", 25, BRASS, bold=True)
    d.text(562, 119, "aarch64-unknown-none", 20, mono=True)
    d.text(562, 150, "Raw Image; DTB address arrives in x0.", 20)
    d.text(562, 179, "Enter EL1; construct BootInfo from RAM.", 20)
    d.line(26, 195, 1038, 195)
    d.text(26, 228, "BootInfo v5", 24, bold=True)
    d.text(1038, 228, "104 bytes in C layout", 21, anchor="end")

    fields = [("ABI", 8, PALE_TEAL), ("Display", 24, PALE_TEAL),
              ("RAM", 16, PALE_BRASS), ("ACPI", 8, PALE_BRASS),
              ("Image", 16, PALE_TEAL), ("Modules", 16, PALE_BRASS),
              ("Package", 16, PALE_TEAL)]
    left, width, offset = 26, 1012, 0
    for name, length, fill in fields:
        x = left + offset / 104 * width
        cell_width = length / 104 * width
        d.text(x, 260, str(offset), 20, TEAL, mono=True)
        d.rect(x, 274, cell_width, 48, fill)
        d.line(x, 274, x, 322, PAPER, 2)
        d.text(x + cell_width / 2, 305, name, 20, anchor="middle")
        offset += length
    d.text(1038, 260, "104", 20, TEAL, mono=True, anchor="end")
    d.text(26, 357, "Version, size and memory map are checked before memory ownership changes.", 20)
    d.text(26, 389, "Protected ELF services use the matching freestanding architecture target.", 20)
    d.line(26, 408, 1038, 408)
    d.text(26, 438, "One native task, graph, channel and registry model.", 22, TEAL, bold=True)
    d.save("native-boot-contract")


if __name__ == "__main__":
    ROOT.mkdir(parents=True, exist_ok=True)
    compatibility_views()
    boot_transcript()
    boot_contract()
    print("Generated three native SVG/vector PDF plates and inspection PNGs.")
