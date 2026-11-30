"""Draw the OS ownership section used on the publication's opening page."""

from pathlib import Path

from generate_kernel_plates import (
    Plate, INK, TEAL, BRASS, RULE, PAPER, PALE_TEAL, PALE_BRASS, PALE_ROSE,
)


def ecosystem():
    d = Plate("LaplacianOS: an independent operating-system ecosystem", height=340)
    d.header("FREESTANDING RUST ACROSS TWO CPU ARCHITECTURES")
    d.rect(26, 69, 1012, 208, PAPER, INK, 2)
    d.rect(28, 71, 1010, 82, PALE_TEAL)
    d.text(46, 101, "NATIVE APPLICATIONS", 20, TEAL, bold=True)
    d.text(46, 134, "Rust programs and SDKs", 20)
    d.line(365, 80, 365, 145, RULE)
    d.text(390, 101, "PROTECTED SERVICES", 20, TEAL, bold=True)
    d.text(390, 134, "Private ELF address spaces", 20)
    d.line(710, 80, 710, 145, RULE)
    d.text(734, 101, "RUST SDKS", 20, BRASS, bold=True)
    d.text(734, 134, "UI, graphics and native calls", 20)
    d.line(28, 154, 1036, 154, INK, 2)
    d.text(532, 185, "LaplacianOS system-call ABI and capability checks", 22, INK, bold=True, anchor="middle")
    d.rect(28, 202, 1010, 73, PALE_BRASS)
    d.text(46, 232, "Freestanding Rust kernel", 21, bold=True)
    d.text(46, 261, "Memory, tasks and devices", 20)
    d.line(395, 211, 395, 268, RULE)
    d.text(418, 232, "Layer-zero system state", 21, TEAL, bold=True)
    d.text(418, 261, "Typed graph and predictive twin", 20)
    d.line(754, 211, 754, 268, RULE)
    d.text(778, 232, "OS interfaces", 21, bold=True)
    d.text(778, 261, "ELF, Wasm, POSIX", 20)
    for x in (275, 789):
        d.line(x, 299, x, 279, TEAL, 2)
        d.line(x, 279, x-6, 287, TEAL, 2)
        d.line(x, 279, x+6, 287, TEAL, 2)
    d.text(275, 329, "x86-64 CPU · UEFI entry", 23, TEAL, bold=True, anchor="middle")
    d.text(789, 329, "AArch64 CPU · Image entry", 23, BRASS, bold=True, anchor="middle")
    d.save("ecosystem-native-os")


if __name__ == "__main__":
    ecosystem()
