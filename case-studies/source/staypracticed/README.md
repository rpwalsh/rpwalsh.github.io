# StayPracticed case study

Editable manuscript, architectural plates and closing artwork for the ten-page
StayPracticed engineering case study in `case-studies/stay.pdf`.

The article presents a finished training product for juniors through architects:
local computation, private learning records, independent practice, MCP teaching,
Cloudflare cost controls and automated commerce. Scheduled content is part of the
commercial delivery model.

## Build

From the repository root:

```sh
python -m pip install reportlab PyMuPDF
python scripts/render-staypracticed.py
```

The renderer uses Noto Serif, Liberation Serif, Open Sans and DejaVu Sans Mono
from `/usr/share/fonts/truetype`. It writes the final PDF and temporary page-layout
diagnostics. Overflow stops the build.

Body paragraphs use left alignment, half-inch first-line indentation and normal
word spacing. The two-column publication layout retains vector illustrations and
selectable labels. Closing paragraphs remain intact above the final illustration.

## Illustration assets

The `plates` directory contains five editable SVGs, their vector PDF placement
files and a reproducible drawing script. The `art` directory holds the closing
illustration of a portable engineering workshop.

## Review

Render all ten pages after changing text or artwork. Check paragraph endings,
table wrapping, figure labels, column breaks and page margins. The portfolio's
StayPracticed Case study link opens the PDF in the shared modal reader, with
download and separate-tab controls.
