# Rev P power decision and first bench bring-up plan — 17 December 2026

## User decision

The user explicitly chose to **keep the existing Rev P power architecture unchanged** and to use a bench power supply for the first board test.

No conversion to direct 5 V input is authorized. Do not remove or bypass U10, the ST L7805ABV; do not replace it with a 5 V Zener; do not change the power-input PCB or its protection components.

The active input path remains:

`J1 CUI PJ-102A → F1 RXEF110 PTC → D1 1N5819 series Schottky → U10 ST L7805ABV → +5V_REG`

D3 (1.5KE18A TVS), the Aavid 523002B00000G heatsink, J4 (optional 5 V USB-to-TTL input) and JP1 source selector remain unchanged.

## Bench supply connection and staged limits

This is a **planned procedure, not a test result**. No physical board has yet been powered or measured.

1. With the bench supply output OFF, connect positive to J1 pin 1 (`VIN_RAW`) and negative to J1 pin 2 (`GND`). J1 pin 3 is the unused switched contact.
2. Set a regulated **8.0 V DC** output for initial testing. Do not apply 5 V to J1; U10 is still in circuit and requires input headroom. Do not begin at 9 V or 12 V.
3. Set JP1 to pins 1–2 (`+5V_REG` to `+5V`). Leave J4 disconnected and unpowered. Never parallel the barrel input and the J4 5 V input.
4. With ICs absent, first check for unintended low resistance from `VIN_RAW`, `VIN_PROTECTED` and `+5V` to GND, allowing for capacitors charging. Start the initial unpopulated-board power test with a 100 mA current limit. Verify the input path and a stable +5 V rail. If the supply remains in current limit or the rail is abnormal, switch OFF and investigate; do not simply increase the limit.
5. Power OFF before inserting ICs. During staged functional tests, raise the current limit only as needed. Use **400 mA as the initial full-board test ceiling**, based on the current approximately 294 mA modelled +5 V load; measure actual input current. If the ceiling is reached, the rail collapses, or current is unexpectedly high, switch OFF and investigate.
6. Verify the +5 V rail, reset, CPU 1 MHz clock, ACIA 460.8 kHz clock, UART, keypad, MAX7219 and EEPROM in stages. At maximum display load, measure input current and +5 V ripple at U6.
7. Measure U10 case/heatsink, PCB under U10, and ASA case temperatures. Do not leave the board unattended during initial power and thermal testing. Stop for abnormal current, unstable rail voltage, smoke/odour, or temperatures approaching component/material limits.

The 100 mA and 400 mA figures are staged initial bench limits, not measured board currents or a substitute for the fuse and component datasheet limits. Record actual voltage, current, ripple and temperatures before changing any power assumptions.

## Procurement impact

The exact standalone adapter remains unresolved (regulated 8 V DC, at least 1 A, centre-positive, 5.5 mm OD × 2.00 mm ID plug). This is a later convenience item and **does not block the first bench-powered test**. The 2.1 mm and 2.5 mm centre-pin alternatives are not approved substitutes.

## Design integrity

The active PCB and schematic are unchanged from the previously recorded files:

- PCB SHA-256: `dff3cb57e2b802e8406860777159d956a0a90a91e26515cee066771a7b2f798f`
- Schematic SHA-256: `e6393636eb9bfc07950441f93089445abc416f66726ce607cb98021238dd0427`

The PCBKit workspace `DESIGN.md` was updated to record this decision and procedure. No PCB, schematic, BOM, purchasing, inventory or manufacturing file was altered by this decision. No order or payment was made.

## Open prototype risks

- The thermal model predicts significant U10/heatsink heating; physical temperatures must be measured at the intended 8.0 V input and maximum display load.
- The MAX7219 U6 +5 V power-integrity model remains a concern; measure ripple at U6 under maximum display load.
- CPU/ACIA clocks, reset, UART levels, keypad, displays and EEPROM timing/readback still require physical bench validation.
- This is not manufacturing approval. Keep factory preview and first-article acceptance gates open.
