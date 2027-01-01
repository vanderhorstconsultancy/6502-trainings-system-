## 1 January 2027 — J1 repaired; bare-board prototype package available

**The J1 plated-slot blocker is resolved on the active PCBKit board.** The board now uses the Same Sky PJ-202AH manufacturer slot geometry (pin 1: 3.50 × 1.00 mm; pin 2: 3.00 × 1.00 mm; pin 3: 1.00 × 3.00 mm). Pad centres, connector body position and electrical mapping are preserved: pin 1 VIN_RAW, pin 2 GND, pin 3 unused switched contact. A 0.60 mm local VIN_RAW B.Cu dogleg clears pad 2. The front native pick-and-place export was regenerated for the new footprint origin.

- PCBKit native check: **0 errors / 0 warnings**; 41/41 DRC checks evaluated.
- KiCad 10.0.9 error-level DRC with schematic parity: **0 errors**, 0 unconnected pads; schematic ERC: **0 errors**.
- Factory package and made-file check: 0 blocks/errors/warnings. Gerber ZIP integrity passed. 112 fitted component references / 81 BOM lines; H1–H4 mechanical holes excluded from BOM and placement.
- Gerber ZIP SHA-256: 736e5847e86daae1fd33af146ae01dc74176d914f1efdfcbffc7d0061230891a.

**Downloads (temporary links expire 8 January 2027):**
- [Bare-board Gerber and drill ZIP](https://pcbkit.io/api/download/gerbers.zip?ticket=eyJraW5kIjoiZG93bmxvYWQiLCJ1c2VyIjoiNzcwMDU4ZmEtNGExZS00MzM1LTk0NzQtMjQ1MzAyY2I5YTQ2IiwicHJvamVjdCI6InB2b295N20yb3htbHFkcDZ2IiwicGF0aCI6ImJ1aWxkL2ZhY3RvcnlfajFfdmVyaWZpZWQvZ2VyYmVycy56aXAiLCJleHAiOjE3OTk0MjAxOTd9.cBPZEn_FPYrWH9uog6MiUeQeKD1iK_3UkoGFVmn9B6U)
- [Complete J1-fixed KiCad + Gerber + BOM/placement + workbook package](https://pcbkit.io/api/download/RevP_J1_FIXED_ORDER_PACKAGE_2027-01-01.zip?ticket=eyJraW5kIjoiZG93bmxvYWQiLCJ1c2VyIjoiNzcwMDU4ZmEtNGExZS00MzM1LTk0NzQtMjQ1MzAyY2I5YTQ2IiwicHJvamVjdCI6InB2b295N20yb3htbHFkcDZ2IiwicGF0aCI6ImJ1aWxkL1JldlBfSjFfRklYRURfT1JERVJfUEFDS0FHRV8yMDI3LTAxLTAxLnppcCIsImV4cCI6MTc5OTQyMTE2N30.9N87PEKSj9p4_czk8JRIyBfv8skGLrlnrCiAKeMlVB0)
- [Active KiCad PCB source](https://pcbkit.io/api/download/board.kicad_pcb?ticket=eyJraW5kIjoiZG93bmxvYWQiLCJ1c2VyIjoiNzcwMDU4ZmEtNGExZS00MzM1LTk0NzQtMjQ1MzAyY2I5YTQ2IiwicHJvamVjdCI6InB2b295N20yb3htbHFkcDZ2IiwicGF0aCI6ImJvYXJkLmtpY2FkX3BjYiIsImV4cCI6MTc5OTQyMDIwMX0.yE0-RJG6euOl0_7QYusRjfs7mlaZY0jFtkT7hsclumc)
- [Updated order and inventory workbook](https://pcbkit.io/api/download/6502_RevP_Order_and_Inventory_CANONICAL_2027-01-01_J1_FIXED.xlsx?ticket=eyJraW5kIjoiZG93bmxvYWQiLCJ1c2VyIjoiNzcwMDU4ZmEtNGExZS00MzM1LTk0NzQtMjQ1MzAyY2I5YTQ2IiwicHJvamVjdCI6InB2b295N20yb3htbHFkcDZ2IiwicGF0aCI6InJlbGVhc2UvMDVfcHVyY2hhc2luZy82NTAyX1JldlBfT3JkZXJfYW5kX0ludmVudG9yeV9DQU5PTklDQUxfMjAyNy0wMS0wMV9KMV9GSVhFRC54bHN4IiwiZXhwIjoxNzk5NDIxMTcxfQ.IkPfXihNak_DzIywtXNhC7SEmc5H418Fzi8KwKh-ozE)

**Release boundary:** this is a bare-board prototype candidate, not a production or PCBA release. No order, payment, factory upload or manufacturing submission has been made. PCBA is not ready: 45 references lack factory numbers and 9 catalogue stock entries are zero. VIN_PROTECTED continuous-current bound remains unspecified. Adapter regulation/ripple and Singapore landed cost remain unqualified. Enclosure thermal model still has a 91.8°C U10 hotspot at 50°C ambient; PETG/ASA documentation and physical fit remain unresolved. Total landed project cost below S$250 is not yet proven.

The full unfiltered KiCad reports retain local-library configuration warnings and warning-level parity findings for intentional no-connect pads/mechanical mounting holes; there are no error-level DRC/ERC findings. Earlier J1 HOLD notes below are superseded by this dated verification.

PCBKit project: https://pcbkit.io/p/pvooy7m2oxmlqdp6v
Manufacturer reference: https://www.sameskydevices.com/product/resource/pj-202ah.pdf

---

## J1 footprint recheck — 30 December 2026, 05:18 SGT

A fresh native PCBKit check of the authoritative active root still reports one hard PCB error at J1. The selected Same Sky PJ-202AH requires a 1.00 × 3.50 mm plated slot for terminal 1 and 1.00 × 3.00 mm slots for terminals 2 and 3 (manufacturer datasheet rev 1.05, 24 July 2025, page 2). The active footprint instead has 1.60 × 1.00 mm drills on pads 1 and 2 and 1.00 × 1.60 mm on pad 3. Electrical net/terminal-centre mapping is not being changed.

A non-destructive comparison against the separate 0.20 mm TTL candidate found its J1 footprint is named `BarrelJack_Pin2mm_PJ-102A` and has the same undersized drill geometry. Its otherwise reported zero copper/design DRC violations do not qualify it for the PJ-202AH. That candidate also uses a different clock architecture (2.000 MHz Y2 divided by two) and is not a drop-in replacement for the active direct 1.000 MHz CPU oscillator design.

Active schematic and PCB hashes are unchanged: `bf033066faba014465c290d1facb69e90345a60f03bc9e676d98d172c6c877a8` and `b3192b4f94b8a2668e24fae9b9d55e2ff1f2d84f5d1ee61320d606884d0c42d1`. Native check: one J1 footprint-hole error; schematic ERC zero errors; 68 component-card coverage checks remain unresolved and one current-dependent VIN_PROTECTED track-width check is partial. This is not configured-library KiCad sign-off.

Next: redesign J1 in a temporary board copy from the manufacturer recommended layout, preserving terminal centres and nets, then resolve copper, hole-clearance and solder-mask conflicts before any active-board change. Fabrication remains on hold. No BOM, workbook, Gerbers, enclosure geometry or order records changed; no purchase or manufacturing submission was made.

Sources: [Same Sky PJ-202AH datasheet](https://www.sameskydevices.com/product/resource/pj-202ah.pdf) · [PCBKit PJ-202AH record](https://pcbkit.io/parts/pj_202ah) · [DigiKey Singapore](https://www.digikey.sg/en/products/detail/same-sky-formerly-cui-devices/PJ-202AH/408450)

---

## Sourcing and qualification refresh — 30 December 2026, 02:17 SGT

Fresh public-source check; no hardware or purchasing quantities changed.

- **J1:** DigiKey Singapore lists Same Sky PJ-202AH at S$1.18 ex-GST (S$1.2862 with displayed GST), 33,547 shown in stock, and 17-week manufacturer standard lead time. The current Same Sky datasheet (24 July 2025) specifies plated slots 1.00 × 3.50 mm for terminal 1 and 1.00 × 3.00 mm for terminals 2 and 3. The active PCB still has one hard PCBKit design error at J1. A canonical-footprint trial preserved pad centres/nets but produced 17 errors; do not use it as a drop-in replacement.
- **Adapter:** AMPUL AM4262 listing: €5.86 ex-VAT, 8 V DC / 1 A, centre-positive 5.5 × 2.1 mm, 1 m cable. Loaded regulation/ripple and Singapore landed cost remain unverified; use a current-limited 8.0 V bench supply for first bring-up.
- **Keycaps:** Yuzu custom 20 × 1U set is US$22 base at US$1.10/u. Production may take up to 9 working days, then photo approval. Shipping guide says US$15 to most destinations and 4–18 days after dispatch; Singapore is usually under a week, but exact checkout/import charges remain open. Artwork and physical MX-stem/plate clearance remain unapproved.
- **Enclosure:** PETG model remains 28/28 CAD checks but U10 hotspot is modelled at 91.8°C at 50°C ambient versus 70°C PETG reference. Do not print pending thermal and physical validation.

References: [Same Sky datasheet](https://www.sameskydevices.com/product/resource/pj-202ah.pdf) · [DigiKey Singapore](https://www.digikey.sg/en/products/detail/same-sky-formerly-cui-devices/PJ-202AH/408450) · [AMPUL AM4262](https://ampul.eu/en/plug-in-power-adapters/3857-power-supply-socket-8v-1a-55x21mm) · [Yuzu custom pricing](https://yuzukeycaps.com/custom-keycaps) · [Yuzu shipping](https://yuzukeycaps.com/guides/orders/shipping)

Disposition remains **ENGINEERING CANDIDATE — FABRICATION HOLD**. No BOM, order list, inventory checklist, workbook, Gerber, schematic, PCB or enclosure geometry was changed. No orders, payments or manufacturing submissions were made.

---

## User decision — retain the manual power-source jumper (29 December 2026)

The user has confirmed that the existing three-pin JP1 selector after the 5 V regulator is to remain. Do not add automatic source switching and do not connect J1 pin 3 to the USB 5 V path.

- JP1 pin 1 = U10 regulated output (+5V_REG).
- JP1 pin 2 = common board +5 V rail.
- JP1 pin 3 = USB-to-TTL adapter 5 V after F2 (+5V_TTL).
- Fit the shunt on pins 1–2 for regulator power, or 2–3 for USB-to-TTL power. Never bridge both; remove power before moving the shunt.
- J1 pin 3 remains unused. The 8 V input continues through the existing input protection and L7805 regulator.

This confirms the existing schematic arrangement; no electrical or PCB change is required. Keep this manual selector arrangement in the assembly instructions, BOM and release records.

---

## Latest verification — 27 December 2026, 06:16 SGT

**FABRICATION HOLD.** Reopened active PCBKit electrical and enclosure projects. PCB/schematic/DESIGN hashes remain `b3192b4f…`, `bf033066…`, `b677a733…`; PCBKit native check exited 0 with 0 semantic errors and 0 native warnings, but 68 parts-set MPN coverage notices remain, including Y2 without an MPN. This is not a clean configured-library KiCad DRC/ERC sign-off.

The enclosure status has advanced: `enclosure/out_active_20261227` in PCBKit has a manifest matching the active PCB hash and a report with 28/28 findings passing. PETG STEP/GLB/STL and 3MF outputs exist. Physical fit, print tolerances, heatsink/insert fit and thermal tests remain unverified; prior U10 model hotspot was 91.8 °C at 50 °C ambient. The older ASA archive is a separate unqualified output.

J1 plated-slot geometry remains the fabrication blocker: terminal centres match the manufacturer layout but the current oval drills do not match its elongated slots. Keep the footprint unchanged pending manufacturer CAD overlay or physical sample. AM4262 remains a nominal 8 V/1 A centre-positive 5.5 × 2.1 mm candidate at €5.86 excl. VAT; regulation/ripple, safety evidence and Singapore landed cost are not qualified. Yuzu custom 20-key legend proof and fit remain pending; standard local keycap sets are not equivalent.

The GitHub KiCad source archive remains stale and was not refreshed. Full evidence: [06:16 engineering audit](hardware/kicad/audits/2026-12-27_0616_SGT.md) and [release status](manufacturing/RELEASE_STATUS.md).

No orders, payments, factory submissions or printing were made.

---

## Latest verification — 26 December 2026, 12:12 SGT

**FABRICATION HOLD — do not order or print from the current J1 footprint or stale enclosure files.** Reopened the authoritative PCBKit Single Board Rev P source. Current SHA-256: PCB `b3192b4f94b8a2668e24fae9b9d55e2ff1f2d84f5d1ee61320d606884d0c42d1`; schematic `bf033066faba014465c290d1facb69e90345a60f03bc9e676d98d172c6c877a8`; DESIGN `b677a7334068ff9997dbfb5cfcf7edcb28415aae65fd669aca5ee5d7657bf580`. Native PCBKit check: 0 errors; 4 H1–H4 mounting-hole warnings; parts-set MPN coverage remains incomplete.

**J1 mechanical mismatch now directly inspected:** the active PJ-202AH footprint uses oval drills 1.6 × 1.0 mm (pads 1 and 2) and 1.0 × 1.6 mm (pad 3). The manufacturer’s 24 Jul 2025 recommended PCB layout shows elongated plated slots. Pad centre arrangement appears consistent after board rotation, but the drill/slot geometry does not. Manufacturer-native CAD was not retrieved/overlaid. Do not fabricate this J1 footprint or guess revised drill sizes; obtain official CAD or verify against a physical sample. [Manufacturer datasheet](https://www.sameskydevices.com/product/resource/pj-202ah.pdf).

**Fresh Singapore source lead:** DigiKey lists exact Same Sky PJ-202AH at 33,040 stock, S$1.18 ex-GST / S$1.2862 incl. displayed GST at quantity 1, with 17-week standard manufacturer lead time. This is sourcing evidence, not a delivery guarantee. [DigiKey Singapore listing](https://www.digikey.sg/en/products/detail/same-sky-formerly-cui-devices/PJ-202AH/408450).

**Adapter/keycaps:** AMPUL AM4262 remains a plug/polarity-compatible 8 V / 1 A candidate at €5.86 ex-VAT, but regulation/ripple and Singapore landed cost are unqualified. [AMPUL listing](https://ampul.eu/en/plug-in-power-adapters/3857-power-supply-socket-8v-1a-55x21mm). Yuzu 20-key custom 1u set indicates US$22 plus generally US$15 shipping; KAM is only a profile candidate pending artwork proof and installed clearance. [Yuzu custom pricing](https://yuzukeycaps.com/custom-keycaps) · [shipping](https://yuzukeycaps.com/guides/orders/shipping).

Full measurements, sources and release limits: [J1 mechanical and sourcing audit](documentation/REV_P_J1_MECHANICAL_SOURCING_AUDIT_2026-12-26_1212_SGT.md).

No PCB, schematic, footprint, BOM quantity, workbook, Gerber or enclosure geometry changed. The existing enclosure remains stale; factory placement, workbook reconciliation, thermal/PDN and first-article tests remain open. No order, payment, factory upload or paid print was made.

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


## Fresh scheduled verification — 26 Dec 2026, 06:13 SGT
- Reopened PCBKit project “6502 Hexadecimal Microcomputer Trainer — Single Board Rev P” and verified the active root files. SHA-256 unchanged: PCB `b3192b4f94b8a2668e24fae9b9d55e2ff1f2d84f5d1ee61320d606884d0c42d1`; schematic `bf033066faba014465c290d1facb69e90345a60f03bc9e676d98d172c6c877a8`; DESIGN `e0f505fefbf05479d84c2dd6ff3e0850384979fa4ae18de8d8e6c0ccfaf5b61d`.
- Fresh `pcbkit check board.kicad_sch board.kicad_pcb --json --all`: **0 semantic errors, 4 warnings**, all H1–H4 board-only mounting-hole footprints. This current result does not reproduce the earlier SW21 semantic errors documented for the older 22 Dec source snapshot; do not carry those old SW21 errors forward as current findings. KiCad CLI 10.0.9 DRC separately reports 22 local `parts` library-configuration warnings, 0 unconnected items and 0 footprint errors; ERC reports 23 local footprint-link warnings and 0 errors. These are not clean target-workstation sign-off because the local `parts` library is not configured.
- Current public source refresh: Same Sky PJ-202AH datasheet revision 1.05 dated 24 Jul 2025 still provides the manufacturer PCB layout and a PCB-footprint resource link, but the downloadable CAD was not retrieved or compared to the active footprint. J1 remains mechanically unqualified; no drill edits made. DigiKey Singapore lists the exact PJ-202AH, 5 A / 24 V, 2.00 mm actual centre contact, 5.5 mm OD mating family, with 32,103 listed stock on the current regional listing and a 17-week manufacturer standard lead time; live price/landed cost remains checkout-dependent. Sources: https://www.sameskydevices.com/product/resource/pj-202ah.pdf ; https://www.digikey.sg/en/products/detail/same-sky-formerly-cui-devices/PJ-202AH/408450 .
- Exact existing Kingbright SC56-11EWA display sourcing is confirmed as a manual-buy lead: element14 Singapore shows 430 stock, S$2.65 ex-GST each at qty 1 and S$2.17 ex-GST at qty 10; DigiKey Singapore shows 9,748 stock at S$3.62 ex-GST each; Mouser Singapore shows 708 stock at S$3.45 each. Eight displays at element14 qty-10 tier indicate S$17.36 ex-GST (not a final quote or landed total). These are same-MPN distributor leads, not JLC assembly availability. Sources: https://sg.element14.com/kingbright/sc56-11ewa/display-seven-segment-19-05mm/dp/1142441 ; https://www.digikey.sg/en/products/detail/kingbright/SC56-11EWA/2163728 ; https://www.mouser.sg/en/c/optoelectronics/displays/led-displays-accessories/?character+size=0.56+in&configuration=Common+Cathode .
- Yuzu's current custom page confirms US$1.10 per 1u below 45u, and its FAQ confirms a 10-key minimum. Thus 20 custom 1u keys indicate US$22 base at current public tier; shipping is calculated at checkout, so the previous US$15 shipping estimate is not treated as verified. KAM remains a profile candidate only; exact 20-legend proof, stem fit, case/adjacent-key clearance and Singapore delivered total remain open. Sources: https://yuzukeycaps.com/custom-keycaps ; https://yuzukeycaps.com/faq .
- AMPUL AM4262 is **dimensionally compatible with current J1**: its 5.5 × 2.1 mm centre-positive plug is the specified mating size for PJ-202AH's Ø2.0 mm jack centre pin. The previous incompatibility claim was incorrect and is withdrawn. Its published 8 V DC / 1 A output still requires regulation/ripple qualification and Singapore delivery/landed-cost confirmation; keep current-limited 8.0 V bench-supply bring-up. Sources: https://ampul.eu/en/plug-in-power-adapters/3857-power-supply-socket-8v-1a-55x21mm ; https://www.sameskydevices.com/product/resource/pj-202ah.pdf .
- Enclosure project remains stale relative to active PCB (case board hash `dff3cb57...`; alternate snapshot `4eaaace2...`). No new case export or manufacturing package was released. BOM, order lists, inventory checklist and workbook were not changed because their source copies remain unreconciled. Fabrication HOLD; no orders, payments, uploads or paid print jobs.


## Fresh scheduled verification — 26 Dec 2026, 07:19 SGT
Reopened the authoritative PCBKit Single Board Rev P source. PCB and schematic hashes remain `b3192b4f...` and `bf033066...`. Fresh `pcbkit check` reports 0 semantic errors and four intentional H1–H4 mounting-hole warnings. KiCad 10.0.9 reports 22 DRC and 23 ERC local `parts` footprint-library configuration warnings, with 0 unconnected pads, 0 footprint errors and 0 ERC electrical errors; configure the local library before target-workstation sign-off.

**Adapter correction:** PJ-202AH's Ø2.0 mm dimension is the jack centre pin; 5.5 × 2.1 mm is the mating plug size. AMPUL AM4262 is therefore dimensionally compatible, not rejected. The supplier page checked 26 Dec lists 8 V DC, 1 A, centre-positive, €5.86 ex-VAT and in-stock status. Output regulation/ripple and Singapore delivery/landed cost remain unverified. First power-up remains on a current-limited 8.0 V bench supply. J1 plated-slot geometry remains separately unqualified. The enclosure remains stale and workbook copies remain unreconciled. No BOM quantities, purchasing files, Gerbers or enclosure outputs changed. FABRICATION HOLD; no orders, payments, factory uploads or paid prints.


## Scheduled verification and public sourcing refresh — 30 December 2026, 08:19 SGT

Reopened the authoritative PCBKit Single Board Rev P root. PCB SHA-256 remains `b3192b4f94b8a2668e24fae9b9d55e2ff1f2d84f5d1ee61320d606884d0c42d1`; schematic SHA-256 remains `bf033066faba014465c290d1facb69e90345a60f03bc9e676d98d172c6c877a8`. Fresh native PCBKit check: one hard J1 `footprint_holes` error, zero warnings. The VIN_PROTECTED track-width check is partial because design current is unspecified; 68 component-card proximity checks remain unresolved. This is not configured-library KiCad DRC/ERC sign-off.

The active PJ-202AH footprint explicitly says its land pattern was retained from PJ-102A geometry. Current slots are 1.60 × 1.00 mm on pads 1/2 and 1.00 × 1.60 mm on pad 3. Same Sky datasheet rev 1.05 (24 July 2025) provides a recommended PCB layout and a PCB-footprint resource link, but manufacturer CAD has not yet been retrieved and independently overlaid. Do not infer PCB drill sizes from the jack's Ø2.0 mm internal centre contact. Preserve terminal centres and nets; do not edit the active board until official CAD or a verified sample establishes the slot geometry and a temporary-board routing/clearance trial passes.

**J1 sourcing:** JLCPCB lists PJ-202AH as C7435395, 136 shown in stock, 107 available, $1.306 at qty 1. JLCPCB states parts are held in its PCBA library and cannot be shipped separately, so this is not a manual-buy quote. DigiKey Singapore confirms exact MPN PJ-202AH and a 17-week standard manufacturer lead time; regional stock and price need checkout confirmation. Keep the MPN unchanged.

**Adapter:** AMPUL AM4262 is listed at €5.86 ex-VAT for 8 V DC / 1 A, centre-positive, 5.5 × 2.1 mm plug. The plug is dimensionally compatible with PJ-202AH. Loaded regulation/ripple, safety-document review and Singapore landed cost remain unverified. Use a current-limited 8.0 V bench supply for initial bring-up.

**Keycaps:** Yuzu's current custom tier is US$1.10 per 1u below 45u, making the 20 legends 0–9, A–F, R, G, S, X a US$22 base set. Its FAQ says custom sets start at 10 keys. Shipping is US$15 to most countries and 4–18 days after dispatch; Singapore is usually under a week, but destination price and import charges remain checkout-dependent. KAM profile, exact artwork/photo proof and installed MX-stem/plate/case clearance remain unapproved.

The separate enclosure remains the PETG project with 28/28 CAD checks and a modelled U10 hotspot of 91.8°C at 50°C ambient against a 70°C PETG reference. Do not print. Canonical purchasing workbook SHA-256 remains `a6cf24071f627b45fcc96a3e250bc3d1717c82412e2c1217ed5631ea5b8bf59d`; no workbook or purchasing quantities changed.

Disposition: **ENGINEERING CANDIDATE — FABRICATION HOLD**. No schematic/PCB, BOM, Gerber, enclosure geometry or order records changed. No orders, payments, manufacturing submissions or print jobs.

Sources checked 30 December 2026: [Same Sky PJ-202AH datasheet](https://www.sameskydevices.com/product/resource/pj-202ah.pdf) · [JLCPCB PJ-202AH C7435395](https://jlcpcb.com/partdetail/CUI-PJ202AH/C7435395) · [DigiKey Singapore PJ-202AH](https://www.digikey.sg/en/products/detail/same-sky-formerly-cui-devices/PJ-202AH/408450) · [AMPUL AM4262](https://ampul.eu/en/plug-in-power-adapters/3857-power-supply-socket-8v-1a-55x21mm) · [Yuzu custom keycaps](https://yuzukeycaps.com/custom-keycaps) · [Yuzu FAQ](https://yuzukeycaps.com/faq) · [Yuzu shipping](https://yuzukeycaps.com/guides/orders/shipping)


## Scheduled verification — 1 January 2027, 14:13 SGT

Reopened the authoritative PCBKit Single Board Rev P project and reran native PCBKit plus KiCad 10.0.9 checks. The active source hashes remain PCB `b3192b4f94b8a2668e24fae9b9d55e2ff1f2d84f5d1ee61320d606884d0c42d1` and schematic `bf033066faba014465c290d1facb69e90345a60f03bc9e676d98d172c6c877a8`. Native check still has one hard J1 plated-slot error: the selected PJ-202AH requires manufacturer slot geometry (1.00 × 3.50 mm and 1.00 × 3.00 mm), not the active footprint's 1.60 × 1.00 / 1.00 × 1.60 mm drills. KiCad ERC reports 0 electrical errors and 23 local `parts` library warnings; DRC reports 0 unconnected pads, 0 footprint errors and 22 local library warnings. These local library warnings still prevent a clean configured-workstation sign-off. The VIN_PROTECTED width/current check remains partial because the input current limit is not established; 68 parts-card coverage notices remain open.

**J1 connector clarification:** the Same Sky PJ-202AH datasheet dated 24 July 2025 specifies a 2.0 mm jack centre contact. This is distinct from the mating barrel plug's 2.1 mm inner diameter. The current board's stated 5.5 mm OD / 2.1 mm ID plug compatibility is therefore not, by itself, a contradiction. The actual blocker is the PCB terminal plated-slot geometry. See [Same Sky datasheet](https://www.sameskydevices.com/product/resource/pj-202ah.pdf).

**Keycaps:** Akko's official SGD catalogue, freshly crawled today, lists Akko Love Keycaps (21-key) at S$11.51 and marked in stock: [official catalogue](https://en.akkogear.com/store/?wmc-currency=SGD). This supersedes the prior waitlist-only catalogue observation, but the exact product page/checkout, exact 20-key layout, installed switch/plate clearance and legend method remain to be checked. Do not yet change the BOM or approve purchase. Yuzu remains a higher-cost custom fallback (20 × US$1.10 plus indicative US$15 shipping; exact Singapore landed price and proof still unconfirmed).

**Adapter:** AMPUL AM4262 remains only a nominal candidate (8 V DC, 1 A, centre-positive, 5.5 × 2.1 mm, €5.86 ex-VAT in the last verified supplier listing). Loaded regulation, ripple, safety evidence and Singapore landed price are not established. Use the current-limited bench supply for first bring-up.

**Enclosure and manufacturing:** the separate enclosure project's saved PETG output still has 28 CAD checks, but these are not a thermal pass; its U10 hotspot is modelled at 91.8 °C at 50 °C ambient against an 85 °C model limit, and the enclosure project conflicts with ASA claims elsewhere. Do not print pending material reconciliation, thermal measurements and physical fit checks. Do not release Gerbers/placements from stale exports while J1 remains unresolved.

No schematic, PCB, BOM quantities, supplier order lists, inventory checklist, workbook, manufacturing geometry or procurement totals were changed. Full landed cost below S$250 remains unproven. Release remains **ENGINEERING CANDIDATE — FABRICATION HOLD**. No order, payment, factory submission or print job was made.


## Scheduled verification — 1 January 2027, 15:19 SGT

Reopened PCBKit project “6502 Hexadecimal Microcomputer Trainer — Single Board Rev P” and checked the active root files before considering any edits. The active root remains `board.kicad_pcb` / `board.kicad_sch`; source hashes match the prior 14:13 audit (PCB `b3192b4f94b8a2668e24fae9b9d55e2ff1f2d84f5d1ee61320d606884d0c42d1`, schematic `bf033066faba014465c290d1facb69e90345a60f03bc9e676d98d172c6c877a8`). A fresh explicit `pcbkit check board.kicad_pcb --json --all` exits 1 with exactly one hard error, J1 `footprint_holes`; no active board change was made. `pcbkit factory board.kicad_pcb --status --json` reports `{"state":"missing"}`: there is no current factory package registered for this active board.

A separate legacy guard script, `scripts/verify_rev_p.py`, was run as a cross-check and **fails with numerous architecture/pin-map assertions** (including oscillator, U11, SW21, U3 and obsolete RS-232 expectations). Those assertions conflict with the current 31 Dec DESIGN.md/netlist description and therefore indicate that this guard script is stale, not evidence that the active board should be rewired to satisfy it. It must be reconciled to the current authoritative schematic before it is used as a release gate. This is a newly identified verification-tool defect; no schematic or PCB edits were made.

**J1:** Same Sky's 24 July 2025 rev 1.05 datasheet confirms the manufacturer recommended plated-slot layout and the Ø2.0 mm jack centre contact. The latter is distinct from the mating 5.5 × 2.1 mm plug specification. The active J1 footprint remains mechanically wrong; use the datasheet layout or a manufacturer CAD overlay, then validate copper, mask, board-edge and enclosure clearances on a disposable copy. [Same Sky datasheet](https://www.sameskydevices.com/product/resource/pj-202ah.pdf) · [SnapMagic CAD listing](https://www.snapeda.com/parts/PJ-202AH/Same%20Sky/view-part/).

**Keycaps:** current public evidence conflicts: Akko's SGD catalogue lists the 21-key Love set at S$11.51 and “instock”, while the individual product page still presents “Join Waitlist / Out of Stock”. Treat availability as **unconfirmed**, not approved. The set is blank, so 20 required legends and actual switch/plate/case clearance remain unresolved. [Akko catalogue](https://en.akkogear.com/store/?wmc-currency=SGD) · [individual product page](https://en.akkogear.com/product/akko-love-keycaps/).

**Adapter:** AMPUL AM4262 page still specifies 8 V DC / 1 A, centre-positive 5.5 × 2.1 mm, 100–240 V AC input and €5.86 ex-VAT. The page now exposes an EU responsible-person/product-safety contact and IP22, but no verified ripple/load-regulation report or complete Singapore compliance/landed-cost evidence. It remains unqualified; use current-limited 8.0 V bench power for first bring-up. [AMPUL AM4262](https://ampul.eu/en/plug-in-power-adapters/3857-power-supply-socket-8v-1a-55x21mm).

The canonical BOM, procurement addendum, order lists, inventory checklist and seven-sheet workbook were not changed; the complete landed project total below S$250 remains unproven. Enclosure project remains the PETG variant with modelled U10 hotspot 91.8 °C at 50 °C ambient, above its 85 °C model limit and inconsistent with ASA references. No factory package was regenerated. Release remains **ENGINEERING CANDIDATE — FABRICATION HOLD**. No orders, payments, factory uploads or print jobs.


### Exact verified artifact hashes — 1 January 2027

- Active PCB: 2fcd7493a73f66b056b4a8533d7c3fd1c31d3c19a64379705928dbab45b43b92
- Active schematic: bf033066faba014465c290d1facb69e90345a60f03bc9e676d98d172c6c877a8
- DESIGN.md: 1bfa577eeb32da6e957ad6269135affd5cb851862c93f89286f925083cdaa3ce
- Bare-board Gerber ZIP: 736e5847e86daae1fd33af146ae01dc74176d914f1efdfcbffc7d0061230891a
- Complete order package ZIP: fdb724ecfba78255be551a944c348327b7485aba2d7041030327eed2b13d5af0
- Seven-sheet order/inventory workbook: 55fa33f2306b5ffb03187292f964fddb8f29add382612e058bf5fb271ecd8af8
