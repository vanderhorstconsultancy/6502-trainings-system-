# Rev P BOM and sourcing notes — 7 December 2026

**Use the BOM generated from the active root KiCad schematic.** This file supersedes earlier notes that describe an older USB-C/buck-converter or different fuse/clock arrangement.

- Source: `board.kicad_sch` exported with KiCad 10, with reference population checked against `board.kicad_pcb`.
- Board population: 112 fitted component references, represented in `manufacturing/BOM.csv` and `release/01_manufacturing/BOM_from_current_PCB.csv`.
- Detailed sourcing and ownership: `release/05_purchasing/Full_BOM_with_Sourcing.csv`.
- Current grouped order lists and inventory: `release/05_purchasing/Mouser_Order_Search.csv`, `Supplier_Order_List.csv`, `Inventory_Checklist.csv`, and `6502_RevP_Order_and_Inventory.xlsx`.
- All purchase-required PCB parts have an MPN. `manufacturing/BOM_missing_MPN.csv` is header-only. Y2 has no recorded MPN because the 1.000 MHz oscillator is user-owned.

## Confirmed user-owned parts

U1 R65C02 CPU, U2 HM62256 SRAM, U3 AT28C256 EEPROM, U4 W65C22 VIA, U5 MC68B50 ACIA, Y1 1.8432 MHz oscillator, Y2 1.000 MHz oscillator. The 28-pin ZIF socket is also user-owned but is an inventory item rather than a separately referenced schematic component.

## Key current design purchasing notes

- CPU clock: user-owned 1.000 MHz Y2 directly drives CPU PHI0; no divide-by-two.
- ACIA clock: user-owned 1.8432 MHz Y1 is divided by four by U11 to 460.8 kHz.
- Power: 8 V regulated DC barrel input preferred (9 V fallback) through PTC, series Schottky and ST L7805ABV 5 V regulator with heatsink. Confirm loaded input headroom after D1 and verify the 5 V rail. Do not use 12 V as the default.
- J4 is an optional 5 V USB-to-TTL input selected by JP1; never parallel it with the regulator source. J3 is TTL UART only (GND/TX/RX), no VCC and not true RS-232.
- 20 Cherry MX2A-11NW switches are provisional; confirm switch feel and keycap/plate fit before buying. Purchase 20 compatible 1U keycaps separately.
- Case hardware: four M3 x 5.7 mm heat-set inserts and four M3 x 8 mm button-head screws.
- 46 of 112 component references lack JLCPCB/LCSC part numbers. Treat the PCB quote as bare-board fabrication; plan hand assembly or separate sourcing for those components.
- Supplier prices and inventory are not live quotes. Verify exact MPN, lead pitch, body size, stock and price before checkout.

## First prototype order gate

The JLCPCB Gerber preview must be checked for outline, copper, mask, silkscreen and drill alignment. The case build must be checked against the physical display and heatsink dimensions. Bench-test the first board before treating the design as production-ready. This is an engineering prototype candidate, not a production release.

- R11 is assigned Yageo MFR-25FBF52-10K (10 kΩ, ±1%, 250 mW axial THT), LCSC C1519255, matching the same part used at R9/R10. PCBKit parts-library snapshot 8 Dec 2026: USD $0.020 each, stock 16,313; recheck before purchase.


## Fresh sourcing and package reconciliation — 17 December 2026, 23:20 SGT

### R11 and matching 10 kΩ resistors
- Active BOM already specifies Yageo MFR-25FBF52-10K / LCSC C1519255 for R11 and the matching 10 kΩ network positions. `manufacturing/BOM_missing_MPN.csv` is header-only; R11 is not an MPN gap.
- Fresh Mouser Singapore listing for MFR-25FBF52-10K showed 70,000 stock and SGD pricing: S$0.136 at qty 1, S$0.057 each at qty 10, S$0.042 each at qty 25. For the 11 matching 10 kΩ references, the qty-10 tier is a useful standalone sourcing estimate, subject to checkout confirmation: https://www.mouser.sg/en/ProductDetail/YAGEO/MFR-25FBF52-10K
- LCSC's C1519255 product page showed out-of-stock in one current listing, while JLCPCB's part-library page showed 19,177 available for PCBA-library use. JLCPCB notes those parts are stored in the user's parts library and cannot be shipped separately. Do not treat the two listings as interchangeable standalone stock.

### Keycaps — current candidates, not approved purchases
- Best functional quote lead: Yuzu custom 1U keycaps. Current custom page price is USD 1.10/u below 45u; 20 keys = USD 22. Its shipping guide states USD 15 to most destinations and Singapore is among the faster destinations, giving an indicative USD 37 before any applicable local charges. Made-to-order production can take up to 9 working days and a photo is sent for approval before dispatch. Supplier confirmation is still required for Cherry MX cross-stem compatibility, selected profile, the 20 exact legends (0–9, A–F, R, G, S, X) and the final proof. Links: https://yuzukeycaps.com/custom-keycaps and https://yuzukeycaps.com/guides/orders/shipping
- Lower-cost blank alternative: Krome single blank Cherry PBT caps are listed at GBP 0.89 each (20 = GBP 17.80 before shipping), minimum three, Cherry MX-compatible; no legends are supplied. This would require separate durable legend marking. Link: https://www.kromekeycaps.com/products/single-blank-cherry-pbt-keycaps-choose-any-row
- Keep both as quote leads only. Do not mark keycaps purchased or approved. The provisional CHERRY MX2A-11NW switch feel remains a separate user choice.

### Adapter
- Fresh search did not identify a qualified exact SKU for regulated 8 V DC, >=1 A, centre-positive, 5.5 mm OD × 2.00 mm ID to fit CUI PJ-102A. Common 2.1/2.5 mm centre pins remain rejected. Adapter stays HOLD and does not block the first bench test; use the user's current-limited 8.0 V bench supply through J1 with the existing 7805 circuit unchanged.

### Current enclosure and manufacturing package
- Active enclosure report: 36 checks passed, zero failed. Current dimensions are base 245.7 × 205.7 × 14.1 mm and top 250.0 × 210.0 × 40.0 mm; both fit a 256 mm bed. Model reports zero overlaps, connector/ZIF/display access, 1U keycap envelope and M3 insert/screw checks. Roof-to-heatsink clearance is 2.50 mm. Printed fit, tolerance, airflow and thermal performance remain untested.
- Current board-fab ZIP in the PCBKit release folder passed `unzip -t`; SHA-256 is `2e71ba3a9e0a4b22599f0e436f2e132fe1e380bc539813a0db1e3534799be39d`. This archive is a checksum-verified candidate, not a substitute for the factory-generated Gerber preview.
- The four local workbook copies (purchasing and release/01, /04, /05) were refreshed and revalidated. They retain the 112-reference current PCB BOM and six worksheets; add dated R11/keycap/adapter quote notes and correct the current enclosure dimensions. SHA-256 for all four refreshed copies: `e46df63f9a678c224d01ad06c90542fcc6288655e19b278569814c170299ec44`. The XLSX is maintained in the PCBKit workspace; GitHub text documentation is updated separately.

No PCB, schematic, BOM quantities, or power circuit were changed. No order or payment was made. First-prototype only; factory preview and physical first-article tests remain mandatory.


## Fresh supplier recheck — 18 December 2026, 00:11 SGT

- Mouser Singapore's current product page for Yageo MFR-25FBF52-10K reports 126,557 in stock. Published SGD tiers: S$0.136 at qty 1, S$0.057 each at qty 10, S$0.042 each at qty 25, S$0.037 at qty 100. For the 11 matching 10 kΩ positions, qty-10 tier remains a useful estimate; the 100-piece tier is not a sensible single-board buy. This replaces the older 70,000-stock snapshot, not the BOM MPN. See https://www.mouser.sg/en/ProductDetail/YAGEO/MFR-25FBF52-10K.
- LCSC's C1519255 product page still displays Out of Stock and a 50-piece minimum on the captured listing. Treat the Mouser bulk/cut-tape listing as the standalone purchase path; do not assume LCSC availability from JLCPCB PCBA-library stock.
- A fresh Singapore-targeted search surfaced Thockfactory custom Cherry MX keycaps at US$103.99 for a full 109-key ANSI set, not a 20-key custom set. It is not a cost-effective or exact kit match for this 4×5 keypad. Keep the previously documented Yuzu (custom-legend quote lead) and Krome (blank Cherry PBT) as unapproved candidates pending a proof showing exactly 20 required 1U legends and MX cross-stem/profile confirmation. Thockfactory listing: https://thockfactory.com/sg/products/custom-keycaps-cherry-mx-2-0s.
- Fresh adapter search did not verify an exact regulated 8 V DC, ≥1 A, centre-positive 5.5 × 2.0 mm supply. Keep adapter HOLD; the user has elected to use the current-limited 8.0 V bench supply for first bring-up, with the existing L7805 circuit unchanged.
- Current root PCB and schematic hashes remain unchanged: PCB `dff3cb57e2b802e8406860777159d956a0a90a91e26515cee066771a7b2f798f`; schematic `e6393636eb9bfc07950441f93089445abc416f66726ce607cb98021238dd0427`. The latest KiCad CLI DRC attempt exceeded the available command time and did not complete; prior saved reports remain 22 local `parts` library warnings / 0 unconnected pads / 0 footprint errors (17 Dec), and 23 local footprint-link ERC warnings / 0 errors (16 Dec). Do not call these fresh rerun results.
- The project-root PCBKit workspace contains 148 board files, mostly archived evaluations. Always explicitly select `board.kicad_pcb` and `board.kicad_sch`; implicit board selection is ambiguous. The check-only enclosure request is still reported as running; the last completed saved CAD report is dated 12 Dec and records 36 checks passing. No new enclosure pass is claimed.

No electrical design, PCB, schematic, BOM quantity, workbook, inventory or manufacturing output was changed in this recheck. No order or payment was made. Factory preview, fresh completed checks, physical thermal/PDN measurements and keycap proof remain open.


## Fresh scheduled verification and sourcing — 18 December 2026, 01:18 SGT

- Explicitly selected active root files `board.kicad_sch` and `board.kicad_pcb` in PCBKit project `pvooy7m2oxmlqdp6v`. Fresh schematic ERC: no syntax problems and no violations. Fresh PCB DRC: no violations and nothing unconnected. The comparator reports only H1–H4 as four intentional PCB-only mounting-hole footprints; these are mechanical-only differences, not connected-pad net mismatches.
- Fresh enclosure check: **36/36 checks pass**. Base 245.7 × 205.7 × 14.1 mm and top 250.0 × 210.0 × 40.0 mm; both fit 256 mm bed. Zero detected overlaps. Minimum roof-to-Aavid 523002B00000G clearance 2.50 mm. CAD-only; printed fit, strength, airflow and temperature remain untested.
- Read active PCB nets for J1, F1, D1, D3, U10, JP1, J4, U5 and R11. J1.1=VIN_RAW, J1.2=GND, J1.3 unused; F1 is in series to VIN_FUSED; D1 series path reaches U10 VIN_PROTECTED; D3 clamps VIN_FUSED to GND; U10 pin 3=+5V_REG; JP1 selects +5V_REG (pin 1) or +5V_TTL (pin 3) onto +5V (pin 2); J4.1 is +5V_TTL_RAW and J4.2=GND. This confirms the user's unchanged 7805 design and bench-supply connection. U5 and R11 pad nets were also inspected; no electrical files were changed.
- Fresh Mouser Singapore MFR-25FBF52-10K page shows 126,557 in stock; SGD tiers S$0.136 qty 1, S$0.057 qty 10, S$0.042 qty 25, S$0.037 qty 100. Verify checkout price/stock. LCSC C1519255 remains a separate PCBA-library stock route, not a standalone shipment assumption. Source: https://www.mouser.sg/en/ProductDetail/YAGEO/MFR-25FBF52-10K
- Yuzu custom page currently prices under-45u orders at USD 1.10/u: 20 keys = USD 22. Shipping guide quotes USD 15 to most destinations including Singapore: indicative USD 37 before local charges. Made-to-order up to 9 working days, then photo approval. Exact legends, chosen profile and Cherry MX cross-stem compatibility still need supplier proof. Sources: https://yuzukeycaps.com/custom-keycaps and https://yuzukeycaps.com/guides/orders/shipping
- Krome blank Cherry PBT listing is GBP 0.89 each: 20 = GBP 17.80 before shipping, minimum 3, no legends; seller states Cherry MX/MX-clone compatibility. Source: https://www.kromekeycaps.com/products/single-blank-cherry-pbt-keycaps-choose-any-row
- No exact regulated 8 V DC, ≥1 A, centre-positive, 5.5 × 2.00 mm adapter SKU was verified. RS Singapore search results and local listings returned mostly 2.1/2.5 mm or other voltage/current combinations; reject these as direct substitutes. Adapter remains HOLD and does not block first bench test.
- Refreshed the six-sheet purchasing workbook with the current Yuzu/Krome quote terms, Mouser R11 stock/price snapshot and adapter HOLD note. Copied it to purchasing and release/01, /04, /05; all four files now share SHA-256 `c0db6a2f50f14b4349420f44cb03c4065c9aa21d867c0fc20e23d34c282b67fc`. BOM quantities, inventory statuses, electrical files and order quantities were not changed.


## Fresh fabrication archive — 18 December 2026
- Active root PCB export downloaded and passed `unzip -t` (14 entries, no compressed-data errors). SHA-256: `b7fb6f2f6ae3732fa5d235c36c6168f4e5b99d258616937517fc041ef7b82a02`.
- Export: 2 copper layers, 240 × 200 mm, closed outline, 1,012 plated holes including 3 slots, 64 NPTH, 112 placements, 81 BOM lines. Temporary link: https://pcbkit.io/api/downloads/8799cdf2-254d-43e2-9744-4d441d3a9d05/board-fab.zip
- Factory placement/rotation preview still needs human inspection; 46/112 parts have no JLCPCB code.


## Fresh supplier and prototype-risk recheck — 18 December 2026, 03:20 SGT

- Mouser Singapore's current Yageo MFR-25FBF52-10K listing shows 126,557 in stock and SGD pricing S$0.136 qty 1, S$0.057 qty 10, S$0.042 qty 25, S$0.037 qty 100. The 11 matching 10 kΩ positions remain a small standalone purchase; reconfirm checkout stock/price. https://www.mouser.sg/en/ProductDetail/YAGEO/MFR-25FBF52-10K
- Yuzu's current FAQ confirms its custom keycaps use standard MX cross-mounts compatible with mainstream Cherry MX-style switches (not low-profile Choc/Gateron LP). Custom page price below 45u is USD 1.10/u: 20 custom 1U keys = USD 22 before shipping and taxes. Profile, exact legends (`0–9, A–F, R, G, S, X`) and photo proof remain open; no purchase approval. https://yuzukeycaps.com/faq and https://yuzukeycaps.com/custom-keycaps
- Adapter remains HOLD: current search did not verify an exact regulated 8 V DC, ≥1 A, centre-positive 5.5 × 2.00 mm plug SKU. Do not accept adjustable marketplace supplies without exact output regulation, polarity, safety and plug specification; 2.1/2.5 mm plug variants are not direct substitutes. Use current-limited bench supply for first bring-up.
- Fresh active-board heat model flags U10 L7805 board temperature at 93.2 °C under the 50 °C still-air scenario (model limit 85 °C), with 1.13 W modelled at U10. The heatsink exterior model approaches 93 °C; junction temperature is higher. This is a model, not a measured result. Physical thermal measurement under sustained loaded operation is a mandatory first-article gate before extended use.
- Fresh PDN model flags +5 V at MAX7219 U6 at 3.2 Ω / 37.6 MHz against 1.64 Ω target, and a modelled 152 mA step of 487 mV. User's prior decision to assess the concern on first article remains respected; measure rail ripple at U6 under full display load. No PCB or decoupling changes made.



## Fresh sourcing and active-source checks — 18 December 2026, 06:17 SGT

- Mouser Singapore listing for Yageo MFR-25FBF52-10K: 126,557 in stock; SGD tiers S$0.136 qty 1, S$0.057 qty 10, S$0.042 qty 25, S$0.037 qty 100. The current BOM MPN is unchanged; confirm live price/stock at checkout. https://www.mouser.sg/en/ProductDetail/YAGEO/MFR-25FBF52-10K
- Yuzu custom keycaps: current tier below 45u is US$1.10/u; 20 × 1u is US$22 before shipping/tax. Shipping guide states US$15 to most destinations; confirm Singapore checkout total. FAQ confirms standard MX cross-mount compatibility and minimum custom set size of 10 keys. Cherry profile is available. Production up to 9 working days with photo approval. Candidate only until the final 20 legends (0–9, A–F, R, G, S, X), profile and artwork proof are checked. https://yuzukeycaps.com/custom-keycaps ; https://yuzukeycaps.com/faq ; https://yuzukeycaps.com/guides/orders/shipping
- Exact regulated 8 V DC, ≥1 A, centre-positive 5.5 × 2.00 mm adapter remains unqualified. Do not substitute 2.1/2.5 mm plugs; use current-limited bench supply for first bring-up.
- Fresh active PCBKit checks on 18 Dec: root schematic ERC clean; root PCB DRC clean and no unconnected pads; only H1–H4 intentional mounting-hole footprints differ in the PCB/schematic comparison. Enclosure check 36/36 pass (CAD only). Fresh heat/PDN model still flags U10 at 93.2 °C board temperature in 50 °C still air with 1.13 W dissipation, and +5 V at U6 at 3.2 Ω / 37.6 MHz versus 1.64 Ω target (modelled 152 mA step: 487 mV). These are model results, not measurements; measure U10/heatsink temperature and U6 ripple on the first article before extended operation.
- Fresh factory ZIP from active root PCB: https://pcbkit.io/api/downloads/4ff131bf-3027-4ec4-8ede-cd7bf5ce9cd1/board-fab.zip ; SHA-256 `43cfe83c0e6b66c22e455cf7e2b88783edffe2fc3089a7efc81407565e32602b`; downloaded archive passes `unzip -t`. 2 copper layers, closed 240 × 200 mm outline, 10 Gerbers, 1,012 plated holes (3 slots), 64 NPTH, 112 placements, 81 BOM lines; 46/112 lack LCSC/JLCPCB codes. Factory placement/rotation preview remains uninspected.
- Four current six-sheet workbook copies were verified byte-identical in PCBKit: SHA-256 `c0db6a2f50f14b4349420f44cb03c4065c9aa21d867c0fc20e23d34c282b67fc`. No workbook or purchasing quantity change required.


## Fresh supplier and first-article recheck — 18 December 2026, 07:17 SGT

- Mouser Singapore Yageo MFR-25FBF52-10K listing remains 126,557 stock with SGD tiers S$0.136 qty 1 / S$0.057 qty 10 / S$0.042 qty 25 / S$0.037 qty 100. Use as price snapshot only; confirm checkout. https://www.mouser.sg/en/ProductDetail/YAGEO/MFR-25FBF52-10K
- Yuzu custom caps: US$1.10 per 1U below 45u; 20 keys = US$22. Shipping guide says US$15 to most destinations; Singapore exact checkout total not established. FAQ confirms MX cross mount and Cherry profile availability. Keep as preferred candidate only until the final profile and proof with all 20 legends is reviewed. https://yuzukeycaps.com/custom-keycaps ; https://yuzukeycaps.com/faq ; https://yuzukeycaps.com/guides/orders/shipping
- Adapter remains unqualified: the surfaced exact 8 V / 1 A supply uses 5.5 × 2.1 mm, not the 5.5 × 2.00 mm CUI PJ-102A requirement. Do not substitute. Use current-limited bench supply for initial bring-up.
- 18 Dec fresh active-root checks: ERC zero violations; PCB DRC zero violations / no unconnected pads; four H1–H4 mechanical-only footprints remain the only schematic/PCB comparison differences. Enclosure 36/36 CAD checks pass. Modelled U10 L7805 board temp 93.2 °C at 50 °C still air (1.13 W); MAX7219 U6 +5 V PDN 3.2 Ω at 37.6 MHz vs 1.64 Ω target, modelled 152 mA step 487 mV. These are simulation results, not measurements.
- New factory ZIP independently downloaded and integrity-tested: SHA-256 `0f13cfb5a6fa7b43999419786fcd4c54d9b8c76e63b59fed75ce57c7355d4d9e`; 14 entries, all passed. 10 Gerbers, closed 240 × 200 mm outline, 1,012 plated holes (3 slots), 64 NPTH, 112 placements, 81 BOM lines; 46/112 missing JLCPCB/LCSC codes. Factory-rendered placement/rotation preview is still not inspected.


## Fresh active-source, placement and supplier verification — 18 December 2026, 08:13 SGT

- Re-opened active PCBKit project `pvooy7m2oxmlqdp6v`; active root source hashes unchanged: schematic `e6393636eb9bfc07950441f93089445abc416f66726ce607cb98021238dd0427`, PCB `dff3cb57e2b802e8406860777159d956a0a90a91e26515cee066771a7b2f798f`. Fresh explicit schematic ERC: no violations. Fresh explicit PCB DRC: no violations and nothing unconnected. The only four schematic/PCB parity differences are H1–H4, intentional mechanical mounting holes.
- Fresh explicit enclosure check on `board.kicad_pcb`: all 36 checks pass; base 245.7 × 205.7 × 14.1 mm, top 250 × 210 × 40 mm; no detected overlaps; minimum top-to-Aavid heatsink gap 2.50 mm. CAD only; print fit, strength, airflow and temperature remain untested.
- Fresh normal-detail thermal/PDN analysis: U10 L7805 board temperature 93.2 °C at 50 °C still-air scenario with 1.13 W dissipated (model threshold 85 °C); MAX7219 U6 +5 V impedance peak 3.2 Ω at 37.6 MHz against 1.64 Ω target, modelled 152 mA step 487 mV. These are model results, not measurements. Respect the owner's first-prototype evaluation decision, but measure U10/heatsink/nearby PCB temperature and U6 rail ripple under full display load before extended operation.
- Regenerated factory archive: https://pcbkit.io/api/downloads/c186b3d5-fbbb-44f8-b871-ab8d484e3967/board-fab.zip. Independently downloaded, all 14 ZIP entries passed `unzip -t`; SHA-256 `bd21fc7e3962c809fabbe7d43f8389ce9c98fe13e1ee68c87f15bfff1e33e2f3`. 2 copper layers, closed 240 × 200 mm outline, 10 Gerbers, 1,012 plated holes (3 slots), 64 NPTH, 112 placements, 81 grouped BOM lines.
- Independent CPL-to-active-PCB comparison: 112 rows / 112 unique refs, no duplicates; 109 Top and 3 Bottom; all X/Y coordinates and rotations match after applying the documented export Y-axis inversion and equivalent-angle normalization. Only H1–H4 are absent as mechanical mounting holes. This verifies the file data, not the manufacturer's rendered preview; human factory-preview inspection remains open. 46/112 references still lack JLCPCB/LCSC codes, so this is not turnkey PCBA.
- Current Yuzu pages now explicitly confirm standard MX cross-mount compatibility, no minimum custom order, Cherry profile availability, USD 1.10/u below 45u (20 = USD 22), photo approval and up to 9 working days production. Shipping guide says USD 15 to most destinations; exact Singapore checkout amount/local charges remain unconfirmed. Keep as preferred candidate, not approved purchase, until exact 20 legend layout and photo proof are reviewed. https://yuzukeycaps.com/custom-keycaps ; https://yuzukeycaps.com/faq ; https://yuzukeycaps.com/guides/orders/shipping
- Mouser Singapore Yageo MFR-25FBF52-10K: listed 126,557 stock; SGD 0.136 qty 1, S$0.057 qty 10, S$0.042 qty 25, S$0.037 qty 100. Snapshot only; reconfirm at checkout. https://www.mouser.sg/en/ProductDetail/YAGEO/MFR-25FBF52-10K
- Fresh adapter search still found no exact regulated 8 V DC / ≥1 A / centre-positive / 5.5 mm OD × 2.00 mm ID SKU for CUI PJ-102A. Search surfaced 5.5 × 2.1 mm and 5.5 × 2.5 mm plugs only; do not substitute. Keep adapter HOLD and use current-limited 8.0 V bench supply for first bring-up.
- Refreshed the four local six-sheet purchasing workbooks identically with the confirmed Yuzu MX/Cherry-profile details, current price/shipping caveats, adapter HOLD and Mouser price snapshot. SHA-256 for all four copies: `7ace76164ec65597db8974d83ad94acdb109eaa0eb9ad947a156e9ca2f393183`. BOM quantities, inventory ownership and order quantities unchanged.

Disposition: first-prototype candidate only; factory-rendered preview and physical first-article validation remain mandatory. No order/payment or irreversible external action.


## 18 December 2026 — 09:12 SGT reconciliation

- Active root schematic/PCB hashes unchanged and explicit KiCad checks remain clean: ERC zero violations; PCB DRC zero violations / nothing unconnected. The only comparator differences are H1–H4 intentional mechanical mounting-hole footprints. Active-board enclosure check: 36/36 pass, base 245.7 × 205.7 × 14.1 mm, top 250 × 210 × 40 mm, minimum heatsink clearance 2.50 mm (CAD only).
- Fresh fabrication archive generated from active `board.kicad_pcb`: https://pcbkit.io/api/downloads/545526c4-7d59-4adc-a502-26e2329867c1/board-fab.zip; downloaded archive passes ZIP integrity test; SHA-256 `956f7aedb52cc118734b9d6ea6051d8359065486b4793c45f38fd5f3913e31a0`. 10 Gerbers, closed 240 × 200 mm outline, 1,012 plated holes including 3 slots, 64 NPTH, 112 placements, 81 BOM lines. 46 components lack JLCPCB/LCSC codes; bare-board/manual assembly only. Factory rendered preview remains outstanding.
- Yuzu custom keycaps: current under-45u tier US$1.10/u; 20 × 1U = US$22. Shipping guide US$15 to most destinations; estimate US$37 before local charges, Singapore checkout not confirmed. FAQ confirms MX cross-mount, Cherry profile, no minimum, up to 9 working days and photo approval. Keep quote lead only pending exact 4×5 proof and approval. Krome blank Cherry PBT: GBP 0.89 each, 20 = GBP 17.80 before shipping, no legends.
- Adapter search on 18 Dec found no exact regulated 8 V / ≥1 A / centre-positive / 5.5 × 2.00 mm. Reject near-matches: RS PRO 7.5 V / 2.82 A 2.1 mm, Soundteoh SPS-EU8 with no 8 V setting, and 5.5 × 2.5 mm products. Use current-limited bench supply for initial bring-up.
- Socket U5: DigiKey CNC Tech 245-24-1-06 / 1175-2554-ND is 600 mil, 2.54 mm pitch THT kinked-pin but manufacturer drawing calls for 1.00 mm PCB holes; active U5 drill is 0.80 mm, so reject this SKU for the current board. A straight-pin CNC Tech 243-24-1-06 appears at DigiKey S$0.55, 1,535 listed stock, but manufacturer lead diameter/hole requirement has not been established; do not promote it to approved BOM. PCBKit's C72120/C2874015 candidate footprints are SMD 8.89 mm row-spacing variants and are not compatible. U5 remains HOLD until a true THT 600 mil part with documented pin diameter fitting 0.80 mm drill is found.
- Mouser Yageo MFR-25FBF52-10K: 126,557 listed stock; S$0.136 qty 1, S$0.057 qty 10, S$0.042 qty 25, S$0.037 qty 100; confirm checkout.

No PCB/schematic geometry or BOM quantities changed. First-prototype only; physical thermal/PDN measurements and factory preview remain mandatory.


## Purchasing pack reconciliation — 18 December 2026, 09:12 SGT

- Reconciled the supplier-order CSVs with the six-sheet workbook: Yuzu is the preferred custom 20 × 1U quote lead (US$22 caps + US$15 typical shipping estimate, not an approved purchase); Krome blank caps remain a no-legend alternative. The four workbook copies were updated identically with the U5 sourcing note; SHA-256 `2ce2f405f87a36cc70323c46b1e2bb9443fed8b0cb1500581bdd6d616c5ec119`.
- U5 sourcing: CNC Tech 245-24-1-06 remains rejected because its drawing calls for Ø1.00 mm PCB holes while active U5 is Ø0.80 mm. CNC Tech 243-24-1-06 / DigiKey 1175-2551-ND is a straight-pin THT 600 mil candidate listed at S$0.55 and 1,535 stock; reviewed sources do not state the pin diameter/recommended hole, so it remains HOLD and is not an approved substitute. Do not enlarge board holes.


## Fresh supplier and source check — 18 December 2026, 10:12 SGT

- Mouser Singapore Yageo MFR-25FBF52-10K: 126,557 listed stock; SGD S$0.136 qty 1, S$0.057 qty 10, S$0.042 qty 25, S$0.037 qty 100. Listing snapshot, confirm at checkout: https://www.mouser.sg/en/ProductDetail/YAGEO/MFR-25FBF52-10K.
- Yuzu custom 1U keycaps: US$1.10 per key below 45u; 20 keys US$22. Shipping guide says US$15 to most destinations; exact Singapore checkout amount remains unconfirmed. MX cross-mount and Cherry profile are confirmed by the supplier FAQ; exact 20-key artwork and photo approval remain required. https://yuzukeycaps.com/custom-keycaps ; https://yuzukeycaps.com/faq ; https://yuzukeycaps.com/guides/orders/shipping.
- U5 alternate CNC Tech 243-24-1-06 / DigiKey 1175-2551-ND: listing S$0.55 each, 1,535 stock; straight THT, 24 positions, 15.24 mm row spacing, 2.54 mm pitch. No reviewed source states post diameter/recommended drill, and PCBKit's returned XFCN C2874015 footprint is SMD with 8.89 mm row spacing, so it is not a usable footprint. Keep U5 HOLD; no PCB change and no purchase until a supplier drawing or sample confirms the active 0.80 mm drill. DigiKey: https://www.digikey.sg/en/products/detail/cnc-tech/243-24-1-06/3441574.
- Adapter remains unqualified: no exact regulated 8 V DC / ≥1 A / centre-positive / 5.5 mm OD × 2.00 mm ID SKU verified. Reject 5.5 × 2.1 and 5.5 × 2.5 mm direct plugs for CUI PJ-102A.
- Current export link: https://pcbkit.io/api/downloads/8f26d8af-548e-49f8-99e2-0cfa905a7d44/board-fab.zip. Factory preview is not inspected; 46/112 references lack JLCPCB/LCSC codes, so bare-board/manual assembly only.


## Purchasing workbook and inventory sync — 18 December 2026, 10:12 SGT

- Updated all four active local six-sheet workbooks (purchasing, release/01_manufacturing, release/04_order_pack and release/05_purchasing) with the same U5 socket HOLD evidence. All four local files validated with six sheets and SHA-256 `ebc2d427eb795c898905e6537c7b61589e0cb1c80a0dc490054fbb1a4445c885`.
- Synchronized the same workbook binary to the three tracked GitHub copies (purchasing, release/01_manufacturing and release/05_purchasing); Git blob SHA `2fd212c5a392256632446c07008049594cf227fe` verified on all three paths. The 7-Dec dated workbook remains a historical archive and is not an active copy.
- Updated the active inventory checklist U5 SOCKET status to HOLD — NO QUALIFIED SOCKET. The rejected 245-24-1-06 Ø1.00 mm hole requirement and the unqualified 243-24-1-06 alternate (S$0.55, 1,535 listed stock; pin diameter/drill not published) are now recorded. Purchasing and release/05 GitHub CSV copies have identical blob SHA `692a7af30cac1506269cfba5542a93d1fb5e748b`; the four active local CSV copies are byte-identical at SHA-256 `3ebe671d74f8b135711353b80a08a363ffab0b5865162948b83a142f4a5b6296`.
- No PCB/schematic geometry, BOM quantities, ownership flags or purchase approvals changed.


## Fresh sourcing verification — 18 Dec 2026, 16:12 SGT
- Yuzu custom keycaps: current official custom page sets the under-45u tier at US$1.10/u; 20 × 1U = US$22. Cherry profile selectable; FAQ confirms standard MX cross-mount; no minimum. Production up to 9 working days and photo approval before dispatch. Shipping guide says US$15 to most destinations and 4–18 days after dispatch overall; Singapore usually under a week. Exact checkout shipping and any local import charges remain to be confirmed. Keep preferred/quote-only until a 4×5 proof with all legends 0–9, A–F, R/G/S/X is reviewed. Sources: https://yuzukeycaps.com/custom-keycaps ; https://yuzukeycaps.com/faq ; https://yuzukeycaps.com/guides/orders/shipping
- U5 socket candidate CNC Tech 243-24-1-06 / DigiKey 1175-2551-ND: current Singapore listing S$0.550 each (S$0.5995 incl. VAT), S$0.448 at qty 20 before VAT, 1,535 listed stock, 20-week lead time, 1 A rating, 3.15 mm termination-post length. Pin diameter and recommended finished-hole size remain absent. HOLD against active 0.80 mm drill; do not buy or modify board. CNC Tech 245-24-1-06 remains rejected for its Ø1.00 mm hole requirement. DigiKey listing: https://www.digikey.sg/en/products/detail/cnc-tech/243-24-1-06/3441574
- Adapter: no qualified exact regulated 8 V DC, ≥1 A, centre-positive 5.5 × 2.00 mm plug found. Fresh 8 V/1 A Ampul AM4262 is 5.5 × 2.1 mm (€5.85); Kalea 8 V/1 A is 5.5 × 2.5 mm (€14.90). Both are explicitly rejected as direct fits for PJ-102A. Continue current-limited bench supply for first bring-up. https://www.ampul.eu/en/adapter-power-supply/3857-power-supply-socket-8v-1a-55x21mm ; https://www.kalea-informatique.com/220v-to-8v-1a-power-adapter-2-5x5-5mm.htm
- Fresh PCBKit active-root export and 36/36 enclosure check are recorded in manufacturing/RELEASE_STATUS.md. The export has 46/112 parts without JLCPCB/LCSC codes; manual assembly only. Manufacturer's own rendered placement preview is still outstanding. No electrical source change or physical test occurred.


## Purchasing workbook synchronization — 18 Dec 2026, 16:18 SGT
- Refreshed the four active six-sheet workbooks (purchasing and release/01, release/04, release/05) with current Yuzu lead-time/shipping caveats and the detailed CNC Tech 243-24-1-06 U5 hold evidence. All four local copies are byte-identical, SHA-256 `e4e688f82ef1db0d7e41620b0cf2ab45d48dd4d7f87d260bb09c521af2ced991`; all four GitHub copies resolve to the same blob SHA `152ee2de9d336fcc12f18459324ee1b131f9b310`. The dated 7 Dec workbook remains an archive. BOM quantities, inventory ownership, and purchase approvals are unchanged.
