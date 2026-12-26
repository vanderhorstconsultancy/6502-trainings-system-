# Rev P scheduled verification — 26 December 2026, 18:20 SGT

## Active source re-opened and checked

Authoritative PCBKit project: `pvooy7m2oxmlqdp6v` (Single Board Rev P).

SHA-256 values read directly from the active root:
- PCB: `b3192b4f94b8a2668e24fae9b9d55e2ff1f2d84f5d1ee61320d606884d0c42d1`
- Schematic: `bf033066faba014465c290d1facb69e90345a60f03bc9e676d98d172c6c877a8`
- DESIGN: `b677a7334068ff9997dbfb5cfcf7edcb28415aae65fd669aca5ee5d7657bf580`

Fresh `pcbkit check board.kicad_sch board.kicad_pcb --json --all`:
- 0 semantic errors.
- 4 warnings, all intentional board-only H1–H4 mounting-hole footprints.
- Exactly 68 component/MPN records are not represented in the local parts set. This is a library/factory-manifest coverage issue; it is not an assertion that 68 components lack manufacturer numbers or cannot be bought.

Fresh KiCad CLI 10.0.9:
- PCB DRC: 22 violations, all `parts` footprint-library configuration warnings; 0 unconnected pads and 0 footprint errors.
- Schematic ERC: 23 warnings, all `parts` footprint-library link warnings; 0 errors.
- Configure the local `parts` library before treating this as a clean target-workstation sign-off.

## Procurement consistency finding

The live project currently contains `manufacturing/BOM.csv` with 112 data rows. `manufacturing/BOM_missing_MPN.csv` contains only its header (zero data rows), while the PCBKit checker independently reports 68 entries absent from the local parts set. These are different tests: the zero-row CSV does not mean local parts-set coverage is complete. Do not use that CSV as the missing-library worklist.

The live project root contains `manufacturing/PROCUREMENT_ADDENDUM.csv` (5 data rows) and `manufacturing/RELEASE_STATUS.md`, whose heading still says 25 Dec 23:11 SGT. Current workbook and inventory/order spreadsheets are not in the active project's manufacturing root; several dated/undated workbook copies are under old-disk archives and their canonical relationship is unresolved. No workbook or purchasing quantities were changed.

## Enclosure

The separate PCBKit enclosure project `pd3g6keqbojt7i36j` was inspected. Its output manifest identifies PETG and its board hash `dff3cb57e2b802e8406860777159d956a0a90a91e26515cee066771a7b2f798f`, not the active PCB hash above. Its saved 28/28 geometry checks apply only to that older board. Its thermal report shows 91.8 °C at the U10 board hotspot against an 85 °C model reference, 90 °C at the heatsink envelope and 63 °C at the PETG base. These are model outputs, not measurements. Existing enclosure outputs remain not approved for printing; rebase and rerun geometry and thermal analysis from the exact active PCB before release.

## Current public adapter and keycap facts

- AMPUL AM4262 product information confirms 8 V DC, 1 A, centre-positive, 5.5 × 2.1 mm plug. The current product page search result shows €5.86 ex-VAT and shipping from €9.06 for the displayed destination; this is not a Singapore delivered quote. Output regulation/ripple, applicable electrical safety compliance and Singapore landed cost remain unverified. It is a dimensionally compatible candidate only. Keep initial power-up on a current-limited 8.0 V bench supply. Product facts: https://ampul.eu/en/module/producttopdf/view?id_product=3857 and https://ampul.eu/sv/natadaptrar/3857-natadapter-8-v-1-a-5-5-x-2-1-mm
- Yuzu's current custom-keycap page lists US$1.10 per 1u for sets under 45u, making 20 custom 1u keys US$22 base; PBS is +US$0.10/u. Its shipping page says US$15 to most destinations, Singapore usually under a week after dispatch, with actual price determined at checkout and possible import charges outside the listed prepaid-duty countries. Custom production can take up to 9 working days and photo approval occurs before shipping. KAM remains a profile candidate, not a mechanical approval. Confirm exact legends, stem fit, travel and enclosure clearance before order. Sources: https://yuzukeycaps.com/custom-keycaps and https://yuzukeycaps.com/guides/orders/shipping

## Disposition

**FABRICATION HOLD — first-prototype candidate only, not production-approved.**

Outstanding: J1 official CAD/physical plated-slot qualification; local parts-set mapping for 68 entries; library configuration and clean target-workstation KiCad checks; enclosure rebase and thermal re-evaluation; factory placement review; canonical workbook/order/inventory reconciliation; adapter electrical/safety/landed-cost qualification; keycap proof and physical fit; first-article electrical and thermal measurements.

No PCB, schematic, footprint, BOM quantity, workbook, order list, inventory quantity, Gerber, enclosure geometry or factory file was changed. No purchase, payment, factory upload or paid print was made.
