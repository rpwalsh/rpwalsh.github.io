"""Precise native Wasm interpreter specimen, 1064 x 450 vector artwork.

The source bytecode body is executed by laplacianos-wasm-probe.rs against the
unchanged kernel/src/wasm/sandbox.rs. This is a component example, not a .gapp
launch trace or a benchmark. Inherits the established publication palette and
vector/text exporter; does not change any earlier graphics plates.
"""

import generate_graphics_plates as graphics
from generate_graphics_plates import Plate, PAPER, INK, TEAL, ROSE, BRASS, RULE, PALE_TEAL, MUTED

graphics.H = 450


def native_wasm_execution():
    d = Plate(
        "Native Wasm instruction-body execution and bounded state",
        "The unchanged Rust interpreter executes six instructions. Destination zero, constants six and seven, multiplication, store and end produce little-endian integer42 in supplied linear memory. Interpreter storage has512 operands,64 locals and64 control labels. A separate call of import index zero without CAP_STDOUT yields CapabilityDenied. No module-launch or complete WASI implementation is implied.",
    )
    d.header("NATIVE BYTECODE, EXPLICIT EXECUTION STATE")
    d.text(26, 84, "CODE-BODY EXAMPLE", 20, TEAL, bold=True)
    d.text(688, 84, "LINEAR MEMORY", 20, BRASS, bold=True)
    d.line(654, 73, 654, 430)

    d.text(40, 119, "Instruction", 20, bold=True)
    d.text(257, 119, "Bytes", 20, bold=True)
    d.text(430, 119, "Operand stack", 20, bold=True)
    d.line(26, 132, 630, 132)
    rows = [
        ("i32.const 0", "41 00", "[0]"),
        ("i32.const 6", "41 06", "[0, 6]"),
        ("i32.const 7", "41 07", "[0, 6, 7]"),
        ("i32.mul", "6c", "[0, 42]"),
        ("i32.store", "36 02 00", "[]"),
        ("end", "0b", "return"),
    ]
    for i, (instruction, opbytes, stack) in enumerate(rows):
        y = 160 + i * 32
        if i in (3, 4):
            d.rect(26, y-23, 604, 30, PALE_TEAL)
        d.text(40, y, instruction, 20, mono=True)
        d.text(257, y, opbytes, 20, mono=True)
        d.text(430, y, stack, 20, TEAL if i == 3 else INK, mono=True)
    d.line(26, 338, 630, 338)

    d.text(688, 119, "Byte offset", 20, MUTED)
    for i, value in enumerate(("2a", "00", "00", "00")):
        x = 688 + i * 80
        d.text(x + 35, 150, str(i), 20, MUTED, anchor="middle")
        d.rect(x, 164, 70, 58, PALE_TEAL, TEAL, 1.2)
        d.text(x + 35, 202, value, 28, TEAL, mono=True, anchor="middle")
    d.text(688, 255, "Little-endian i32: 42", 22)
    d.text(688, 289, "Supplied memory: 16 bytes", 20)
    d.text(688, 321, "Other bytes remain zero", 20)

    d.rect(26, 363, 604, 67, PALE_TEAL)
    d.text(40, 391, "512 operand slots · 64 local slots", 20, TEAL)
    d.text(40, 420, "64 control labels · fixed interpreter storage", 20, TEAL)

    d.text(688, 363, "IMPORT POLICY GATE", 20, ROSE, bold=True)
    d.text(688, 395, "call 0 · CAP_STDOUT absent", 20)
    d.text(688, 427, "CapabilityDenied", 22, ROSE, mono=True)
    d.save("native-wasm-execution")


if __name__ == "__main__":
    native_wasm_execution()
