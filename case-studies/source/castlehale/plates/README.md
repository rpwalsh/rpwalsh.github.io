# Castlehale engineering plates

Source-reviewed architectural illustrations for the Castlehale Press case study.
The plates use exact implementation relationships and schematic geometric sections;
they do not depict physical deployed hardware.

## Figures

- `operating-section`: A cutaway of the public storefront, publisher workspace and
  reader account, including their actual data access and storage responsibilities.
  Public snapshot storage is separate from authenticated operational records.

- `edition-anatomy`: Book identity, independent edition records, identifiers and
  channel references. Initial catalog migration; the work retains artwork and rights.
- `publication-section`: Selected public data, preferred R2 snapshot and committed
  fallback. `readPublicSnapshot`, `publishPublicSnapshot`, `loadPublicCatalog` and
  `loadPublishedSnapshot`. Anonymous catalog reads do not query D1.
- `delivery-section`: A single joined entitlement query checks owning reader,
  active entitlement, paid live order and available edition file before R2 reads.
  `handleReaders`, downloads branch. The four ribs show conjunctive conditions,
  not separate services or sequential network calls.
- `authenticated-workspaces`: OAuth account linkage, hashed publisher session,
  role gates and author scope. `createSession`, `authorScopeSql` and role helpers.
  Reader identity remains separate. An unassigned non-staff author scope returns
  `1 = 0`. Financial access is separately controlled.

Examined source revision: `f44cb202bb4f8bec6c04093863f9288473ea408d`.

## Regeneration

Run `python generate_plates.py` from this directory. Python's standard library
creates the SVG files, and Inkscape exports PNG previews and vector PDF plates.
Open Sans is used for clear typeset labels. Interior SVGs have a 1064 by 420 viewBox; the cover operating section is 1064 by 500
and is designed for placement at 532 points wide. Label text is at least 17 px
in the SVG. Place the PDF variant to preserve vector lines and selectable text.

The PNG previews were inspected for overlap, clipping and annotation clarity.
