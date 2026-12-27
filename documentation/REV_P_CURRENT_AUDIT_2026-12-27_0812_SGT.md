# Rev P engineering verification — 27 December 2026, 08:12 SGT

## Starting point and current GitHub state
- Reopened repository `vanderhorstconsultancy/6502-trainings-system-`, branch `main`; latest commit at start of this run was `f5687c20092d7f1de18e5acbb9e8e143c9f67565`.
- Reopened PCBKit electrical project `pvooy7m2oxmlqdp6v` and enclosure project `pd3g6keqbojt7i36j`; read both saved project statuses before checks.
- The GitHub file `purchasing/6502_RevP_Order_and_Inventory.xlsx` exists on `main` (binary workbook fetched; Git blob `deb84f7c74b09a8c5cf0ab2bf2c8d4861125a0f0`). It must not be described as absent. Its canonical relationship to the other release copies and supplier CSVs has not yet been reconciled in this run.
- Existing `purchasing/PRICE_CHECK_2026-12-27.md` is present (blob `cdcad810afcb2c983128a344d3444301f7c38949`).

## Active schematic and PCB
- Recomputed active PCBKit source SHA-256:
  - `board.kicad_pcb`: `b3192b4f94b8a2668e24fae9b9d55e2ff1f2d84f5d1ee61320d606884d0c42d1`
  - `board.kicad_sch`: `bf033066faba014465c290d1facb69e90345a60f03bc9e676d98d172c6c877a8`
- PCBKit native `pcbkit check board.kicad_sch board.kicad_pcb --json --all`: exit 0, 0 semantic errors, 0 native warnings. It reports 68 parts-set coverage notices; these are sourcing/library coverage notices, not DRC violations. Y2 has no exact MPN.
- KiCad CLI 10.0.9, explicit root files: DRC found 22 violations, 0 unconnected items, 0 footprint errors; ERC found 23 warnings and 0 errors. The findings remain project-local footprint-library/link configuration warnings. These are not clean DRC/ERC sign-off; do not suppress or dismiss them.
- Electrical source hashes are unchanged; no schematic, PCB, footprint, Gerber or BOM edit was made.

## J1 — Same Sky PJ-202AH
- Current PCB footprint is `parts:BarrelJack_Pin2mm_PJ-202AH`. It is present in the active board.
- Manufacturer's current [PJ-202AH datasheet](https://www.sameskydevices.com/product/resource/pj-202ah.pdf), rev 1.05 dated 24 July 2025, specifies a Ø2.0 mm jack centre pin, standard Ø5.5 mm mating-plug outside diameter, 5 A / 24 V rating and a recommended PCB layout.
- Footprint pad-centre pattern agrees with the published layout after board rotation. Existing oval drills (1.6 × 1.0 mm, 1.6 × 1.0 mm, 1.0 × 1.6 mm) are not yet qualified as the manufacturer's recommended elongated plated slots. No native CAD overlay or physical sample measurement was completed.
- Keep the footprint unchanged. Do not submit the board for fabrication until J1 slot geometry is resolved. DigiKey's [Singapore listing](https://www.digikey.sg/en/products/detail/same-sky-formerly-cui-devices/PJ-202AH/408450) identifies the common 5.5 × 2.1 mm mating standard and actual 2.0 mm centre contact; listing showed a 17-week manufacturer lead time, so stock snapshot is not a delivery commitment.

## Enclosure manufacturing files
- Rechecked `enclosure/out_active_20261227/manifest.json` and `report.json` in the enclosure PCBKit project.
- Manifest source board hash equals active PCB SHA-256 above. Process material is PETG; bed is 256 × 256 × 256 mm.
- Geometry report: 28 findings, 28 passed, 0 failed. Eight critical exports were present and hashed: base/top STEP, GLB, STL and two 3MF plates. This verifies saved CAD exports and report integrity, not a physical print or fit.
- Base 245.8 × 205.8 × 14.1 mm; top 249.4 × 209.4 × 40.0 mm. Physical print, tolerance, heatsink and insert fit remain open. Earlier U10 thermal model warning (91.8 °C at 50 °C ambient) still requires measurement. PETG versus the older ASA archive remains undecided.

## Current public sourcing observations
- Adapter: [AMPUL AM4262](https://ampul.eu/en/module/producttopdf/view?id_product=3857) listing identifies 8 V DC, 1 A, centre-positive, 5.5 × 2.1 mm plug and €5.86 excl. VAT. It does not publish output tolerance or ripple/noise on the product page. Singapore delivery/landed cost and locally applicable safety documentation were not established. Candidate only; do not buy or treat nominal plug marking as physical fit proof.
- Keycaps: [Yuzu custom keycaps](https://yuzukeycaps.com/custom-keycaps) currently states below 45u at US$1.10/u, so 20 × 1U = US$22 before shipping. It supports custom legends and selectable profiles, made-to-order production up to 9 working days and photo approval before dispatch. [Shipping page](https://yuzukeycaps.com/guides/orders/shipping) states US$15 to most countries and Singapore usually under a week after dispatch; the exact Singapore checkout amount must still be checked. KAM is the preferred profile, but the exact 20-key proof, MX cross fit and installed enclosure clearance are not approved.
- [CHERRY MX2A-11NW supplier observations](../purchasing/PRICE_CHECK_2026-12-27.md) are still dated listing snapshots, not reserved stock or checkout quotes.

## Purchasing consistency and release
- The current purchasing workbook exists on GitHub, but this run did not materialise and compare every workbook copy or reconcile all BOM/order/inventory quantities. No workbook, BOM, order list, inventory or supplier CSV was modified.
- GitHub's current KiCad source archive remains to be refreshed from the active PCBKit source and verified as an archive; do not use older archived Gerbers/placement files for an order.
- Disposition remains **ENGINEERING CANDIDATE — FABRICATION HOLD**.
- Outstanding gates: J1 plated-slot CAD/sample qualification; clean configured-library DRC/ERC; refresh and verify GitHub KiCad source archive/manufacturing outputs; canonical workbook/order-list reconciliation; qualify adapter output/safety and Singapore landed price; approve keycap proof/fit; decide PETG/ASA; physical enclosure, thermal and first-article electrical tests.
- No purchase, payment, factory submission, paid print or irreversible external change was made.
