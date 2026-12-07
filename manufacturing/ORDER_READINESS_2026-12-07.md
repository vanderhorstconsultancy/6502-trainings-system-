# Rev P order preparation — 7 December 2026

## Source of truth

The BOM was regenerated from the active root `board.kicad_sch` using KiCad 10 and checked against the root `board.kicad_pcb`. Do not use old BOMs in archived candidate folders. The primary `manufacturing/BOM.csv` now matches `release/01_manufacturing/BOM_from_current_PCB.csv`.

- Board: 240 x 200 mm, 2 copper layers, 1.6 mm FR-4, THT assembly intended.
- Schematic/PCB population: 112 fitted component references; 81 lines in the factory's grouped BOM.
- Purchasing workbook: `release/05_purchasing/6502_RevP_Order_and_Inventory.xlsx`.
- Detailed per-reference source BOM: `release/05_purchasing/Full_BOM_with_Sourcing.csv`.
- Mouser search list: `release/05_purchasing/Mouser_Order_Search.csv`.
- Supplier order list: `release/05_purchasing/Supplier_Order_List.csv`.
- Inventory checklist: `release/05_purchasing/Inventory_Checklist.csv`.
- Missing MPN list: `manufacturing/BOM_missing_MPN.csv` (currently R11 only; choose a 10 kΩ 1% axial THT part after confirming body/lead pitch).

## User-owned parts already excluded from purchase quantities

- R65C02 CPU (U1)
- HM62256 SRAM (U2)
- AT28C256 EEPROM (U3)
- W65C22 VIA (U4)
- MC68B50 ACIA (U5)
- 1.8432 MHz oscillator (Y1)
- 1.000 MHz CPU oscillator (Y2)
- 28-pin ZIF socket (inventory note; not a PCB component ref)

## Orders to split

1. Bare PCB: JLCPCB quote/review package generated from the active root board. This is a fabrication quote, not an assembly order. Factory assembly is not practical as-is because 47/112 component references lack JLCPCB/LCSC part numbers; the design is predominantly through-hole and intended for hand assembly.
2. Printed case: two ASA parts, base and top, plus four M3 x 5.7 mm heat-set inserts and four M3 x 8 mm button-head screws. Both printed shells fit individually on a 256 x 256 mm FDM bed. Check the latest `enclosure/out/report.json` before printing. Measure the heatsink and display heights on received parts before committing to a full print.
3. Components: use the current workbook/CSV, not the legacy `manufacturing/BOM.csv` from earlier commits. It contains 112 PCB parts, 54 grouped supplier/search lines, and excludes the eight owned items above. Supplier prices and stock are not live-verified; confirm before checkout.
4. Keypad: 20 Cherry MX2A-11NW switches are a provisional selection; confirm the preferred switch feel and keycap fit before ordering. Buy 20 compatible 1U keycaps separately.
5. Power adapter: regulated DC input. 8–9 V is the intended working range to reduce 7805 dissipation while preserving input headroom after the series Schottky diode. Confirm the adapter voltage under load and the 5 V rail remains regulated; do not use 12 V as the default.

## Remaining order cautions

- This is a first-prototype candidate, not a production release.
- Check JLCPCB's Gerber preview, board outline, drill map and copper layers before checkout.
- 47 of 112 parts have no JLCPCB/LCSC part number; plan to hand-solder or source these separately.
- R11 needs an exact MPN selection.
- Validate the first board physically: 5 V rail, clock, reset, serial, display, keypad, EEPROM write protection and current draw.
- A lower input voltage reduces regulator heat but must not violate the 7805 dropout/headroom requirement after D1.
