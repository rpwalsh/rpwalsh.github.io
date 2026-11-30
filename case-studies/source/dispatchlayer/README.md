# DispatchLayer engineering case study

Editable sources for Sarah Mackenzie Walsh’s 20-page publication at `case-studies/dispatch.pdf`.

The study follows renewable resource history through physical generation models, seasonal validation, temporal interactions, compact predictive state, residual analysis, evidence, recommendation policy and battery dispatch. It includes fourteen vector engineering plates, three actual application captures, two tables and an exploded generation-plant illustration.

## Build the document

Run from the portfolio repository root:

```sh
python scripts/render-dispatchlayer.py
```

The renderer requires Python 3, ReportLab, PyMuPDF and Pillow. It loads Noto Serif, Liberation Serif, Open Sans and DejaVu Sans Mono from `/usr/share/fonts/truetype`.

The build uses the included plate PDFs and images. It writes the publication to `case-studies/dispatch.pdf` and intermediate typesetting and layout reports to `../tmp/pdfs/dispatchlayer`. Content bounds and the 20-page limit are checked during composition. Render and inspect the finished pages after changing text or figures.

## Editable assets

| Location | Purpose |
|---|---|
| `manuscript.json` | Page order, titles, decks, paragraphs, tables, captions and figure references |
| `plates/` | Editable SVGs, final vector PDFs and figure generators |
| `screens/` | Unretouched application captures; crop rectangles are recorded in the manuscript |
| `art/` | The closing exploded generation plant and its art direction |

The figures retain declared inputs and units. The seasonal and Fourier figures use the selected Albuquerque archive window; policy examples identify their worked inputs. Keep physical power, modeled energy, hypothesis support, forecast trust and recommendation priority distinct when editing.

## Optional figure regeneration

The checked-in PDFs are sufficient to compose the publication. The workspace generator uses ReportLab and PyMuPDF; the decision generator also uses Inkscape. Both use DejaVu fonts. The scientific generator additionally uses Matplotlib and NumPy and accepts the original calculation inputs through `--source`, `--forecast-data` and `--spectral-data`. Those analysis inputs are maintained with the originating project.

```sh
python case-studies/source/dispatchlayer/plates/generate_dispatch_workspace_plates.py
python case-studies/source/dispatchlayer/plates/generate_decision_plates.py
```

Inspect regenerated figures at their 528 pt placement width. The figure labels are at least 9.5 pt at that size. Inspection PNGs are excluded from version control.
