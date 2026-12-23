# Rev P release and order status — updated 21 December 2026, 21:19 SGT

**Current disposition: HOLD — first-prototype candidate only; not production-approved.** Latest native PCBKit check: 2 schematic semantic errors and 1 PCB footprint-land error on SW21; 4 mechanical-hole warnings H1–H4; 11 stacked-track warnings. Fresh local-only factory package is blocked on SW21 and H1–H4. Do not submit.

No orders, payments, quote uploads, fabrication submissions or paid print jobs have been made.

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
- R11 is sourced as Yageo MFR-25FBF52-10K, 10 kΩ, 1%, 250 mW axial THT; LCSC C1519255. Recheck live price and stock at order time.

## First-article tests
Measure 5 V ripple, regulator/heatsink temperature, CPU/ACIA clocks, UART levels, keypad, MAX7219 and EEPROM CE/OE/WE timing and full-image readback. Do not describe the design as production-ready until physical validation is complete.

## Fresh scheduled verification — 23 December 2026, 10:16 SGT
- Reopened PCBKit projects and GitHub `main`. Current GitHub HEAD before this correction was `7cc176a55c6f180176c1b45e7cdef699916416b7`.
- Recomputed authoritative PCBKit source hashes: `board.kicad_sch` = `40632c665f4bc92237eb83cdf769eede6056d788be1c8366f0e028274ecebfda`; `board.kicad_pcb` = `ff1c486d436f16d77287ca84c054532d1a3a3a195b5a8e90773e12478d56a5d7`.
- Ran `pcbkit check board.kicad_sch board.kicad_pcb --json --all` against those explicit root files. Result: **3 errors and 4 warnings**, not 3 errors and 15 warnings. The 3 errors remain two SW21 joined-contact schematic errors and one SW21 footprint-land mapping error. The 4 warnings are H1–H4 board-only mechanical mounting holes. The eleven stacked-track warnings are still cleared. No schematic or PCB source was modified.
- The earlier 08:14 release-status header and older historical entries still contain pre-cleanup counts; this 10:16 section is the latest authoritative native check and supersedes those older warning counts.
- Separate enclosure project remains blocked: its board SHA-256 is `dff3cb57e2b802e8406860777159d956a0a90a91e26515cee066771a7b2f798f`, not the active cleaned board hash above; its schematic also differs. Existing outputs are PETG and the sandbox lacks Python `OCP`. No enclosure outputs were regenerated.
- Current public supplier refresh: element14 Singapore lists exact Kingbright SC56-11EWA, 430 in stock, S$2.650 incl GST each at qty 1 and S$2.170 incl GST each at qty 10. Eight at qty-1 tier = S$21.20 incl GST before delivery; 10 at qty-10 tier = S$21.70 incl GST before delivery (two spares). DigiKey lists 9,748 at S$3.62 ex-VAT; Mouser lists 1,220 at S$3.45. No MPN substitution. Sources: https://sg.element14.com/kingbright/sc56-11ewa/display-seven-segment-19-05mm/dp/1142441 ; https://www.digikey.sg/en/products/detail/kingbright/SC56-11EWA/2163728 ; https://www.mouser.sg/en/ProductDetail/Kingbright/SC56-11EWA
- Yuzu's current custom keycap page prices orders below 45u at US$1.10/u, so 20 × 1u remains US$22 before shipping. The page confirms made-to-order customization and photo approval; the current public page does not confirm a fixed US$15 Singapore shipping amount. Treat US$37 delivered as an older indicative estimate only, not a current checkout quote. KAM remains preferred but exact profile, legends, clearance and final delivered cost are not approved. Source: https://yuzukeycaps.com/custom-keycaps
- No exact regulated 8 V DC, ≥1 A, centre-positive 5.5 × 2.00 mm adapter was established. The 5.5 × 2.1 mm and 2.5 mm alternatives remain rejected. Use the current-limited 8.0 V bench supply for initial bring-up.
- BOM quantities, order quantities, inventory ownership, workbook and electrical source were not changed. No order, payment, quote upload, fabrication submission or paid print.
- **Disposition: HOLD — first-prototype candidate only; not production-approved.** Next gates: physical SW21 continuity/orientation and coordinated correction; classify H1–H4; refresh GitHub KiCad binary archive and manufacturing outputs from the cleaned PCB; rebase and revalidate ASA enclosure; reconcile binary purchasing workbook; complete first-article electrical, thermal and mechanical tests.

## Price-display clarification — 23 December 2026, 10:16 SGT
The element14 result labels the main displayed price as S$2.650 at quantity 1 and shows the GST-inclusive equivalent in parentheses as S$2.8885. At quantity 10 the corresponding figures are S$2.170 ex-GST and S$2.3653 incl-GST. Therefore eight at the single-unit tier total S$23.108 incl-GST before delivery; ten at the quantity-10 tier total S$23.653 incl-GST before delivery. This clarification supersedes the incorrectly labelled and calculated figures in the immediately preceding 10:16 sourcing bullet. Source: https://sg.element14.com/kingbright/sc56-11ewa/display-seven-segment-19-05mm/dp/1142441


## Fresh source/enclosure reconciliation — 23 December 2026, 12:19 SGT

See [REV_P_SOURCE_ENCLOSURE_RECONCILIATION_2026-12-23_1219_SGT.md](../documentation/REV_P_SOURCE_ENCLOSURE_RECONCILIATION_2026-12-23_1219_SGT.md) for the fresh PCBKit and GitHub comparison. The authoritative board remains 3 errors/4 warnings (SW21: two schematic joined-contact errors and one footprint-land error; H1–H4: four mechanical warnings). The separate enclosure project has different schematic and PCB hashes from the authoritative source. Its saved 28-check report and build manifest are PETG, not ASA; OCP is unavailable, so no current ASA rebuild has been verified. The older enclosure README's 36-check ASA statement must not be treated as verification of these current case-project files. Adapter remains unqualified; KAM keycaps remain provisional. The workbook and order/inventory records were not reconciled in this run. **Disposition remains HOLD — first-prototype candidate only; not approved for fabrication or production.**


## Scheduled verification — 23 December 2026, 13:17 SGT

See [REV_P_SCHEDULED_VERIFICATION_2026-12-23_1317_SGT.md](../documentation/REV_P_SCHEDULED_VERIFICATION_2026-12-23_1317_SGT.md). A fresh native PCBKit check on the authoritative project confirms **3 errors and 4 warnings**: two SW21 joined-contact schematic errors, one SW21 footprint-land mapping error, and four board-only H1–H4 warnings. Active source hashes remain `40632c665f4bc92237eb83cdf769eede6056d788be1c8366f0e028274ecebfda` (schematic) and `ff1c486d436f16d77287ca84c054532d1a3a3a195b5a8e90773e12478d56a5d7` (PCB). No physical SW21 continuity/orientation evidence was available; no electrical edit was made. Enclosure project remains unsynchronized and OCP remains unavailable, so no fresh ASA output. Current element14 and Yuzu public pricing is recorded in the audit; exact Singapore keycap shipping and an exact 8 V / 1 A / 5.5 × 2.00 mm adapter remain unqualified. Workbook/BOM/order/inventory records were not changed. **HOLD — first-prototype candidate only; not approved for fabrication or production.**


## Active PCBKit correction — 23 December 2026, 16:18 SGT

See [REV_P_ACTIVE_PCBKIT_CORRECTION_2026-12-23_1618_SGT.md](../documentation/REV_P_ACTIVE_PCBKIT_CORRECTION_2026-12-23_1618_SGT.md). In the active PCBKit working copy, SW21's custom symbol contact groups were corrected to B3F-1000's joined pins 1+3 and 2+4; PCB pad numbers 2 and 3 were swapped in place to match the canonical lands. All four physical pads were retained for the user's external wired reset switch. The active-root native check now reports **0 PCB errors, 4 H1–H4 mechanical warnings, 0 schematic errors and 0 schematic warnings**. KiCad reports zero unconnected pads and zero clearance violations; its 22 DRC and 23 ERC warnings are local custom footprint-library configuration/link warnings. All net classes and the global minimum are 0.25 mm. This is not JLCPCB DFM approval. The active PCBKit hashes now differ from the GitHub compressed KiCad archive, which has not yet been rebuilt; no new Gerbers or manufacturing package were released. Adapter remains unqualified; Yuzu's 20-key price remains US$22 before shipping, with exact Singapore checkout total unconfirmed. No BOM quantities, workbook, inventory or order records changed. **HOLD — first-prototype candidate only; not approved for fabrication or production.**


## Active-root verification and sourcing refresh — 23 December 2026, 17:15 SGT

See [REV_P_ACTIVE_ROOT_AUDIT_2026-12-23_1715_SGT.md](../documentation/REV_P_ACTIVE_ROOT_AUDIT_2026-12-23_1715_SGT.md). The active PCBKit source now passes its targeted semantic check with **0 errors**: the schematic has 0 errors/warnings and the PCB has 4 warnings for intentional board-only H1–H4 mounting holes. KiCad DRC reports 0 clearance violations, 0 unconnected pads and 0 footprint errors; 22 DRC warnings and 23 ERC warnings are custom `parts` library configuration/link warnings. The global minimum and all eight net classes are 0.25 mm.

SW21 is retained as a four-pad landing footprint for the external wired momentary reset switch. Verified active pad nets are pad 1 and pad 3 = RESET_N; pad 2 and pad 4 = GND, matching the B3F-1000 internal pairs 1+3 and 2+4.

A local factory package was generated and held against the active board. It contains 12 Gerber/drill/job outputs, 112 BOM references in 81 groups and 116 placements. It remains blocked by H1–H4 not being in the schematic/BOM. 74 placements require visual review; no JLCPCB upload or quote was submitted. Some factory-coded parts are currently zero stock (R3 C1371014 and SC56-11EWA C6671987), and many parts have no factory code, so turnkey assembly is not qualified.

The GitHub ASA enclosure report records 36/36 checks passing but its recorded board hash differs from the current active PCB hash; it is not a fresh enclosure verification. The separate PCBKit enclosure project remains a different PETG artefact. Rebase the ASA case on the current PCB before relying on its outputs.

Current accessory search: Yuzu custom 1U keycaps are US$1.10 each below 45 units (US$22 for 20) plus shipping listed at US$15 to most destinations; exact Singapore checkout amount and import charges remain unconfirmed. A custom KAM profile with the exact 20 legends remains the preferred candidate, pending proof and physical clearance. No exact 8 V / ≥1 A / centre-positive / 5.5 × 2.00 mm adapter was found. 8 V / 1 A and 9 V / 1 A examples with 5.5 × 2.1 mm plugs are rejected; use the current-limited 8.0 V bench supply for initial bring-up.

BOM, supplier order lists, inventory checklist and workbook were not changed because no new adapter SKU or complete keycap quote is approved. **Disposition remains HOLD — first-prototype engineering candidate only; not approved for fabrication or production.** No orders, payments, paid prints, external quote uploads or fabrication submissions.


## Scheduled refresh — 23 December 2026, 19:18 SGT

See [REV_P_SCHEDULED_REFRESH_2026-12-23_1918_SGT.md](../documentation/REV_P_SCHEDULED_REFRESH_2026-12-23_1918_SGT.md). Fresh active PCBKit root hashes are PCB `4eaaace22a321bbe30ee69dd5a4a62bd7e5b4d2112c8d7f6041a17a2cf00e99c`, schematic `05e2f122ebe6eba134ada10c132b145ec6fd07dd3119cbcad928a12cb5b5fd5b`, and project `09baea276ff0b1b6ddcf11efdf7227b40e87f8d51f1f4787b139eaab7e4c3513`. Fresh semantic check: 0 errors, 4 H1–H4 mechanical warnings. KiCad DRC: 22 custom library warnings, zero unconnected pads and no clearance violation reported. ERC: 23 custom library warnings. SW21 remains 4 pads, 1+3 RESET_N and 2+4 GND for external momentary wiring.

Public sourcing refresh: Yuzu custom 1U pricing remains US$1.10 each below 45U; 20 caps = US$22 base, current shipping guidance says US$15 to most destinations and Singapore usually under a week after dispatch, but checkout total and final artwork proof remain pending. Element14 Singapore lists exact Kingbright SC56-11EWA, 430 stock, S$2.650 ex-GST at qty 1 and S$2.170 ex-GST at qty 10; 8 pcs = S$23.108 incl GST before delivery, 10 pcs = S$23.653 incl GST before delivery. These are public snapshots, not reserved stock. No exact 8 V / >=1 A / centre-positive / 5.5 x 2.00 mm adapter was verified.

No BOM/order/inventory/workbook changes: the adapter remains unqualified, keycap proof and checkout remain pending, and factory/enclosure blockers remain. The active PCBKit root still differs from the GitHub KiCad archive; ASA enclosure outputs remain based on an older board hash. **HOLD — first-prototype engineering candidate only; not approved for fabrication or production.** No purchases, payments, external quote uploads or fabrication submissions.


## Scheduled engineering audit — 23 December 2026, 20:15 SGT

See [REV_P_SCHEDULED_AUDIT_2026-12-23_2015_SGT.md](../documentation/REV_P_SCHEDULED_AUDIT_2026-12-23_2015_SGT.md). A fresh targeted check of the active PCBKit root files reports 0 PCBKit errors and four warnings for intentional board-only H1–H4 mounting holes. KiCad DRC reports zero unconnected pads and no copper-clearance violation; its 22 warnings are custom `parts` footprint-library configuration warnings. ERC reports zero errors and 23 custom footprint-library configuration/link warnings. Active PCB, schematic and project SHA-256 values are recorded in the audit. SW21 remains retained with pads 1+3 RESET_N and pads 2+4 GND for the external wired reset switch.

Current public procurement observations: Element14 Singapore lists exact Kingbright SC56-11EWA at S$2.650 ex-GST each for qty 1 and S$2.170 ex-GST each at qty 10; 8 units are S$23.108 incl. GST before delivery, while 10 are S$23.653 incl. GST before delivery. Yuzu confirms custom 1U keycaps at US$1.10/u below 45u and US$15 shipping to most destinations; 20 caps imply a US$37 planning subtotal, but the exact Singapore checkout charge remains unconfirmed. KAM remains preferred pending photo proof and physical fit. No exact regulated 8 V / ≥1 A / centre-positive / 5.5 × 2.00 mm adapter was verified; 2.1 mm and 2.5 mm alternatives remain rejected.

H1–H4 still block clean factory BOM representation; 74/116 placements previously needed visual review; the previous ASA enclosure outputs do not match the active PCB hash. No BOM quantities, order lists, inventory, workbook, PCB, schematic, Gerbers or enclosure files were changed. No orders, payments or fabrication submissions. **HOLD — first-prototype engineering candidate only; not approved for fabrication or production.**


## Scheduled source and procurement refresh — 23 December 2026, 21:15 SGT

- Re-read GitHub `main`; latest commit before this refresh was `51014ec734acbc178f63365340a65b5d1924a771`. Reopened the authoritative PCBKit root project `pvooy7m2oxmlqdp6v` and ran a new explicit check of `board.kicad_sch` and `board.kicad_pcb`.
- Active PCB SHA-256 remains `4eaaace22a321bbe30ee69dd5a4a62bd7e5b4d2112c8d7f6041a17a2cf00e99c`; schematic `05e2f122ebe6eba134ada10c132b145ec6fd07dd3119cbcad928a12cb5b5fd5b`; project `09baea276ff0b1b6ddcf11efdf7227b40e87f8d51f1f4787b139eaab7e4c3513`. Native targeted check: 0 errors and four warnings, all H1–H4 board-only mounting holes. KiCad DRC: 0 unconnected items; 22 local custom-library warnings. ERC: 23 custom-library warnings and no errors. Global and eight net-class clearances remain 0.25 mm. SW21 remains four physical pads with 1+3 RESET_N and 2+4 GND for external momentary switch wiring.
- The root schematic check also reports many part records absent from PCBKit's local electrical parts set (including passives, displays, ICs, switches and connectors). This is a sourcing/library qualification gap, not an ERC error; it remains unsafe to claim turnkey assembly qualification.
- Refreshed public procurement pages: Element14 Singapore exact Kingbright SC56-11EWA listing reports 430 in stock, 9-week manufacturer lead time, S$2.650 incl-GST display at qty 1 and S$2.170 incl-GST at qty 10 (page table's parentheses show the GST-inclusive values: S$2.8885 and S$2.3653 respectively; the base values are ex-GST). Eight at single-unit tier = S$23.108 incl GST before delivery; ten at qty-10 tier = S$23.653 incl GST before delivery. DigiKey Singapore lists same exact MPN at S$3.62 before VAT, 9,748 in stock, 8-week manufacturer lead time. These are unreserved public snapshots.
- Yuzu custom keycaps page still confirms US$1.10 per 1U below 45u; 20 caps = US$22. Yuzu's current shipping page states US$15 to most countries, and Singapore delivery is usually under a week after dispatch; actual country shipping is determined at checkout. Custom keycaps are made to order, with up to 9 working days production and a photo approval before shipping. KAM remains the preferred profile candidate; exact artwork and physical fit against the switch/roof clearance remain unapproved.
- Adapter search did not identify an exact regulated 8 V DC, ≥1 A, centre-positive supply with 5.5 × 2.00 mm plug. Newly surfaced 8 V/1 A options were 5.5 × 2.1 mm, and the 8 V/1 A Jex listing is out of stock and also 2.1 mm; these are not approved. Continue current-limited 8.0 V bench supply for bring-up.
- Separate case project `pd3g6keqbojt7i36j` was rechecked. It still lacks OCP and CadQuery, and its saved board/schematic are not reconciled with the active root; no fresh ASA geometry or print files were generated. The existing case output must not be treated as current-board verification.
- No PCB/schematic, BOM quantities, order lists, inventory ownership, workbook, enclosure outputs, Gerbers or drill files were changed. No orders, payments, quote uploads, fabrication submissions or paid prints. The GitHub KiCad source archive remains unsynchronized to the active PCBKit root.

**Disposition: HOLD — first-prototype engineering candidate only; not approved for fabrication or production.** Next useful gates: resolve H1–H4's mechanical-only representation without polluting the electrical BOM; make custom KiCad libraries portable; rebuild the source archive; visually review the 116-entry factory placement list (74 previously flagged); restore CAD dependencies and rebase the ASA enclosure to the active PCB; verify exact adapter or retain bench supply; approve keycap artwork and fit.
