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
- Fresh Mouser Singapore listing for MFR-25FBF52-10K showed 70,000 stock and SGD pricing: S$0.136 at qty 1, S$0.057 each at qty 10, S$0.042 each at qty 25. For the 11 matching 10 kΩ references, the qty-10 tier is a useful standalone sourcing reference; recheck at checkout.

## U5 socket footprint audit and sourcing recheck — 18 Dec 2026, 15:17 SGT

- U5 is the 24-pin MC68B50CP ACIA at 15.24 mm row spacing / 2.54 mm pitch, with 0.80 mm drilled pads.
- PCBKit catalogue candidates XKB Connection X5621FV-2X12-C1524D7430 (LCSC C2684765) and CONNFLY DS1009-24AT1WX-0A2 (LCSC C72120) are rejected: the actual returned KiCad footprint is `DIP-24_W8.89mm_SMDSocket_LongPads`, with SMD pads and 8.89 mm row spacing, contradicting catalogue descriptions. See `manufacturing/U5_SOCKET_FOOTPRINT_AUDIT_2026-12-18_1517.md`.
- CNC Tech 245-24-1-06 is rejected: its drawing calls for Ø1.00 mm PCB holes, not the active Ø0.80 mm drill.
- CNC Tech 243-24-1-06 / DigiKey 1175-2551-ND remains HOLD. Fresh DigiKey Singapore page lists 24-position THT open-frame, 15.24 mm row spacing, 2.54 mm post pitch, 3.15 mm termination-post length, 1 A rating, 20-week standard lead time, 1,535 stock; S$0.550 each at qty 1 and S$0.448 at qty 20 before VAT (S$0.5995 and S$0.48784 including 9% VAT). The accessible attributes and drawing link do not establish post diameter or recommended finished-hole size. Do not infer drill fit from post length. Do not buy or alter the 0.80 mm PCB drill without written dimensional confirmation or a sample fit.
- DigiKey listing: https://www.digikey.sg/en/products/detail/cnc-tech/243-24-1-06/3441574.

## Fresh sourcing recheck — 18 Dec 2026, 17:15 SGT

- **R11 / Yageo MFR-25FBF52-10K:** Mouser Singapore listing currently shows 126,557 in stock; SGD unit prices S$0.136 (qty 1), S$0.057 (qty 10), S$0.042 (qty 25), S$0.037 (qty 100). Listing confirms 10 kΩ, 1%, 250 mW, axial THT and 0.55 mm lead diameter. This is consistent with the existing 0.8 mm drill and BOM MPN; pricing/stock are snapshots, not a purchase commitment. https://www.mouser.sg/en/ProductDetail/YAGEO/MFR-25FBF52-10K
- **Yuzu custom keycaps:** current custom page confirms $1.10 per 1u for sets below 45u, so 20 custom 1u caps = US$22. Cherry profile is selectable and the workflow includes actual photo approval before dispatch; production is up to 9 working days. Shipping guide states US$15 to most destinations and 4–18 days after dispatch overall; Singapore is usually under a week. Exact Singapore checkout shipping/import charges and final 4×5 artwork proof remain open. This remains a quote lead, not an approved purchase. https://yuzukeycaps.com/custom-keycaps https://yuzukeycaps.com/guides/orders/shipping
- **CNC Tech 243-24-1-06:** fresh DigiKey listing still shows S$0.550 each / S$0.448 at qty 20 before VAT, 1,535 stock, 20-week standard lead time, 1 A rating and 3.15 mm termination-post length. No pin diameter or recommended finished-hole size was found in the listing attributes. U5 stays HOLD against the active 0.80 mm drill; the part remains unqualified. https://www.digikey.sg/en/products/detail/cnc-tech/243-24-1-06/3441574
- **Power adapter:** targeted searches did not identify a complete regulated 8 V DC, ≥1 A, centre-positive adapter with a verified 5.5 mm OD × 2.00 mm ID plug for CUI PJ-102A. Nearby 2.1 mm and 2.5 mm plug models remain incompatible; keep adapter HOLD and use a current-limited bench supply for first bring-up.
- No BOM quantities, inventory ownership, electrical design, PCB geometry or purchase approvals changed in this sourcing-only update. No orders/payments.


## Scheduled sourcing and manufacturing audit — 21 December 2026, 10:13 SGT

- Current live supplier checks: B3F-1000 DigiKey S$0.480 (23,859 listed; 26-week manufacturer lead time), RS S$1.67 per five ex-GST (in stock), element14 S$0.397 each ex-GST at MOQ 10 (9,737 total stock shown; 880 next-business-day Singapore stock), Mouser S$0.462 each (28,002 listed). Retain LCSC C93157 as the BOM candidate until the physical footprint/terminal orientation is verified; these are alternate price snapshots, not purchase approvals.
- Yuzu custom Cherry-profile keycaps remain the strongest exact-legend route: 20 × 1u at US$1.10/u = US$22; typical shipping US$15; indicative US$37 before Singapore import/local charges. The supplier supports individual legends, photo approval before dispatch, and up to 9 working days production. Final 4×5 artwork and checkout shipping remain open.
- No qualified exact 8 V / >=1 A / centre-positive 5.5 × 2.00 mm adapter was found. The 8 V/1 A Kalea listing is 5.5 × 2.5 mm and is rejected. Continue current-limited bench-supply bring-up.
- Fresh active-board factory export produces 116 THT-inclusive placement rows but remains blocked by SW21 land-numbering disagreement and H1–H4 mechanical mounting-hole classification. It is a bare-board/manual-sourcing package; do not present as turnkey assembly.


## Fresh supplier and dimensional recheck — 21 December 2026, 12:18 SGT

- SW21 / B3F-1000: current Singapore snapshots: Mouser S$0.462 each (28,002 listed); DigiKey S$0.480 each (23,859 listed; 26-week manufacturer lead); RS S$1.67 per bag of five ex-GST / S$1.82 inc-GST (listed in stock); element14 S$0.397 each ex-GST at MOQ 10 (9,737 total stock shown, including 880 next-business-day SG stock). These are supplier alternatives only; keep LCSC C93157 as the BOM candidate until the actual switch's terminal orientation and physical continuity are proven. Sources: https://www.mouser.sg/en/ProductDetail/Omron-Electronics/B3F-1000 ; https://www.digikey.sg/en/products/detail/aratas-america-llc/B3F-1000/33150 ; https://sg.rs-online.com/web/p/tactile-switches/6866847 ; https://sg.element14.com/aratas/b3f-1000/switch-spno-0-05a-24v-tht-0-98n/dp/176432 .
- U5 socket: active U5 footprint is 24-pin, 15.24 mm row spacing, 2.54 mm pitch, Ø0.80 mm drilled pads. Fresh DigiKey result for CNC Tech 245-24-1-06 (S$1.47 qty 1, 806 stock) explicitly describes kinked posts and its drawing was previously found to require Ø1.00 mm holes; reject for the current Ø0.80 mm board. CNC Tech 243-24-1-06 (S$0.55 qty 1, 1,535 stock) matches the broad 15.24 mm / 2.54 mm / THT description but its post diameter and recommended finished-hole size remain unverified; keep HOLD. Multicomp Pro SPC15503 (S$0.862 ex-GST / S$0.9396 inc-GST, 384 listed) and 3M 4824-6000-CP (S$1.13 ex-GST / S$1.23 inc-GST) also match row pitch and THT description, but no verified pin diameter/drill fit was established. Do not change the PCB drill or buy any candidate until the manufacturer's post dimension and recommended hole size are confirmed. Sources: https://www.digikey.sg/en/products/detail/cnc-tech/245-24-1-06/3441585 ; https://www.digikey.sg/en/products/detail/cnc-tech/243-24-1-06/3441574 ; https://sg.element14.com/multicomp-pro/spc15503/dip-socket-24pos-2-54mm-th/dp/2678575 ; https://sg.element14.com/3m/4824-6000-cp/dip-socket-24pos-2row-2-54mm-th/dp/2672304 .
- Adapter: another current targeted search still found no regulated 8 V DC / ≥1 A / centre-positive supply with the exact 5.5 mm OD × 2.00 mm ID plug required by PJ-102A. Search results again surfaced 8 V / 1 A supplies with 2.1 mm or 2.5 mm inner diameters; both remain rejected. Keep adapter HOLD and use a current-limited bench supply for first bring-up. Sources: https://www.jex-electronics.com/pa8v1a.html ; https://ampul.eu/en/adapter-power-supply/3857-power-supply-socket-8v-1a-55x21mm ; https://www.kalea-informatique.com/220v-to-8v-1a-power-adapter-2-5x5-5mm.htm .
- Yuzu custom caps: current page confirms US$1.10/1U for fewer than 45U; 20 custom 1U caps = US$22. PBS adds US$0.10/u. Shipping guide says US$15 to most destinations; Singapore usually under a week after dispatch, while production may take up to nine working days. Indicative Cherry-profile total US$37 before any local charges; exact Singapore checkout and final legend/MX fit proof remain unapproved. Sources: https://yuzukeycaps.com/custom-keycaps ; https://yuzukeycaps.com/guides/orders/shipping .
- No BOM supplier selection, electrical design, drill size, artwork or purchasing status was changed. No order/payment.


## Fresh distributor recheck — 21 December 2026, 16:20 SGT

- **SW21 / B3F-1000:** rechecked current Singapore listings. Mouser shows S$0.462 each and 28,002 stock; DigiKey S$0.480 each and 23,859 stock (26-week standard lead); element14 S$0.397 each ex-GST at MOQ 10, with 9,737 total stock shown (880 Singapore stock); RS S$1.67 per bag of five ex-GST. These are external procurement alternatives only. The native PCBKit audit still reports two SW21 schematic contact-pair semantic errors and a SW21 footprint-land numbering error. Do not change the active LCSC BOM, symbol wiring or footprint until the physical B3F-1000 terminal orientation/contact pairs are verified.
  - https://www.mouser.sg/en/ProductDetail/Omron-Electronics/B3F-1000
  - https://www.digikey.sg/en/products/detail/aratas-america-llc/B3F-1000/33150
  - https://sg.element14.com/aratas/b3f-1000/switch-spno-0-05a-24v-tht-0-98n/dp/176432
  - https://sg.rs-online.com/web/p/tactile-switches/6866847
- **DS1–DS8 / Kingbright SC56-11EWA:** fresh Singapore distributor listings provide a viable manual-sourcing route despite the JLCPCB catalogue entry C6671987 showing zero stock in the current factory audit. element14 Singapore lists 430 in stock at S$2.650 each before GST (S$2.8885 inc GST), minimum one; DigiKey Singapore lists 9,748 in stock at S$3.620 each before VAT. The datasheet and distributor attributes confirm 0.56-inch, red, common-cathode, 10-DIP, 15.24 mm row spacing; this is consistent with the named MPN but the actual PCB footprint and polarity still require preview/first-article confirmation. Eight displays at the element14 single-quantity tier would be S$21.20 ex-GST / S$23.108 inc-GST before delivery. Keep C6671987 as the factory code only if its exact equivalence is verified; otherwise buy the named Kingbright MPN separately and hand-solder. Do not mark as JLC assembly available.
  - https://sg.element14.com/kingbright/sc56-11ewa/display-seven-segment-19-05mm/dp/1142441
  - https://www.digikey.sg/en/products/detail/kingbright/SC56-11EWA/2163728
  - Datasheet: https://www.ocean-components.kr/datasheet/b1-SC56-11EWA.pdf
- **U5 socket:** CNC Tech's manufacturer page confirms 243-24-1-06 is a 24-contact, 2.54 mm pitch, 15.24 mm row-spacing socket and currently describes it as non-stocking with MOQ and 8–10 week lead time. It does not publish the post diameter/recommended PCB hole in the accessible product description. Retain HOLD against the active 0.80 mm drill; the DigiKey listing's 3.15 mm post length is not a drill-diameter specification. https://cnctech.us/productdetails.asp?ID=23
- **Adapter and keycaps:** no new exact-match adapter listing was verified; keep the 8 V regulated, ≥1 A, centre-positive 5.5 × 2.00 mm adapter on HOLD. Yuzu's current pricing page still confirms US$1.10 per 1u for fewer than 45u; 20 keys = US$22 before shipping and local charges. The exact 4×5 legends and final Singapore shipping checkout remain unapproved. https://yuzukeycaps.com/custom-keycaps
- These are supplier-page snapshots, not quotes or purchase approvals. No BOM quantity, ownership, electrical design, PCB geometry or order list was changed; no order/payment was made.


## Fresh scheduled recheck — 21 December 2026, 17:11 SGT

- Reopened the authoritative PCBKit single-board project `pvooy7m2oxmlqdp6v` and reran `pcbkit check board.kicad_sch board.kicad_pcb --json --all`. Result: 3 errors total (2 schematic `joined_apart` errors on SW21; 1 PCB `footprint_lands` error on SW21), 4 warnings for H1–H4 as PCB-only footprints, and 11 stacked-track warnings. No new findings relative to the last saved native check. The SW21 factory error explicitly says lands 2 and 3 are swapped relative to the canonical B3F-1000 land map. Do not change the symbol wiring or footprint until the physical switch terminal layout/continuity is verified.
- Regenerated a local through-hole factory package at `audit_20261221_1711/factory/` without `--quote` or upload. It contains 12 Gerber/drill/job outputs, `gerbers.zip`, BOM (112 references / 81 grouped rows) and 116 placement rows. The package check still blocks on SW21 and H1–H4. 46 components have no factory code; the current JLC stock check shows no stock for C1371014 and C6671987 and only 3 for C1519255. This is not a turnkey assembly package. Active source SHA-256 remained unchanged: PCB `dff3cb57e2b802e8406860777159d956a0a90a91e26515cee066771a7b2f798f`; schematic `40632c665f4bc92237eb83cdf769eede6056d788be1c8366f0e028274ecebfda`; DESIGN `b1dad65ec93ebda1180e29e875fc72ab8904b8bb170e8cb9f78ac7b505dbef6a`.
- Fresh public Yuzu custom-keycap page still prices sets below 45u at US$1.10/u; 20 custom 1u Cherry-profile caps = US$22. The FAQ confirms custom sets can be made from 10 keys, and Yuzu's shipping guide says US$15 to most destinations (Singapore typically under a week after dispatch); production can take up to 9 working days and photo approval occurs before dispatch. Indicative 20-key estimate remains US$37 before any local charges, but exact Singapore checkout shipping and final 4×5 artwork/MX-stem fit are not approved. Sources: https://yuzukeycaps.com/custom-keycaps ; https://yuzukeycaps.com/faq ; https://yuzukeycaps.com/guides/orders/shipping .
- Fresh distributor results reconfirm the Kingbright SC56-11EWA manual-sourcing route: element14 Singapore lists 430 and S$2.650 each (S$2.8885 inc GST) at quantity 1; DigiKey lists 9,748 at S$3.620 before VAT. Both describe the 0.56-inch red common-cathode 10-DIP display. For eight at element14's quantity-1 tier, S$21.20 ex-GST / S$23.108 inc-GST before delivery. This is a hand-sourcing alternative, not JLCPCB assembly availability; confirm the actual board footprint/polarity before treating it as a substitute. Sources: https://sg.element14.com/kingbright/sc56-11ewa/display-seven-segment-19-05mm/dp/1142441 ; https://www.digikey.sg/en/products/detail/kingbright/SC56-11EWA/2163728 .
- Adapter search again found no complete regulated 8 V / >=1 A / centre-positive supply with the PJ-102A's exact 5.5 mm OD × 2.00 mm ID mating plug. A fresh 8 V / 1 A result uses 5.5 × 2.1 mm and is out of stock; it is not compatible. Keep the exact adapter on HOLD and use a current-limited bench supply for first bring-up. The PJ-102A datasheet confirms a 2.0 mm centre pin. Sources: https://www.jex-electronics.com/pa8v1a.html ; https://m.media-amazon.com/images/I/81ZaJNEQ5JL.pdf#page=1 .
- No source design, BOM quantities, order lists, inventory ownership, workbook, keycap artwork, enclosure geometry or manufacturing release files were changed. No orders, payments, uploads to JLCPCB, fabrication submissions or print jobs were made.
