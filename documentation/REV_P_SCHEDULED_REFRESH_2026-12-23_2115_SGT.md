# Rev P scheduled source and procurement refresh — 23 December 2026, 21:15 SGT

## Authoritative project
- GitHub repository: `vanderhorstconsultancy/6502-trainings-system-`, branch `main`.
- GitHub HEAD before this note: `51014ec734acbc178f63365340a65b5d1924a771`.
- Active PCBKit project: `pvooy7m2oxmlqdp6v` (Single Board Rev P).
- Active PCB SHA-256: `4eaaace22a321bbe30ee69dd5a4a62bd7e5b4d2112c8d7f6041a17a2cf00e99c`.
- Active schematic SHA-256: `05e2f122ebe6eba134ada10c132b145ec6fd07dd3119cbcad928a12cb5b5fd5b`.
- Active project SHA-256: `09baea276ff0b1b6ddcf11efdf7227b40e87f8d51f1f4787b139eaab7e4c3513`.

## Native verification
Explicit check of root `board.kicad_sch` and `board.kicad_pcb`: 0 errors; four warnings, all board-only mounting holes H1–H4. KiCad DRC: 0 unconnected items; 22 custom-library configuration warnings. KiCad ERC: 23 custom-library configuration warnings, no errors. Global and eight net-class minimum copper clearance: 0.25 mm. SW21 is retained as a four-pad landing footprint; pads 1+3 = RESET_N and pads 2+4 = GND.

The native parts-set report lists numerous MPN/LCSC entries absent from the local PCBKit electrical parts set. This is a library/procurement qualification gap, not a KiCad ERC error. Turnkey assembly is not qualified by these checks.

## Public procurement observations
- Element14 Singapore lists exact Kingbright SC56-11EWA, 430 in stock, 9-week manufacturer lead time. Qty 1 tier: S$2.650 ex-GST / S$2.8885 incl-GST. Qty 10 tier: S$2.170 ex-GST / S$2.3653 incl-GST. Eight at qty-1 tier: S$23.108 incl GST before delivery. Ten at qty-10 tier: S$23.653 incl GST before delivery. [Element14](https://sg.element14.com/kingbright/sc56-11ewa/display-seven-segment-19-05mm/dp/1142441)
- DigiKey Singapore lists the same exact MPN at S$3.62 before VAT, 9,748 in stock, 8-week manufacturer lead time. [DigiKey](https://www.digikey.sg/en/products/detail/kingbright/SC56-11EWA/2163728)
- Yuzu custom keycaps: US$1.10 per 1U below 45u; 20 caps = US$22. Shipping page says US$15 to most destinations; Singapore is usually under a week after dispatch, but exact country cost is determined at checkout. Production up to 9 working days and custom photo approval before shipping. KAM is a candidate profile, pending artwork and mechanical fit. [Custom keycaps](https://yuzukeycaps.com/custom-keycaps) · [Shipping](https://yuzukeycaps.com/guides/orders/shipping)
- No exact regulated 8 V DC, ≥1 A, centre-positive, 5.5 × 2.00 mm supply was verified. Newly surfaced 8 V / 1 A listings use 5.5 × 2.1 mm plugs; Jex listing is out of stock. Do not use as direct substitutes. Continue current-limited 8.0 V bench supply for bring-up.

## Enclosure and release
The separate case project `pd3g6keqbojt7i36j` lacks OCP and CadQuery in its current environment, and its saved PCB/schematic do not match the authoritative root. No fresh ASA geometry or print files were generated. Previous placement review still has 74 of 116 entries flagged. GitHub's compressed KiCad source archive remains unsynchronized with the active PCBKit root.

No design source, BOM quantities, supplier order list, inventory ownership, workbook, enclosure outputs, Gerbers or drill files were changed. No orders, payments, external quote uploads, fabrication submissions or paid prints.

**Disposition: HOLD — first-prototype engineering candidate only; not approved for fabrication or production.**
