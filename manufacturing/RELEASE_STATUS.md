# Rev P release and order status — 8 December 2026

**Disposition: ready to prepare one first-article PCB fabrication and one ASA case print after the factory Gerber preview is checked; not production-approved. No order or paid print job has been submitted.**

## Current source and board verification
- Authoritative KiCad source is the live PCBKit project `pvooy7m2oxmlqdp6v`; the GitHub source archive was refreshed on 8 Dec 2026. The earlier GitHub backup was stale (function labels RESET/GO/STEP/EXAM and C29=3.9 nF); the current source is 0–9, A–F, R/G/S/X and C29=2.2 nF.
- Integrated two-layer through-hole PCB, 240 × 200 mm, 1.6 mm FR-4. CPU Y2 1 MHz directly clocks PHI0; separate 1.8432 MHz Y1 divided by four to 460.8 kHz for ACIA.
- KiCad 10 DRC: zero errors, zero unconnected pads and zero footprint errors; 22 warnings are custom `parts` library configuration only. ERC: zero errors; 23 local footprint-link configuration warnings for the same custom library setup.
- Schematic/PCB parity: zero connected-pad net mismatches; 34 explicit NC pins and four intentional PCB-only mounting holes. Address decoder passes all 65,536 addresses.
- Current PCBKit Gerber export: 10 Gerber files, closed outline, 1,012 plated holes (including three slots), 64 non-plated holes, 112 placements (109 top / 3 bottom), 81 BOM lines. 46/112 parts lack LCSC/JLCPCB codes; this is bare-board fabrication, not turnkey assembly.
- Current one-week PCB fabrication download is in `manufacturing/GERBER_DOWNLOAD.txt`. Inspect the factory preview before submitting any order.

## Enclosure
- Current board-derived ASA case: 36 mechanical checks passed, zero failed. Base 245.8 × 205.8 × 14.1 mm; top 249.4 × 209.4 × 40.0 mm; both fit a 256 mm bed separately.
- Displays, ZIF lever, connectors, barrel plug access, 1U MX keycap envelope, four M3 × 5.7 mm heat-set inserts and four M3 × 8 mm screws pass CAD checks.
- User accepts 2.50 mm roof-to-heatsink CAD clearance for the first prototype. Verify actual heatsink and mounting hardware before assembly.
- Current case package: `release/03_enclosure/RevP_ASA_Case_2026-12-08.zip.xz`; run `release/03_enclosure/reassemble_case.sh` to recover the ZIP and verify its SHA-256.

## User decisions and remaining procurement
- User accepts the modelled 5 V PDN concern for first-prototype evaluation; do not delay the prototype solely for the 2.52 Ω / 100 MHz model result. Measure ripple at MAX7219 U6 under full display load; this is not production sign-off.
- Key legends confirmed: `0 1 2 3 / 4 5 6 7 / 8 9 A B / C D E F / R G S X`. Use standard 1U MX-cross-stem caps; exact profile/supplier remains open.
- Switches provisionally CHERRY MX2A-11NW linear 5-pin PCB mount; confirm feel before buying, but it does not block bare-board fabrication.
- Adapter target: regulated 8 V DC, 1 A, centre-positive 5.5 mm OD × 2.00 mm ID plug for CUI PJ-102A. No exact SKU confirmed; 5.5 × 2.1 and 5.5 × 2.5 mm plugs are not approved substitutes. J4 offers separate regulated 5 V bring-up input via JP1.
- R11 is now sourced as Yageo MFR-25FBF52-10K, 10 kΩ, 1%, 250 mW axial THT; LCSC C1519255. PCBKit parts-library snapshot: USD $0.020 each, stock 16,313 on 8 Dec 2026; recheck live price and stock at order time.

## First-article tests
Measure 5 V ripple, regulator/heatsink temperature, CPU/ACIA clocks, UART levels, keypad, MAX7219 and EEPROM CE/OE/WE timing and full-image readback. Do not describe the design as production-ready until physical validation is complete.
