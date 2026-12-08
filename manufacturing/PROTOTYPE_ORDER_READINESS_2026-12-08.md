# 6502 Hex Trainer Rev P — first-prototype order readiness (8 Dec 2026)

**Disposition: prepare for one first-article PCB and one ASA case print; not a production release. No order or paid print job has been submitted.**

## Current source and verification
- Active KiCad source: PCBKit project `pvooy7m2oxmlqdp6v`, root `board.kicad_pcb` / `board.kicad_sch`; GitHub source archive refreshed 8 Dec 2026.
- Board: two copper layers, 240 × 200 mm, 1.6 mm board thickness; 112 schematic parts and 116 PCB footprints (four intentional mounting-hole footprints).
- KiCad 10 DRC: 0 errors, 0 unconnected pads and 0 footprint errors; 22 warnings are only that the custom `parts` footprint library is not enabled in the headless checker configuration.
- KiCad 10 ERC: 0 errors; 23 local footprint-link configuration warnings for the same custom-library setup.
- Schematic/PCB pad-net parity: 0 mismatches on shared connected pins; 34 explicit no-connect pins and four intentional mounting holes.
- Address decode test: PASS for all 65,536 addresses.
- Fresh PCBKit manufacturing export: 10 Gerber files, closed outline, 1,012 plated holes (including three slots), 64 non-plated holes, 112 placements (109 top / 3 bottom), 81 BOM lines. 46/112 parts have no JLCPCB/LCSC code, so this is not turnkey assembly.
- Current PCB fabrication ZIP (PCBKit download link, available for one week): https://pcbkit.io/api/downloads/7d6df705-d577-4c6f-84a4-9828af1f34f2/board-fab.zip
- PCBKit live project: https://pcbkit.io/p/pvooy7m2oxmlqdp6v

## Enclosure
- Current board-derived ASA case rebuilt; 36 mechanical checks passed, 0 failed.
- Base 245.8 × 205.8 × 14.1 mm; top 249.4 × 209.4 × 40.0 mm; each fits a 256 × 256 × 256 mm printer envelope.
- Display sight lines, ZIF access, connector access, barrel plug approach, MX 1U keycap envelope, four M3 heat-set inserts and four M3 × 8 screws all pass.
- Roof-to-heatsink CAD clearance is 2.50 mm. User explicitly accepts this clearance for the first prototype. Verify the actual heatsink/mounting hardware on the first assembly.
- Reassemble the case archive with `release/03_enclosure/reassemble_case.sh`; check `SHA256_2026-12-08.txt` after extraction.

## User decisions and prototype risks
- User accepts the modelled 5 V distribution concern for first-prototype evaluation; do not hold up the prototype solely for the 2.52 Ω / 100 MHz PDN model result. Measure 5 V ripple at MAX7219 U6 under full display load. This is not a production sign-off.
- User accepts the 2.50 mm heatsink clearance for the first prototype; no further CAD clearance redesign requested. Measure regulator/heatsink temperature during bring-up.
- Confirmed 4×5 keypad legends: `0 1 2 3 / 4 5 6 7 / 8 9 A B / C D E F / R G S X`. Use standard 1U MX-cross-stem caps; exact profile and supplier remain open.
- Key switches remain provisionally CHERRY MX2A-11NW, linear 5-pin PCB mount; confirm feel before component purchase. This does not block bare-board fabrication.
- Adapter target: regulated 8 V DC, 1 A, centre-positive 5.5 mm OD × 2.00 mm ID plug for CUI PJ-102A. No exact adapter SKU confirmed. Do not assume 5.5 × 2.1 or 5.5 × 2.5 mm plugs fit. J4 provides a separate regulated 5 V bring-up input selected by JP1.
- R11 is now sourced as Yageo MFR-25FBF52-10K, 10 kΩ, 1%, 250 mW axial THT; LCSC C1519255. PCBKit snapshot: USD $0.020 each, 16,313 in stock on 8 Dec 2026; recheck at order time.
- 46/112 components lack LCSC/JLCPCB numbers; plan on bare-board fabrication plus hand sourcing/assembly for those parts.

## Before pressing the factory order button
1. Upload the current Gerber ZIP to the factory quote page and inspect the factory-generated layer/outline/drill preview against the KiCad board.
2. Confirm board finish, thickness and copper weight on the quote; do not assume a turnkey assembly quote.
3. Check the BOM for exact MPN, lead pitch and owned inventory. Verify live R11 stock/price and the remaining specialist components before the component order.
4. Print the case as a first article; check real display and heatsink fit before final assembly.
5. On the first board, measure the 5 V rail/ripple, regulator temperature, CPU/ACIA clocks, UART, keypad, MAX7219 and EEPROM programming/readback.

The PCB fabrication ZIP is a first-prototype candidate. The factory preview and physical first-article tests remain mandatory; no production approval is implied.
