# 6502 Hex Trainer Rev P — live status (7 Dec 2026)

## Current candidate
- Single integrated two-layer through-hole PCB, 240 x 200 mm; 6502 DIP CPU, AT28C256E 28-pin ZIF socket, eight 0.56-inch MAX7219-driven displays and 4 x 5 mechanical keypad.
- CPU clock: owner's 1.000 MHz oscillator drives the CPU directly. No divide-by-two stage in the CPU clock path.
- ACIA clock: independent 1.8432 MHz oscillator divided by four to 460.8 kHz for MC68B50 RxCLK/TxCLK.
- Power: 9 V DC barrel input, PTC fuse, TVS, series 1N5819 reverse-polarity protection and ST L7805ABV linear regulator. Optional protected 5 V USB-TTL input selected by JP1; never parallel the two sources.
- U10 heatsink/case model: Aavid 523002B00000G, 13.6 C/W, 25.4 x 12.7 x 29.97 mm, exposed through the roof. Case changed to ASA.
- TTL UART header J3: GND, TX, RX; no VCC pin.
- EEPROM /WE is controlled by W65C22S PB7 through EEPROM_WE_N and pulled high by R11.

## Latest software verification
- Firmware build PASS; ROM image 32,768 bytes; SHA256 `7a785392f5fb45f58844a664abe6ace7c795fa02f7dd78879aaed0d1fa421026`.
- Six firmware tests PASS, including the end-to-end SRAM updater: 512 CRC-checked pages, 32,750 writable EEPROM bytes read back, PB7 write protection restored, reset completed.
- Intel HEX checksum and byte-for-byte binary comparison PASS.
- Host serial flasher `firmware/tools/flash_eeprom.py` included in the firmware package.

## Latest PCB and enclosure verification
- KiCad 10 DRC: 0 unconnected pads; 21 project-local footprint-library configuration warnings remain. No copper/clearance/track violations reported.
- Schematic/PCB pad-net comparison previously passed with zero mismatches; rerun ERC after release sync.
- Enclosure rebuilt from the current board: all 36 mechanical checks PASS; two-piece ASA case fits 256 x 256 mm bed; minimum top-to-heatsink clearance 2.50 mm; displays, keypad, ZIF lever, connectors and barrel plug access clear.
- Current enclosure exports are in `enclosure/out/`; the previous release STL/STEP files must be replaced from this build before fabrication.

## Open before manufacturing release
- +5 V PDN remains above target at the MAX7219: 2.52 ohm at 100 MHz vs 1.64 ohm target; C29 effective resonance is 45.6 MHz. Do not mark PDN closed.
- Thermal analysis still flags the board under U10 at 111 C at 50 C still-air assumptions. The heatsink model and ASA case improve the mechanical/thermal arrangement, but do not substitute for a measured thermal result. Consider a buck preregulator or a lower-voltage input if measurements confirm excess dissipation.
- Verify actual Aavid heatsink mounting hardware, clearance and datasheet dimensions before ordering/printing.
- Physical first-article checks remain: CPU/ACIA clocks, UART levels, keypad, MAX7219, EEPROM page timing/CE/WE/OE waveforms, full-image readback, 5 V ripple, regulator/heatsink and case temperatures.
- KiCad local footprint-library configuration warnings must be resolved or documented on the user's target installation.

**Disposition: engineering candidate only — not approved for manufacture or ordering.**

## Independent PCBKit audit — 8 Dec 2026, 12:10 SGT

The live PCBKit project `pvooy7m2oxmlqdp6v` was inspected against its active root board (`board.kicad_pcb`) and schematic (`board.kicad_sch`).

- **PCB DRC:** KiCad reports no design-rule violations and nothing unconnected.
- **Schematic ERC:** no electrical-rule violations.
- **Board/schematic comparison:** the checker reports four extra PCB footprints, H1–H4 at (6,194), (229,6), (6,6), and (229,194) mm. These are the four 3.2 mm NPTH mechanical mounting holes present on the board and absent from the schematic. They carry no electrical nets; this is a known mechanical-only difference, but the comparison is not a zero-difference pass. Keep it visible in release review rather than claiming full schematic/PCB equivalence.
- **Connectivity inspection:** 116 board parts and 116 nets. No pads are reported as shorted by DRC. The board contains the expected 1.000 MHz CPU oscillator, separate 1.8432 MHz ACIA oscillator/divide-by-four chain, protected selectable 5 V sources, EEPROM_WE_N from VIA PB7, and three-wire TTL UART. Several IC pins and oscillator pads are intentionally unconnected; review each against datasheets and the schematic before fabrication.
- **Enclosure:** independent check of the active board reports **all 36 mechanical checks pass**. Two ASA shells fit a 256 × 256 mm bed; minimum roof-to-Aavid 523002B00000G heatsink clearance is 2.50 mm. Connector, display, ZIF, keypad and fastener access checks pass. This is CAD clearance only, not a physical fit test.
- **Adapter:** J1 is CUI PJ-102A, 5.5 mm OD / 2.0 mm ID, centre-positive. Keep regulated 8 V DC / 1 A as preferred and 9 V as conditional fallback. Current supplier research did not establish a verified exact 5.5 × 2.0 mm adapter SKU; common 5.5 × 2.1 mm products are not accepted as drop-in replacements.
- **Keycaps:** legend layout is confirmed as 0–9, A–F, R, G, S, X. Purchase ordinary 1U MX-cross caps only after confirming a set contains the required legends and its profile/height clears the case. The exact set remains unselected.
- **Release disposition:** prototype candidate only. Do not treat DRC/ERC or enclosure checks as electrical, thermal, adapter-fit, keycap-fit, or first-article validation. The 5 V PDN and regulator thermal concerns and physical bring-up tests remain open.

**Important:** the local live status in PCBKit is newer than this repository copy. This audit records only the checks actually run in this session; it does not certify the whole repository bundle or the contents of its previously generated manufacturing exports.
