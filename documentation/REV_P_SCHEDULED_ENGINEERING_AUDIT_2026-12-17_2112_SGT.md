# Rev P scheduled engineering audit — 17 December 2026, 21:12 SGT

## Source review
- GitHub repository: `vanderhorstconsultancy/6502-trainings-system-`, branch `main`.
- Latest commit before this audit: `d7d298b27251c50e9519ac2e7c43c1f4490e4ca7`.
- Active PCBKit project: `pvooy7m2oxmlqdp6v` (Single Board Rev P).
- PCBKit project directory is not a Git checkout. No claim is made that its entire working tree is synchronized with GitHub.
- Active root files remain `board.kicad_pcb` and `board.kicad_sch`. Previously recorded SHA-256: PCB `dff3cb57e2b802e8406860777159d956a0a90a91e26515cee066771a7b2f798f`; schematic `e6393636eb9bfc07950441f93089445abc416f66726ce607cb98021238dd0427`.

## Fresh checks
- KiCad 10.0.8 PCB DRC on active root board: 0 unconnected items, 0 footprint errors, 22 warnings. The current report identifies custom `parts` footprint-library configuration warnings; no electrical DRC errors were reported.
- Schematic ERC command exceeded the 20-second execution limit in this run. The existing `board-erc.rpt` is dated 16 Dec 2026 09:25 and shows custom footprint-link warnings, but it is not a fresh ERC result. Do not describe this run as a fresh ERC pass.
- PCBKit's prior recorded schematic/PCB parity audit reported 542 connected pin nodes and zero shared-pad net mismatches; four extra PCB footprints H1–H4 are mechanical mounting holes.
- A fresh KiCad position export from the active PCB produced 112 unique populated references: 109 top and 3 bottom (C14, C31, C32), with no duplicate references.
- Compared every field (reference, value, package, X/Y position, rotation, side) against the current local placement CSVs: `PICKPLACE_ALL_FRONT.csv` exactly matches all 109 top-side records; `PICKPLACE_ALL_BACK.csv` exactly matches all 3 bottom-side records. Both SMD placement files are header-only; the active populated BOM/placement set is through-hole. This verifies positional CSV content against the current board, not a factory's import format or assembly technology classification.
- The four placement files are local to PCBKit; this audit does not claim they were committed to GitHub.

## Fresh thermal and power-integrity analysis
PCBKit normal-detail analysis was run against the active root PCB for heat and supply impedance:
- At 50 °C ambient in still air, board temperature directly under U10 (ST L7805ABV) is predicted at 93.2 °C, above the model's 85 °C board-under-part reference. U10 dissipates 1.13 W. The junction is hotter than the board under the package; modelled Aavid 523002B00000G heatsink outer surface peaks around 93 °C.
- Total modelled board dissipation is 2.83 W. These are simulation outputs, not measured temperatures; the thermal scenario assumes still air and a closed enclosure model.
- +5 V supply impedance at MAX7219 U6 peaks at 3.2 ohm around 37.6 MHz against a 1.64 ohm target (1.9×). A modelled 152 mA load step corresponds to about 487 mV. The nearest +5 V bypass capacitor is 152 mm from U6 (C18); C29's modelled effective resonance is about 50 MHz. Several other loads also have relatively distant nearest bypass capacitors.
- Thermal and PDN are significant OPEN prototype risks. Do not approve the first board for sustained full-load operation without measuring regulator/heatsink/case temperatures and +5 V ripple at maximum display load. Consider design changes only after reviewing the full electrical/placement constraints and rerunning checks.

## Current sourcing snapshot (fresh web search, 17 Dec 2026)
- Keycaps: Lazada result advertises a 20-piece blank XDA PBT 1U MX-compatible set at S$4.63 (another result S$6.21). Listing is only a fit-test candidate: exact seller stock, shipping, actual MX cross stem, keycap height/clearance and final legends 0–9, A–F, R/G/S/X are not physically verified.
- U5: E-TEC LOP-624-S083-95 remains dimensionally documented as 24-pin, 2.54 mm pitch, 15.24 mm row spacing, through-hole turned-pin, for 0.80 mm PCB holes. RS Singapore reports unavailable. Enrgtech shows tube quantity 18 at £5.05 each (£90.90 ex VAT). No economical single-piece qualified source; keep procurement HOLD and preserve the current drill.
- Adapter: no verified Singapore source found for the design requirement: regulated 8 V DC preferred, at least 1 A, centre-positive, exact 5.5 mm OD / 2.00 mm ID plug for CUI PJ-102A. Current Singapore catalogue results predominantly specify 5.5 × 2.1 mm or 2.5 mm plugs; those are not substitutes. 9 V is only a thermal/headroom validation case, not a blanket approval. Do not use 12 V as the normal input.

## Manufacturing and release
- Prior enclosure audit recorded 36/36 CAD checks passing, including the 256 mm printer envelope and 2.50 mm modelled heatsink clearance. Physical print fit, strength, tolerance, airflow and thermal performance remain untested.
- Current local placement CSVs are exact to a fresh board export, but Gerber/factory preview, drill/slot inspection, BOM-to-board reconciliation, rotation/import validation and first-article inspection remain release gates.
- No schematic, PCB, BOM, workbook, inventory or purchasing files were changed in this run. No order or payment was made.
- Disposition: first-prototype engineering candidate only; not manufacturing-approved. Required first-board tests include CPU/ACIA clocks, UART levels, keypad, all displays, EEPROM timing/readback, MAX7219 ripple, regulator/heatsink/case temperatures and physical enclosure fit.
