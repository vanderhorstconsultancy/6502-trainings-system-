# Release purchasing mirror — updated 1 January 2027

The purchasing CSVs in this folder now mirror the current canonical purchasing records in the purchasing/ directory. The J1 row is the correct Same Sky PJ-202AH / DigiKey CP-202AH-ND part; the manufacturer land pattern and local routing were verified on 1 Jan 2027. Last indexed DigiKey Singapore page snapshot (crawled 3 months ago): S$1.18 ex-GST / S$1.2862 incl. GST, 33,259 shown in stock, 17-week standard lead time. Not a live quote; recheck checkout, shipping and landed cost. The USD 0.86 / 31,003 stock result is a separate USD-region page, not Singapore pricing. No order has been placed.

Current canonical seven-sheet workbook: 6502_RevP_Order_and_Inventory_CANONICAL_2027-01-01_J1_FIXED.xlsx. The 28 Dec dated workbook is retained as a historical snapshot and is superseded for current J1 status. The generic workbook in this folder is synchronized to the current version; the six repository workbook copies have identical SHA/blob content (38,155 bytes).

This is a bare-board prototype candidate only; PCBA assembly remains blocked by 45 references without factory numbers and 9 zero-stock catalogue entries. Adapter qualification, enclosure thermal/fit checks and the strict below-S$250 landed-cost reconciliation remain open.

---

# Rev P purchasing release — reconciled 14 December 2026

This folder mirrors the current purchasing source files in [`purchasing/`](../../purchasing/). The five CSVs below were synchronized from that source set on 14 December 2026; use `purchasing/` as the canonical editable baseline.

- `6502_RevP_Order_and_Inventory.xlsx` — six-sheet workbook (PCB BOM, Mouser search, other suppliers, inventory, read-me, assembly socket BOM). GitHub copies are identical to one another, but the PCBKit local workbook differs in seven U5-related purchasing/status cells. The local copy conservatively rejects CNC Tech 245-24-1-06 for its 1.00 mm hole requirement against the active 0.80 mm drill; do not overwrite it with the stale GitHub workbook. Binary synchronization remains open.
- `Full_BOM_with_Sourcing.csv` — per-reference sourcing/inventory record; not an instruction for the assembler to supply IC chips.
- `Inventory_Checklist.csv` — current inventory and purchase-status checklist.
- `Mouser_Order_Search.csv` — current grouped search list; live stock/prices must be checked at checkout.
- `Other_Suppliers_Order.csv` — specialist items, including sockets, key switches, keycaps, enclosure hardware and adapter.
- `Supplier_Order_List.csv` — grouped preferred-source list.

## Assembly scope

Assembler supplies and fits **empty sockets only** at socketed IC positions. Do not supply or install IC chips. The owner installs the loose ICs and oscillator after first-power, polarity and clock checks. U3's 28-pin ZIF socket is user-supplied; the other 14 socket positions are to be sourced. U5 DIP-24 remains on hold pending a confirmed supplier and fit check. Use the assembly socket BOM tab for the factory socket scope.

## Items not approved for purchase

- U5: E-TEC LOP-624-S083-95 is the preferred dimensional candidate for the existing 0.80 mm drill, but Singapore supply/landed price is not confirmed. Rejected CNC Tech and unqualified Mill-Max parts must not be substituted.
- Keycaps: Ktechs White on Black with Sublegends (listed S$35) is a candidate; seller must confirm all 20 required 1U legends and MX-cross stem compatibility.
- Adapter: regulated 8 V DC, at least 1 A, centre-positive, exact 5.5 × 2.0 mm plug. No exact SKU is qualified. Do not substitute 5.5 × 2.1 mm or 5.5 × 2.5 mm plugs.

This is a reconciled purchasing reference, not a purchase authorization or manufacturing approval. Recheck all prices and stock before ordering. No orders or paid print jobs have been placed.
