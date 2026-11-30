# Castlehale Press case study

This directory contains the editable manuscript, five architectural plates and
the closing illustration for `case-studies/castlehale.pdf`.

The case study follows Sarah Mackenzie Walsh's five-day sprint to build
a system her mother Johna can use to publish and manage her own novels. The
technical sections explain the application architecture and implementation.

## Build the PDF

From the repository root:

```sh
python -m pip install reportlab PyMuPDF
python scripts/render-castlehale.py
```

The renderer uses Noto Serif, Liberation Serif, Open Sans and DejaVu Sans Mono
from `/usr/share/fonts/truetype`. It writes the final ten-page PDF to
`case-studies/castlehale.pdf` and layout diagnostics to a temporary directory
alongside the checkout. It stops if the body text overflows.
Illustrations are embedded from vector PDF plates, preserving sharp lines and
selectable labels. See `plates/README.md` to regenerate them from their SVG
construction script with Inkscape.

Body paragraphs use left alignment, a half-inch first-line indent, normal word
spacing and no additional paragraph gap. Publication leading and the two-column
layout retain the illustrated article format. The closing artwork appears below
the conclusion on page ten. There are no citation footers or source register.

## Review changes

Render and inspect every page after manuscript, font or plate changes. Check
text flow, annotation size, paragraph endings and page margins. Open the
Castlehale Case study link in the portfolio to review the PDF in its modal,
including the download link, close control and keyboard focus restoration.

Only Castlehale currently opts into this reader. The other case study files
and links are independent.
