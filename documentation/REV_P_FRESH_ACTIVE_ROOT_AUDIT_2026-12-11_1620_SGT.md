# Rev P fresh active-root verification — 2026-12-11 16:20 SGT

## Scope and immutable design baseline
Reviewed GitHub main and PCBKit project `pvooy7m2oxmlqdp6v` (6502 Hexadecimal Microcomputer Trainer — Single Board Rev P). PCBKit project is a separate workspace, not a Git checkout. Explicit active files: root `board.kicad_sch` and `board.kicad_pcb`; archived experiments were not selected.

SHA-256:
- `board.kicad_sch`: `e6393636eb9bfc07950441f93089445abc416f66726ce607cb98021238dd0427`
- `board.kicad_pcb`: `dff3cb57e2b802e8406860777159d956a0a90a91e26515cee066771a7b2f798f`

## Fresh KiCad 10.0.8 checks
- Schematic ERC: 23 warnings, 0 errors. All 23 are footprint-link configuration warnings because local footprint library `parts` is not enabled in the sandbox configuration; R11 also reports an empty library nickname. No electrical ERC errors.
- PCB DRC: 22 warnings, 0 unconnected pads, 0 footprint errors. All 22 are local footprint-library configuration warnings for `parts` not enabled in this KiCad configuration. No geometric/electrical DRC violations were reported.
- The ERC command exceeded the sandbox's 20-second command window after writing its complete report; the saved report records 0 errors. PCB DRC completed and saved its report with 0 unconnected pads.
- These results do not mean warning-free configuration; enable/map the local `parts` library for a clean portable KiCad setup.

## Fresh enclosure check
Explicitly checked against `board.kicad_pcb` (not an arbitrary archived board): ALL 36 CHECKS PASS.
- Board 240.0 × 200.0 mm, 1.6 mm; four 3.2 mm mounting holes.
- ASA base 245.7 × 205.7 × 14.1 mm; top 250 × 210 × 40 mm; both fit 256 × 256 mm printer envelope.
- 135 board solids have known heights; 10 enclosure parts checked; zero overlaps.
- Minimum top-to-Aavid 523002B00000G heatsink clearance 2.50 mm.
- Displays, ZIF lever, connectors, barrel plug, 1U keycap clearance, M3 inserts and M3 × 8 screws pass CAD checks.
- CAD geometry only; no physical fit, strength, impact or print-tolerance certification.

## Fresh thermal and PDN analysis
- U10 L7805ABV board temperature: 93.2 °C at 50 °C still-air assumption; model reference limit 85 °C; estimated dissipation 1.13 W. Model says the outside of the Aavid heatsink reaches about 93 °C in this scenario. Junction temperature is not established by board temperature.
- +5 V peak at MAX7219 U6: 3.2 Ω at 37.6 MHz against 1.64 Ω target (1.9×); a modelled 152 mA step corresponds to 487 mV.
- Sampled curve separately gives +5 V 2.32 Ω at 100 MHz. Do not conflate the 100 MHz sample with the 37.6 MHz peak.
- These are models with assumed loads and thermal boundary conditions, not measured results. Physical thermal and oscilloscope ripple measurements remain mandatory first-article checks.

## Fresh manufacturing export
PCBKit KiCad export:
https://pcbkit.io/api/downloads/450ce895-1af6-4988-a050-557bc787c537/board-fab.zip
Temporary download link, expected available about one week.
- 2 copper layers; 240.0 × 200.0 mm; closed outline; 10 Gerbers.
- 1,012 plated holes (3 slots); 64 non-plated holes.
- 112 placements (109 top, 3 bottom); 81 grouped BOM lines; 112 parts from schematic.
- 46/112 parts lack JLCPCB/LCSC part numbers. Bare-board fabrication plus manual sourcing only; not turnkey assembly.
- Factory placement/rotation preview still requires manual inspection before any order.

## Purchasing and documentation
- Purchasing folder contains Full_BOM_with_Sourcing.csv, Inventory_Checklist.csv, Supplier_Order_List.csv, Mouser_Order_Search.csv, Other_Suppliers_Order.csv and workbook `6502_RevP_Order_and_Inventory.xlsx`. No purchasing file or workbook was modified in this audit.
- J1's required connector remains CUI PJ-102A, 5.5 mm OD / 2.0 mm ID, centre-positive; external regulated 8 V DC ≥1 A adapter SKU/price/stock still unresolved. Do not substitute a 2.1 mm plug.
- Key legends remain 0–9, A–F, R, G, S, X, arranged 4 × 5. Exact set/profile/delivered price remains unconfirmed.
- PCBKit root README is stale and contradicts the current root status/design: it still cites 9 V, 111 °C and 2.52 Ω at 100 MHz. Current root `REV_P_STATUS.md`, `DESIGN.md`, and this fresh analysis support preferred 8 V and the newer 93.2 °C / 3.2 Ω-at-37.6-MHz scenario. Reconcile that README before treating the separate PCBKit workspace as a consistent release pack.
- PCBKit workspace is not a Git repository. GitHub main is the versioned backup; no automatic sync is implied.

## Release disposition
First-prototype bare-board candidate only; not production-approved. No schematic, PCB, BOM, workbook, order list or release-status source was changed. No order, payment or irreversible external action was made. Outstanding: portable local footprint-library configuration; README reconciliation; exact adapter; exact 20 × 1U cap set; 46 assembly part numbers if turnkey assembly is desired; placement preview; physical clock/UART/keypad/display/EEPROM timing and readback, thermal and 5 V ripple tests.
