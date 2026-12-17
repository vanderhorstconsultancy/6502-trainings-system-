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
