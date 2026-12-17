# Rev P active-root verification and placement audit — 17 December 2026, 15:13 SGT

## Source identity
- Repository: `vanderhorstconsultancy/6502-trainings-system-`, branch `main`.
- Verified GitHub HEAD before this audit: `8171b5b9477d3971deb05f993c587f97f7025f4d` (2026-12-17 07:24:43 +08:00).
- PCBKit project: `pvooy7m2oxmlqdp6v`.
- Active root PCB SHA-256: `dff3cb57e2b802e8406860777159d956a0a90a91e26515cee066771a7b2f798f`.
- Active root schematic SHA-256: `e6393636eb9bfc07950441f93089445abc416f66726ce607cb98021238dd0427`.
- The PCBKit workspace is not a Git checkout. The two active design-file hashes match the corresponding source snapshot in the current project context; this report does not claim that every PCBKit-side document is already synchronized with GitHub.

## Fresh KiCad checks
Ran KiCad CLI against `board.kicad_pcb` and `board.kicad_sch` in the active PCBKit project.
- PCB DRC: 22 warnings, 0 unconnected pads, 0 footprint errors. All 22 warnings are `lib_footprint_issues`: custom `parts` footprint library is not enabled in the headless KiCad configuration. No DRC errors were reported.
- Schematic ERC: 23 warnings, 0 errors. Warnings are local footprint-link configuration warnings for the custom `parts` library (one symbol also has an empty library nickname).
- Project guard script: PASS (two copper layers, 240 × 200 mm outline, clock, EEPROM write-protect, power path, TTL UART and 40 passive/fuse through-hole-pad checks).
- Schematic/PCB connected-pad parity: PASS; 112 schematic components, 116 PCB footprints, 542 connected schematic pins, 34 explicit NC pins, 610 PCB pads, 0 shared-pad net mismatches. Four additional PCB footprints are intentional mounting holes.
- Power-budget script: modelled 5 V load 294 mA. At 9 V input, estimated U10 dissipation 1.04 W and junction temperature 68.2 °C at 40 °C ambient under stated assumptions. At 12 V, estimated 1.93 W and 92.0 °C. These are estimates, not measurements; 9 V remains a thermal validation case, not a blanket adapter approval.

## Fresh placement export and discrepancy
Exported position data from the active PCB using KiCad CLI (`kicad-cli pcb export pos`, CSV, mm, both sides).
- Active PCB: 112 populated footprints: 109 top-side and 3 bottom-side.
- Bottom-side references: C14, C31, C32.
- Existing `manufacturing/PICKPLACE_ALL_FRONT.csv`: 113 rows, all marked top; contains obsolete references D2, J2, L1, R1, R2, SW22 and omits current references C31, C32, J4, JP1, R11 (plus the active bottom-side placement C14 is not represented as a bottom placement).
- Existing `manufacturing/PICKPLACE_SMD_FRONT.csv`: 5 rows (D1, D3, J2, U10, Y1); it is not a reliable current SMD placement file and includes obsolete J2.
- Therefore both existing placement exports are stale and MUST NOT be supplied to an assembly house. The board's current design remains suitable for bare-board review only; regenerate and validate front/back assembly outputs from the current board after confirming the factory's required format and classifying actual assembly technology.

## Mechanical check
Fresh PCBKit enclosure check on `board.kicad_pcb`: ALL 36 CHECKS PASS.
- Board 240 × 200 × 1.6 mm; four mounting holes at (6,6), (229,6), (6,194), (229,194) mm.
- Base 245.7 × 205.7 × 14.1 mm; top 250 × 210 × 40 mm; both fit 256 × 256 × 256 mm printer envelope.
- 135 board solids modelled; 10 enclosure/hardware placements; no overlaps.
- Minimum top-to-heatsink clearance 2.50 mm; barrel jack clearance and 1U MX keycap envelope pass; ZIF, display, connectors and M3 inserts/screws pass.
- CAD result only; physical print, fit and thermal test remain mandatory.

## Procurement snapshot (17 Dec 2026)
- U5 E-TEC LOP-624-S083-95: 24-pin, 2.54 mm pitch, 15.24 mm row spacing, through-hole turned-pin socket. RS Singapore listing reports unavailable. Enrgtech listing shows tube quantity 18 at £5.05 each (£90.90 ex VAT); not economical for one prototype. No substitute approved.
- Blank 20-key XDA PBT 1U set: Lazada search result shows S$4.63 for one listing and S$6.21 for another; verify exact seller, shipping, quantity and MX cross-stem compatibility before purchase. This is a fit-test option only; custom legends 0–9, A–F, R/G/S/X still need application/printing.
- No verified Singapore adapter SKU found for regulated 8 V DC, >=1 A, centre-positive, exact 5.5 × 2.0 mm plug. Do not substitute 5.5 × 2.1 or 2.5 mm.

## Release disposition
- Enclosure CAD passes.
- Electrical connectivity/parity checks pass with custom-library configuration warnings.
- Existing placement exports are stale; assembly placement package is on hold.
- Thermal estimates and 5 V ripple remain prototype measurement gates; verify CPU/ACIA clocks, UART levels, keypad, MAX7219 and EEPROM CE/OE/WE timing/readback on the first assembled board.
- Do not place orders or describe the design as production-ready. Bare-board fabrication still requires factory preview and the user's procurement choices.
