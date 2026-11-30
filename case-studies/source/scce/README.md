# SCCE engineering case study

Editable sources for the 20-page publication at `case-studies/scce.pdf`.

## Build

Run from the repository root:

```sh
python scripts/render-scce.py
```

The compositor uses ReportLab and PyMuPDF, with Noto Serif, Liberation Serif, Open Sans and DejaVu Sans Mono installed under `/usr/share/fonts/truetype`. It keeps body text left aligned with a half-inch first-line indent, embeds engineering plates as vector PDF, and checks page boundaries and the 20-page limit. Render reports and inspection files go outside the repository under `../tmp/pdfs/scce`.

`manuscript.json` owns the page copy, captions, tables, image crops and figure placement. Original screenshot bytes remain intact; the PDF compositor clips them to the relevant interface region.

## Engineering plates

The three scripts in `plates` regenerate the typed graph, cognition and workspace figures. SVGs are editable masters; PDFs are the publication assets. PNGs are temporary inspection renders and are ignored. The figures use implemented structures and explicit worked examples, with no benchmark results inferred from their geometry.

## Interface captures

The browser screenshots show a locally entered Meridian Observatory source, its actual answer and supporting passage, the learned-source inventory, and task events restored after reloading SQLite OPFS state. The portable source view mounts the existing source import and source list without the native-only curriculum query. Kernel learning, answer generation, persistence and task events are unmodified. The VS Code image shows the extension beside workspace source and local readiness output.

## Closing artwork

`art/memory-theatre.jpg` is an architectural analogy. Its pencil-and-watercolor direction is recorded in `art/art-direction.txt`. Technical figures remain separate vector drawings.
