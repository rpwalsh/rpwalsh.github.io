# RiskLab Mission — Building a Coordinated Analytical Workbench

Author: **Sarah Mackenzie Walsh**  
Edition: **November 2026**

The case study explains RiskLab Mission as an application layer for analytical workspaces: operational templates, linked domain records, readable starter configuration, framework integration, shared temporal context and evidence-preserving reports.

- [Read the PDF](../../mission.pdf)
- [Open the Mission Console](https://devgrrl.github.io/?view=mission)
- [Read the manuscript](manuscript.json)

## Implementation and observation dates

The implementation described in the study is the RiskLab monorepo at revision `fe72ab89f52ce622c640b2e4535794e7f3bd0c8e`, dated November 27, 2026. The public console screenshots were captured November 30, 2026. Capture dates and synthetic data timestamps have different meanings: the command fixture describes a May scenario, and the separate public-data manifest records an April 7 acquisition.

The paper distinguishes three consumers: the template/scenario/scaffold framework, the active React Mission composition, and the public five-tab console. React and vanilla initialization emit complete Vite starters; Vue, Svelte, Angular, Lit and Solid initialization emit integration slices for a host application.

## Contents

| Material | Location | Purpose |
|---|---|---|
| Manuscript | `manuscript.json` | Page titles, prose, captions and visual placement |
| Original screenshots | `images/` | Four authentic captures from the public console |
| Capture records | `images/capture-provenance.json` | URLs, dates, viewport, capture bounds, interaction steps and hashes |
| Vector figures | `plates/*.pdf` and `plates/*.svg` | Six source-derived figures, with editable SVG text and vector PDF marks |
| Core figure inputs | `plates/plate-evidence.json` | Exact template defaults, emitted record references, fixture counts and scaffold classifications |
| Console figure inputs | `plates/command-fixture-subset.json` | Exact copied values and records used in the clock and report figures |
| Figure generators | `plates/generate_mission_plates.py`, `plates/generate_product_plates.py` | Rebuild the six illustrations from adjacent inputs |
| PDF compositor | `../../../scripts/render-risklab-mission.py` | Typeset the paper, preserve vector figures, embed fonts and render inspection pages |

## Figure provenance

1. **Template priorities:** the ten registry definitions and six selected feature defaults. Each template declares five specializations. Defaults describe configuration rather than identical runtime depth across adapters.
2. **Linked records:** actual direct references in Mission Overview, medium scale, mixed mode, seed 24. The specimen includes observation, event, alert, evidence and annotation records.
3. **Scenario controls:** exact emitted counts for three scales and the named condition modes. The larger `stress` preset is a fixture size, not a measured throughput result.
4. **Framework surfaces:** emitted initialization plans for seven framework values, together with each integration's runtime form.
5. **Shared clock:** every five-minute sample in a 36-hour window for three series from the public synthetic fixture. The plate marks both the selected sample and the actual event target.
6. **Report contract:** source run, evidence IDs, action IDs and panel data references from the default advisory report. The visible report mounts two charts; its specification also declares a timeline reference.

The public numerical source is [command-demo-display-contract.json](https://devgrrl.github.io/data/command-demo-display-contract.json). It contains fifteen aligned series of 2,016 values, fifteen events, four actions and five predefined advisories. The advisory interaction selects predefined responses by keywords. The paper treats those values as demonstration data and makes no claim about inference accuracy or operational deployment outcomes.

## Reproduction

From the repository root:

```sh
python scripts/render-risklab-mission.py --render
```

This writes `case-studies/mission.pdf` and inspection PNGs plus `layout.json` under `../tmp/pdfs/mission`. The compositor raises an error for page overflow or an unembedded used font.

To rebuild the illustrations:

```sh
python case-studies/source/mission/plates/generate_mission_plates.py
python case-studies/source/mission/plates/generate_product_plates.py
```

The four core figures outline lettering in their PDFs to preserve glyphs during composition; their SVG companions retain editable text. The two console figures retain embedded fonts.

The compositor requires Python, ReportLab and PyMuPDF. Figure generation also uses Inkscape. Font families are Noto Serif, Liberation Serif, Open Sans, Liberation Sans and DejaVu Sans Mono; the compositor has embedded-font fallbacks listed in its font registration function. Figure input files are included, so rebuilding the published figures does not require access to implementation source.

## Verification scope

The core fixture check evaluated ten templates × three scales × five modes. All 150 combinations produced byte-identical full JSON on repeated runs with seed 24; all changed with seed 25; every inspected direct sensor/entity/evidence/annotation/graph reference resolved to an emitted record. These are finite checks at the pinned implementation revision.

Public browser verification exercised the five console tabs and the Build Report action. The screenshots preserve the rendered interface without content edits. The 2D views used here rendered in the capture browser; spatial WebGL views are described from their contracts and implementation, rather than illustrated with a reconstructed screenshot.
