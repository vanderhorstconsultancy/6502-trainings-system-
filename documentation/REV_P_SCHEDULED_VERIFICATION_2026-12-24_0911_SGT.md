# Rev P scheduled native and procurement verification — 24 December 2026, 09:11 SGT

## Source and native checks

Reopened PCBKit Single Board Rev P project `pvooy7m2oxmlqdp6v`. The active root file SHA-256 values are:

- `board.kicad_sch`: `05e2f122ebe6eba134ada10c132b145ec6fd07dd3119cbcad928a12cb5b5fd5b`
- `board.kicad_pcb`: `4eaaace22a321bbe30ee69dd5a4a62bd7e5b4d2112c8d7f6041a17a2cf00e99c`
- `board.kicad_pro`: `09baea276ff0b1b6ddcf11efdf7227b40e87f8d51f1f4787b139eaab7e4c3513`

Fresh native command `pcbkit check board.kicad_sch board.kicad_pcb --json --all`: **0 errors, 4 warnings**. All four warnings are board-only H1–H4 mechanical mounting-hole footprints. No schematic findings were returned. The electrical parts-set check lists many MPNs not represented in PCBKit's local parts set; this is a sourcing/parts-database coverage gap, not an electrical-check error.

KiCad CLI version 10.0.9 was run against the same explicit root files. DRC: 22 violations, all reported as missing custom `parts` footprint-library configuration; **0 unconnected pads and 0 footprint errors**. ERC: **0 errors, 23 warnings**, all custom `parts` footprint-library link warnings. This is not a clean portable-workstation run. The root `fp-lib-table` maps the custom library to `${KIPRJMOD}/parts.pretty`, and the directory exists, but the command environment still reports the library as not enabled. Do not claim portability until tested with a clean KiCad configuration and the project-local tables loaded.

## SW21

Direct PCB inspection confirms footprint `PB_OMRON_B3F-1000`, orientation 0 degrees, with:
- pad 1: RESET_N
- pad 2: GND
- pad 3: RESET_N
- pad 4: GND

The four-pad external wired reset arrangement is unchanged. Global and eight net-class minimum clearance settings remain 0.25 mm. No schematic or PCB edits were made.

## Mechanical mounting-hole schedule

Direct PCB inspection confirms H1–H4 are all `MountingHole_3.2mm_M3`, value “M3 mounting hole 3.2mm NPTH”, with 3.2 mm non-plated drills at (6,194), (229,194), (6,6), and (229,6) mm. A separate `manufacturing/MECHANICAL_HARDWARE_SCHEDULE.csv` now records these four features. They remain excluded from the electrical BOM because they are non-plated board clearance holes, not electrical components. This resolves their documentation classification without inventing screws/inserts or altering BOM quantities.

## Public sourcing checked 24 December 2026

- Exact display MPN Kingbright SC56-11EWA: [Element14 Singapore](https://sg.element14.com/kingbright/sc56-11ewa/display-seven-segment-19-05mm/dp/1142441) showed 430 in stock and 9-week manufacturer lead time. Displayed tier values: S$2.650 (S$2.8885 including GST) at 1+, S$2.170 (S$2.3653 including GST) at 10+. Planning totals: 8 at single-unit tier = S$23.108 incl GST before delivery; 10 at 10+ tier = S$23.653 incl GST before delivery. [DigiKey Singapore](https://www.digikey.sg/en/products/detail/kingbright/SC56-11EWA/2163728) showed 9,748 in stock at S$3.62 before VAT (S$3.9458 incl VAT); [Mouser Singapore](https://www.mouser.sg/en/ProductDetail/Kingbright/SC56-11EWA) showed 1,220 in stock and S$3.45. These are unreserved snapshots, not purchase commitments.
- [Yuzu custom keycaps](https://yuzukeycaps.com/custom-keycaps) lists US$1.10 per 1U for orders below 45u: 20 × 1U = US$22 base. [Yuzu shipping](https://yuzukeycaps.com/guides/orders/shipping) states US$15 to most destinations, but exact destination price is calculated at checkout; Singapore delivery is usually under a week after dispatch. Up to 9 working days production and photo approval before dispatch. KAM profile and the previously confirmed 20 legends remain a candidate only; artwork proof, exact stem/profile confirmation and physical roof/switch clearance are not approved.
- The surfaced [Jex 8 V / 1 A adapter](https://www.jex-electronics.com/pa8v1a.html) is out of stock and has a 5.5 × 2.1 mm plug. It is not suitable for the PJ-102A 5.5 × 2.00 mm target. No exact regulated 8 V DC, >=1 A, centre-positive 5.5 × 2.00 mm adapter was verified. Continue current-limited 8.0 V bench-supply bring-up; do not substitute 2.1 or 2.5 mm plugs.

## Manufacturing and enclosure

The prior local factory package remains review-only; no new package was regenerated or promoted in this run. Historical flags remain: 74/116 placements needing visual review, 46/112 references without factory codes, R3 and DS1–DS8 zero-stock in the prior local factory check, and SW21 orientation/pin-1 factory-preview confirmation. The enclosure PCB remains hash-mismatched to the active PCB and the case sandbox previously lacked OCP/CadQuery; existing STEP/STL outputs remain unqualified against the active source.

## Document control and disposition

The mechanical schedule is the only new manufacturing record. Electrical BOM quantities, supplier order lists, inventory ownership, purchasing workbook, Gerbers, placement outputs, schematic, PCB and enclosure files were not changed. The archived workbook remains historical; no current reconciled workbook/inventory file has been fabricated from stale data.

**Disposition: HOLD — first-prototype engineering candidate only; not approved for fabrication or production.** Remaining gates: portable KiCad library verification; placement and factory-code/stock resolution; enclosure rebase and reproducible rebuild; current workbook/inventory reconstruction from reconciled BOM; exact adapter qualification; KAM proof and physical fit; first-article electrical, thermal and mechanical testing.

No orders, payments, quote uploads, fabrication submissions or paid print jobs were made.
