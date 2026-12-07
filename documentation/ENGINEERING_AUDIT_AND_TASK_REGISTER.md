# Engineering audit and task register

Audit date: 2026-12-07
Source examined: `6502_GitHub_Backup_2026-12-07.zip`

## Snapshot inventory

- Loose KiCad PCB and schematic recovered with 2026-12-03 timestamps.
- KiCad project wrapper, custom symbol library and footprint table recovered from the Rev P archive.
- Corrected Rev P BOM workbook and detailed sourcing draft.
- Capacitor Mouser upload CSV and a separate supplier-response CSV.
- Historical DRC report dated 2026-12-01.
- Prior interface-basis PDF and project notes.
- No populated manufacturing, mechanical, firmware or test deliverables in the snapshot.

## Findings requiring action before ordering

### 1. PCB and schematic
Status: BLOCKED — engineering candidate only.

The DRC report in the source folder reports 501 violations, including shorts and clearance errors. Its timestamp is 2026-12-01, so it must not be represented as a current check of the loose 2026-12-03 board. The project wrapper README has an older claim of zero violations, but also calls the project interim and explicitly says not to manufacture. These statements are not sufficient evidence for release.

Required: open the exact loose PCB and schematic together in KiCad 10; confirm schematic/PCB consistency; run fresh ERC and DRC; resolve all errors; inspect accepted warnings; confirm board outline, two-layer stackup, footprints, mounting holes and power topology.

### 2. Power and clock
Status: NOT VERIFIED AGAINST CURRENT BOARD.

Required design: DC input, series Schottky diode, 7805, no USB-C. Verify polarity, input range, diode current/drop, regulator dissipation at the intended load, heatsink clearance and decoupling. The 1 MHz oscillator must drive 6502 PHI0 directly with no divide-by-two stage. The 1.8432 MHz oscillator is a separate ACIA clock source and must not be mistaken for the CPU clock.

### 3. BOM and supplier lists
Status: DRAFT — DO NOT PLACE FULL ORDER.

The corrected BOM workbook identifies C29 as 1.5 nF C0G/NP0 with 2.5 mm pitch and explicitly rejects the 5.08 mm pitch alternative. This part remains unresolved.

The supplier-response CSV is inconsistent with the corrected BOM: it includes obsolete C31 and C32 rows and groups 19 x 100 nF capacitors, whereas the corrected Rev P BOM records 18 x 100 nF. Rebuild the order CSV from the final PCB/BOM rather than reusing that response CSV.

Verify all semiconductor manufacturer part numbers, package/pinout compatibility and quantities. Exclude already-owned CPU, ACIA, SRAM, EEPROM, VIA, oscillators and ZIF socket from purchase totals, while retaining any separately required conventional DIP sockets not already owned.

### 4. Gerber and drill package
Status: NOT PRESENT.

Generate only after the PCB is frozen and clean. Include the required copper, solder mask, silkscreen, board outline and Excellon drill files. Inspect layer mapping, drill sizes, plated/non-plated holes, board dimensions and a rendered Gerber preview. Record the source PCB revision and export date.

### 5. Enclosure
Status: NOT PRESENT.

Do not create a production STL from an unverified board. First freeze board outline, mounting-hole coordinates, connector cutouts, display window, keypad switch/keycap geometry, component heights and access to the ZIF socket / power connector. Then create and inspect a dimensionally matched enclosure and export STL.

### 6. BIOS, monitor, BASIC and test firmware
Status: NOT PRESENT.

No verified BIOS/monitor/MS BASIC source or HEX images were found. Recover or write the source against the final memory map and I/O decode. Build with a documented 6502 assembler; retain source, listing/map, HEX, checksums and a reproducible build note. Test reset, memory, VIA, ACIA serial, keypad, display and monitor commands before marking firmware verified.

## Task completion register

| Task | Current status | Release evidence needed |
|---|---|---|
| Snapshot inventory | COMPLETE | This audit |
| GitHub baseline README | COMPLETE | Commit on main |
| KiCad 10 ERC/DRC | BLOCKED | Fresh clean reports for exact source |
| Power/clock reconciliation | OPEN | Schematic and PCB review |
| Final BOM / order CSV | OPEN | Same-revision BOM and verified MPNs |
| Gerber / Excellon | NOT STARTED | Reviewed fabrication export |
| Enclosure STL | NOT STARTED | Matched mechanical model |
| BIOS / monitor / BASIC | NOT PRESENT | Source, build and HEX checksums |
| Hardware bring-up checklist | NOT STARTED | Test procedure and recorded results |

## Immediate priority sequence

1. Establish the exact latest KiCad project and run fresh KiCad 10 ERC/DRC.
2. Correct the board to the agreed power and clock architecture; rerun checks after every board change.
3. Freeze the PCB revision and generate reviewed Gerbers/drills.
4. Rebuild the BOM and supplier order sheets from that exact revision.
5. Model the enclosure against the frozen PCB and verify clearances.
6. Build and test firmware; prepare the hardware bring-up checklist.

No PCB, enclosure or full component order should be placed until its relevant release evidence is complete.
