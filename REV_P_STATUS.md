# 6502 Hex Trainer Rev P — live status (8 Dec 2026)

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
- KiCad PCB check: no syntax problems, no DRC violations and nothing unconnected. Schematic/PCB comparison reports only four intentional board-only mounting-hole footprints H1–H4.
- KiCad schematic ERC: no syntax problems and no electrical-rule violations.
- Enclosure recheck: all 36 checks pass. Base 245.8×205.8×14.1 mm and top 249.4×209.4×40.0 mm fit a 256×256 mm bed; minimum top-to-heatsink clearance 2.50 mm. Mechanical model still needs real display/heatsink confirmation before printing.
- BOM contains 112 fitted parts. R11 remains the only purchase item without an exact MPN. Seven IC/oscillator parts and the ZIF socket are user-owned.
- JLCPCB bare-board pre-review: 2-layer 240×200 mm board, 112 placements and 81 BOM lines. 47/112 parts lack LCSC/JLCPCB numbers; this is not a turnkey assembly package.

## Confirmed keypad keycap legends
- User-confirmed 4×5 order: `0 1 2 3` / `4 5 6 7` / `8 9 A B` / `C D E F` / `R G S X`.
- Use ordinary 1U Cherry-MX-compatible cross-stem number/alphabet caps. Single-letter R/G/S/X function legends are required; no full-word custom caps. Exact set/profile/supplier remain unselected.

## First-prototype follow-up
- 5 V PDN model still flags MAX7219 U6 at 2.52 ohm / 100 MHz versus 1.64 ohm target. Measure 5 V ripple under full display load on the first board.
- Adapter SKU remains unresolved: J1 is CUI PJ-102A, requiring 5.5 mm OD / 2.00 mm ID, centre-positive. Regulated 8 V DC, 1 A is the preferred target; 9 V is fallback only after loaded-headroom and thermal review. Do not assume a 5.5×2.1 mm plug fits.
- Confirm actual heatsink mounting kit and display heights before final case printing.
- Physical checks remain: CPU/ACIA clocks, UART, keypad, MAX7219, EEPROM page timing/CE/WE/OE waveforms, full-image readback, 5 V ripple and temperature.
- The workbook and compressed source/manufacturing archives have not yet been regenerated from the latest design changes. Treat the checked-in workbook/XZ parts as a 7 Dec snapshot, not the current order workbook.

**Disposition: first-prototype candidate; not production-ready or approved for production batch.**
