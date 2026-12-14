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
