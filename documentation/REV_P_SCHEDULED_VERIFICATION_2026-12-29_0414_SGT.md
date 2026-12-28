# Rev P scheduled verification — 29 December 2026, 04:14 SGT

## Active electrical source

Reopened PCBKit Single Board Rev P project `pvooy7m2oxmlqdp6v` and reran the native checker against the root files.

- PCB SHA-256: `b3192b4f94b8a2668e24fae9b9d55e2ff1f2d84f5d1ee61320d606884d0c42d1`.
- Schematic SHA-256: `bf033066faba014465c290d1facb69e90345a60f03bc9e676d98d172c6c877a8`.
- DESIGN SHA-256: `b677a7334068ff9997dbfb5cfcf7edcb28415aae65fd669aca5ee5d7657bf580`.
- PCBKit native design check: one PCB error, zero PCB warnings. Exact error: J1 PJ-202AH lead geometry does not fit the active custom footprint drills (1.60 × 1.00 mm); checker reports terminal corner envelopes 3.01, 2.52 and 2.53 mm and recommends the set's PJ-202AH footprint. No substitution was applied because copper, mask, board-edge clearance and complete DRC must be checked together.
- Schematic electrical check: zero errors and zero warnings.
- KiCad CLI 10.0.9 DRC: 22 warnings, all local `parts` footprint-library-not-enabled messages; zero unconnected pads and zero footprint errors. ERC: 23 warnings, all footprint-library configuration/link messages; zero electrical errors. This is not a configured-library sign-off.
- Part-set coverage remains partial. Y2 is explicitly user-owned in the schematic, with no exact manufacturer MPN recorded.

## Power and sourcing

- AMPUL AM4262 current public listing: €5.86 excluding VAT, listed in stock; 8 V DC, 1 A, 8 W, centre-positive, 5.5 × 2.1 mm, 1 m cable, IP22, 100–240 V AC input. The plug size is the nominal mating size for PJ-202AH. The page does not supply adequate output regulation/ripple/noise qualification or a Singapore landed quote. Use a current-limited 8.0 V bench supply for first bring-up. Source: [AMPUL AM4262](https://ampul.eu/en/plug-in-power-adapters/3857-power-supply-socket-8v-1a-55x21mm).
- DigiKey Singapore PJ-202AH listing: S$1.18 excluding VAT / S$1.2862 including VAT at quantity one; 33,477 stock shown in the current result. The jack's actual centre contact is 2.00 mm; its recognised mating plug is 5.5 mm OD / 2.1 mm ID. Stock is not reserved and does not resolve the active PCB drill geometry. Source: [DigiKey PJ-202AH](https://www.digikey.sg/en/products/detail/same-sky-formerly-cui-devices/PJ-202AH/408450).
- Yuzu custom pricing: US$1.10 per 1U below 45U, so 20 1U keys calculate to US$22 before shipping/import. Yuzu's current FAQ says custom sets start at 10 keys; the homepage also advertises no minimum, and 20 keys satisfy either statement. KAM is the preferred uniform profile and MX cross mount is the required stem. Shipping page says US$15 to most destinations, with Singapore usually under a week after dispatch; exact Singapore checkout and any import charges are not verified. Up to nine working days production and photo approval are stated. Sources: [custom pricing](https://yuzukeycaps.com/custom-keycaps), [KAM profile](https://yuzukeycaps.com/guides/keycap-profiles/kam), [FAQ](https://yuzukeycaps.com/faq), [shipping](https://yuzukeycaps.com/guides/orders/shipping).

## Enclosure and manufacturing

The separate PCBKit enclosure project `pd3g6keqbojt7i36j` remains a PETG candidate with 28/28 CAD checks on its dated output. The recorded U10 model hotspot is 91.8 °C at 50 °C ambient versus the stated PETG 70 °C softening limit. Physical fit and thermal tests are outstanding; do not print. Factory placement review, BOM/order/inventory reconciliation and configured KiCad library sign-off remain open.

The purchasing workbook and BOM quantities were not edited. The canonical workbook is present in the project tree, but no cell-level reconciliation was performed in this run. No factory upload or manufacturing submission was made.

## Disposition

**ENGINEERING CANDIDATE — FABRICATION HOLD.** No electrical source, BOM quantity, workbook, Gerber or enclosure geometry changed. No orders, payments, supplier contact or printing.
