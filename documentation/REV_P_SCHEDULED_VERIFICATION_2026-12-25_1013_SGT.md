# Rev P scheduled verification — 25 December 2026, 10:13 SGT

**Disposition: HOLD — first-prototype engineering candidate only; not approved for fabrication or production.**

## Starting state
- Queried GitHub `main`; HEAD before this audit: `5dc3c1725b7a6c7fc6af8c2f3121fd1ba6415166` (07:10 factory/enclosure audit).
- Reopened PCBKit Single Board Rev P project `pvooy7m2oxmlqdp6v` and enclosure project `pd3g6keqbojt7i36j`.
- GitHub purchasing README and `manufacturing/RELEASE_STATUS.md` reviewed. Existing BOM, purchasing addendum, order lists, workbook and inventory records were not modified.

## Active electrical source
Explicitly checked `board.kicad_sch` and `board.kicad_pcb` with:
```
pcbkit check board.kicad_sch board.kicad_pcb --json --all
```
Result: exit 0, **0 errors and 4 warnings**, all intentional board-only H1–H4 mounting-hole footprints. Schematic findings: 0.

SHA-256:
- PCB: `4eaaace22a321bbe30ee69dd5a4a62bd7e5b4d2112c8d7f6041a17a2cf00e99c`
- Schematic: `05e2f122ebe6eba134ada10c132b145ec6fd07dd3119cbcad928a12cb5b5fd5b`
- DESIGN.md: `384e9e6ec9248b54b497defa812f35fa64ce5416abbc1086e61172a76bf43222`

The 69 `not_in_the_set` entries are PCBKit parts-catalogue/MPN coverage gaps, not electrical errors. The SW21 contact pairing and pad mapping are now reflected in the clean semantic check. H1–H4 remain intentional mechanical board-only features and must be handled explicitly in the manufacturing BOM path. The 0.25 mm minimum-clearance requirement remains documented; this run did not independently rerun workstation KiCad library portability.

## Manufacturing candidate
Reviewed the latest local through-hole factory candidate under `audit_20261225_0513/factory_tht/`:
- 12 Gerber/drill/job outputs in the ZIP.
- 112 electrical references in 81 grouped BOM rows.
- 116 placement rows: 113 top, 3 bottom.
- 42 rows transformed to known factory footprints; 74 remain at KiCad footprint positions and need visual factory-preview review.
- Factory metadata blocks on H1–H4 being on the PCB but absent from the electrical BOM.
- R3 (C1371014) and DS1–DS8 (C6671987) were reported zero stock in that factory data snapshot.
- Many through-hole components have no factory number and must be manually sourced/fitted.

No `--quote`, upload, order or fabrication submission was made. The candidate files were not promoted to the release package. The older committed 109-reference placement file is not a replacement for this 116-row candidate.

## Enclosure
The separate case project still has PCB hash `dff3cb57e2b802e8406860777159d956a0a90a91e26515cee066771a7b2f798f`, which differs from the active PCB above. Python `build123d` 0.15.0 is installed, but `OCP` and CadQuery are unavailable. No current-board STEP/STL/GLB was generated; historical enclosure outputs remain unqualified against the active PCB.

## Procurement refresh
- Exact Kingbright SC56-11EWA remains the selected display MPN. Element14 Singapore's surfaced listing reports S$2.650 ex-GST / S$2.8885 incl-GST at 1+, S$2.170 / S$2.3653 at 10+, and 430 listed stock (public snapshot, not reserved). Eight at the 1+ tier: S$23.108 incl-GST before delivery; ten at the 10+ tier: S$23.653 incl-GST before delivery. DigiKey lists the same MPN at S$3.62 ex-VAT and 9,748 stock; Mouser lists S$3.45 and 1,220 stock. Sources: https://sg.element14.com/kingbright/sc56-11ewa/display-seven-segment-19-05mm/dp/1142441 ; https://www.digikey.sg/en/products/detail/kingbright/SC56-11EWA/2163728 ; https://www.mouser.sg/en/ProductDetail/Kingbright/SC56-11EWA .
- Yuzu's custom-keycap page still prices under-45u custom 1U caps at US$1.10/u, so 20 = US$22 base. Custom profile/colour/legends and photo approval are supported; its shipping page says US$15 to most destinations, with exact Singapore shipping at checkout and possible import fees. KAM remains the preferred uniform-profile candidate; exact proof and installed clearance are pending. Sources: https://yuzukeycaps.com/custom-keycaps ; https://yuzukeycaps.com/guides/orders/shipping .
- U5 TruConnect 22-1727 remains drawing-qualified only: £1.12 each at 5+ ex-VAT, MOQ five, supplier snapshot six stock. Body-height clearance, physical sample fit and Singapore landed cost remain unverified. Do not approve purchase or overwrite the E-TEC comparison yet.
- No exact regulated 8 V DC, >=1 A, centre-positive, 5.5 mm OD x 2.00 mm ID adapter SKU was verified. Continue current-limited 8.0 V bench-supply bring-up; reject 2.1 mm and 2.5 mm plugs.

## Records and next gates
No electrical source, BOM quantities, order lists, inventory rows, workbook, release Gerbers or enclosure outputs were changed. Reconcile H1–H4 as mechanical-only manufacturing entries without altering electrical BOM semantics; inspect 74 placements; resolve R3/display manual sourcing versus factory assembly; physically verify U5; obtain Yuzu artwork proof and measure keycap clearance; qualify adapter; restore OCP and rebase/validate the enclosure; then reconcile the purchasing workbook and all lists.

No orders, payments, quote uploads, paid prints or fabrication submissions. **Release remains HOLD.**
