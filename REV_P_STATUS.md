# 6502 Hex Trainer Rev P — live status (7 Dec 2026)

## Current candidate
- Single integrated two-layer through-hole PCB, 240 x 200 mm; 6502 DIP CPU, AT28C256E 28-pin ZIF socket, eight 0.56-inch MAX7219-driven displays and 4 x 5 mechanical keypad.
- CPU clock: owner's 1.000 MHz oscillator drives CPU directly. No divide-by-two stage.
- ACIA clock: independent 1.8432 MHz oscillator divided by four to 460.8 kHz for MC68B50 RxCLK/TxCLK.
- Power: regulated 8 V DC adapter preferred (9 V fallback), PTC fuse, TVS, series 1N5819 reverse-polarity protection and ST L7805ABV linear regulator. Optional protected 5 V USB-TTL input selected by JP1; never parallel the two sources. Do not use 12 V as the default.
- U10 heatsink/case model: Aavid 523002B00000G, 13.6 C/W, 25.4 x 12.7 x 29.97 mm, exposed through the ASA case roof.
- TTL UART header J3: GND, TX, RX; no VCC pin.
- EEPROM /WE is controlled by W65C22S PB7 through EEPROM_WE_N and pulled high by R11.

## Latest software verification
- Firmware build PASS; ROM image 32,768 bytes; SHA256 `7a785392f5fb45f58844a664abe6ace7c795fa02f7dd78879aaed0d1fa421026`.
- Six firmware regression suites PASS, including SRAM updater simulations; physical EEPROM timing remains unverified.
- Intel HEX checksum and byte-for-byte binary comparison PASS.
- Host serial flasher `firmware/tools/flash_eeprom.py` included in firmware package.

## Latest PCB and enclosure verification
- KiCad 10 DRC: exit 0, zero unconnected pads, zero footprint errors; 22 custom footprint-library configuration warnings only.
- KiCad 10 ERC: exit 0, zero errors; 23 local footprint-link configuration warnings only.
- Enclosure rebuilt from current board: all 36 mechanical checks PASS; two-piece ASA case fits 256 x 256 mm bed; minimum top-to-heatsink clearance 2.50 mm.
- BOM regenerated from active schematic and cross-checked against PCB: 112 fitted parts, one missing purchase MPN (R11). Seven board IC/oscillator parts and the ZIF socket are marked user-owned.
- JLCPCB bare-board pre-review generated: 2-layer 240 x 200 mm board, 112 placements and 81 BOM lines. 47/112 parts lack LCSC/JLCPCB numbers, so this is a bare-board quote, not a turnkey assembly package.

## Confirmed keypad keycap legends
- User-confirmed 4×5 legend order: `0 1 2 3` / `4 5 6 7` / `8 9 A B` / `C D E F` / `R G S X`.
- Use ordinary 1U Cherry-MX-compatible number/alphabet keycaps, with single-letter R, G, S and X caps in the final row. Do not source custom full-word RESET/GO/STEP/EXAM caps.
- This is a keycap legend/procurement clarification only; the switch matrix, electrical design and PCB are unchanged.

## First-prototype follow-up
- 5 V PDN model still flags MAX7219 U6 at 2.52 ohm / 100 MHz versus 1.64 ohm target. Measure 5 V ripple under full display load on the first board.
- Use regulated 8 V DC adapter to reduce 7805 dissipation; 9 V is fallback. Verify 5 V rail and temperature during first-article testing.
- Confirm actual heatsink mounting kit and display heights before final case printing.
- Physical checks remain: CPU/ACIA clocks, UART, keypad, MAX7219, EEPROM page timing/CE/WE/OE waveforms, full-image readback, 5 V ripple and temperature.

**Disposition: first-prototype order candidate; not approved for production batch.**

## 8 Dec verification and procurement update
- Confirmed keypad legend matrix: 0–9, A–F, R/G/S/X in 4×5 order. Active switch value labels and current BOM exports now show SW17=R, SW18=G, SW19=S, SW20=X. Standard 1U MX-cross-stem caps are specified; supplier/model and profile remain unselected.
- KiCad PCB check: no syntax problems, no DRC violations and nothing unconnected. Schematic/PCB comparison reports only the four intentional board-only mounting-hole footprints H1–H4.
- KiCad schematic ERC: no syntax problems and no electrical-rule violations.
- Enclosure recheck: all 36 checks pass. Base 245.8×205.8×14.1 mm and top 249.4×209.4×40.0 mm fit a 256×256 mm bed; minimum top-to-heatsink clearance 2.50 mm. Mechanical model still needs real display/heatsink confirmation before printing.
- PJ-102A datasheet confirms a 5.5 mm outer / 2.00 mm inner mating diameter, centre contact on terminal 1. The exact adapter must therefore have a 5.5×2.0 mm plug, centre positive. No suitably documented 8 V/1 A Singapore-stock adapter with this exact plug was verified; do not substitute a 2.1 or 2.5 mm plug.
- The workbook and compressed source/manufacturing archives have not yet been regenerated from these latest changes. Do not treat old workbook/ZIP packages as matching the current files.
