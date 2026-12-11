# Rev P fresh active-root verification — 2026-12-11 19:19 SGT

## Scope
Reviewed GitHub main, then PCBKit project `pvooy7m2oxmlqdp6v` (6502 Hexadecimal Microcomputer Trainer — Single Board Rev P). Explicit active files: root `board.kicad_sch` and `board.kicad_pcb`; no archived candidate was selected. PCBKit workspace is separate from GitHub and is not a Git checkout.

## Fresh native KiCad checks
- Schematic syntax: no problems.
- Schematic ERC: zero violations.
- PCB syntax: no problems.
- PCB DRC: zero violations and nothing unconnected.
- Schematic/PCB comparison reports four PCB-only footprints H1–H4 at (6,194), (229,6), (6,6), (229,194) mm. These are the four intentional mounting holes; no electrical pad/net discrepancy was reported.
- Unlike the earlier 11 Dec 16:20 audit, the current checks report no local footprint-library warnings.

## Fresh active-root enclosure check
Explicit board argument: `board.kicad_pcb`.
- ALL 36 checks pass.
- Board 240.0 × 200.0 mm, 1.6 mm; four 3.2 mm mounting holes.
- ASA base: 245.7 × 205.7 × 14.1 mm; top: 250 × 210 × 40 mm. Both fit 256 × 256 × 256 mm printer envelope.
- 135 board solids have known heights; 10 enclosure parts checked; zero overlaps.
- Minimum top-to-Aavid 523002B00000G 13.6 °C/W heatsink gap: 2.50 mm.
- Display sightlines, ZIF lever, J3/J4/JP1 access, 1U keycap clearance, barrel-plug clearance, M3 inserts and M3 × 8 screws pass CAD checks.
- CAD only: physical fit, print tolerances, strength, impact and thermal performance are not certified.

## Fresh thermal and PDN models
- U10 L7805ABV board temperature: 93.2 °C at 50 °C still-air assumption; model reference 85 °C; estimated regulator dissipation 1.13 W. Junction temperature is hotter than the board and is not established by this board-temperature result.
- +5 V peak at MAX7219 U6: 3.2 Ω at 37.6 MHz versus 1.64 Ω target (1.9×); modelled 152 mA step corresponds to 487 mV.
- The sampled +5 V value at 100 MHz is 2.32 Ω; this is not the 37.6 MHz peak.
- These are model outputs based on assumed loads and boundary conditions, not physical measurements. User has accepted the existing PDN concern for first-prototype evaluation; measure ripple at U6 under full display load. Measure regulator/heatsink/PCB/case temperatures with the intended 8 V input.

## Fresh manufacturing export
PCBKit KiCad export:
https://pcbkit.io/api/downloads/7e86e6fb-6b4e-456c-9395-4dce47cd0dc1/board-fab.zip
Temporary link, expected available for about one week.
- 2 copper layers, 240.0 × 200.0 mm, closed outline, 10 Gerbers.
- 1,012 plated holes (3 slots); 64 non-plated holes.
- 112 placements (109 top, 3 bottom); 81 grouped BOM lines; 112 parts from schematic.
- 46/112 parts have no JLCPCB/LCSC part number. This is bare-board fabrication plus manual sourcing, not turnkey assembly.
- Factory placement/rotation preview remains a mandatory manual inspection before ordering.

## Purchasing review
Purchasing directory contains:
- `Full_BOM_with_Sourcing.csv`
- `Inventory_Checklist.csv`
- `Supplier_Order_List.csv`
- `Mouser_Order_Search.csv`
- `Other_Suppliers_Order.csv`
- `6502_RevP_Order_and_Inventory.xlsx`
- price-check notes dated 7 Dec 2026.
No BOM, inventory, supplier CSV or workbook was changed: no new exact adapter or keycap product has been verified sufficiently to add as a purchase line.

### Keycap research
- Legends remain exactly 0–9, A–F, R, G, S, X in the confirmed 4 × 5 arrangement.
- Growerks Singapore advertises 2D-printed logo/name keycaps from S$1–2 each, but its page does not confirm a small batch of twenty individual 1U MX-cross caps or quote the actual job. Treat as a quotation lead, not a selected part: https://growerks.com.sg/custom-clickers-keycaps-singapore/
- A Carousell listing advertises custom XDA 1U printed keycaps at S$4.50 first key and S$2.80 each additional key (indicative 20-key arithmetic S$57.70 before shipping), but listing is marked Reserved and is not a current confirmed offer: https://www.carousell.sg/p/custom-keycap-printing-1162107184/
- No cap set is approved for purchase.

### Adapter research
- J1 remains CUI PJ-102A: 5.5 mm OD / 2.0 mm ID, centre-positive.
- Required external supply: regulated 8 V DC, at least 1 A, centre-positive, exact 5.5 × 2.0 mm plug. No current Singapore listing reviewed in this run verified all requirements together.
- RS Singapore's surfaced adapter listings mainly specify 2.1 mm plugs and other voltages; do not substitute them without checking connector fit and board thermal/headroom implications: https://sg.rs-online.com/web/c/power-supplies-transformers/power-supplies/ac-dc-adapters/

## Documentation and release disposition
- GitHub README was refreshed to reflect this 11 Dec active-root check and point to this report.
- The separate PCBKit root README remains stale (9 V / 111 °C / 2.52 Ω historical figures) and must be reconciled in that workspace; PCBKit is not a Git checkout, so no GitHub push can synchronise it automatically.
- GitHub `REV_P_STATUS.md` still contains older PDN wording (2.52 Ω at 100 MHz) in its historical/follow-up sections; this audit and the updated README give the current peak and distinguish the 100 MHz sample. Reconcile the status file in a deliberate documentation pass.
- No schematic, PCB, BOM, workbook, order list, inventory record or release disposition was changed.

## Release disposition
First-prototype bare-board candidate only; not production-approved. Outstanding: exact regulated 8 V adapter; exact 20 × 1U MX-cross keycap set and delivered quote; 46 assembly part numbers if turnkey assembly is desired; factory placement preview; physical clock/UART/keypad/display/EEPROM timing and readback, 5 V ripple, regulator/heatsink/case temperature and printed-case fit tests. No order, payment or irreversible external action was made.
