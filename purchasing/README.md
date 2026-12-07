# Purchasing files

The Excel workbook and CSV files are generated from the active KiCad schematic netlist and cross-checked against the PCB.

- Full_BOM_with_Sourcing.csv — per-reference BOM with MPN, manufacturer, preferred supplier and supplier part number where recorded.
- Mouser_Order_Search.csv — grouped MPN/search list; stock and price are not live-verified.
- Supplier_Order_List.csv — grouped preferred-source list.
- Inventory_Checklist.csv — user-owned components and items to source.
- Other_Suppliers_Order.csv — keypad switches/keycaps, M3 hardware and heatsink.

The user's 6502 CPU, SRAM, EEPROM, VIA, ACIA, 1 MHz oscillator, 1.8432 MHz oscillator and 28-pin ZIF socket are excluded from purchase totals. R11 has no assigned MPN and remains a generic 10 kΩ, 1% axial THT search item.
