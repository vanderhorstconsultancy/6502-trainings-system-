# Rev P scheduled verification — 27 December 2026, 03:11 SGT

## Baseline checked first
- GitHub repository: `vanderhorstconsultancy/6502-trainings-system-`, default branch `main`.
- Verified branch head before this run: `ed5103b9dd0f1ca8c54ccdecab434a14ab59e883` (commit search, descending committer date).
- PCBKit authoritative electrical project: `pvooy7m2oxmlqdp6v` — “6502 Hexadecimal Microcomputer Trainer — Single Board Rev P”.
- PCBKit enclosure project: `pd3g6keqbojt7i36j`; its saved status explicitly says its board snapshots do not match the active electrical PCB.
- No live PCBKit editor was connected; inspection used saved project files and sandbox checks.

## Active electrical source and fresh KiCad checks
- Active PCB SHA-256: `b3192b4f94b8a2668e24fae9b9d55e2ff1f2d84f5d1ee61320d606884d0c42d1`.
- Active schematic SHA-256: `bf033066faba014465c290d1facb69e90345a60f03bc9e676d98d172c6c877a8`.
- KiCad CLI DRC: 22 reported violations, all `lib_footprint_issues`: local footprint library `parts` is not enabled in this sandbox configuration. Report states 0 unconnected pads and 0 footprint errors.
- KiCad CLI ERC: 23 warnings, 0 errors. All 23 are `footprint_link_issues` because the same local `parts` footprint library is not included in this sandbox's library configuration.
- These are environment/library-resolution warnings, not 22 demonstrated copper-clearance violations or 23 demonstrated electrical connectivity errors. They still need a clean configured-workstation run before release.
- Source hashes are unchanged; no schematic, PCB or footprint edits were made.

## BOM and factory-output reality check
- Active `manufacturing/BOM.csv`: 112 data rows (113 including header).
- Active `manufacturing/PROCUREMENT_ADDENDUM.csv`: 6 data rows (7 including header).
- `manufacturing/BOM_missing_MPN.csv` exists, but Y2 is explicitly described in the active BOM as a user-owned 1.000 MHz TTL CPU oscillator with exact MPN not recorded. This is an inventory identity gap, not proof that a purchase is needed.
- The latest located factory snapshot is `audit_20261225_2219/factory_tht/bom.csv` (81 data rows). This is a prior dry-run artifact, not a newly generated factory package in this run. Do not treat it as an order-ready pick list.
- The active root has no canonical current XLSX workbook. Older workbooks and supplier/inventory lists are under archived `old-disk` trees; they were not selected or overwritten because their lineage and reconciliation are not established.

## Enclosure and thermal risk
- Separate enclosure project `pd3g6keqbojt7i36j` still uses board snapshots with hashes `dff3cb57…` and `4eaaace2…`, not the active PCB hash above. Its STEP/GLB/STL/3MF outputs are not qualified against current Rev P.
- Its own saved check notes report a still-air thermal model at 50 °C ambient with U10 board hotspot 91.8 °C against an 85 °C model limit, heatsink envelope 90 °C, and PETG base 63 °C against a 70 °C reference. These are model outputs, not measurements, and remain a physical prototype risk.
- No enclosure rebase or print was performed.

## Sourcing snapshot checked this run
- CHERRY `MX2A-11NW` remains the 5-pin PCB-mount version. Mouser Singapore search result showed 2,295 listed stock and S$2.30 each at quantity 1; DigiKey Singapore showed 1,213 listed stock and S$2.40 each before VAT. These are dated public listing snapshots, not reserved stock or delivered quotes. Sources: https://www.mouser.sg/en/ProductDetail/CHERRY/MX2A-11NW and https://www.digikey.sg/en/products/detail/cherry-americas-llc/MX2A-11NW/21738444.
- Local Ktechs listing showed S$5.50 each, with optional lubrication/filming services; not directly price-equivalent to unmodified distributor stock. Source: https://ktechs.store/products/cherry-mx2a-11nw-lubed-blacks.
- The current public listing data are stale/dated (Mouser crawled about three months ago, DigiKey about two months ago); reconfirm checkout pricing and stock before purchasing.
- Adapter AM4262 remains only a nominal voltage/plug candidate; regulation, ripple, safety certification and Singapore landed cost are not qualified.
- Yuzu 20-key custom set remains provisional; legend proof, MX stem compatibility, profile and installed enclosure clearance are not approved.

## Disposition
**FABRICATION HOLD — first-prototype engineering candidate only.**

No project source files, BOM quantities, order lists, workbook, enclosure, Gerbers or placement files were changed. No order, payment, supplier reservation, factory submission or print job was made.

Next safe work: (1) run KiCad with the project-local `parts` library configured and archive the clean DRC/ERC outputs; (2) obtain/measure J1 slot geometry; (3) establish the authoritative workbook from source BOM and current supplier evidence; (4) rebase enclosure from the exact active PCB and rerun fit/thermal checks; (5) confirm Y2's actual marking/MPN and perform adapter/keycap physical qualification.
