# Rev P current CPL-to-PCB placement audit — 18 December 2026, 12:15 SGT

Source: active PCBKit project `pvooy7m2oxmlqdp6v`, root `board.kicad_pcb`; current factory export `0b3cc917-a335-4c54-a002-3a4f087be911`.

## Independent comparison

Downloaded the current `board-fab.zip` from PCBKit, tested every ZIP member, parsed `board-CPL.csv`, and compared all references against active KiCad footprints using KiCad's `pcbnew` API.

- ZIP entries: 14; corrupt member: none.
- ZIP SHA-256: `7448b0f471e69d4cbb5b7b23b5b684f6c1d2da3ae498f9ce53e0ee9af9c5ecfa`.
- CPL rows / unique references / populated active footprints: 112 / 112 / 112.
- X and Y coordinates: all match (CPL's Y is the negative of KiCad Y; 0.001 mm tolerance).
- Rotation: all match (0.01° tolerance).
- Side: all match.
- Mismatches, duplicate refs, missing refs: **0**.
- Top / bottom placements: 109 / 3.

This independently validates generated CPL coordinates, rotations and side against the active PCB. It does not validate the manufacturer's rendered component images, feeder orientation or physical polarity marks; inspect the factory viewer before any assembly order. 46/112 BOM items lack JLCPCB/LCSC codes, so this remains bare-board/manual sourcing, not turnkey assembly.

## Fresh design checks — 18 Dec 2026

- Active root schematic ERC: zero violations.
- Active root PCB DRC: zero violations and nothing unconnected. Parity reports only H1–H4 as intentional extra mechanical mounting-hole footprints.
- Enclosure: 36/36 checks pass; base 245.7 × 205.7 × 14.1 mm; top 250.0 × 210.0 × 40.0 mm; no overlaps; minimum roof-to-heatsink gap 2.50 mm. CAD result only; printed fit and strength are untested.
- Thermal model: U10 board location 93.2 °C at 50 °C still air with 1.13 W dissipation (85 °C model threshold). Measure regulator, heatsink and adjacent PCB on the first article before extended operation.
- PDN model: +5 V at U6 reaches 3.2 Ω at 37.6 MHz against 1.64 Ω target; modelled 152 mA step response is 487 mV. This is a model, not measured ripple. Measure at U6 under full display load.

## Fresh sourcing checks — 18 Dec 2026

- Yageo MFR-25FBF52-10K / Mouser 603-MFR-25FBF52-10K: 10 kΩ, 1%, 250 mW axial THT, 0.55 mm lead. Mouser Singapore lists 126,557 stock; SGD price 1 pc $0.136, 10 pcs $0.057 each, 25 pcs $0.042 each, 100 pcs $0.037 each. https://www.mouser.sg/en/ProductDetail/YAGEO/MFR-25FBF52-10K
- Yuzu custom caps: current custom pricing under 45u is US$1.10 per 1u; 20 caps = US$22. Singapore shipping guide quotes US$15 to most destinations, so US$37 indicative before taxes/other charges; checkout is definitive. No minimum, Cherry profile option, standard MX cross-mount, up to 9 working days production, photo approval before shipping. Preferred custom option for 0–9, A–F, R/G/S/X. Require artwork/profile proof approval before purchase. https://yuzukeycaps.com/custom-keycaps ; https://yuzukeycaps.com/guides/orders/shipping ; https://yuzukeycaps.com/faq
- U5 alternate CNC Tech 243-24-1-06 / DigiKey 1175-2551-ND: Singapore listing SGD $0.55 each, $0.448 each at qty 20, stock 1,535; 24-position THT, 15.24 mm row spacing, 2.54 mm pitch, 3.15 mm termination post, 20-week standard lead time. Neither the reviewed DigiKey attributes nor the linked drawing accessible in this run established post diameter/recommended finished hole. **HOLD** against active 0.80 mm drill; do not buy or modify PCB until supplier confirms fit or sample is measured. https://www.digikey.sg/en/products/detail/cnc-tech/243-24-1-06/3441574
- Adapter remains unresolved: no verified regulated 8 V DC, >=1 A, centre-positive 5.5 mm OD × 2.00 mm ID plug found. Reject 2.1 and 2.5 mm alternatives; use current-limited 8.0 V bench supply for initial bring-up.

No schematic/PCB geometry, BOM quantities, inventory ownership, workbook or purchase authorization changed. No order/payment made. Rev P remains first-prototype candidate only, not production-approved.
