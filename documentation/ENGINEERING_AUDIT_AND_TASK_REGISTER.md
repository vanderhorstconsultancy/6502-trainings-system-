# Engineering audit and task register — 7 December 2026

## Completed

- Located the newest 7 December PCBKit project and established the root KiCad PCB/schematic as the source of truth.
- Confirmed Y2 is the user's 1.000 MHz oscillator directly on 6502 PHI0; no CPU divider. Y1 is a separate 1.8432 MHz source divided by four to 460.8 kHz for the ACIA.
- Confirmed the existing J1 → F1 → D1 → L7805ABV U10 supply path; regulated 8 V DC is preferred (9 V fallback), with no USB-C power connector.
- User decision (17 Dec): retain the existing 7805 power design unchanged and use a current-limited 8.0 V bench supply for the first prototype; adapter sourcing is not a blocker for initial bring-up.
- Updated the release guard, schematic annotations, current design note, status file and assembly checklist to remove stale 2 MHz / 921.6 kHz assumptions.
- Removed the incorrect 2 MHz MPN from the user's owned 1 MHz oscillator record.
- Corrected five schematic/PCB footprint value mismatches. The parity helper now accepts the four intentional PCB-only mounting holes.
- KiCad 10 DRC completed: zero unconnected pads and no copper/design-rule errors. The report still includes 21 custom footprint library configuration warnings, 34 explicit NC pad parity messages and four intentional mounting-hole messages.
- KiCad 10 ERC completed: zero errors; 22 project-local footprint-link configuration warnings remain.
- Address decode verified across all 65,536 addresses.
- Four firmware regression suites passed. ROM image is 32,768 bytes and the Intel HEX was decoded and compared byte-for-byte against the BIN.
- Enclosure regenerated against the current root board; all 36 mechanical checks pass.
- Current Gerber/drill export generated: 2 layers, 240 × 200 mm, closed outline, 1,012 plated holes, 64 non-plated holes, 112 placements.
- Purchasing workbook and CSVs regenerated from the active schematic netlist and cross-checked against the current PCB. The user's seven owned board parts and separate ZIF socket are excluded from buying.
- Complete release archive created and split into six parts for GitHub backup.

## Current purchasing baseline

- 112 fitted PCB components.
- Confirmed owned: U1 CPU, U2 SRAM, U3 EEPROM, U4 VIA, U5 ACIA, Y1 1.8432 MHz oscillator, Y2 1.000 MHz oscillator; separate 28-pin ZIF socket also owned.
- 54 grouped Mouser search lines, excluding owned parts and the 20 keypad switches.
- Preferred supplier list includes schematic MPNs, supplier part numbers and URLs where recorded.
- R11 is assigned Yageo MFR-25FBF52-10K (LCSC C1519255); verify live stock and price at purchase time.
- 46/112 parts currently have no JLCPCB/LCSC code; turnkey assembly will need owner-supplied parts or hand soldering.
- Supplier prices and live stock are not verified; the workbook is a sourcing list, not a live quote.

## Open before production release

1. Inspect the factory Gerber preview and order one first-article prototype only.
2. Assemble and bench-test reset, CPU clock, memory map, VIA, ACIA, keypad, MAX7219 and EEPROM write interlock.
3. With the existing L7805 supply retained, measure U10/heatsink, PCB and ASA case temperatures at full display load using the 8.0 V bench supply. The latest thermal analysis is a model, not a measurement; sustained operation remains on hold pending physical readings.
4. Measure +5 V ripple/PDN at MAX7219 U6. The latest 17 Dec model peaks at 3.2 Ω around 37.6 MHz versus a 1.64 Ω target; the modelled 152 mA load step is about 487 mV, not a physical measurement.
5. Complete and test the SRAM-resident serial EEPROM updater, including transfer integrity and full-image readback.
6. Resolve the local custom footprint library registration on the target KiCad workstation and archive clean target-machine reports.
7. Rebuild the final BOM/Gerber/enclosure against the measured prototype revision before any production batch.

## Disposition

A single first-article prototype is reasonable after factory-preview inspection. The user will bench-power the unchanged 7805 design first; this is not a production-qualified design.
