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


## Independent follow-up verification — 8 Dec 2026, 17:12 Singapore time
- Active PCB explicitly selected as `board.kicad_pcb` (the project contains 147 PCB files including archived trials; never rely on an implicit default).
- PCBKit check: no syntax problems; KiCad board DRC reports no violations and nothing unconnected. Schematic check: no syntax problems and no ERC violations. Independent KiCad CLI 10.0.8 reports 22 DRC and 23 ERC warnings, all local custom `parts` library configuration warnings; zero unconnected pads and zero footprint errors.
- The first explicit schematic/PCB comparison found R11's PCB footprint lacked hidden sourcing properties present in the schematic. The live PCB footprint was updated with matching hidden MPN, Manufacturer, LCSC, Supplier and Supplier Part Number values. A second comparison confirms the R11 mismatch is gone; only H1–H4 remain as four intentional PCB-only mounting-hole footprints. No electrical geometry, pads, nets, tracks or placement was changed.
- Fresh PCBKit manufacturing export after this metadata correction: https://pcbkit.io/api/downloads/91076422-48f2-4d9a-a653-c4004a3812a2/board-fab.zip (one-week link); 10 Gerbers, closed outline, 1,012 plated holes including three slots, 64 NPTH, 112 placements (109 top / 3 bottom), 81 BOM lines. 46/112 parts have no LCSC/JLCPCB code; not turnkey assembly.
- Explicit active-board enclosure check: all 36 checks pass. Base 245.8 × 205.8 × 14.1 mm; top 249.4 × 209.4 × 40.0 mm; minimum top/heatsink gap 2.50 mm; both fit the 256 mm bed. Existing STL/STEP/3MF package was already generated 8 Dec 03:59 UTC from the same board geometry; this check-only pass did not rebuild it.
- BOM audit: 112 references; one blank MPN is Y2, the user's owned 1 MHz oscillator whose exact manufacturer part number is not recorded. This is not a purchase-MPN gap. Seven owned IC/oscillator/ZIF items are marked owned. 46 missing LCSC/JLCPCB codes are a separate assembly limitation.
- Adapter remains unresolved: local catalog search did not find a regulated 8 V / 1 A supply with exact 5.5 × 2.0 mm centre-positive plug. Common SG listings surfaced 2.1 mm or 2.5 mm plugs and are explicitly rejected as unverified. Do not substitute without a correct plug or a verified cable/plug change.
- Keycap candidate: Keyreative blank Cherry-profile ABS caps from Ktechs Singapore, listed from SGD 9 for an add-on kit; exact base/add-on coverage of 20 × 1U keys and total price are not yet confirmed. Blank caps require durable labels/legend marking. The user's required legends remain `0–9, A–F, R, G, S, X`.
- Release remains first-prototype only. Factory Gerber preview, actual adapter, exact keycap kit coverage, and physical first-article tests remain outstanding.


## Fresh active-project verification — 12 Dec 2026, 12:14 SGT
- Explicit PCBKit check of active `board.kicad_sch`: no syntax problems and no ERC violations. Explicit check of active `board.kicad_pcb`: no syntax problems, no DRC violations and nothing unconnected. Netlist comparison identifies only H1–H4 as intentional PCB-only mounting-hole footprints.
- KiCad CLI 10 independently reports 0 ERC errors (23 custom `parts` footprint-link configuration warnings) and 0 unconnected pads / 0 footprint errors (22 custom `parts` library-enable warnings). The PCBKit explicit checks are clean; warnings are library configuration, not reported copper/clearance violations.
- Fresh enclosure check: 36/36 pass. Base 245.7 × 205.7 × 14.1 mm; top 250.0 × 210.0 × 40.0 mm; both fit 256 mm printer envelope. Minimum top-to-heatsink clearance remains 2.50 mm. CAD pass is not printed-fit or strength validation.
- Fresh DC/thermal/PDN analyses: at the modelled 305 mA +5 V load, copper drop to JP1.1 is 6.29 mV. Thermal model at 50 °C still air predicts U10 board temperature 93.2 °C with 1.13 W dissipated, above the 85 °C model threshold. PDN model predicts +5 V at U6 peaks at 3.2 Ω / 37.6 MHz against 1.64 Ω target (1.9×); estimated 152 mA step response is 487 mV. These are scenario/model outputs, not measurements. Thermal and display-rail behaviour must be measured on the first article before extended operation.
- Ktechs current listing confirms the existing White-on-Black with Sublegends candidate is in stock, 143 keys, Cherry profile, PBT dye-sublimated, S$35. Still confirm the exact 20 required 1U key positions/variant before purchase. No exact regulated 8 V, ≥1 A, centre-positive 5.5 × 2.0 mm adapter SKU found; 5.5 × 2.1 mm and 5.5 × 2.5 mm plugs remain unapproved.
- No PCB/schematic geometry, BOM, purchasing or workbook changes. No order/payment. First-prototype only; factory preview and physical tests remain mandatory.
