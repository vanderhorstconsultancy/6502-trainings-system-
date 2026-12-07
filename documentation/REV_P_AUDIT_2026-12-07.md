# Rev P engineering audit — 7 December 2026, updated 12:10

## Disposition

**Engineering candidate only; not approved for production manufacture or batch ordering.** The current root KiCad project is authoritative. The latest source, firmware, procurement files, Gerber/drill archive and ASA enclosure exports have been refreshed and mirrored to the GitHub backup. Review the current status and all open warnings before ordering even a first prototype.

## Current design baseline

- Single integrated two-layer through-hole PCB, 240 x 200 mm.
- Owner-supplied 1.000 MHz oscillator Y2 drives 6502 PHI0 directly. No CPU divide-by-two.
- Separate owner-supplied 1.8432 MHz oscillator Y1 is divided by U11 SN74LS74AN by four to 460.8 kHz for MC68B50 RxCLK/TxCLK.
- 9 V DC barrel input through PTC fuse, TVS and series 1N5819 reverse-polarity diode to ST L7805ABV 5 V regulator. Optional protected 5 V USB-TTL input is selected by JP1; never parallel both sources.
- U10 heatsink model: Aavid 523002B00000G, 13.6 °C/W, 25.4 x 12.7 x 29.97 mm. Datasheet requires a TO-220 mounting kit; Aavid 4880G is listed as the candidate kit, but exact fit and whether an insulating washer is required for the grounded regulator tab must be confirmed before purchase.
- Case material changed to ASA; two-piece base/top with exposed heatsink opening.
- J3 is TTL UART GND/TX/RX only; no VCC pin and no true RS-232 interface.
- Eight 0.56-inch Kingbright SC56-11EWA common-cathode displays driven by MAX7219.
- 4 x 5 Cherry MX-compatible keypad with individual 1N4148 isolation diodes.
- 6502, SRAM, EEPROM in 28-pin ZIF socket, 6522 VIA and MC68B50 ACIA.

## Verification results

### KiCad 10

- `scripts/verify_rev_p_current.py`: PASS. Checks two copper layers, 240 x 200 mm outline, direct CPU clock, ACIA /4 clock, EEPROM write-protection path, DC/diode/7805 path, TTL UART and 40 passive/fuse references for plated through-hole pads.
- Fresh PCB DRC: 21 findings, all are local custom-footprint-library registration warnings. Zero unconnected pads, zero copper/clearance/short errors and zero footprint errors.
- Fresh schematic ERC: 22 findings, all are custom footprint-link registration warnings from the headless KiCad configuration. No functional ERC errors were reported. The project-local custom library and tables are included.
- Previous connected schematic/PCB pad-net parity check: zero mismatches; 34 explicit NC pins and H1-H4 intentional mechanical mounting holes accounted for.
- Address decoder test: all 65,536 addresses select exactly one target.

### Firmware

- Current firmware build: PASS. ROM image is 32,768 bytes; SHA-256 `7a785392f5fb45f58844a664abe6ace7c795fa02f7dd78879aaed0d1fa421026`.
- Six firmware suites PASS: ROM map/vectors and monitor/BASIC, BIOS edge cases, VIA keypad and MAX7219 serial output, EEPROM PB7 write interlock, host CRC framing, and full SRAM updater simulation.
- Intel HEX checksum and byte-for-byte 32 KiB comparison: PASS.
- Added monitor command `P` and an SRAM-resident AT28C256 page updater. The ROM bootstrap copies the page engine into SRAM before writes. Host utility `firmware/tools/flash_eeprom.py` sends 512 CRC-16/CCITT-FALSE page packets over 28,800-baud TTL UART.
- End-to-end simulation PASS: all 512 pages accepted, all 32,750 writable EEPROM bytes read back, PB7 write protection restored and reset completed. A bad-CRC page is rejected before writes are enabled.
- Physical EEPROM CE/WE/OE timing, DQ7 behaviour and full-image readback remain unverified until the first assembled board. Initial EEPROM loading still requires an external programmer.

### Enclosure

- Two-piece ASA base/top generated from the current root board.
- All 36 mechanical checks PASS. STL, 3MF plates, STEP models, manifest and print notes regenerated.
- Base/top fit a 256 x 256 mm printer bed. Four M3 mounting points, display apertures, keypad, connectors, ZIF access, barrel-jack tunnel and heatsink opening are included.
- Minimum top-to-heatsink clearance is 2.50 mm. Measure the real heatsink, TO-220 mounting kit and regulator body before printing the final case.
- ASA is recommended; do not revert to PETG without a new thermal check.

### Power and signal integrity

- +5 V PDN model: impedance reaches 2.52 Ω at 100 MHz at MAX7219 U6 against a 1.64 Ω target (1.5x over). A 152 mA step is modelled as a 385 mV movement. C29 is 1.5 nF C0G/NP0, 2.5 mm pitch; modelled effective resonance is 45.6 MHz with 8.12 nH of copper/package inductance. This remains open; do not claim the PDN has passed.
- Fine 50 °C still-air heat model: U10 dissipates 1.13 W; board under U10 reaches 111 °C and the outside of the Aavid heatsink model reaches approximately 110 °C. The solver injects device heat at the PCB pads and is conservative for an externally clamped TO-220 heatsink, but these results are still a warning and are not measured temperatures.
- D1 board temperature is modelled at 71.2 °C. Other listed board parts remain below the 85 °C board limit.
- Use a regulated 9 V DC adapter; 12 V increases 7805 dissipation. Consider a buck preregulator or lower input voltage if first-article measurements confirm excessive heat.
- Physical 5 V ripple, regulator/heatsink, PCB and case temperatures must be measured at full display load before production approval.

## Manufacturing and purchasing

- Fresh Gerber/drill archive regenerated from the restored current board. It contains front/back copper, soldermask, paste, silkscreen, Edge.Cuts, Gerber job, separate PTH/NPTH Excellon drill files, drill-map PDFs, BOM and CPL. SHA-256: `2e71ba3a9e0a4b22599f0e436f2e132fe1e380bc539813a0db1e3534799be39d`.
- 2 copper layers; 240 x 200 mm; 1.6 mm nominal thickness. Check the factory preview, drill map, board outline and rotations before ordering.
- 112 fitted PCB components. Confirmed owned: U1 CPU, U2 SRAM, U3 EEPROM, U4 VIA, U5 ACIA, Y1 1.8432 MHz oscillator, Y2 1.000 MHz oscillator and the 28-pin ZIF socket.
- Mouser search list: 54 grouped MPN/search lines, excluding owned parts and the 20 keypad switches. R11 has no assigned MPN and remains a generic 10 kΩ, 1% axial through-hole search item.
- The 20 MX switches, 20 keycaps, M3 inserts/screws/washers, Aavid heatsink and candidate 4880G mounting kit are listed separately. Verify live stock, mounting hardware and exact mechanical fit before ordering.
- Supplier prices and live stock are not confirmed; the workbook is an MPN/search list, not a live quote.

## Remaining before production release

1. Review the factory Gerber preview and order only a single prototype after accepting the open PDN and thermal risks.
2. Assemble and bench-test reset, 6502 clock, ACIA at 28,800/7,200 baud, keypad, MAX7219 display and EEPROM write interlock.
3. Verify EEPROM page-load/write timing, CE/WE/OE waveforms, DQ7 polling and full-image readback with a logic analyser/scope.
4. Measure +5 V ripple at U6 and decide whether the local decoupling layout needs a physical change.
5. Measure 7805/heatsink, PCB under U10 and ASA case temperatures at full display load; consider a buck preregulator if needed.
6. Confirm Aavid 523002B00000G and 4880G mounting hardware fit, including the grounding/isolation arrangement.
7. Resolve/document custom footprint library registration on the target KiCad workstation and archive clean target-machine ERC/DRC reports.
8. Freeze the final BOM, Gerber, firmware and enclosure against the same measured prototype revision.

**Recommendation:** engineering candidate only. Do not approve production or order a batch until the physical validation and open PDN/thermal items are closed.