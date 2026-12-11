# Rev P first-prototype assembly and bring-up checklist

## Before placing the first prototype order
- [ ] Confirm the current Gerber ZIP and factory preview are from the 7 December 2026 root PCB (240 x 200 mm, two layers).
- [ ] Confirm U1 CPU, U4 VIA, U2 SRAM, U3 EEPROM and U5 ACIA package/pinouts match the board footprints.
- [ ] Confirm all 40 passive/fuse references are through-hole and verify lead pitch/body diameter.
- [ ] Fit the user's 1.000 MHz Y2 oscillator directly to CPU PHI0. No CPU divide-by-two stage is used.
- [ ] Fit the separate user's 1.8432 MHz Y1 oscillator; U11 divides this ACIA source by four to 460.8 kHz.
- [ ] Confirm the 28-pin ZIF socket is on hand and matches the U3 footprint.
- [ ] Confirm 8 x SC56-11EWA common-cathode display pinout and height.
- [ ] Confirm 20 x 5-pin Cherry MX-compatible switches and keycap legends/plate fit.
- [ ] Confirm M3 heat-set inserts, M3 x 8 mm screws and 21 C/W TO-220 heatsink fit.
- [ ] Review the current BOM MPNs, package, lead pitch and preferred supplier. Verify current stock and price; R11 still needs a selected 10 kΩ axial part.
- [ ] Review Gerber preview, plated/non-plated drill files, slots, board outline and component rotations.

## PCB assembly
- [ ] Inspect bare PCB against the current schematic and Gerber layers before fitting parts.
- [ ] Check all IC socket orientation/notches and pin-1 markers.
- [ ] Fit low-profile resistors, diodes and capacitors first; observe diode/capacitor polarity.
- [ ] Fit IC sockets, headers, switches, displays, DC jack, reset switch, fuses and regulator.
- [ ] Do not insert CPU/EEPROM/other ICs until power rail and orientation checks pass.
- [ ] Verify J3 is TTL UART only (GND, TX, RX); never connect RS-232 voltage levels or adapter VCC to J3.
- [ ] Set JP1 for only one selected 5 V source; never parallel the onboard regulator and external 5 V source.
- [ ] Use a regulated 9 V DC barrel adapter. Do not use 12 V as the normal input; it increases 7805 heat.

## First power-up / test
- [ ] With ICs removed, check for shorts between +5 V and GND.
- [ ] Apply current-limited 9 V DC and verify polarity, input path and regulated 5 V.
- [ ] Check regulator/heatsink temperature at maximum intended load, in the closed case.
- [ ] Verify CPU PHI0 at 1.000 MHz and ACIA clock at 460.8 kHz with an oscilloscope/frequency counter.
- [ ] Verify MC68B50 E/bus-enable timing and reset behaviour.
- [ ] Fit ICs with power off; check monitor banner at 28,800 baud, 8N1 (or 7,200 baud if configured for /64).
- [ ] Test monitor examine/deposit/run and BASIC PRINT, loops, INPUT, GET and Ctrl-C.
- [ ] Test keypad row/column scan and MAX7219 display driver on real hardware; software model tests are not hardware tests.
- [ ] Program EEPROM externally for initial use; the complete SRAM-resident serial updater is not yet validated.
- [ ] Record measured rails, clocks, temperatures, serial results and firmware hash.

## Prototype release sign-off
- [ ] KiCad ERC/DRC and schematic/PCB parity reviewed on target KiCad installation.
- [ ] Factory Gerber preview, drill map, slots and rotations checked against the signed-off board revision.
- [ ] EEPROM updater tested end-to-end, or explicitly disabled and external programming procedure accepted.
- [ ] Hardware bring-up checks signed off before any production batch.
- [ ] Re-export Gerbers and record SHA256 after any board change.

## Assembly provider instruction — 12 December 2026
**Do not supply or install the IC chips. Install the empty sockets only, including the U3 28-pin ZIF socket.** The U3 ZIF socket is customer-owned and will be supplied to the assembler. Fit the DIP-14 socket at Y2, but leave the owner's 1.000 MHz oscillator out. Do not install any IC chips at U1,U2,U3,U4,U5,U6,U7,U8,U9,U11,U13,U14,U15 or U16. The owner will insert the chips with power disconnected after power, polarity and clock checks. U10 is a non-socketed TO-220 regulator and remains a normal board component. Use `manufacturing/ASSEMBLY_SOCKET_BOM.csv` for socket references, footprints, quantities and supplier candidates. Confirm the assembler accepts through-hole socket soldering; this is not a turnkey JLC assembly pack.
