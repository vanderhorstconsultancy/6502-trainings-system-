# 6502 Hexadecimal Microcomputer Trainer

Backup repository for the integrated 6502 Hexadecimal Microcomputer Trainer.

## Agreed design baseline

- One integrated two-layer, through-hole board (target envelope about 240 x 200 mm).
- 1.000 MHz oscillator drives the 6502 PHI0 directly. No divide-by-two stage.
- Separate 1.8432 MHz oscillator retained for the ACIA serial clock chain; it is not the CPU clock.
- DC barrel-jack input, series Schottky diode for reverse-polarity protection / voltage drop, and 7805 regulator. No USB-C power input.
- Eight 0.56-inch seven-segment digits driven by MAX7219.
- Mechanical MX-compatible matrix keypad.
- Target load estimate around 400 mA; regulator thermal and input-headroom checks remain mandatory.

## Repository status (snapshot audit: 2026-12-07)

The recoverable snapshot includes a Rev P KiCad candidate, schematic, BOM workbooks, supplier CSVs, a historical DRC report and design notes. The Rev P source is **not released for fabrication**.

### Confirmed blockers

- The historical DRC report dated 2026-12-01 records 501 violations, including shorts and clearance errors. It is not a clean report for the loose 2026-12-03 board source.
- The latest loose PCB and schematic have not yet been re-run through KiCad 10 ERC/DRC in this environment.
- The recovered Rev P project notes identify unresolved differences in the power-input/regulator circuit versus the later agreed DC / diode / 7805 design.
- Capacitor C29 remains unresolved: 1.5 nF C0G/NP0, 2.5 mm lead pitch. Do not order a 5.08 mm pitch substitute.
- The supplier response CSV contains stale capacitor rows C31/C32 and a 19-piece 100 nF grouping that does not match the corrected Rev P BOM (18 pieces). Do not use it as the final purchase upload.
- No final Gerber/Excellon set, matched enclosure STL, verified firmware source/HEX or hardware bring-up evidence is present in the snapshot.

## Ordering rule

Do not order the PCB or enclosure from Rev P yet. PCB fabrication requires a same-revision KiCad 10 ERC/DRC-clean project, reviewed Gerbers and drills, and a frozen BOM. Enclosure ordering requires the final board outline, mounting holes, connector locations, display geometry and switch/keycap heights.

## Existing parts noted as owned

6502 CPU, ACIA, SRAM, EEPROM, 6522 VIA, 1 MHz oscillator, 1.8432 MHz ACIA oscillator and ZIF socket. These should be excluded from purchase quantities unless ownership changes.

## Release policy

Keep candidate, historical and release files distinct. Only label a file `latest-verified` after its source revision and verification evidence are recorded. A backup commit is not a fabrication approval.
