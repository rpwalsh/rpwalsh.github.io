# StayPracticed engineering plates

Five architectural engineering illustrations in ink, graphite and restrained
teal. The sections depict data ownership, execution responsibilities and
interfaces within the product.

| Plate | Relationship |
| --- | --- |
| `local-control-section` | Local execution and private progress beside hosted accounts, commerce and content services. |
| `runtime-section` | Shared language operations across distinct browser and native adapters. |
| `offline-transfer` | Device request, encrypted update, signed manifest and offline lease across a manual transfer boundary. |
| `progress-replay-section` | Atomic local persistence, restricted observations, canonical ordering and local replay. |
| `coaching-boundary` | Public teaching and authorized member coaching, with separate progress consent and retained assistance history. |

## Regenerate

Run `PYTHONDONTWRITEBYTECODE=1 python generate_plates.py` from this directory.
The generator uses `draft.py` and Inkscape to export the SVGs to vector PDF and
PNG inspection copies. All lettering uses Open Sans.

The cover is 1064 by 500 pixels; supporting illustrations are 1064 by 420.
Labels are at least 20 SVG pixels, approximately 10 points at a placement width
of 528 points. Preserve each figure's aspect ratio. The PDFs retain sharp vector
geometry and selectable text.

Inspect the placed figures for clipping, label collisions and construction lines
crossing text after every edit.
