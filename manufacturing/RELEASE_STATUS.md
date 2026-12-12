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


## Fresh scheduled engineering run — 12 Dec 2026, 18:11 SGT

- Reconfirmed PCBKit active project `pvooy7m2oxmlqdp6v` (Single Board Rev P). Explicit schematic check: no syntax problems and no ERC violations. Explicit PCB check: no syntax problems, no DRC violations and no unconnected pads. The comparator reports only H1–H4 as four intentional PCB-only mounting-hole footprints; these are mechanical and not connected-pad mismatches.
- Fresh active-board enclosure check: **36/36 checks pass, zero failed**. Board 240.0 × 200.0 × 1.6 mm; base 245.7 × 205.7 × 14.1 mm; top 250.0 × 210.0 × 40.0 mm; both fit the 256 mm printer envelope. Largest overlap 0.0000 mm3. Minimum top-to-Aavid 523002B00000G heatsink gap 2.50 mm. ZIF lever, all eight display sightlines, J3/J4/JP1 access, 1U keycap envelope, barrel plug access and M3 hardware checks pass. CAD result only; no physical print validation.
- Re-ran normal-detail thermal and PDN analyses. U10 L7805 board temperature remains 93.2 °C at 50 °C still-air scenario with 1.13 W dissipation (model threshold 85 °C); the heatsink exterior model reaches about 93 °C. The +5 V rail at MAX7219 U6 peaks at 3.2 Ω around 37.6 MHz against 1.64 Ω target; estimated 152 mA step response is 487 mV. These are scenario/model outputs, not measured temperatures or ripple. Respect the owner's decision to assess the PDN on the first article; record U6 rail ripple and regulator/heatsink/nearby PCB temperatures under worst-case display load before extended operation.
- Regenerated the fabrication export from the active root PCB after the clean check: https://pcbkit.io/api/downloads/96001284-3183-4edc-af96-97c8bb464e61/board-fab.zip (available for approximately one week from this run). Export reports 2 copper layers, 240.0 × 200.0 mm, closed outline, 10 Gerbers, 1,012 plated holes (including 3 slots), 64 non-plated holes, 112 placements (109 top / 3 bottom), and 81 BOM lines. 46/112 parts have no JLCPCB part number; the export is for bare-board fabrication / manual sourcing, not turnkey assembly. Factory placement/rotation preview is still required.
- Rechecked U5 library search: no candidate found that simultaneously documents 24-pin THT construction, 15.24 mm row spacing, 2.54 mm pitch and a lead diameter suitable for the PCB's 0.80 mm drill. Do not substitute the earlier CONNFLY or XFCN catalogue options: their available library footprints were previously found to be SMD/8.89 mm row-spacing variants. CNC Tech 245-24-1-06 remains a dimensional candidate, but supplier evidence still does not state post diameter; the SKU discrepancy in older records must be reconciled before purchase.
- Fresh keycap page review: Ktechs White on Black with Sublegends remains listed in stock at S$35, 143 keys, Cherry profile, PBT dye-sub; the product page offers Korean/Japanese/Arabic sublegend variants but does not publish a key-by-key kit diagram confirming the required 20 single-unit legends/positions. Candidate only, not finalized. The required legends remain 0–9, A–F, R/G/S/X.
- Adapter search did not establish a verified regulated 8 V DC, >=1 A, centre-positive supply with an exact 5.5 mm OD / 2.0 mm ID plug for CUI PJ-102A. Do not substitute 5.5 × 2.1 mm or 5.5 × 2.5 mm plugs. The PJ-102A drawing confirms a 2.00 mm centre opening and 5.50 mm mating plug diameter.
- No schematic, PCB, enclosure source, BOM quantities, order lists, inventory checklist or workbook was modified. No purchase, payment or irreversible external action was made.

**Disposition: first-prototype candidate only; not production-approved and not turnkey-assembly-ready.**


## Scheduled verification and U5 supplier correction — 12 Dec 2026, 19:18 SGT

- Re-opened GitHub `main` and active PCBKit project `pvooy7m2oxmlqdp6v` before changes. Active root schematic SHA-256 remains `e6393636eb9bfc07950441f93089445abc416f66726ce607cb98021238dd0427`; active root PCB SHA-256 remains `dff3cb57e2b802e8406860777159d956a0a90a91e26515cee066771a7b2f798f`. No electrical design file was changed.
- Fresh explicit schematic ERC: no syntax problems and no violations. Fresh PCB DRC: no syntax problems, no DRC violations and no unconnected pads. PCBKit's schematic/PCB parity report lists only H1–H4 as extra PCB footprints, the four intentional mounting holes; its overall comparison therefore reports those four mechanical-only differences, not connected-pad net mismatches.
- Fresh active-board enclosure check: **36/36 pass**. Base 245.7 × 205.7 × 14.1 mm; top 250.0 × 210.0 × 40.0 mm; each fits 256 mm bed; no overlaps; minimum roof-to-Aavid heatsink clearance 2.50 mm. STL, STEP and 3MF outputs are present. This is CAD-only, not physical fit/strength validation.
- Fresh supplier-page review resolved the obsolete U5 DigiKey SKU: CNC Tech 245-24-1-06 is currently listed as **1175-2554-ND**, not the older 1175-1480-ND in the order documents. Current DigiKey Singapore listing: **S$1.47 each**, 806 listed in stock, 20-week manufacturer lead time; confirms 24-position through-hole kinked-pin socket, 2.54 mm post pitch, 15.24 mm row spacing and 3.15 mm termination-post length. It does **not** publish post diameter. Since the active PCB drill is 0.80 mm, U5 remains a candidate only until the post diameter is confirmed with the supplier or a physical sample.
- Corrected the stale U5 supplier SKU and clarified this dimensional hold in `manufacturing/ASSEMBLY_SOCKET_BOM.csv`, `purchasing/Other_Suppliers_Order.csv` and `purchasing/Inventory_Checklist.csv`. No quantities, price, or approval status were changed. The same three GitHub files were updated sequentially and fetched again for verification.
- Ktechs White on Black with Sublegends remains S$35, 143-key Cherry-profile PBT dye-sub, but listing does not expose a key-by-key kit map confirming all required 20 1U legends. Exact coverage remains unverified. No exact regulated 8 V, ≥1 A, centre-positive 5.5 × 2.0 mm adapter SKU found; 2.1/2.5 mm plugs remain rejected.
- No PCB/schematic geometry, BOM quantities, or purchase authorization changed. No orders, payments or irreversible external changes were made. Workbook binary copies were not modified in this run; reconcile/regenerate them with the corrected text CSVs before treating the purchasing pack as fully synchronized.

**Disposition: first-prototype candidate only; not production-approved and not turnkey-assembly-ready.**
