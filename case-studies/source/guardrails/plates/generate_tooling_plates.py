#!/usr/bin/env python3
"""Regenerate three editable vector plates for the Agentic Guardrails study.

No reference checkout, probe output, browser, or network is required. The
specimens transcribe the implemented tool contracts and executed safe examples.
Source research and execution receipts are intentionally kept outside this file.
"""
from pathlib import Path

import fitz
import matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt
from matplotlib.patches import FancyArrowPatch, Rectangle


HERE = Path(__file__).resolve().parent
W, H = 528, 225
PAPER = '#fcfbf8'
INK = '#263944'
PLUM = '#675064'
SAGE = '#56736c'
BLUSH = '#b88287'
COPPER = '#b38b58'
RULE = '#d8dddc'
MUTED = '#637078'
PALE_SAGE = '#edf1ec'
PALE_PLUM = '#f0e9ed'
PALE_COPPER = '#f5eee3'

plt.rcParams.update({
    'font.family': 'DejaVu Sans', 'font.size': 9.5,
    'figure.facecolor': PAPER, 'savefig.facecolor': PAPER,
    'text.color': INK, 'pdf.fonttype': 42, 'ps.fonttype': 42,
    'svg.fonttype': 'none', 'path.simplify': False,
})


def plate(title):
    fig = plt.figure(figsize=(W / 72, H / 72), dpi=144)
    ax = fig.add_axes([0, 0, 1, 1])
    ax.set(xlim=(0, W), ylim=(H, 0))
    ax.axis('off')
    text(ax, 18, 18, title, size=12, weight='bold')
    line(ax, [(18, 32), (510, 32)], RULE, .7)
    return fig, ax


def text(ax, x, y, content, size=9.5, color=INK, weight='normal',
         mono=False, ha='left', va='center', **kwargs):
    return ax.text(x, y, content, fontsize=size, color=color,
                   fontfamily='DejaVu Sans Mono' if mono else 'DejaVu Sans',
                   fontweight=weight, ha=ha, va=va, linespacing=1.4, **kwargs)


def line(ax, points, color=RULE, width=.8, dashed=False, z=1):
    ax.plot([p[0] for p in points], [p[1] for p in points], color=color,
            lw=width, linestyle=(0, (2, 3)) if dashed else '-',
            solid_capstyle='butt', zorder=z)


def arrow(ax, a, b, color=INK, width=1, scale=7):
    ax.add_patch(FancyArrowPatch(a, b, arrowstyle='-|>', mutation_scale=scale,
                                color=color, lw=width, shrinkA=0, shrinkB=0))


def dot(ax, x, y, color=SAGE, radius=2.6, hollow=False):
    ax.scatter([x], [y], s=(radius * 2) ** 2,
               facecolors=PAPER if hollow else color,
               edgecolors=color, linewidths=1, zorder=5)


def rect(ax, x, y, w, h, face, edge='none', lw=.7):
    ax.add_patch(Rectangle((x, y), w, h, facecolor=face, edgecolor=edge, lw=lw))


def export(fig, name):
    stem = HERE / name
    fig.savefig(stem.with_suffix('.pdf'), metadata={
        'Title': name.replace('-', ' '), 'Author': 'Sarah Mackenzie Walsh',
        'CreationDate': None, 'ModDate': None,
    })
    fig.savefig(stem.with_suffix('.svg'), metadata={'Date': None})
    with fitz.open(stem.with_suffix('.pdf')) as doc:
        page = doc[0]
        assert abs(page.rect.width - W) < .01 and abs(page.rect.height - H) < .01
        assert not page.get_images(), f'{name}: PDF must stay vector'
        spans = [s for b in page.get_text('dict')['blocks'] if 'lines' in b
                 for ln in b['lines'] for s in ln['spans'] if s['text'].strip()]
        assert spans and min(s['size'] for s in spans) >= 9.45
        for span in spans:
            x0, y0, x1, y1 = span['bbox']
            assert min(x0, y0) >= 0 and x1 <= W and y1 <= H, (name, span)
        page.get_pixmap(matrix=fitz.Matrix(2, 2), alpha=False).save(stem.with_suffix('.png'))
    plt.close(fig)
    print(name)


def workspace_control():
    fig, ax = plate('Implementation and control stay visible together')

    text(ax, 18, 49, 'IMPLEMENTATION WORKSPACE', weight='bold', color=SAGE)
    text(ax, 302, 49, 'REPOSITORY CONTROLS', weight='bold', color=PLUM)

    # The file tree names ownership; the opposing bracket names the tools
    # governing work. Neither side is a second application runtime.
    line(ax, [(27, 66), (27, 145)], SAGE, 1.1)
    rows = [(73, 'renderer', 'presentation'),
            (95, 'preload + IPC', 'validated bridge'),
            (117, 'domain', 'authoritative state'),
            (139, 'persistence', 'durable records')]
    for y, owner, responsibility in rows:
        line(ax, [(27, y), (38, y)], SAGE, 1.0)
        dot(ax, 27, y, SAGE, 1.8)
        text(ax, 44, y, owner, size=10, weight='bold')
        text(ax, 145, y, responsibility)

    # A control bracket is structurally distinct from the ownership tree.
    line(ax, [(300, 66), (291, 66), (291, 146), (300, 146)], PLUM, 1.1)
    controls = [(73, 'Permissions', 'capability'),
                (95, 'Tool hooks', 'decisions'),
                (117, 'Shared policy', 'invariants'),
                (139, 'Verification + review', 'evidence')]
    for y, name, purpose in controls:
        text(ax, 306, y, name, size=10, weight='bold')
        text(ax, 442, y, purpose, color=MUTED)

    # The invoked tool crosses from a proposed operation to a structured
    # response; this exact payload cut-section ties the two work surfaces.
    rect(ax, 18, 169, 492, 43, '#f2f2ec')
    line(ax, [(18, 169), (510, 169)], INK, .8)
    line(ax, [(18, 212), (510, 212)], RULE, .7)
    line(ax, [(267, 169), (267, 212)], PLUM, 1)
    line(ax, [(27, 145), (27, 160), (79, 160), (79, 169)], SAGE, .8)
    line(ax, [(291, 146), (291, 160), (364, 160), (364, 169)], PLUM, .8)
    text(ax, 29, 181, 'tool_input', size=10, mono=True, weight='bold', color=SAGE)
    text(ax, 29, 198, 'file_path · new_string · command', size=9.5)
    text(ax, 282, 181, 'hookSpecificOutput', size=10, mono=True, weight='bold', color=PLUM)
    text(ax, 282, 198, 'decision or additionalContext', size=9.5)
    arrow(ax, (244, 183), (260, 183), PLUM, 1)

    export(fig, 'tooling-workspace-control')


def edit_lifecycle():
    fig, ax = plate('Feedback arrives at the point of change')
    lanes = [(63, 'Agent tool'), (102, 'Hooks'), (141, 'Workspace'), (180, 'Verification')]
    for y, label in lanes:
        text(ax, 18, y, label, color=MUTED)
    for y in (81, 120, 159):
        line(ax, [(18, y), (510, y)], RULE, .6)

    # The principal trace is a concrete tool lifecycle. A deny returns before
    # any disk write; an ownership notice can continue along the main trace.
    line(ax, [(116, 63), (196, 63), (196, 102)], INK, 1)
    arrow(ax, (196, 88), (196, 99), INK, 1)
    line(ax, [(196, 102), (300, 102), (300, 141)], SAGE, 1.25)
    arrow(ax, (300, 127), (300, 138), SAGE, 1.2)
    line(ax, [(300, 141), (391, 141), (391, 102)], INK, 1)
    arrow(ax, (391, 116), (391, 105), INK, 1)
    line(ax, [(391, 102), (480, 102), (480, 180)], INK, .9, dashed=True)
    arrow(ax, (480, 166), (480, 177), INK, 1)

    dot(ax, 116, 63, INK)
    dot(ax, 196, 102, PLUM)
    dot(ax, 300, 141, SAGE)
    dot(ax, 391, 102, PLUM)
    dot(ax, 480, 180, INK)

    text(ax, 116, 46, 'Edit / Write', weight='bold')
    text(ax, 186, 88, 'PreToolUse', mono=True, ha='right')
    text(ax, 232, 113, 'notice may continue', color=SAGE, ha='center')
    text(ax, 286, 141, 'write to disk', color=SAGE, ha='right')
    text(ax, 399, 88, 'PostToolUse', mono=True)
    text(ax, 399, 113, 'repair context', color=PLUM)
    text(ax, 435, 172, 'Full check', ha='center', weight='bold')
    text(ax, 435, 188, 'before report', ha='center')

    # A refusal is a terminating branch, not a file rollback.
    line(ax, [(222, 102), (246, 102), (246, 63)], BLUSH, 1.2)
    line(ax, [(242, 59), (250, 67)], BLUSH, 1.6)
    line(ax, [(250, 59), (242, 67)], BLUSH, 1.6)
    text(ax, 258, 63, 'deny: no write', color=PLUM)

    # Shell classification is a separate tool path with an approval response.
    rect(ax, 18, 202, 492, 22, PALE_COPPER)
    text(ax, 26, 213, 'Shell path', weight='bold')
    text(ax, 94, 213, 'Bash / PowerShell')
    arrow(ax, (188, 213), (206, 213), COPPER, 1)
    text(ax, 214, 213, 'classifier finding')
    arrow(ax, (297, 213), (316, 213), COPPER, 1)
    text(ax, 324, 213, 'ask', mono=True, weight='bold', color=PLUM)
    text(ax, 359, 213, 'approval required', color=MUTED)
    export(fig, 'tooling-edit-lifecycle')


def ast_integrity():
    fig, ax = plate('Inspect the type node, not the word')
    line(ax, [(314, 41), (314, 212)], RULE, .7)
    line(ax, [(18, 107), (510, 107)], RULE, .7)
    line(ax, [(18, 165), (510, 165)], RULE, .7)

    text(ax, 18, 47, 'NARROW AN UNTYPED BOUNDARY', color=SAGE, weight='bold')
    code1 = 'export const decode = (value: unknown) =>'
    code2 = "  typeof value === 'string' ? value : ''"
    # The highlight is geometric; source remains editable text in the SVG.
    advance = 9.5 * .602
    x_unknown = 18 + len('export const decode = (value: ') * advance
    rect(ax, x_unknown - 1.5, 62, len('unknown') * advance + 3, 14, PALE_SAGE)
    text(ax, 18, 69, code1, mono=True)
    text(ax, 18, 89, code2, mono=True)
    text(ax, 329, 49, 'Parameter type', weight='bold')
    line(ax, [(334, 60), (334, 71), (343, 71)], SAGE, .9)
    text(ax, 350, 71, 'UnknownKeyword', color=SAGE, mono=True)
    text(ax, 329, 91, 'Narrowed before use', color=SAGE)

    text(ax, 18, 121, 'PROPOSED TYPE DEGRADATION', color=PLUM, weight='bold')
    code3 = 'export const decode = (value: any) => value'
    x_any = 18 + len('export const decode = (value: ') * advance
    rect(ax, x_any - 1.5, 136, len('any') * advance + 3, 14, PALE_PLUM)
    text(ax, 18, 143, code3, mono=True)
    text(ax, 329, 119, 'AnyKeyword', color=PLUM, mono=True, weight='bold')
    text(ax, 329, 137, 'Feedback excerpt', color=MUTED)
    text(ax, 329, 153, '"permissionDecision": "deny"', color=PLUM, mono=True)

    text(ax, 18, 179, 'ORDINARY DATA AND COMMENT', color=MUTED, weight='bold')
    text(ax, 18, 199, "export const company = 'any' // any of these", mono=True)
    text(ax, 329, 182, 'StringLiteral + comment', color=SAGE)
    text(ax, 329, 202, 'No AnyKeyword node', color=SAGE)
    export(fig, 'tooling-ast-integrity')


if __name__ == '__main__':
    workspace_control()
    edit_lifecycle()
    ast_integrity()
