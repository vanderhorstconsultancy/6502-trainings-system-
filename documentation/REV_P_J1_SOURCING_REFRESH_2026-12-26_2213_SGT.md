# Rev P J1 sourcing refresh — 26 December 2026, 22:13 SGT

## Scope and source baseline

Reopened PCBKit project `pvooy7m2oxmlqdp6v` before changes. Active source hashes remain:
- PCB: `b3192b4f94b8a2668e24fae9b9d55e2ff1f2d84f5d1ee61320d606884d0c42d1`
- Schematic: `bf033066faba014465c290d1facb69e90345a60f03bc9e676d98d172c6c877a8`
- DESIGN: `b677a7334068ff9997dbfb5cfcf7edcb28415aae65fd669aca5ee5d7657bf580`

Fresh native `pcbkit check board.kicad_sch board.kicad_pcb --json --all`: 0 errors; 4 warnings, all intentional board-only H1–H4 mounting-hole footprints. The electrical check still lists 68 `not_in_the_set` notices for existing MPNs absent from the local parts set; these are not missing MPN fields. Y2 remains the separate user-owned oscillator with no exact MPN recorded.

## New J1 sourcing result

The active BOM already identifies J1 as Same Sky PJ-202AH / JLCPCB C7435395. A fresh public lookup found a JLCPCB part listing for this exact manufacturer MPN:
- JLCPCB part: C7435395
- Listing price: US$1.3060 at quantity 1
- Listing stock snapshot: 136; minimum 1; available order quantity 107
- Assembly type: wave soldering
- DigiKey Singapore also lists the exact PJ-202AH at S$1.18 ex-VAT (S$1.2862 including VAT) at quantity 1, with 33,040 listed stock on the page snapshot and a 17-week manufacturer lead time.

Sources checked 26 Dec 2026:
- JLCPCB: https://jlcpcb.com/partdetail/CUI-PJ202AH/C7435395
- DigiKey Singapore: https://www.digikey.sg/en/products/detail/same-sky-formerly-cui-devices/PJ-202AH/408450
- Same Sky datasheet, revision 1.05 dated 24 Jul 2025: https://www.sameskydevices.com/product/resource/pj-202ah.pdf

This resolves the previous sourcing uncertainty for J1: the exact MPN has a public JLCPCB part record and a Singapore distributor source. It does **not** qualify the existing footprint. The manufacturer datasheet confirms the recommended terminal layout and plug class but the available text extract does not provide enough native drill geometry to certify the active oval drill dimensions. Keep the current footprint unchanged until manufacturer CAD or a physical sample is overlaid/measured. Review JLCPCB placement and rotation in the factory preview before any assembly submission.

## Procurement record update

Added one J1 sourcing row to `manufacturing/PROCUREMENT_ADDENDUM.csv`. Existing PCB, schematic, BOM quantities and pick-and-place files were not changed. The addendum now has six data rows. The J1 row explicitly separates sourcing availability from mechanical qualification.

## Other current release gates

- Native board check: 0 errors / 4 H1–H4 warnings.
- 68 local parts-set notices remain; map exact existing MPNs without changing component selections.
- The previous factory dry run had zero recognised placements and 116 THT hand-solder items; the new J1 listing may improve one component mapping but the complete factory package has not yet been regenerated or previewed.
- Enclosure files remain stale against the active PCB; do not print.
- No verified canonical purchasing workbook is present in the active PCBKit root; archived workbook copies must not be treated as reconciled.
- AMPUL AM4262 is dimensionally plug-compatible (8 V, 1 A, centre-positive, 5.5 × 2.1 mm), but regulation/ripple, safety evidence and Singapore landed cost remain unqualified.
- Yuzu custom 20 × 1U keycaps remain provisional: US$22 published base tier; final legend proof, KAM profile confirmation, MX fit, installed clearance and Singapore checkout cost remain open.

## Disposition

**FABRICATION HOLD — first-prototype candidate only.** No PCB or schematic edits, no BOM quantity changes, no orders, payments, JLCPCB quote submissions, manufacturing uploads or paid printing. J1's exact-MPN sourcing is improved; its mechanical qualification and all other first-article gates remain open.
