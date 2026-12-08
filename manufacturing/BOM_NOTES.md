# Rev P BOM and sourcing notes — 7 December 2026

**Use the BOM generated from the active root KiCad schematic.** This file supersedes earlier notes that describe an older USB-C/buck-converter or different fuse/clock arrangement.

- Source: `board.kicad_sch` exported with KiCad 10, with reference population checked against `board.kicad_pcb`.
- Board population: 112 fitted component references, represented in `manufacturing/BOM.csv` and `release/01_manufacturing/BOM_from_current_PCB.csv`.
- Detailed sourcing and ownership: `release/05_purchasing/Full_BOM_with_Sourcing.csv`.
- Current grouped order lists and inventory: `release/05_purchasing/Mouser_Order_Search.csv`, `Supplier_Order_List.csv`, `Inventory_Checklist.csv`, and `6502_RevP_Order_and_Inventory.xlsx`.
- Only missing MPN for a part to purchase: R11 (10 kΩ axial through-hole resistor). Y2 has no recorded MPN because the 1.000 MHz oscillator is user-owned.

## Confirmed user-owned parts

U1 R65C02 CPU, U2 HM62256 SRAM, U3 AT28C256 EEPROM, U4 W65C22 VIA, U5 MC68B50 ACIA, Y1 1.8432 MHz oscillator, Y2 1.000 MHz oscillator. The 28-pin ZIF socket is also user-owned but is an inventory item rather than a separately referenced schematic component.

## Key current design purchasing notes

- CPU clock: user-owned 1.000 MHz Y2 directly drives CPU PHI0; no divide-by-two.
- ACIA clock: user-owned 1.8432 MHz Y1 is divided by four by U11 to 460.8 kHz.
- Power: 8 V regulated DC barrel input preferred (9 V fallback) through PTC, series Schottky and ST L7805ABV 5 V regulator with heatsink. Confirm loaded input headroom after D1 and verify the 5 V rail. Do not use 12 V as the default.
- J4 is an optional 5 V USB-to-TTL input selected by JP1; never parallel it with the regulator source. J3 is TTL UART only (GND/TX/RX), no VCC and not true RS-232.
- 20 Cherry MX2A-11NW switches are provisional; confirm switch feel and keycap/plate fit before buying. Purchase 20 compatible 1U keycaps separately.
- Case hardware: four M3 x 5.7 mm heat-set inserts and four M3 x 8 mm button-head screws.
- 46 of 112 component references lack JLCPCB/LCSC part numbers. Treat the PCB quote as bare-board fabrication; plan hand assembly or separate sourcing for those components.
- Supplier prices and inventory are not live quotes. Verify exact MPN, lead pitch, body size, stock and price before checkout.

## First prototype order gate

The JLCPCB Gerber preview must be checked for outline, copper, mask, silkscreen and drill alignment. The case build must be checked against the physical display and heatsink dimensions. Bench-test the first board before treating the design as production-ready. This is an engineering prototype candidate, not a production release.

- R11 is assigned Yageo MFR-25FBF52-10K (10 kΩ, ±1%, 250 mW axial THT), LCSC C1519255, matching the same part used at R9/R10. PCBKit parts-library snapshot 8 Dec 2026: USD $0.020 each, stock 16,313; recheck before purchase.
