# Rev P release and order status — 7 December 2026

**Disposition: prototype-order candidate; not a production release.** The active source is the root `board.kicad_pcb` and `board.kicad_sch`. Archived 2-layer/4-layer trials and 1 December release notes are not authoritative.

## Current design

- Integrated two-layer through-hole PCB, 240 x 200 mm, 1.6 mm FR-4.
- CPU: user's 1.000 MHz oscillator Y2 drives R65C02 PHI0 directly; no CPU divide-by-two.
- ACIA: separate user's 1.8432 MHz Y1 divided by four through U11 to 460.8 kHz.
- Power: regulated 8 V DC adapter preferred (9 V fallback), J1 → PTC → 1N5819 series Schottky → ST L7805ABV 5 V regulator. Optional 5 V USB-TTL input is selected separately by JP1; never parallel the sources. Do not use 12 V as the default.
- J3 is TTL UART GND/TX/RX only, with no VCC; it is not a true RS-232 interface.
- Eight 0.56-inch Kingbright SC56-11EWA common-cathode displays driven by MAX7219; 4 x 5 Cherry MX-compatible keypad.
- Four board mounting holes at (6,6), (229,6), (6,194), (229,194) mm.

## Current CAD and mechanical checks

- Direct KiCad 10 CLI DRC on the active root PCB: exit 0, zero unconnected pads, zero footprint errors; 22 warnings, all custom `parts` footprint-library configuration warnings.
- Direct KiCad 10 CLI ERC on the active root schematic: exit 0, zero errors; 23 warnings, all footprint-library-link configuration warnings for the local `parts` library.
- Enclosure check against active root PCB: 36 checks passed, 0 failed. ASA base 245.8 x 205.8 x 14.1 mm; top 249.4 x 209.4 x 40.0 mm. Each fits separately on a 256 x 256 x 256 mm printer bed. Minimum top-to-heatsink clearance 2.50 mm.
- Case hardware: four M3 x 5.7 mm heat-set inserts and four M3 x 8 mm button-head screws.
- Current BOM regenerated from the active schematic and checked against PCB population: 112 fitted parts. Only missing purchase MPN is R11 (10 kΩ axial THT); user-owned CPU, SRAM, EEPROM, VIA, ACIA, 1 MHz oscillator, 1.8432 MHz oscillator and ZIF socket are excluded from buy quantities.

## Fabrication quote prepared

- JLCPCB bare-board pre-review generated from `board.kicad_pcb`: 2 copper layers, 240 x 200 mm, closed outline, separate plated and non-plated drills, 112 placements, 81 BOM lines.
- 47 of 112 parts have no JLCPCB/LCSC part number. This is not a turnkey assembly-ready BOM; treat the quote as bare PCB fabrication and hand-assemble or source components separately.
- Upload the generated `board-fab.zip` on JLCPCB's quote page and review the Gerber preview, outline and drill map before checkout.

## Purchasing package

- `release/05_purchasing/6502_RevP_Order_and_Inventory.xlsx` — workbook.
- `release/05_purchasing/Full_BOM_with_Sourcing.csv` — 112 per-reference parts.
- `release/05_purchasing/Mouser_Order_Search.csv` and `Supplier_Order_List.csv` — grouped search/order lines; prices and stock are not live-verified.
- `release/05_purchasing/Other_Suppliers_Order.csv` — 20 provisional Cherry MX2A-11NW switches, 20 MX 1U keycaps, case hardware, heatsink/mounting kit and regulated 8 V adapter.

## First prototype validation (after fabrication)

1. Inspect solder joints, shorts and input polarity before power.
2. Use a current-limited regulated 8 V supply; verify 5 V rail before inserting the CPU/other ICs.
3. Verify 1 MHz CPU PHI0 and 460.8 kHz ACIA clock.
4. Test reset, UART, keypad, display, EEPROM CE/OE/WE and write-protection interlock.
5. Measure +5 V ripple at MAX7219 U6 under full-display load and record current draw.
6. Measure regulator/heatsink and case temperature with the preferred 8 V adapter.

The 5 V PDN model still flags a peak of 2.52 Ω at 100 MHz versus the 1.64 Ω target. This is a known prototype validation item, not a claim that the board has been bench-tested. Do not order a production batch until first-article measurements and the factory preview are reviewed.
