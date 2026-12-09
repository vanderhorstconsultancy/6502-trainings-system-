# Rev P purchasing files — order pack refreshed 9 December 2026

This folder contains the per-reference component BOM, supplier search/order lists, inventory checklist and accessory order list. The complete refreshed ordering package is documented in [ORDER_PACK_2026-12-09.md](ORDER_PACK_2026-12-09.md). Its 80-file ZIP includes the updated Excel workbook, fresh Gerber/drill package, current design source, **reinforced 9 Dec enclosure**, firmware and assembly checklist. The previous full ZIP and 8 Dec enclosure are superseded.

## Current files
- `Inventory_Checklist.csv` — user-owned items and items to source.
- `Full_BOM_with_Sourcing.csv` — 112 per-reference MPN, manufacturer, preferred supplier and ownership rows.
- `Mouser_Order_Search.csv` — grouped MPN/search list across preferred suppliers; it is not a confirmed Mouser cart and stock/price are not live-verified.
- `Supplier_Order_List.csv` — grouped preferred-source order list.
- `Other_Suppliers_Order.csv` — switches, keycaps, case hardware, heatsink/mounting kit and adapter.
- `PRICE_CHECK_2026-12-09.md` — dated partial price evidence and unresolved accessory selections.

The user owns U1–U5 (CPU, SRAM, EEPROM, VIA, ACIA), Y1 1.8432 MHz oscillator, Y2 1.000 MHz oscillator and the 28-pin ZIF socket. R11 is Yageo MFR-25FBF52-10K, 10 kΩ, 1%, 250 mW axial THT; LCSC C1519255. PCBKit snapshot: USD $0.020 each, 16,313 in stock on 8 Dec 2026; recheck at order time.

## Keypad
The confirmed 4×5 legends are `0 1 2 3 / 4 5 6 7 / 8 9 A B / C D E F / R G S X`. The 20 Cherry MX2A-11NW 5-pin switches remain provisional pending confirmation of linear feel. Ktechs White on Black with Sublegends is a candidate keycap kit: SGD 35 listing, 143 keys, Cherry profile, PBT, dye-sublimated, 60%–100% compatibility. Confirm it contains 20 suitable 1U MX-cross-stem keys for the requested legends and choose a variant before purchase.

## Power
Adapter target: regulated 8 V DC, at least 1 A, centre-positive, with a 5.5 mm outer / 2.0 mm inner barrel plug to match CUI PJ-102A. No exact SKU is verified. Do not assume a common 5.5 × 2.1 mm or 5.5 × 2.5 mm plug is compatible. A regulated 9 V unit is a fallback only after checking loaded headroom and regulator dissipation; do not use 12 V as the default. J4 can accept a separate regulated 5 V bring-up source selected by JP1.

## Fabrication and prototype status
The fresh 9 Dec factory export is for a two-layer 240 × 200 mm bare board: 10 Gerbers, closed outline, 1,012 plated holes including three slots, 64 NPTH, 112 placements and 81 grouped BOM lines. KiCad 10.0.8 direct DRC/ERC checks on the active PCBKit root source reported zero PCB violations, zero unconnected pads, zero schematic parity issues and zero ERC errors. The factory preview still needs manual inspection.

46/112 components lack JLCPCB/LCSC codes; this is a bare-board + manual sourcing/assembly route, not turnkey assembly. The reinforced case CAD report records 36/36 checks passing, with 2.0 mm nominal lid skirt, 2.4 mm main walls/roof and 2.50 mm heatsink clearance. Sampled STL analysis found isolated 1.72 mm corner transitions; see the wall-thickness review in the order pack. Measure actual regulator/heatsink temperature and 5 V ripple during first-article testing; neither is production sign-off. No order or paid print job has been placed.
