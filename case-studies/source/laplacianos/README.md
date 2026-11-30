# LaplacianOS engineering case study

Editable sources for Sarah Mackenzie Walsh’s publication at `case-studies/os.pdf`.

## Build the document

Run from the portfolio repository root:

```sh
python scripts/render-laplacianos.py
```

The renderer requires Python 3 with ReportLab, PyMuPDF and Pillow:

```sh
python -m pip install reportlab PyMuPDF Pillow
```

Fonts are loaded from `/usr/share/fonts/truetype` at these locations:

| Family | Files |
|---|---|
| Noto Serif | `noto/NotoSerif-Regular.ttf`, `NotoSerif-Bold.ttf`, `NotoSerif-Italic.ttf` |
| Liberation Serif | `liberation/LiberationSerif-Regular.ttf`, `LiberationSerif-Bold.ttf`, `LiberationSerif-Italic.ttf` |
| Open Sans | `open-sans/OpenSans-Regular.ttf`, `OpenSans-Semibold.ttf` |
| DejaVu Sans Mono | `dejavu/DejaVuSansMono.ttf` |

The build writes the finished PDF to `case-studies/os.pdf` and intermediate typesetting and layout reports to `../tmp/pdfs/laplacianos`. It embeds engineering plates as vector PDF and checks content boundaries and the 20-page limit. After changing copy or assets, rebuild and visually inspect the pages at their final size.

## Source roles

| Location | Purpose |
|---|---|
| `manuscript.json` | Page order, titles, decks, paragraphs, captions, tables, image crops and figure references |
| `plates/` | Editable SVG figures and the vector PDFs embedded in the publication |
| `art/` | Closing architectural artwork and its art direction |
| `screens/` | Executed demonstration captures used as publication images |

The native GL SDK scene capture, `screens/laplacianos-sdk-demo.png`, comes from executing the supplied desktop demonstration into a 1280 × 800 framebuffer. Its panel labels and displayed values are demonstration fixtures, not benchmark data. Preserve that distinction when updating its caption or surrounding text.

## Optional figure regeneration

The existing plate PDFs are sufficient to build the document. To regenerate figures, run the relevant script from the repository root:

```sh
python case-studies/source/laplacianos/plates/generate_kernel_plates.py
python case-studies/source/laplacianos/plates/generate_prediction_plates.py
python case-studies/source/laplacianos/plates/generate_graphics_plates.py
```

The kernel and graphics generators use ReportLab, PyMuPDF and DejaVu Sans regular, bold and mono fonts. The prediction generator additionally requires Inkscape and Poppler. Generators produce SVG and PDF assets plus PNGs for inspection. Review the regenerated figures at the publication’s 528 pt figure width before rebuilding the document.
