#!/usr/bin/env python3
"""Exact layer-zero and graph-operator plates for the LaplacianOS study.

The operator values are worked inputs, never performance measurements.
Uses the shared drawing primitives from generate_prediction_plates.py.
"""

from generate_prediction_plates import Plate, PAPER, INK, TEAL, ROSE, BRASS, RULE, export


def layer0():
    p = Plate(
        "The twin belongs at the operating substrate",
        "Protected services and applications share a native syscall boundary above "
        "the LaplacianOS kernel. Task creation, IPC, frame allocation, display writes "
        "and timer interrupts supply exact identities and bounded observations. "
        "The architectural layer is common to x86_64 and AArch64.",
    )
    p.text(34, 38, "Observation starts at the operating mechanism", 27, weight=600)
    p.text(532, 76, "PROTECTED WORKLOADS · INDEPENDENT ADDRESS SPACES", 20, TEAL, 600, "middle")
    p.text(532, 111, "init · servicemgr · graphd · compositor · native applications", 22, anchor="middle")
    p.line(34, 139, 357, 139, INK, 1.8)
    p.text(532, 146, "native syscall boundary", 20, INK, 500, "middle")
    p.line(707, 139, 1030, 139, INK, 1.8)

    p.rect(20, 163, 1024, 238, TEAL, .06)
    p.text(34, 191, "LAYER ZERO · LAPLACIANOS KERNEL", 21, TEAL, 600)
    p.text(1030, 191, "graph and twin before first dispatch", 20, anchor="end")
    columns = [
        (130, "Task creation", "graph identity", "creator · kind"),
        (330, "IPC send", "channel rights", "enqueue · wake"),
        (530, "Frame change", "used / total", "after pool lock"),
        (730, "Display write", "pixels · bytes", "write interval"),
        (930, "Timer IRQ", "1 kHz clock", "100-tick drain"),
    ]
    for x, action, state, event in columns:
        p.text(x, 232, action, 22, INK, 600, "middle")
        p.text(x, 265, state, 20, INK, 400, "middle")
        p.text(x, 294, event, 20, TEAL, 500, "middle")
    for x in [230, 430, 630, 830]:
        p.line(x, 213, x, 301)
    p.line(34, 314, 1030, 314)
    p.text(34, 344, "Typed object graph", 22, INK, 600)
    p.text(34, 376, "identity · relations", 20)
    p.text(374, 344, "Bounded twin state", 22, INK, 600)
    p.text(374, 376, "32 sensors · 8 horizons", 20)
    p.text(740, 344, "Kernel orchestrator", 22, INK, 600)
    p.text(740, 376, "poll interval: 1–16 ticks", 20)
    p.line(34, 414, 1030, 414)
    p.text(34, 441, "x86_64 PIT or AArch64 generic timer · common graph, twin and policy code", 20)
    return p.save("layer0-kernel-observation")


def theory():
    p = Plate(
        "Typed, temporal and structural graph operators",
        "Three worked operator specimens: a typed message with one-tick half-life "
        "and one-half structural coefficient; second-order PowerWalk scores one-half, "
        "three, one-half normalized to 8192, 49152, 8192; and a directed unit edge "
        "viewed through directed adjacency and a symmetric unweighted Laplacian.",
    )
    p.text(34, 38, "Typed, temporal and structural views", 27, weight=600)
    p.text(34, 75, "Worked primitives · Q16 one = 65,536", 21)
    p.line(34, 96, 1030, 96)
    p.line(356, 114, 356, 397)
    p.line(718, 114, 718, 397)

    p.text(34, 133, "TYPE AND TIME", 20, TEAL, 600)
    p.text(34, 174, "Task → Service", 25, weight=500)
    p.text(34, 209, "DependsOn", 22, TEAL, 600)
    p.text(34, 251, "w = 1 · c = ½ · h = 1", 21)
    p.text(34, 286, "λ Q16 = 45,426 · Δt = 1 tick", 20)
    p.text(34, 326, "m = w exp(−λΔt) c h", 22)
    p.text(34, 376, "m = ¼ = 16,384 Q16", 24, TEAL, 600)

    p.text(383, 133, "SECOND-ORDER WALK", 20, TEAL, 600)
    p.text(383, 174, "p = 2 · q = 2 · λ = 0", 21)
    p.text(383, 214, "CANDIDATE", 20, weight=600)
    p.text(566, 214, "SCORE", 20, weight=600, anchor="middle")
    p.text(697, 214, "MASS", 20, weight=600, anchor="end")
    rows = [
        (254, "Return", "½", "8,192", BRASS),
        (294, "Local", "3", "49,152", TEAL),
        (334, "Outward", "½", "8,192", ROSE),
    ]
    for y, label, score, mass, color in rows:
        p.text(383, y, label, 21)
        p.text(566, y, score, 22, anchor="middle")
        p.text(697, y, mass, 21, color, 600, "end", True)
    x = 383
    for fraction, color in [(.125, BRASS), (.75, TEAL), (.125, ROSE)]:
        p.rect(x, 355, 314*fraction, 14, color)
        x += 314*fraction
    p.text(540, 395, "Total mass = 65,536", 21, INK, 500, "middle")

    p.text(746, 133, "STRUCTURAL VIEW", 20, TEAL, 600)
    p.text(746, 174, "One stored edge: A → B", 21)
    p.text(746, 215, "A", 24, TEAL, 600)
    p.matrix(812, 190, [[0, 1], [0, 0]], 77, 38, 23, highlight={(0, 1)})
    p.text(746, 307, "L", 24, TEAL, 600)
    p.matrix(812, 281, [[1, "−1"], ["−1", 1]], 77, 38, 23, highlight={(0, 0), (1, 1)})
    p.text(746, 395, "L = D − (A + Aᵀ)", 21)

    p.line(34, 414, 1030, 414)
    p.text(34, 441, "Structural coefficients, decay rates and normalized probabilities retain distinct meanings.", 20)
    return p.save("theory-explicit-operators")


def main():
    # Exact worked transition: weights 1, 3, 1 with p=q=2 and no decay.
    scores = [32768, 196608, 32768]
    probabilities = [(x << 16) // sum(scores) for x in scores]
    assert probabilities == [8192, 49152, 8192]
    assert sum(probabilities) == 65536
    # exp_neg_q16(LN_2_Q16) is exactly one half by binary range reduction.
    decayed_weight = (65536 * 32768) >> 16
    assert ((decayed_weight * 32768) >> 16) == 16384
    for builder in [layer0, theory]:
        svg = builder()
        export(svg)
        print(svg.stem)


if __name__ == "__main__":
    main()
