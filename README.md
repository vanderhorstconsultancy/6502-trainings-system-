# 6502 Hexadecimal Microcomputer Trainer — Rev P

Current engineering backup for the integrated 6502 trainer.

## Current design baseline

- One integrated, two-layer, through-hole PCB, 240 × 200 mm.
- User-owned 1.000 MHz oscillator Y2 drives 6502 PHI0 directly. There is no CPU divide-by-two stage.
- Separate user-owned 1.8432 MHz oscillator Y1 is divided by U11 SN74LS74AN by four to 460.8 kHz for the MC68B50 ACIA.
- 9 V DC barrel input → PTC → 1N5819 series reverse-polarity diode → L7805ABV 7805 regulator with clip-on heatsink. No USB-C power connector.
- Eight 0.56-inch seven-segment displays driven by MAX7219; 4 × 5 MX-compatible keypad.

## Latest verified work

- Current KiCad guard passes; two layers, 240 × 200 mm, direct 1 MHz CPU clock, ACIA /4 clock and through-hole passives verified.
- KiCad 10 DRC: no copper/design-rule errors and no unconnected pads; remaining warnings are project-local library configuration, explicit NC pins and intentional mounting holes.
- Schematic ERC: zero errors; project-local footprint-link warnings remain.
- Address decoder passes all 65,536 addresses.
- Four firmware regression suites pass.
- Enclosure passes 36 mechanical checks; STL, 3MF and STEP outputs are included in the release archive.
- Current Gerber/drill export and a schematic-derived BOM are included in the release archive.

## Complete backup archive

The full 7 December 2026 engineering package is stored in /releases as six binary parts. Reassemble it with the supplied script:

- Linux/macOS: run `releases/reassemble_package.sh`
- Windows: run `releases/reassemble_package.bat`

Archive SHA256: `43b116c4a726380d5300f8099750de8750659b752bee6113da3f4d58312e0593`

## Ordering status

**First-prototype candidate only; not production-qualified.** One prototype PCB may be ordered after factory Gerber-preview inspection. Thermal/PDN results are simulations, the board has not yet been assembled, and the complete SRAM-resident EEPROM updater remains unfinished. Do not order a production batch yet.

See [the engineering audit](documentation/ENGINEERING_AUDIT_AND_TASK_REGISTER.md) and [the release archive instructions](releases/README.md).
