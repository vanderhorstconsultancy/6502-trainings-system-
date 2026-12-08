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

## Confirmed keypad keycap legends
- User-confirmed 4×5 legend order: `0 1 2 3` / `4 5 6 7` / `8 9 A B` / `C D E F` / `R G S X`.
- Use ordinary 1U Cherry-MX-compatible number/alphabet keycaps, with single-letter R, G, S and X caps in the final row. Do not source custom full-word RESET/GO/STEP/EXAM caps.
- This is a keycap legend/procurement clarification only; the switch matrix, electrical design and PCB are unchanged.

## Open before manufacturing release
- +5 V PDN remains above target at the MAX7219: 2.52 ohm at 100 MHz vs 1.64 ohm target; C29 effective resonance is 45.6 MHz. Do not mark PDN closed.
- Thermal analysis still flags the board under U10 at 111 C at 50 C still-air assumptions. The heatsink model and ASA case improve the mechanical/thermal arrangement, but do not substitute for a measured thermal result. Consider a buck preregulator or a lower-voltage input if measurements confirm excess dissipation.
- Verify actual Aavid heatsink mounting hardware, clearance and datasheet dimensions before ordering/printing.
- Physical first-article checks remain: CPU/ACIA clocks, UART levels, keypad, MAX7219, EEPROM page timing/CE/WE/OE waveforms, full-image readback, 5 V ripple, regulator/heatsink and case temperatures.
- KiCad local footprint-library configuration warnings must be resolved or documented on the user's target installation.

**Disposition: engineering candidate only — not approved for manufacture or ordering.**