# LaplacianOS engineering case study

Editable sources for Sarah Mackenzie Walsh’s 20-page publication at `case-studies/os.pdf`.

The case study presents LaplacianOS as an independent Rust operating-system ecosystem with a non-POSIX core and a POSIX compatibility layer. It follows native boot and protected execution on x86-64 and AArch64, layer-zero predictive state, graph operators, the WebAssembly interpreter, SDKs and software graphics.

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
| `manuscript.json` | Page order, titles, decks, paragraphs, captions, tables and figure references |
| `plates/` | Editable SVG figures and the vector PDFs embedded in the publication |
| `art/` | Closing architectural artwork and its art direction |

The native boot plate contains selected serial messages from the x86-64 and AArch64 boots. Numeric specimens in the engineering figures use explicit inputs and results; retain those contracts when editing them. The portfolio card uses a crop of the publication’s opening architecture view.

## Optional figure regeneration

The existing plate PDFs are sufficient to build the document. To regenerate figures, run the relevant script from the repository root:

```sh
python case-studies/source/laplacianos/plates/generate_kernel_plates.py
python case-studies/source/laplacianos/plates/generate_ecosystem_plate.py
python case-studies/source/laplacianos/plates/generate_native_plates.py
python case-studies/source/laplacianos/plates/generate_layer0_theory_plates.py
python case-studies/source/laplacianos/plates/generate_native_wasm_plate.py
python case-studies/source/laplacianos/plates/generate_prediction_plates.py
python case-studies/source/laplacianos/plates/generate_graphics_plates.py
```

The kernel and graphics generators use ReportLab, PyMuPDF and DejaVu Sans regular, bold and mono fonts. The prediction generator additionally requires Inkscape and Poppler. Generators produce SVG and PDF assets plus PNGs for inspection. Review the regenerated figures at the publication’s 528 pt figure width before rebuilding the document.
