# Current purchasing status — 1 January 2027

J1 footprint hold is cleared. **All dated J1 HOLD / footprint_holes statements further down this file are historical and superseded by the verified 1 January 2027 repair.** Current source and Gerber links are in manufacturing/GERBER_DOWNLOAD.txt. The Singapore DigiKey price is only a three-month-old indexed snapshot (S$1.18 ex-GST); recheck checkout, stock, shipping and landed cost before purchasing. No order has been placed.

---

# Rev P purchasing records — current status 1 January 2027

J1 is no longer on mechanical footprint hold. The active PCB now uses the Same Sky PJ-202AH manufacturer plated slots and the local VIN_RAW routing passes PCBKit native checks (0 errors/0 warnings) and KiCad error-level DRC. The preferred separate-purchase route is DigiKey Singapore CP-202AH-ND; last indexed Singapore page snapshot (crawled 3 months ago) S$1.18 ex-GST / S$1.2862 incl. GST, 33,259 shown in stock, 17-week manufacturer standard lead time. This is not a live quote; recheck checkout, shipping and landed cost. The USD 0.86 / 31,003 stock result is a separate USD-region page, not Singapore pricing. JLCPCB C7435395 is PCBA-only, not separately shipped. No order placed.

Current canonical seven-sheet workbook: purchasing/6502_RevP_Order_and_Inventory_CANONICAL_2027-01-01_J1_FIXED.xlsx (also mirrored under release/05_purchasing). The older dated 28 Dec workbook is retained as history. The J1 BOM MPN and quantity remain PJ-202AH × 1; pick-and-place origin/rotation was regenerated after the footprint origin change.

Bare-board Gerber ZIP and complete handoff package are available from the PCBKit project; see manufacturing/GERBER_DOWNLOAD.txt. Temporary download links expire 8 January 2027.

This remains a bare-board prototype candidate, not a PCBA or production release. 45 references lack factory numbers, 9 stock entries are zero, VIN_PROTECTED current bound is open, adapter qualification and enclosure thermal/fit checks remain outstanding, and total landed project cost below S$250 is not yet proven. No orders or payments have been made.

---

# Fresh purchasing evidence — 31 December 2026, 19:15 SGT

See [dated verification audit](../documentation/REV_P_SCHEDULED_VERIFICATION_2026-12-31_1915_SGT.md).

- Electrical input remains regulated **8.0 V DC** for first bring-up; the active PCBKit `DESIGN.md` confirms this. First test uses a current-limited bench supply, not an unqualified adapter.
- J1 remains Same Sky PJ-202AH / C7435395. DigiKey Singapore's current page snapshot displays S$1.18 ex-GST (S$1.2862 with displayed GST), 33,487 listed stock and 17-week manufacturer standard lead time. Its active PCB footprint still has one native `footprint_holes` error; stock/price do not qualify the footprint.
- AMPUL AM4262 is listed at €5.86 ex-VAT, in stock, 8 V DC / 1 A, centre-positive, 5.5 × 2.1 mm. Its plug class is compatible with PJ-202AH. Loaded regulation/ripple, compliance evidence and Singapore landed cost remain unverified; candidate only.
- Yuzu custom pricing is currently US$1.10 per 1U below 45U, so 20 custom 1U caps calculate to US$22 base. KAM is available as a profile. Exact shipping/tax/import total, artwork/photo proof and physical clearance remain unapproved.
- No BOM, order-list, inventory-checklist or workbook quantities were changed. Do not use these prices as a purchase order or confirmed cart.

---

# Rev P purchasing files — current reconciliation status 25 December 2026

**Do not treat these CSVs or workbooks as an approved purchase order.** Prices and stock are snapshots; exact adapter, J1 mechanical fit, keycap artwork/clearance, manual THT assembly and first-article testing remain open. No purchases or supplier submissions have been made.

Workbook copies: `purchasing/6502_RevP_Order_and_Inventory.xlsx`, `release/01_manufacturing/6502_RevP_Order_and_Inventory.xlsx` and `release/04_order_pack/6502_RevP_Order_and_Inventory.xlsx` have the same Git blob SHA `ac51710957771ad2c7ca1d36761f1723759b03bb`. `release/05_purchasing/6502_RevP_Order_and_Inventory.xlsx` differs (blob SHA `8882f71c2661d65585a533c9dae72e02d5d97286`). Sheet contents have not been reconciled; do not assume the differing copy is current or overwrite any workbook until its sheets are compared. See [the 25 Dec audit](../documentation/REV_P_SCHEDULED_VERIFICATION_2026-12-25_2311_SGT.md).

# Rev P purchasing files — order pack refreshed 9 December 2026

This folder contains the per-reference component BOM, supplier search/order lists, inventory checklist and accessory order list. The complete refreshed ordering package is documented in [ORDER_PACK_2026-12-09.md](ORDER_PACK_2026-12-09.md). Its ZIP includes the Excel workbook, fabrication package, current design source, reinforced 9 Dec enclosure, firmware and assembly checklist.

## Current files
- `Inventory_Checklist.csv` — user-owned items and items to source.
- `Full_BOM_with_Sourcing.csv` — 112 per-reference MPN, manufacturer, preferred supplier and ownership rows.
- `Mouser_Order_Search.csv` — grouped MPN/search list across preferred suppliers; not a confirmed cart, and stock/price are not live-verified.
- `Supplier_Order_List.csv` — grouped preferred-source order list.
- `Other_Suppliers_Order.csv` — switches, keycaps, case hardware, heatsink/mounting kit and adapter.
- `PRICE_CHECK_2026-12-09.md` — dated partial price evidence and unresolved accessory selections.
- [Fresh 9 Dec 17:10 SGT audit](../documentation/REV_P_FRESH_AUDIT_2026-12-09_1710_SGT.md) — latest active-file checks, export, enclosure, thermal/PDN and accessory holds.

The user owns U1–U5 (CPU, SRAM, EEPROM, VIA, ACIA), Y1 1.8432 MHz oscillator, Y2 1.000 MHz oscillator and the 28-pin ZIF socket. R11 is Yageo MFR-25FBF52-10K, 10 kΩ, 1%, 250 mW axial THT; LCSC C1519255. PCBKit snapshot: USD $0.020 each, 16,313 in stock on 8 Dec 2026; recheck at order time.

## Keypad
The confirmed 4×5 legends are `0 1 2 3 / 4 5 6 7 / 8 9 A B / C D E F / R G S X`. The 20 Cherry MX2A-11NW 5-pin switches remain provisional pending confirmation of linear feel. Ktechs White on Black with Sublegends is listed at SGD 35, 143 Cherry-profile PBT dye-sublimated keys; Black on White with Sublegends is also listed at SGD 35 for 143 keys. Neither product page confirms all 20 required 1U legends are present. Ask the seller for a complete key inventory/1U confirmation before purchase.

## Power
Adapter target: regulated 8 V DC, at least 1 A, centre-positive, with a standard 5.5 mm OD / 2.1 mm ID plug for Same Sky PJ-202AH (LCSC/JLCPCB C7435395). A candidate has surfaced: AMPUL AM4262, listed at €5.86 and in stock, with 8 V DC, 1 A, centre-positive and 5.5 × 2.1 mm output. However, its published details do not state output tolerance/ripple or explicitly confirm regulated performance, and Singapore shipping/landed cost is not verified. Keep it on HOLD; do not order until those points are confirmed. Use current-limited 8.0 V bench supply for first bring-up. A regulated 9 V unit is a fallback only after checking loaded headroom and regulator dissipation; do not use 12 V as the default. J4 can accept a separate regulated 5 V bring-up source selected by JP1.

## Fabrication and prototype status
Fresh PCBKit checks on 9 Dec 2026: active root schematic ERC has zero violations; active root PCB DRC has zero violations and nothing unconnected. Schematic/PCB comparison reports four extra footprints H1–H4, which are the four intentional mounting holes; this is not a literal zero-difference comparison. Fresh export: two-layer 240 × 200 mm bare board, 10 Gerbers, closed outline, 1,012 plated holes including three slots, 64 NPTH, 112 placements and 81 grouped BOM lines. Factory preview still needs manual inspection.

46/112 components lack JLCPCB/LCSC codes; this is a bare-board + manual sourcing/assembly route, not turnkey assembly. The reinforced case CAD report records 36/36 checks passing, with 2.0 mm nominal lid skirt, 2.4 mm main walls/roof and 2.50 mm heatsink clearance. Sampled STL analysis found isolated 1.72 mm corner transitions; see the wall-thickness review in the order pack.

Fresh modelled thermal result: U10 board temperature 93.2 °C at 50 °C still air, above the 85 °C model limit; estimated regulator dissipation 1.13 W. Fresh +5 V PDN result: 3.2 Ω at 37.6 MHz at U6 versus 1.64 Ω target. These are model outputs, not measured temperature/ripple. Measure regulator/heatsink temperatures and 5 V ripple under full display load during first-article testing. No order or paid print job has been submitted.


## Assembly scope — sockets only (12 Dec 2026)
The assembler must **not supply or fit IC chips**. Fit empty sockets at U1–U9, U11, U13–U16 and a DIP-14 socket at Y2. Include the user-owned U3 28-pin ZIF socket as a customer-supplied assembly item. The owner inserts all IC chips and the Y2 oscillator after power/polarity/clock checks. U10 is a non-socketed TO-220 regulator and remains a normal component in the general board assembly scope.

Use [`../manufacturing/ASSEMBLY_SOCKET_BOM.csv`](../manufacturing/ASSEMBLY_SOCKET_BOM.csv) as the assembler's socket list and the workbook's **Assembly Socket BOM** tab. Do not send the chip rows in `Full_BOM_with_Sourcing.csv` as an IC supply list for assembly; those remain the loose-component inventory/purchase record. There are 15 socket positions: 14 sockets to source and one user-owned U3 ZIF socket. Indicative exact-quantity unit-price subtotal for the 14 sockets is S$11.16 before GST/shipping; all distributor stock/price snapshots must be rechecked at checkout.


## Sourcing qualification refresh — 18 Dec 2026
The E-TEC LOP-624-S083-95 manufacturer catalogue confirms 24 contacts, 15.24 mm row spacing, 2.54 mm pitch, terminal style 083 and recommended 0.8 mm PCB drill (0.75 mm solder tail). This is a dimensional match for U5, but RS Singapore marks RS 615-4967 unavailable; keep U5 on HOLD until Singapore supply, lead time and landed price are confirmed. Yuzu currently advertises US$1.10/u below 45u: US$22 for 20 custom 1U caps plus US$15 standard shipping to most destinations. MX-cross/profile, exact 20-key legend proof and final Singapore checkout still require approval. Historical 18 Dec note: the then-selected PJ-102A rejected 5.5 × 2.1 mm plugs. This was superseded on 25 Dec by the PJ-202AH selection for standard 5.5 × 2.1 mm plugs; the complete adapter still remains unqualified. Full dated evidence: `PRICE_CHECK_2026-12-18.md`.


## J1 connector and footprint qualification — 25 Dec 2026
J1 is now listed as Same Sky PJ-202AH (LCSC/JLCPCB C7435395), the right-angle, through-hole jack catalogued for standard 5.5 × 2.1 mm plugs. The manufacturer specifies a 2.0 mm actual centre pin; DigiKey identifies the 2.10 mm industry mating standard. Pad centres match the manufacturer's 6.0 mm spacing and 3.0/4.7 mm offset. The local footprint's oval drills (1.6 × 1.0 mm on pads 1/2 and 1.0 × 1.6 mm on pad 3) and copper lands have not been confirmed against the kinked terminal profile and recommended PCB lands. Do not change drills by inference: obtain the official CAD footprint or physical sample and verify fit. Pin 1 VIN_RAW, pin 2 GND, pin 3 unused remain unchanged. The complete adapter remains unqualified.


## Accessory sourcing refresh — 25 Dec 2026
Yuzu's current custom-keycap page lists US$1.10 per 1U below 45u, so 20 custom 1U caps cost US$22 before shipping; KAM is an available profile and custom legends/colours are supported. Its shipping page says US$15 to most destinations, but exact Singapore shipping and any import charges are checkout-dependent. Yuzu makes custom sets to order, with photo approval before shipment and up to 9 working days' production. Keep the exact 20 legends and final profile/colour proof pending. Sources: https://yuzukeycaps.com/custom-keycaps and https://yuzukeycaps.com/guides/orders/shipping.


## 27 Dec 2026 05:20 SGT — workbook reconciliation

The canonical workbook `6502_RevP_Order_and_Inventory.xlsx` now has its Other Suppliers and Supplier Order List tabs synchronised to the current purchasing CSVs; the Read Me tab records the current J1/adapter, KAM keycap and enclosure status. Matching copies in `release/01_manufacturing` and `release/04_order_pack` were updated to identical bytes. The older `release/05_purchasing` workbook remains a historical snapshot. The 112-row BOM, 127-row inventory checklist and 54-row supplier order list were not changed.
