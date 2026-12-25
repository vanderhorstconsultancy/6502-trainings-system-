# 6502 Hexadecimal Trainer — Rev P engineering backup

Versioned engineering backup for the integrated 6502 trainer. This repository contains the current firmware source and ROM, procurement CSVs, status/audit notes, plus manufacturing, KiCad and enclosure files in compressed multipart form.


## Latest verification — 25 December 2026, 23:11 SGT

**FABRICATION HOLD — do not order from the existing archived manufacturing or enclosure outputs.** The active PCBKit Single Board Rev P source is PCB `b3192b4f94b8a2668e24fae9b9d55e2ff1f2d84f5d1ee61320d606884d0c42d1` and schematic `bf033066faba014465c290d1facb69e90345a60f03bc9e676d98d172c6c877a8`. Fresh PCBKit check: 0 errors and 4 warnings, all intentional H1–H4 mounting-hole footprints. KiCad 10.0.9 DRC: 22 local footprint-library configuration warnings, 0 unconnected pads, 0 footprint errors; ERC: 23 local footprint-library configuration warnings, 0 errors. These local library warnings are not a target-workstation clean sign-off.

The current J1 is Same Sky PJ-202AH / JLCPCB C7435395. Pin orientation is correct, but the local oval drill/land geometry is not yet qualified against the manufacturer's recommended plated slots. The [manufacturer datasheet](https://www.sameskydevices.com/product/resource/pj-202ah.pdf) and [JLCPCB part listing](https://jlcpcb.com/partdetail/CUI-PJ202AH/C7435395) are references, not proof of PCB mechanical fit. Adapter regulation/ripple and Singapore delivery remain unverified; Yuzu's 20-key custom set remains US$22 before shipping with legend proof and clearance pending.

The separate enclosure project remains stale PETG: its board hash is `dff3cb57...`, another snapshot is `4eaaace2...`, and neither matches the active PCB. Its 28/28 CAD checks apply only to that stale board; the thermal model estimates 91.8 °C at the U10 board hotspot against an 85 °C model reference. Do not print its existing STL/3MF/STEP files. The 8 Dec compressed KiCad archive is also stale relative to the 25 Dec active source and must be regenerated before manufacturing use.

Existing factory records contain 112 BOM references / 81 groups and 116 placement rows when THT is included. The JLC parts-library snapshot lists R3 and DS1–DS8 at zero stock, while exact-MPN distributor leads are documented separately; many through-hole parts need hand assembly and all placement rows need preview review. Workbook copies in `purchasing/`, `release/01_manufacturing/` and `release/04_order_pack/` share one Git blob; `release/05_purchasing/` differs. Their sheet contents/version relationship is not yet reconciled. See [the dated audit](documentation/REV_P_SCHEDULED_VERIFICATION_2026-12-25_2311_SGT.md).

No hardware design, BOM quantity, workbook, Gerber, order or enclosure geometry was changed in this verification. No order, payment, factory upload or paid print job was submitted.

## Current design baseline
- Single integrated 240 × 200 mm, two-layer through-hole PCB.
- Owner-supplied 1.000 MHz oscillator drives the 6502 clock directly; no divide-by-two stage.
- Separate 1.8432 MHz oscillator divided by four for the 460.8 kHz ACIA clock.
- Eight 0.56-inch displays driven by MAX7219; 4 × 5 mechanical keypad.
- Power: J1 is now recorded as Same Sky PJ-202AH, mating with a standard 5.5 mm OD / 2.1 mm ID centre-positive plug. The actual jack contact pin is Ø2.0 mm. The active PCBKit footprint has the correct terminal orientation, but its oval drill/land geometry does not match the manufacturer's recommended 1.00 × 3.50 mm and 1.00 × 3.00 mm plated slots; physical fit is not qualified. AMPUL AM4262 is a nominal 8 V DC / 1 A / centre-positive candidate at €5.86, but output regulation/ripple and Singapore delivery remain unverified. Keep current-limited 8.0 V bench-supply bring-up. The legacy scripts/design.py contains a stale 9–12 V note; do not use it. The ST L7805ABV remains thermally flagged in simulation. Do not use 12 V.
- EEPROM /WE is controlled by VIA PB7 with a 10 kΩ pull-up interlock.
- ASA two-piece enclosure; fresh active-root check 11 Dec 2026: 36/36 mechanical checks pass; Aavid 523002B00000G 13.6 °C/W heatsink envelope is included. CAD checks are not impact/drop certification.

## Where the current files are
- `firmware/`: BIOS, monitor, Microsoft BASIC, SRAM EEPROM updater, host serial flasher, regression tests, current 32 KiB ROM binary and Intel HEX.
- `hardware/kicad/source/`: compressed current KiCad PCB, schematic and DESIGN note; see its README and reassembly script.
- `manufacturing/`: current Gerber/drill ZIP split into parts; see README and reassembly script.
- `enclosure/`: current ASA base/top STL and STEP models in compressed parts; see README and reassembly script.
- `purchasing/`: current PCB BOM, inventory checklist and supplier order CSVs.
- `documentation/`: current status, release manifest, SHA-256 register and dated audit reports.

## Firmware verification
The latest 32 KiB ROM SHA-256 is `7a785392f5fb45f58844a664abe6ace7c795fa02f7dd78879aaed0d1fa421026`. Six firmware regression tests and Intel HEX verification pass. The SRAM updater has been tested in simulation: 512 CRC-checked pages, all 32,750 writable EEPROM bytes read back, PB7 write protection restored. Physical EEPROM timing is not yet verified.

## Latest active-root hardware audit — 11 Dec 2026, 19:19 SGT
See [fresh active-root verification](documentation/REV_P_FRESH_ACTIVE_ROOT_AUDIT_2026-12-11_1919_SGT.md).
- Explicit PCBKit checks on root `board.kicad_sch` and `board.kicad_pcb`: no syntax problems, zero ERC violations, zero DRC violations and nothing unconnected. The board/schematic comparison reports only four extra PCB footprints H1–H4, the intentional mounting holes at the board corners.
- Fresh active-root enclosure check: all 36 mechanical checks pass. Base 245.7 × 205.7 × 14.1 mm; top 250 × 210 × 40 mm; 256 × 256 mm printer envelope; zero overlaps; minimum roof-to-heatsink gap 2.50 mm. Physical print tolerance/strength is not certified.
- Fresh thermal model: U10 board temperature 93.2 °C at 50 °C still-air assumption, with 1.13 W regulator dissipation (model reference 85 °C). Fresh +5 V PDN peak at MAX7219 U6 is 3.2 Ω at 37.6 MHz versus 1.64 Ω target; sampled 100 MHz value is 2.32 Ω. These are simulations, not measurements.
- Fresh fabrication export: 2 layers, 240 × 200 mm, closed outline, 10 Gerbers, 1,012 plated holes (3 slots), 64 NPTH, 112 placements and 81 BOM lines. 46/112 parts lack LCSC/JLCPCB codes; bare-board plus manual sourcing only. Inspect factory placement/rotation preview before any order.

## Release status — first prototype only
The board is **not approved for production**. The thermal and +5 V PDN models require physical first-article measurements. The adapter remains a candidate only: AMPUL AM4262 is listed at €5.86 for nominal 8 V DC, 1 A, centre-positive, 5.5 × 2.1 mm; regulation/ripple and Singapore delivery are unverified. Keycap legends are fixed at 0–9, A–F, R, G, S, X; Yuzu custom 1U MX-compatible caps are US$1.10/u below 45u (US$22 for 20), with US$15 shipping to most countries and Singapore typically under a week after dispatch. Exact checkout/import cost, KAM profile/artwork proof and installed clearance remain pending. Physical checks still required for CPU/ACIA clocks, UART, keypad, display, EEPROM page-write timing/readback, 5 V ripple and regulator/case temperatures. No order or paid print job has been submitted.

## Latest scheduled review — 22 Dec 2026, 01:14 SGT
The fresh active-root native check supersedes the 11 Dec zero-error result. It found **3 errors**: two SW21 schematic joined-pin errors and one SW21 footprint-land mapping error. It also found four intentional H1–H4 board-only mounting-hole warnings and eleven stacked-track warnings. No electrical or purchasing files were changed. The local factory candidate has 112 BOM parts across 81 kinds but zero factory placements; 116 through-hole parts remain for hand soldering. The package is blocked by SW21 and the H1–H4 BOM exceptions. See [22 Dec active-root audit](documentation/REV_P_ACTIVE_ROOT_AUDIT_2026-12-22_0114_SGT.md).

The separate saved PCBKit enclosure remains an older PETG build with 28/28 checks for its own board copy. Do not print the old PETG outputs as the current case. Krome's individual 1U OEM PBT/MX-compatible keycap listing is £9.60 each (£192 for 20 before shipping), while exact 20-key legend proof and Singapore delivery remain unconfirmed. No compliant 8 V, centre-positive, 5.5 × 2.0 mm adapter SKU has been verified. U5 socket dimensional match remains known, but Singapore supply and landed price are not confirmed.

## Fresh review — 22 Dec 2026, 06:12 SGT
See [fresh sourcing and enclosure review](documentation/REV_P_FRESH_REVIEW_2026-12-22_0612_SGT.md). The fresh active-root check still reports 3 SW21 errors, 4 H1–H4 mounting-hole warnings and 11 stacked-track warnings. The separate enclosure source/manifest/print notes are still PETG, not the current ASA baseline; its 28/28 check applies only to that old build.

**Keycap clarification:** the official B32 datasheet lists B32 key tops for B3F-1000. A B32 cap is a possible accessory for reset switch SW21, not a replacement for the 20 MX keypad caps. For SW1–SW20, Yuzu's custom MX-cross 1U caps are the lower-price candidate: US$1.10 each below 45U, so 20 indicate US$22 plus US$15 standard shipping, subject to final proof and Singapore checkout/import charges. Krome remains £9.60 each before shipping. The active DESIGN.md specifies current-limited bench-supply bring-up, so the unqualified external adapter is not a blocker for initial bench evaluation.

## Fresh review — 22 Dec 2026, 08:15 SGT
See [08:15 active-root, pinout and enclosure audit](documentation/REV_P_ACTIVE_ROOT_AUDIT_2026-12-22_0815_SGT.md). The active-root native check was rerun: **3 errors and 15 warnings**. A deeper comparison of the actual custom SW21 symbol and footprint with the PCBKit B3F-1000 component card found that both the symbol contact grouping and footprint pad positions disagree with the manufacturer/component-set pinout. The B3F-1000 internally joins pins 1+3 and 2+4; the current schematic groups 1+2 versus 3+4 and routes those groups to RESET_N and GND respectively. The canonical PCBKit footprint places pads 1/3 across the top row and 2/4 across the bottom row; the custom footprint instead places 1/2 across the top and 3/4 across the bottom. Correct the symbol, schematic nets, pad map and copper together. No electrical changes were made.

The separate enclosure project's PCB hash matches the active PCB, but its schematic hash differs; the case source, manifest and print notes remain PETG. Its 28-check result is not an ASA release check, and its saved thermal solve still puts the U10 board hotspot at 91.8 °C against an 85 °C model limit. Rebase the case on current Rev P sources and regenerate it with ASA assumptions before printing.

**Sourcing refresh:** Yuzu currently lists US$1.10 per 1u for custom sets under 45u; 20 keys indicate US$22 plus the published US$15 standard shipping rate (US$37 indicative, not final Singapore checkout/tax). Custom sets accept 10+ keys and include photo approval. The exact regulated 8 V adapter remains unqualified. See the audit for sources and conditions.

## Fresh review — 22 Dec 2026, 10:15 SGT
See [10:15 engineering and sourcing review](documentation/REV_P_FRESH_REVIEW_2026-12-22_1015_SGT.md). Reopened the active PCBKit source files and reran the native checker: **3 errors and 15 warnings**. Recorded active source hashes and confirmed the precise SW21 correction: B3F-1000 pins 1+3 and 2+4 are internally joined; the current custom symbol and pad numbering are wrong. The coordinated correction must change symbol pin numbering, schematic pin-to-net mapping, footprint pad numbering and copper together. No hardware files were changed.

Yuzu's current official FAQ confirms standard MX cross-mount compatibility and a 10-key minimum. At the current under-45u rate, 20 custom 1u keys are US$22 plus US$15 standard shipping to most destinations (US$37 indicative, not final Singapore checkout/tax). The 20 required legends remain 0–9, A–F, R, G, S, X. Yuzu is the preferred proof/quote candidate; final artwork and delivered total remain open. The exact external 8 V / ≥1 A / centre-positive / 5.5 × 2.0 mm adapter is still unqualified.

Important enclosure distinction: the separate PCBKit case project is still PETG with 28 geometry checks and a modelled 91.8 °C U10 board hotspot against an 85 °C reference. GitHub's separately documented ASA package reports 36 checks on 11 Dec. These are different artefacts; do not print the PCBKit PETG outputs. Full details and source links are in the 10:15 review.

## Latest sourcing refresh — 22 Dec 2026, 20:14 SGT
See [same-MPN display and resistor sourcing refresh](documentation/REV_P_SOURCING_REFRESH_2026-12-22_2014_SGT.md). Fresh distributor searches found the existing Kingbright SC56-11EWA displays at DigiKey Singapore (9,748 listed in stock) and Mouser Singapore (1,220), and the existing Yageo MFR-25FTE52-63K4 resistor at DigiKey (1,010). This resolves the prior uncertainty that factory-library zero stock meant global unavailability; it does not resolve factory assembly stock. No component substitutions or electrical source edits were made. Fabrication remains on hold pending SW21 correction, manufacturing review, adapter qualification, keycap proof/fit and first-article tests.


## Fresh scheduled verification — 22 Dec 2026, 21:14 SGT
- Reopened authoritative PCBKit Single Board Rev P project `pvooy7m2oxmlqdp6v`. Active source hashes unchanged: schematic `40632c665f4bc92237eb83cdf769eede6056d788be1c8366f0e028274ecebfda`; PCB `dff3cb57e2b802e8406860777159d956a0a90a91e26515cee066771a7b2f798f`; `DESIGN.md` `01b4bdd1172466c39820596c7d63a5ae092e2ad7989282ffd113e794bc2958f9`. Native PCBKit checker rerun: 3 errors (2 schematic joined-apart errors on SW21; 1 PCB footprint-land mapping error on SW21), 4 H1-H4 extra-footprint warnings and 11 stacked-track warnings. No source hardware changes.
- Fresh distributor lookup: element14 Singapore lists exact existing Kingbright SC56-11EWA at 430 stock, S$2.650 ex-GST / S$2.8885 inc-GST each at qty 1 (eight indicative S$23.108 inc-GST before delivery). DigiKey lists 9,748 at S$3.62 ex-GST; Mouser lists 1,220 at S$3.45. Existing Yageo MFR-25FTE52-63K4 remains listed by DigiKey at 1,010 stock, S$0.14 ex-GST / S$0.1526 incl GST at qty 1, with 18-week manufacturer standard lead time. These are manual-sourcing leads for unchanged MPNs, not JLCPCB assembly availability. Sources: https://sg.element14.com/kingbright/sc56-11ewa/display-seven-segment-19-05mm/dp/1142441 ; https://www.digikey.sg/en/products/detail/kingbright/SC56-11EWA/2163728 ; https://www.mouser.sg/en/ProductDetail/Kingbright/SC56-11EWA ; https://www.digikey.sg/en/products/detail/yageo/MFR-25FTE52-63K4/9140339 .
- Yuzu custom-keycap pricing remains US$1.10/u below 45u; 20 × 1U is US$22 plus typical US$15 shipping (US$37 indicative). Shipping page says exact amount is calculated at checkout. KAM remains the uniform-profile preference; final artwork, profile proof and installed clearance remain unapproved. Sources: https://yuzukeycaps.com/custom-keycaps ; https://yuzukeycaps.com/guides/orders/shipping .
- Exact regulated 8 V / >=1 A / centre-positive / 5.5 × 2.00 mm adapter still not qualified. Fresh result for Robot R Us is 9 V / 1 A with centre-positive 5.5 × 2.1 mm plug, explicitly incompatible with the PJ-102A 2.0 mm centre pin. Do not use. Source: https://robot-r-us.com.sg/p/9v-1a-ac-dc-power-adapter-with-barrel-connector .
- Refreshed `manufacturing/PROCUREMENT_ADDENDUM.csv` with the new element14 display price comparison, DigiKey R3 price, KAM preference, U5 drawing-qualified candidate and adapter HOLD. The CSV has five records and retains existing MPNs; no BOM quantities, electrical files, workbook or order quantities were changed.
- Disposition remains HOLD: SW21 correction must be physically verified and coordinated; classify H1-H4; inspect 11 stacked-track findings and factory placement; rebase older PETG case to current ASA source; measure first-article power ripple, thermal performance and mechanical fit. First-prototype candidate only, not production-approved. No purchase, payment, fabrication submission or paid print.
