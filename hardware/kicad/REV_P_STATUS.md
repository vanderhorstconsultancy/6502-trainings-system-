# 6502 Hex Trainer Rev P — live status (7 Dec 2026)

## Current candidate
- Single integrated two-layer PCB, 240 x 200 mm; standard 6502 DIP package, AT28C256E 28-pin ZIF socket, eight 0.56-inch displays and 4 x 5 keypad.
- Power: 9 V DC barrel input, RXEF110 PTC, 1N5819 series Schottky and ST L7805ABV regulator with a 21 °C/W clip-on heatsink. JP1 selects regulated 5 V or optional 5 V from a USB-to-TTL adapter at J4. No USB-C power connector.
- CPU clock: user's 1.000 MHz Y2 oscillator drives PHI0 directly. No divide-by-two stage in the CPU clock path.
- ACIA clock: user's independent 1.8432 MHz Y1 oscillator is divided by U11 SN74LS74AN by four to 460.8 kHz for MC68B50 RxCLK/TxCLK (28,800 baud /16 or 7,200 baud /64).
- TTL UART header J3: GND, TX, RX; no VCC pin.
- EEPROM /WE is controlled by W65C22S PB7 through EEPROM_WE_N; R11 pulls it high. Hardware write interlock is present.

## Latest verification
- scripts/verify_rev_p_current.py: PASS for the current direct 1 MHz CPU clock, separate ACIA /4 clock, power path, EEPROM interlock, TTL UART, board dimensions and through-hole passives.
- KiCad 10 PCB DRC (7 Dec): zero unconnected pads and zero copper/design-rule errors; 21 project-local footprint-library configuration warnings remain.
- KiCad 10 schematic ERC (7 Dec): zero errors; 22 project-local footprint-link configuration warnings remain.
- Connected schematic/PCB pad-net comparison: zero mismatches; 34 explicit NC pins and four intentional mounting-hole footprints are accounted for.
- Address decoder: all 65,536 addresses select exactly one target.
- Firmware: four regression suites PASS; ROM image is 32,768 bytes, SHA256 5bacdfdaf7fd45c7dd2986b758b74beb10ee0bae45d31b865171ec1e8a0f0f1b.
- Enclosure: 36 mechanical checks PASS; base and top fit a 256 x 256 mm printer bed.

## Open before manufacturing release
- Review +5 V PDN peak (2.52 Ω at 100 MHz versus 1.64 Ω target) and local MAX7219 decoupling.
- Complete SRAM-resident serial EEPROM updater; test transfer, programming timing and full-image readback.
- Validate ACIA, keypad and MAX7219 on assembled hardware.
- Measure L7805/heatsink and PETG case temperatures under full load; thermal values are simulations only.
- Resolve/document the local KiCad library configuration warnings on the target KiCad installation.
- Purchasing workbook and CSVs have been regenerated from the active schematic netlist and checked against the current PCB. The user-owned 1 MHz oscillator is excluded from purchases; no obsolete 2 MHz CPU oscillator/divider entry remains. R11 is the only PCB part without an assigned MPN and remains a generic 10 kΩ axial search item.

**Disposition: engineering candidate — not yet approved for manufacture or ordering.**