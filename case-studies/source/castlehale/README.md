# Castlehale Press case study

This directory contains the editable manuscript, implementation references and
five architectural illustrations for `case-studies/castlehale.pdf`.

The case study follows Sarah Mackenzie Walsh's five-day sprint to build
a system her mother Johna can use to publish and manage her own novels. The
technical sections describe the reviewed application
revision. `sources.md` records the exact
files and symbols examined without including private application source.

## Build the PDF

From the repository root:

```sh
python -m pip install reportlab PyMuPDF pyphen
python scripts/render-castlehale.py
```

The renderer uses Noto Serif, Liberation Serif, Open Sans and DejaVu Sans Mono
from `/usr/share/fonts/truetype`. It writes the final ten-page PDF to
`case-studies/castlehale.pdf` and layout diagnostics to a temporary directory
alongside the checkout. It stops if the body or source register overflows.
Illustrations are embedded from vector PDF plates, preserving sharp lines and
selectable labels. See `plates/README.md` to regenerate them from their SVG
construction script with Inkscape.

## Review changes

Render and inspect every page after manuscript, font or plate changes. Check
text flow, annotation size, source references and page margins. Open the
Castlehale Case study link in the portfolio to review the PDF in its modal,
including the download link, close control and keyboard focus restoration.

Only Castlehale currently opts into this reader. The other case study files
and links are independent.
