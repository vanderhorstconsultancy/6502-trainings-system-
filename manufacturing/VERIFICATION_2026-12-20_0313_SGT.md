# Rev P live verification and enclosure reconciliation — 20 December 2026, 03:13 SGT

This report records a fresh live inspection of the PCBKit projects and a new KiCad CLI/export run. It is evidence of the current prototype candidate only, not production approval.

## Authoritative project and source identity

- Authoritative single-board project: PCBKit `pvooy7m2oxmlqdp6v`.
- Active schematic SHA-256: `e6393636eb9bfc07950441f93089445abc416f66726ce607cb98021238dd0427`.
- Active PCB SHA-256: `dff3cb57e2b802e8406860777159d956a0a90a91e26515cee066771a7b2f798f`.
- Nominal board edge bounding box: 240.0 × 200.0 mm (KiCad bounding box includes 0.05 mm expansion on each side).
- PCB contains 116 footprints, 3,667 track objects and two copper zones.

## Fresh KiCad 10 verification

- ERC: 0 errors, 23 warnings.
- DRC: 0 unconnected items, 0 footprint errors, 22 warnings.
- All current warnings are project-specific `parts` footprint-library lookup/link warnings in the CLI environment. The project-local `fp-lib-table` and `parts.pretty` exist, but the temporary global table test did not clear the warnings. R11's schematic Footprint field has no library nickname. These warnings are not silently waived; target-machine/library configuration and R11 link remain open.
- The source checks returned exit code 0; this does not mean there were zero warnings.

## Manufacturing export smoke test

A fresh export from the active PCB succeeded into a temporary directory (not into release output):
- Gerbers: F.Cu, B.Cu, F/B solder mask, F/B silkscreen and Edge.Cuts.
- Excellon drill file and Gerber job file.
- No factory CAM preview was generated. No PCB order is approved.

Current manufacturing records in the authoritative project:
- `manufacturing/BOM.csv`: 112 data rows.
- `manufacturing/BOM_missing_MPN.csv`: header only, zero missing-MPN rows.
- `manufacturing/PICKPLACE_ALL_FRONT.csv`: 109 top-side rows.
- `manufacturing/PICKPLACE_SMD_FRONT.csv`: header only, zero SMD rows.
- No XLSX/XLSM/ODS workbook or inventory/order workbook was present in this PCBKit sandbox. This is not proof that no workbook exists elsewhere; reconcile the repository/Library copy before changing purchasing records.

## Separate enclosure project is not matched to current source

The enclosure project `pd3g6keqbojt7i36j` was opened and its saved CAD output inspected. Its source hashes differ from the authoritative project:
- Enclosure-copy schematic: `fa03841cb660ebbfe56d6220f3287d30bc4998961af4bae1a659331967e943a8`.
- Enclosure-copy PCB: `01cd41643370f6a4a286f2431d9a3ea375294c16e1516f943afff399691397d5`.

Its saved `out/report.json` / `out/build.json` record 28 checks passed, not the 35 claimed by the older summary. The saved geometry is base 245.8 × 205.8 × 14.1 mm and top 249.4 × 209.4 × 40.0 mm; both fit its recorded 256 mm bed. This result applies only to that separate board copy. Rebase it against the authoritative source and rerun checks before printing or ordering.

Its saved thermal model warns of a 91.8 °C U10 board hotspot against an 85 °C model limit, 90 °C heatsink envelope and 63 °C PETG base against a 70 °C reference. These are model values, not measurements. Physical thermal validation is required.

## Current supplier evidence

### U5 socket
- E-TEC LOP-624-S083-95 remains the exact preferred 24-way turned-pin socket; E-TEC data lists 15.24 mm row spacing and 0.8 mm PCB holes.
- RS Singapore reports unavailable and intended range removal: https://sg.rs-online.com/web/p/dil-sockets/6154967
- Enrgtech lists £5.05 each in a tube of 18 (£90.90 ex VAT), but says pre-order / ask for lead time; its US page says it is not currently in stock: https://www.enrgtech.co.uk/product/dil-sockets/ET14136318/LOP-624-S083-95
- Keep U5 on HOLD; no confirmed Singapore landed quotation.

### Power adapter
- Required: regulated 8 V DC, at least 1 A, centre-positive, exact 5.5 mm OD × 2.0 mm ID plug for PJ-102A.
- Ampul lists 8 V / 1 A / centre-positive at €5.85, but its plug is 5.5 × 2.1 mm, so it is not approved: https://ampul.eu/en/adapter-power-supply/3857-power-supply-socket-8v-1a-55x21mm
- Jex lists an 8 V / 1 A / 2.1 mm option at US$4.94 but out of stock: https://www.jex-electronics.com/pa8v1a.html
- Continue first bring-up on a current-limited 8.0 V bench supply; do not substitute 2.1 mm or 2.5 mm plugs, or 9/12 V supplies.

### Keycaps
- Yuzu's current custom page lists US$1.10 per 1U below 45U; 20 keys = US$22. PBS adds US$0.10 per unit, so 20 PBS keys = US$24: https://yuzukeycaps.com/custom-keycaps
- Shipping page lists US$15 to most destinations, says Singapore usually arrives in under a week after dispatch, and states import fees may apply: https://yuzukeycaps.com/guides/orders/shipping
- Indicative totals: Cherry profile US$37 incl. typical shipping; PBS US$39. Actual checkout/shipping/tax and final art remain unconfirmed.
- Conventional MX-cross keycaps are described as fitting mainstream MX switches; the user's 20 legends remain `0–9, A–F, R, G, S, X`. Cherry is the conservative profile candidate, not yet approved or physically validated.

## Record changes and release disposition

- Updated the authoritative PCBKit `manufacturing/RELEASE_STATUS.md` with this live verification record.
- Updated the separate enclosure project's `enclosure/CHECK_SUMMARY.md` with the 28-check / 40.0 mm top reconciliation and source-hash limitation.
- Updated PCBKit project status to keep the single-board project authoritative and the enclosure project explicitly unpromoted pending rebase.
- No schematic, PCB, Gerber release package, BOM quantity, pick-and-place, purchasing quantity, inventory ownership or workbook values were changed. Temporary Gerbers remain outside the project release tree.
- No orders, payments or irreversible external actions were made.

**Disposition: first-prototype candidate only. Not production-approved, not factory-preview-approved, and not ready for turnkey assembly.**
