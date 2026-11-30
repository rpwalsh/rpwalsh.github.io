# Agentic Guardrails engineering case study

Editable sources for Sarah Mackenzie Walsh’s 20-page publication at `case-studies/slot.pdf`.

The study examines how coding-agent work remains coherent through explicit ownership, native tool hooks, shared architectural policy, deterministic checks, executable verification and independent review. A complete Electron and React application supplies the concrete engineering problems: exact probability, credit transactions, IPC validation, authoritative state, accessible interaction, themes, procedural sound, session recovery, compatible history and configuration-driven extension.

The document includes twelve vector engineering plates, five distinct application captures, three contract tables and a closing exploded cabinet illustration.

## Build the document

From the portfolio repository root:

```sh
python scripts/render-agentic-guardrails.py
```

The renderer requires Python 3, ReportLab and PyMuPDF. It loads Noto Serif, Liberation Serif, Open Sans and DejaVu Sans Mono from `/usr/share/fonts/truetype`.

The included plate PDFs and JPEGs are sufficient for composition. The renderer writes `case-studies/slot.pdf` and intermediate layout reports to `../tmp/pdfs/guardrails`. It checks content bounds and the 20-page maximum. Render the finished PDF and inspect every changed page after editing.

## Editable assets

| Location | Purpose |
|---|---|
| `manuscript.json` | Page order, text, tables, captions, crops and figure references |
| `plates/` | Editable SVGs, final vector PDFs and reproducible figure generators |
| `screens/` | Unretouched captures of the actual renderer in its browser harness |
| `art/` | Closing engineering analogy and its visual direction |

Keep tool permission decisions distinct from hook advisories, completed events distinct from next-action state, theoretical expectation distinct from observed history, and runtime validation distinct from static typing. The browser harness supplies an in-memory API and fixture history; its captures illustrate the real renderer and do not replace native IPC and SQLite integration tests.

## Regenerate figures

The tooling and mathematics generators use Matplotlib and PyMuPDF. The control and application generators use ReportLab and PyMuPDF. All use installed DejaVu fonts and embedded specimens; none requires a private checkout or network access.

```sh
python case-studies/source/guardrails/plates/generate_tooling_plates.py
python case-studies/source/guardrails/plates/generate_control_plates.py
python case-studies/source/guardrails/plates/generate_application_plates.py
python case-studies/source/guardrails/plates/generate_math_plate.py
```

The math generator enumerates the classic configuration with exact rational arithmetic. Its 216 cells represent possible outcomes, not equal probability mass. Inspect regenerated figures at their final 528 pt width; technical labels are at least 9.5 pt. Inspection PNGs are excluded from version control.
