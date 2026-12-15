# Rev P assembly scope — socket-only IC installation

**User instruction, 12 December 2026:** do not supply or fit the IC chips. Fit the corresponding empty sockets instead, including the U3 28-pin ZIF socket.

## Assembly rule
- The assembler supplies/fits sockets at the socketed positions listed in `manufacturing/ASSEMBLY_SOCKET_BOM.csv`.
- **No IC chips are included in the assembler's kit and no IC chips are to be inserted.** This applies to U1, U2, U3, U4, U5, U6, U7, U8, U9, U11, U13, U14, U15 and U16. The owner will insert the loose ICs after power, polarity and clock checks.
- U3's 28-pin ZIF socket is included in the assembly scope but is already user-owned; it is customer-supplied, not a purchase. Check its lever orientation and fit before soldering.
- Y2 has a DIP-14 socket footprint. Fit the DIP-14 socket at Y2; do not fit the owner-owned 1.000 MHz oscillator module. The owner inserts it later.
- Y1 is the owner-owned 1.8432 MHz oscillator in its non-socketed oscillator footprint; it is not part of the socket BOM.
- U10 is the non-socketed TO-220 L7805ABV regulator. It remains a normal board component in the general assembly scope; it is not replaced by a socket.

## Socket count
- 15 socket positions total on the active PCB: 14 to source plus the one user-owned U3 ZIF socket.
- 14 purchased sockets: 2 × DIP-40 wide; 1 × DIP-28 wide; 1 × DIP-24 wide; 1 × DIP-24 narrow; 2 × DIP-16 narrow; 6 × DIP-14 narrow (includes Y2); 1 × DIP-20 narrow.
- Indicative exact-quantity unit-price subtotal for the 14 purchased sockets: **S$11.16**, before GST/shipping and subject to current checkout price/stock. This is a price snapshot, not an order or quotation.

## Reference mapping
| References | Qty | Socket type | MPN candidate | Indicative SGD each |
|---|---:|---|---|---:|
| U1, U4 | 2 | DIP-40 wide, 15.24 mm | TE 1-2199299-5 | 1.77 |
| U2 | 1 | DIP-28 wide, 15.24 mm | TE 1-2199299-2 | 1.36 |
| U3 | 1 | DIP-28 ZIF, 15.24 mm | User-owned; MPN not recorded | — |
| U5 | 1 | DIP-24 wide, 15.24 mm | **UNRESOLVED — CNC Tech 245-24-1-06 REJECTED** | — |
| U6 | 1 | DIP-24 narrow, 7.62 mm | TE 1-2199298-8 | 1.20 |
| U7, U13 | 2 | DIP-16 narrow, 7.62 mm | TE 1-2199298-4 | 0.41 |
| U8, U9, U11, U15, U16, Y2 | 6 | DIP-14 narrow, 7.62 mm | TE 1-2199298-3 | 0.38 |
| U14 | 1 | DIP-20 narrow, 7.62 mm | CNC Tech 243-20-1-03 | 0.49 |

## Important fit / supplier checks
- Confirm each socket manufacturer's lead dimensions against the actual PCB drill/pad dimensions before ordering. U5 remains HOLD: CNC Tech 245-24-1-06 requires Ø1.00 mm PCB holes while the active U5 drill is 0.80 mm. Do not buy, fit or manually enlarge the hole. No replacement is qualified.
- Prices and stock are snapshots from Singapore distributor listings on 12 Dec 2026; verify again at checkout. Stock snapshots are not reservations.
- Confirm the assembly provider accepts through-hole socket soldering. The existing JLCPCB/LCSC assembly-code gap remains 46/112; this socket BOM does not make the design turnkey-assembly-ready.
- The main `Full_BOM_with_Sourcing.csv` and `Current PCB BOM` workbook sheet remain the design/loose-component inventory BOM. **Do not send those IC-chip rows as the assembler's IC supply list. Use `manufacturing/ASSEMBLY_SOCKET_BOM.csv` for socket installation.**

## First power-up sequence
1. Assembler fits empty sockets and all agreed non-socketed components; leaves every IC socket empty.
2. Owner inspects soldering, shorts, polarity, 5 V rail and clock signals.
3. Owner inserts ICs with power disconnected, observing pin-1/notch orientation.
4. Owner inserts Y2 1.000 MHz oscillator into its DIP-14 socket; fits Y1 to its oscillator footprint as planned.


## U5 supplier drawing hold — 13 Dec 2026

The earlier CNC Tech 245-24-1-06 candidate is **not approved for the current PCB**. Its manufacturer's 245-XX-1-06 mechanical drawing specifies a Ø1.00 mm PCB hole for the 24-position version, while active U5 pads use 0.80 mm drills. Do not purchase or fit this socket in the current board. The indicative S$1.47 DigiKey price in the table is historical only and does not make the part compatible. Source drawing: https://www.y-ic.it/datasheet/c8/245-24-1-06.pdf. Find a 24-pin, 15.24 mm row-spacing, 2.54 mm pitch THT socket with a documented solder-tail diameter compatible with 0.80 mm drills, or review a controlled PCB drill/pad change before fabrication. Do not drill/enlarge pads manually. The assembly socket BOM and workbook candidate row still need coordinated replacement once a qualified alternative is identified.


## Additional U5 catalogue screening — 13 Dec 2026
- XKB Connection X5621FV-2X12-C1524D7430 (LCSC C2684765; PCBKit catalogue snapshot $0.738, stock 617) advertises a 24-pin, 15.24 mm row-spacing socket. Its returned KiCad footprint is DIP-24_W8.89mm_SMDSocket_LongPads, however, with SMD pads and 8.89 mm row spacing. It is rejected for U5 and must not be purchased or fitted.
- This is a catalogue/footprint mismatch, not a qualified alternate. The U5 purchase remains on HOLD until a 24-pin, 15.24 mm row-spacing, 2.54 mm pitch through-hole socket is found with a manufacturer's drawing documenting solder-tail dimensions compatible with the active 0.80 mm drill/pad design.
