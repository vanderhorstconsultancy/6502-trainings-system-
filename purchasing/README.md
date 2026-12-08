# Rev P purchasing files — refreshed 8 December 2026

These purchasing files were regenerated from the active KiCad 10 schematic and checked against the active PCB. The current workbook is `release/05_purchasing/6502_RevP_Order_and_Inventory.xlsx`; the same workbook is also backed up at `purchasing/6502_RevP_Order_and_Inventory.xlsx`. Older XZ-part workbook snapshots in this folder are historical only.

- `Inventory_Checklist.csv` — user-owned items and items to source.
- `Full_BOM_with_Sourcing.csv` — per-reference MPN, manufacturer, preferred supplier and ownership.
- `Mouser_Order_Search.csv` — grouped MPN/search list; stock and price are not live-verified.
- `Supplier_Order_List.csv` — grouped preferred-source order list.
- `Other_Suppliers_Order.csv` — switches, keycaps, case hardware, heatsink/mounting kit and DC adapter.

The user owns U1–U5 (CPU, SRAM, EEPROM, VIA, ACIA), Y1 1.8432 MHz oscillator, Y2 1.000 MHz oscillator and the 28-pin ZIF socket. R11 is Yageo MFR-25FBF52-10K, 10 kΩ, 1%, 250 mW axial THT; LCSC C1519255. PCBKit snapshot: USD $0.020 each, 16,313 in stock on 8 Dec 2026; recheck at order time. The 20 Cherry MX2A-11NW switches remain provisional; confirm linear feel and 5-pin PCB version before buying.

The confirmed 4×5 keycap legends are `0 1 2 3 / 4 5 6 7 / 8 9 A B / C D E F / R G S X`. Use ordinary 1U Cherry-MX-compatible cross-stem caps; no custom full-word function caps are required. Exact cap profile and supplier remain open.

Power adapter target: regulated 8 V DC, 1 A, centre-positive, with a 5.5 mm outer / 2.0 mm inner barrel plug to match the CUI PJ-102A jack. A regulated 9 V unit is a fallback only after checking loaded headroom and regulator dissipation. Do not assume a common 5.5 × 2.1 mm plug is compatible; no exact adapter SKU is approved yet. J4 can accept a separate regulated 5 V bring-up source selected by JP1.

The current JLCPCB export has 46/112 parts without LCSC/JLCPCB numbers; it is a bare-board quote, not turnkey assembly. Prices and stock in the sourcing lists are not live-verified.

Prototype disposition (8 Dec 2026): the user accepts the existing 2.50 mm CAD heatsink clearance and the modelled 5 V PDN concern for first-prototype evaluation. Measure actual regulator/heatsink temperature and 5 V ripple during first-article testing; neither is a production sign-off. The user wishes to proceed soon with PCB fabrication and an ASA case print; no order or paid print job has been placed.


## Fresh 8 Dec follow-up
The active PCB's R11 footprint metadata has now been synchronized with the schematic for MPN `MFR-25FBF52-10K`, manufacturer YAGEO, LCSC `C1519255`, supplier and supplier part number. The explicit board/schematic comparison now reports only the four intentional mounting-hole footprints as PCB-only; R11 no longer differs. The current manufacturing ZIP was regenerated after this metadata-only correction; see `manufacturing/GERBER_DOWNLOAD.txt` for the current one-week link.

The one blank MPN in the 112-reference BOM is Y2, the user's already-owned 1.000 MHz oscillator; its exact MPN is not recorded. It is not a missing purchase line. The 46/112 missing LCSC/JLCPCB codes still prevent turnkey assembly.

Keycap lead: Ktechs lists Keyreative blank Cherry-profile ABS caps from SGD 9 for an add-on kit (https://ktechs.store/collections/keycaps/products/keyreative-blank-cherry-profile-keycaps). Exact 20-key 1U coverage and full kit price are unconfirmed; blanks need durable legends. No purchase decision recorded. Adapter remains unselected: do not use common 5.5 × 2.1 or 5.5 × 2.5 mm plugs in the CUI PJ-102A 5.5 × 2.0 mm jack without a verified solution.
