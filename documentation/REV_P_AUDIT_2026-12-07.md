# Rev P engineering audit — 7 December 2026

## Disposition

**Prototype-order candidate only; not a production release.** The current root KiCad project is the authoritative source. The older archived boards, old DRC reports and the legacy scripts/design.py BOM generator are not authoritative.

A current Gerber/drill package has been exported from the root board. It is suitable for a single prototype quote/order after the owner reviews the factory Gerber preview and accepts the remaining thermal/PDN and no-hardware-test limitations. Do not order a production batch yet.

## Current design baseline

- One integrated two-layer through-hole board, 240 x 200 mm.
- User-owned 1.000 MHz oscillator Y2 drives 6502 PHI0 directly. No CPU divide-by-two.
- Separate user-owned 1.8432 MHz oscillator Y1 is divided by U11 SN74LS74AN by four to 460.8 kHz for MC68B50 RxCLK/TxCLK.
- 9 V DC barrel input → RXEF110 PTC F1 → 1N5819 series Schottky D1 → L7805ABV 7805 U10 with 21 °C/W clip-on heatsink. JP1 selects regulated +5 V or optional 5 V from a USB-to-TTL adapter at J4. No USB-C power connector.
- J3 is TTL UART GND/TX/RX only; no VCC pin and no true RS-232 interface.
- Eight 0.56-inch Kingbright SC56-11EWA common-cathode displays driven by MAX7219.
- 4 x 5 Cherry MX-compatible keypad with individual 1N4148 isolation diodes.
- 6502, SRAM, EEPROM in 28-pin ZIF socket, 6522 VIA and MC68B50 ACIA.

## Verification results

### KiCad 10

- Current guard scripts/verify_rev_p_current.py: PASS. It checks two copper layers, 240 x 200 mm outline, direct CPU clock, ACIA /4 clock, EEPROM write-protection path, DC/diode/7805 path, TTL UART and all 40 passive/fuse references for plated through-hole pads.
- Fresh PCB DRC: exit code 0; zero unconnected pads; no copper/design-rule errors. The all-severity report contains 21 local custom-footprint-library configuration warnings. It also records 34 explicit no-connect pads and four intentional PCB-only mounting-hole footprints as schematic parity warnings.
- Five schematic/PCB value mismatches were corrected. The current DRC has no remaining footprint-symbol value mismatches.
- Fresh schematic ERC: exit code 0; zero errors; 22 footprint-link warnings caused by the custom project library not being registered in the headless KiCad configuration. The project-local parts.pretty library and tables are included.
- The dedicated schematic/PCB parity helper passes: zero mismatches on shared connected pins; 34 explicit NC pins are normalized and H1–H4 are treated as intentional mechanical mounting holes.
- Address decoder test passes all 65,536 addresses: 32,768 SRAM, 32,750 ROM, 16 VIA and 2 ACIA.

### Firmware

- Four firmware regression suites pass: ROM map/vectors and write protection; ACIA BIOS TX/RX edge cases; VIA keypad scan and MAX7219 serial register writes; EEPROM write interlock.
- ROM image: 32,768 bytes. SHA256: 5addd921c149dd96db030844bffd711a003b9893daf073b04e15e1635683382f. The Intel HEX image at $8000-$FFFF passes checksum validation and decodes byte-for-byte to the same binary.
- BIOS assembler source, monitor source, generated MS BASIC source, build scripts, listings, map and Intel HEX image are included in the package.
- The EEPROM write-protection interlock is present and tested. The complete SRAM-resident serial EEPROM updater, transfer integrity, programming timing and full-image readback are not yet complete; initial EEPROM loading still requires an external programmer.

### Enclosure

- Two-piece top/base enclosure generated from the current root board.
- All 36 mechanical checks pass. STL, 3MF print plates, STEP models, build manifest and print notes are included.
- Base/top fit a 256 x 256 mm printer bed. Four M3 mounting points, display apertures, keypad, connectors, ZIF access and heatsink envelope are included.
- Thermal model at 50 °C still-air ambient estimates 64 °C at the PETG base and 60 °C at the top. PETG softening is assumed at 70 °C, leaving limited margin at this deliberately hot ambient. Measure the real case before production; ASA is a more heat-tolerant alternative.

### Power and signal integrity

- DC model: 311 mA at the 9 V input and 305 mA on the regulated +5 V rail. The 1N5819 leaves approximately 8.52 V at the protected input. The +5V_REG path loses 6.29 mV to JP1.1.
- U10 is modelled dissipating 1.13 W. At 50 °C still-air ambient the board under U10 reaches about 94 °C; the heatsink envelope is modelled at about 92 °C. These are simulations, not measured temperatures. Use a regulated 9 V adapter; 12 V increases 7805 dissipation.
- PDN model: +5 V impedance peaks at 2.52 Ω at 100 MHz at MAX7219 U6 against a 1.64 Ω target (1.5x over). The model associates this with a 153 mA step and 385 mV movement. This is a warning to validate with a real board, not a measured failure.
- C29 remains 1.5 nF C0G/NP0, 2.5 mm pitch. Isolated PDN studies of 330 pF, 470 pF, 1.0 nF, 1.8 nF and 2.2 nF gave worse modelled peaks than the existing 1.5 nF. Do not substitute a different value based only on nominal capacitance.

## Manufacturing export

The current Gerber export was generated from the root board after the 7 December value-field cleanup.

- Download: https://pcbkit.io/api/downloads/f6adeb10-9f6d-473e-b54a-608cbf162703/board-fab.zip
- 2 copper layers; 240 x 200 mm; closed board outline; 10 Gerber files.
- Plated holes: 1,012, including three plated slots. Non-plated holes: 64.
- Placement list: 112 components (109 top, 3 bottom). JLC-style BOM: 81 lines.
- 47 of 112 parts have no JLCPCB/LCSC part number. PCB fabrication is unaffected, but turnkey assembly will require owner-supplied parts or hand soldering. Check the factory preview, hole/slot map, board outline and all component rotations before placing an order.
- The link is temporary. Keep the individual KiCad source and a local copy of the Gerber ZIP as the durable record.

## Purchasing and inventory

- The workbook and CSVs have been regenerated from the active KiCad schematic netlist and cross-checked against the current PCB. The legacy design.py BOM generator is not used.
- 112 fitted PCB components are listed. Confirmed owned: U1 CPU, U2 SRAM, U3 EEPROM, U4 VIA, U5 ACIA, Y1 1.8432 MHz oscillator and Y2 1.000 MHz oscillator. The 28-pin ZIF socket is separately marked owned.
- The user's 1 MHz oscillator is correctly marked as owned and removed from the purchase list. The obsolete 2 MHz oscillator/divide-by-two purchase entry has been removed.
- Mouser search list: 54 grouped MPN/search lines, excluding owned parts and the 20 keypad switches. Preferred-source list contains the source part numbers/URLs recorded in the schematic. R11 has no assigned MPN and remains a generic 10 kΩ, 1% axial through-hole search item.
- The 20 MX switches, 20 keycaps, M3 inserts/screws/washers and TO-220 heatsink are listed separately. Confirm exact switch/keycap profile and case fit before ordering.
- Supplier prices and live stock have not been verified in this workbook; it is an exact-MPN/search list, not a live quote.

## Remaining before production release

1. Inspect the factory Gerber preview and order one prototype PCB, not a production batch.
2. Assemble and bench-test reset, 6502 clock, memory map, VIA, ACIA at 28,800/7,200 baud, keypad, MAX7219 display and EEPROM write interlock.
3. Measure 7805/heatsink and PETG case temperatures at full display load.
4. Measure +5 V ripple/PDN at U6 and decide whether local decoupling needs a physical change.
5. Complete the SRAM-resident EEPROM updater and verify full-image write/readback.
6. Resolve the custom footprint library registration on the target KiCad workstation and archive clean target-machine ERC/DRC reports.
7. Rebuild and freeze the final BOM, Gerber and enclosure against the same measured prototype revision.

**Recommendation:** use this package for one first-article prototype after the factory preview is checked. Do not order multiple boards or treat this as a production-qualified design.