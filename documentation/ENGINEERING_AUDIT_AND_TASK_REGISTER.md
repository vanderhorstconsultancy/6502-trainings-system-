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

The historical DRC report in the source folder reports 501 violations, including shorts and clearance errors. Its timestamp is 2026-12-01, so it is not a fresh check of the loose 2026-12-03 board. The older KiCad README separately claims zero violations but calls the project interim and explicitly says not to manufacture. These conflicting records cannot establish a clean release.

KiCad CLI / GUI executables are not installed in the current working environment, so a fresh KiCad 10 ERC/DRC run cannot be performed here. Do not interpret the historical zero-violation statement as a current pass.

Required: open the exact loose PCB and schematic together in KiCad 10; confirm schematic/PCB consistency; run fresh ERC and DRC; resolve all errors; inspect accepted warnings; confirm board outline, two-layer stackup, footprints, mounting holes and power topology.

### 2. Power and clock
Status: CLOCK BASIS PARTLY CONFIRMED; POWER TOPOLOGY BLOCKED.

The recovered schematic text and PCB properties identify Y2 as an ECS-100A-010 1.000 MHz oscillator driving the 6502 PHI0 directly. Y1 is a separate 1.8432 MHz CMOS oscillator feeding the ACIA clock divider chain. This is consistent with the agreed architecture: no divide-by-two stage on the CPU clock; retain the separate 1.8432 MHz ACIA clock path.

However, the corrected BOM still lists Y2 as a 2.000 MHz oscillator and describes U11 as a CPU divide-by-two source. The BOM is therefore stale/inconsistent with the current board clock design and must be regenerated from the final board.

The recovered schematic's power notes describe a 9–12 V barrel input, PTC, TVS, SS34 diode, LM2596 buck converter and USB-C 5 V input with a source selector. This conflicts with the later agreed DC input / series diode / 7805 / no-USB-C design. The current board must be reconciled; the BOM's L7805 entry does not prove that a 7805 circuit is actually implemented.

Required design: DC input, series Schottky diode, 7805, no USB-C. Verify polarity, input range, diode current/drop, regulator dissipation at the intended load, heatsink clearance and decoupling. Recheck all power nets after the schematic/PCB changes.

### 3. BOM and supplier lists
Status: DRAFT — DO NOT PLACE FULL ORDER.

The corrected BOM workbook identifies C29 as 1.5 nF C0G/NP0 with 2.5 mm pitch and explicitly rejects the 5.08 mm pitch alternative. This part remains unresolved.

The supplier-response CSV is inconsistent with the corrected BOM: it includes obsolete C31 and C32 rows and groups 19 x 100 nF capacitors, whereas the corrected Rev P BOM records 18 pieces. It also includes an older 2.000 MHz Y2 oscillator and a CPU divider assumption, inconsistent with the 1 MHz direct CPU clock in the current PCB/schematic. Do not use it as the final purchase upload.

Verify all semiconductor manufacturer part numbers, package/pinout compatibility and quantities. Exclude already-owned CPU, ACIA, SRAM, EEPROM, VIA, oscillators and ZIF socket from purchase totals, while retaining any separately required conventional DIP sockets not already owned. Reconcile every BOM row to the final schematic and board before ordering.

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
| GitHub engineering audit | COMPLETE | Commit on main |
| Clock architecture audit | COMPLETE — source and BOM conflict recorded | Final BOM regenerated from frozen design |
| Power topology reconciliation | BLOCKED | Update schematic/PCB to 7805, remove USB-C, verify |
| KiCad 10 ERC/DRC | BLOCKED | Fresh clean reports for exact source |
| Final BOM / order CSV | OPEN | Same-revision BOM and verified MPNs |
| Gerber / Excellon | NOT STARTED | Reviewed fabrication export |
| Enclosure STL | NOT STARTED | Matched mechanical model |
| BIOS / monitor / BASIC | NOT PRESENT | Source, build and HEX checksums |
| Hardware bring-up checklist | NOT STARTED | Test procedure and recorded results |

## Immediate priority sequence

1. Reconcile the power topology and clock/BOM mismatch in the exact KiCad project.
2. Run KiCad 10 ERC/DRC on the reconciled board and resolve all errors.
3. Freeze the PCB revision and generate reviewed Gerbers/drills.
4. Rebuild the BOM and supplier order sheets from that exact revision.
5. Model the enclosure against the frozen PCB and verify clearances.
6. Build and test firmware; prepare the hardware bring-up checklist.

No PCB, enclosure or full component order should be placed until its relevant release evidence is complete.
