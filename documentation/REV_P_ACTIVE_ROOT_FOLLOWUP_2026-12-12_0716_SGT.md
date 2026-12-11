# Rev P active-root follow-up — 12 December 2026, 07:16 SGT

## Source baseline
- GitHub branch: `main`, prior head `24d0ef85609eb88c2d75efa3965c199983845018`.
- PCBKit project: `pvooy7m2oxmlqdp6v`, active root files explicitly used (not archived candidates).
- `board.kicad_sch` SHA-256: `e6393636eb9bfc07950441f93089445abc416f66726ce607cb98021238dd0427`.
- `board.kicad_pcb` SHA-256: `dff3cb57e2b802e8406860777159d956a0a90a91e26515cee066771a7b2f798f`.
- Neither active design file was changed.

## Fresh KiCad 10.0.8 checks
Direct CLI checks were run against the active root files on 12 Dec 2026:
- Schematic ERC exit 0; 23 warnings, 0 errors. All 23 are footprint-link configuration warnings because local `parts` library is not enabled in the headless KiCad configuration (R11 also reports an empty library nickname in that configuration).
- PCB DRC exit 0; 22 warnings, 0 errors; 0 unconnected pads; 0 footprint errors. All 22 warnings concern the local `parts` footprint library not being enabled in the headless configuration.
- These results are not a clean warning-free sign-off. The custom library configuration should be made portable and the checks repeated. The warnings do not report electrical shorts, clearance violations or unconnected pads.

## Fresh enclosure check
Explicitly targeted `board.kicad_pcb`: **36 checks passed, 0 failed**.
- Board 240 × 200 mm, 1.6 mm.
- ASA base 245.7 × 205.7 × 14.1 mm; top 250 × 210 × 40 mm.
- Both are closed solids and fit 256 × 256 × 256 mm printer envelope.
- Largest overlap 0.0000 mm³.
- Minimum gap 2.50 mm from top to Aavid 523002B00000G heatsink.
- Display sightlines, ZIF service access, connectors, 20 standard 1U keycap envelope, J1 plug approach, switch access and four M3 insert/screw assemblies pass CAD checks.
- CAD geometry only; printed tolerances, strength and thermal behaviour remain untested.

## Fresh fabrication export
PCBKit exported the active root PCB:
https://pcbkit.io/api/downloads/629f459c-1442-4b0e-9b99-b072b5b4df18/board-fab.zip
- 2 copper layers, 240 × 200 mm, closed outline, 10 Gerber files.
- 1,012 plated holes (3 slots); 64 non-plated holes.
- 112 placements (109 top, 3 bottom); 81 grouped BOM lines.
- 46/112 components lack JLCPCB/LCSC part numbers. Factory placement/rotation preview still needs manual inspection. Treat this as bare-board plus manual sourcing/assembly, not turnkey assembly.

## Procurement recheck
- The PCBKit purchasing BOM contains 112 rows. Its separate `manufacturing/BOM_missing_MPN.csv` is empty, consistent with the prior status that purchase MPNs are populated; this does not remove the 46 factory assembly-code gap.
- Key legends remain exactly `0–9, A–F, R, G, S, X`.
- Ktechs currently lists Keyreative Blank Cherry Profile keycaps as in stock. The product page shows S$40 for Base Kit + Add-on Kit, Cherry profile, ABS, 1.25 mm, blank surfaces. It does not enumerate the exact 20 1U caps or explicitly confirm MX-cross compatibility. Candidate only; do not mark approved or place an order: https://ktechs.store/products/keyreative-blank-cherry-profile-keycaps
- No exact adapter SKU verified. Requirement remains regulated 8 V DC, minimum 1 A, centre-positive, 5.5 mm OD / 2.0 mm ID to match CUI PJ-102A. Do not substitute 5.5 × 2.1 mm or 2.5 mm.
- Existing 9 Dec price evidence is historical, not a live quote. No BOM, order-list, inventory or workbook changes were justified.

## Risks and disposition
- Modelled regulator temperature: 93.2 °C at 50 °C still-air assumption, 1.13 W dissipation; physical measurement required.
- MAX7219 U6 +5 V PDN model peak: 3.2 Ω at 37.6 MHz against 1.64 Ω target; measure ripple under full display load.
- Physical checks still required: clocks, UART, keypad, display, EEPROM timing/readback, regulator/heatsink temperature, 5 V ripple, printed fit and case strength.
- Status: **first-prototype candidate only; not production-approved and not turnkey-assembly-ready**.
- No order, payment or irreversible external action was made.
