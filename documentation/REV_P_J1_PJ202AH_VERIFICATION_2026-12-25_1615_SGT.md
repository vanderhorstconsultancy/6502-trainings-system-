# Rev P J1 connector verification — 25 December 2026, 16:15 SGT

**Disposition: J1 sourcing identified; land pattern not fully qualified. Fabrication remains HOLD.**

## Current source and project state
- GitHub `main` was read at `d52a4fe5db25d18459146a7b15b99dee613433af` before this note. The latest commit was the 14:15 3D-model and sourcing audit.
- Active PCBKit project: `pvooy7m2oxmlqdp6v`. Current J1 value/footprint is Same Sky PJ-202AH / `BarrelJack_Pin2mm_PJ-202AH`; J1 remains at (225,175) mm, rotation 180°.
- Active PCBKit schematic/board check: zero errors; four warnings, all intentional board-only H1–H4 mounting-hole footprints. Schematic findings: zero.
- Current PCB J1 pad nets and local centres: pad 1 VIN_RAW at (0,0); pad 2 GND at (-6,0); pad 3 unused at (-3,+4.7) after board rotation. Existing oval drills are 1.6 × 1.0 mm for pads 1/2 and 1.0 × 1.6 mm for pad 3.

## New manufacturer and supplier verification
- Same Sky PJ-202AH is explicitly catalogued by DigiKey Singapore as a right-angle, through-hole, kinked-pin jack, rated 5 A / 24 V, with 2.10 mm industry mating ID and 5.50 mm OD. The same page explicitly distinguishes its actual internal diameter as 2.00 mm. The 17-week standard lead time is listed. Page observed 25 Dec 2026: https://www.digikey.sg/en/products/detail/same-sky-formerly-cui-devices/PJ-202AH/408450
- Official Same Sky datasheet revision dated 24 July 2025 confirms 2.0 mm centre pin, 5 A, right-angle, through-hole, kinked pins. Its recommended PCB layout shows terminal centres spaced 6.0 mm across and terminal 3 offset 3.0 mm and 4.7 mm, matching the current board's three pad-centre geometry after rotation. Datasheet: https://www.sameskydevices.com/product/resource/pj-202ah.pdf
- LCSC C7435395 is verified as PJ-202AH. LCSC listing reported 69 in stock, USD 1.062 at qty 1, USD 0.8768 at qty 10, USD 0.7736 at qty 30, USD 0.6572 at qty 100 and USD 0.5835 at qty 400. JLCPCB listing separately reported 136 in stock and USD 1.306 at qty 1 at time of search. These are volatile listing snapshots, not guaranteed stock or final landed prices. Sources: https://www.lcsc.com/product-detail/C7435395.html and https://jlcpcb.com/partdetail/CUI-PJ202AH/C7435395

## Engineering boundary
- Pad-centre geometry is consistent with the PJ-202AH recommended layout. However, the manufacturer's drawing's detailed terminal geometry and the actual plated-hole/drill dimensions have not yet been fully inspected against the local oval 1.6 × 1.0 / 1.0 × 1.6 mm holes. A downloaded/physical sample and direct lead-fit check are still required. The generic barrel-jack 3D model is not an exact PJ-202AH model.
- Do not change the board footprint drills or claim mechanical qualification until the pin thickness/width and recommended hole dimensions are confirmed from the manufacturer's drawing or a physical sample.
- Centre-positive electrical path is unchanged: pad 1 VIN_RAW, pad 2 GND, pad 3 switch unused. Existing protection and regulator circuit remain unchanged.
- The complete adapter is still not qualified: it must be regulated 8 V DC, at least 1 A, centre-positive, with 5.5 × 2.1 mm plug. First power-up remains on current-limited 8.0 V bench supply.
- No PCB source, Gerber, BOM quantity, inventory, order list, workbook, enclosure or purchase was changed in this run. The local PCBKit project has no Git working tree, so its pending J1 source revision was not represented as a GitHub PCB-source commit.
- Four PCBKit warnings are the intentional H1–H4 mounting holes. Other first-prototype gates from the 14:15 audit remain: placement preview, U5 physical socket fit, DS1 and switch 3D visibility, enclosure rebase and fit, keycap artwork/clearance, and workbook reconciliation.

**No orders, payments or manufacturing submissions. Release remains HOLD.**
