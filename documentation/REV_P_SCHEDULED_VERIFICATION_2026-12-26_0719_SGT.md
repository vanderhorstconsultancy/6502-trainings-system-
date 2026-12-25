# Rev P scheduled verification — 26 December 2026, 07:19 SGT

Reopened the authoritative PCBKit Single Board Rev P project. Active source hashes: PCB `b3192b4f94b8a2668e24fae9b9d55e2ff1f2d84f5d1ee61320d606884d0c42d1`; schematic `bf033066faba014465c290d1facb69e90345a60f03bc9e676d98d172c6c877a8`. Fresh PCBKit semantic check: 0 errors, 4 warnings (intentional H1–H4 mounting holes). KiCad 10.0.9: 22 DRC local footprint-library configuration warnings, 0 unconnected pads, 0 footprint errors; 23 ERC local footprint-library warnings, 0 electrical errors. These warnings require the project's `parts` library to be configured before workstation sign-off.

## Adapter compatibility correction

The Same Sky PJ-202AH datasheet specifies a Ø2.0 mm centre pin **in the jack** and a 5.5 mm OD / 2.1 mm ID mating plug. These dimensions are complementary. The previous claim that a 5.5 × 2.1 mm plug is incompatible because the jack pin measures 2.0 mm was incorrect and is withdrawn.

AMPUL AM4262 is dimensionally/polarity compatible on published specifications: 8 V DC, 1 A, 5.5 × 2.1 mm, centre-positive. The supplier page checked 26 Dec lists €5.86 ex-VAT and in-stock status. Output regulation/ripple and Singapore delivery/landed cost remain unverified. Keep first power-up on the current-limited 8.0 V bench supply.

Sources: [Same Sky PJ-202AH datasheet](https://www.sameskydevices.com/product/resource/pj-202ah.pdf); [AMPUL AM4262 listing](https://ampul.eu/en/plug-in-power-adapters/3857-power-supply-socket-8v-1a-55x21mm); [AMPUL specification PDF](https://ampul.eu/en/module/producttopdf/view?id_product=3857).

## Remaining J1 mechanical hold

The active footprint terminal orientation/pad centres agree with the manufacturer drawing, but its oval drills (1.6 × 1.0 mm on pads 1/2 and 1.0 × 1.6 mm on pad 3) remain unqualified against recommended plated slots (1.0 × 3.5 mm pad 1; 1.0 × 3.0 mm pads 2/3). Obtain the actual manufacturer CAD footprint or a physical sample before modifying/releasing J1. No board geometry was changed.

The enclosure project remains stale against the active PCB; workbook copies remain unreconciled. Keycap proof/fit and exact Singapore delivered price remain open. No BOM quantities, purchasing files, Gerbers or enclosure outputs were changed. FABRICATION HOLD; no orders, payments, factory uploads or paid print jobs.
