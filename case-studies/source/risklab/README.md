# RiskLab engineering case study

This directory contains the editable manuscript, six vector technical figures and closing artwork for the ten-page publication.

## Build

From the repository root:

```sh
python scripts/render-risklab.py
```

The compositor uses ReportLab and PyMuPDF, with Noto Serif, Liberation Serif, Open Sans and DejaVu Sans Mono installed under `/usr/share/fonts/truetype`. It writes `case-studies/risklab.pdf`. Temporary typesetting output and the layout report are written outside the repository, under `../tmp/pdfs/risklab`.

The PDF retains the figures as vector geometry and searchable text. Body paragraphs use left alignment, a half-inch first-line indent and natural line wrapping. The compositor checks text overflow and balances the two body columns. The opening package table and framework integration table are typeset from the manuscript.

## Technical figures

The three generators in `plates` reproduce their SVG, vector PDF and inspection PNG files. Inkscape performs the PDF export. PNG inspection files are not committed.

```sh
python case-studies/source/risklab/plates/generate_ui_plates.py
python case-studies/source/risklab/plates/generate_chart_plates.py
python case-studies/source/risklab/plates/generate_design_plates.py
```

Each figure uses a different representation suited to its subject: application plan, scroll geometry, contour cells, terrain surface, style composition and icon construction. The Mission product image reuses `assets/portfolio/risklab-mission.jpg`.

The closing architectural artwork is an editorial analogy. It is separate from the six exact technical figures.

## Check the publication

```sh
pdftoppm -r 110 -png case-studies/risklab.pdf ../tmp/pdfs/risklab/page
```

Review all ten rendered pages, including paragraph endings, figure labels and the closing composition. Check the RiskLab case-study link in the shared modal reader after changes to the PDF or its cache version.
