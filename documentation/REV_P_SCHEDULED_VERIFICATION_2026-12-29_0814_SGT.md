# Rev P scheduled verification — 29 December 2026, 08:14 SGT

## Source and repository state
- Reopened PCBKit Single Board Rev P project `pvooy7m2oxmlqdp6v` and read its saved status before inspection.
- GitHub `main` latest commit at start of run: `a8372673a15a2ca99971c3e133f92c7672190a65` (07:18 sourcing/workbook audit).
- Active PCB file `board.kicad_pcb` SHA-256: `b3192b4f94b8a2668e24fae9b9d55e2ff1f2d84f5d1ee61320d606884d0c42d1`.
- Active schematic `board.kicad_sch` is present in the same root. The PCB source was not modified.
- PCBKit native error-only check confirms exactly one hard PCB error: J1 PJ-202AH lead/hole geometry. Lead 1 is 3.01 mm across corners in a 1.60 × 1.00 mm hole (part requirement 3.50 × 1.00 mm); leads 2 and 3 are 2.52/2.53 mm across corners in 1.60 × 1.00 mm holes (part requirement 3.00 × 1.00 mm). PCBKit recommends its set footprint `pcbkit:BarrelJack_CUI_PJ-202AH_Horizontal`, but this is not adopted automatically: copper, mask, edge and full DRC checks are still required.
- The check reports incomplete parts-card coverage for many passives, switches, displays and ICs; this is coverage uncertainty, not proof those parts are unavailable.
- No schematic/PCB edits, footprint substitutions, BOM quantity changes or manufacturing exports were made in this run.

## Fresh supplier checks
- AMPUL AM4262 current public product page (checked 29 Dec 2026): €5.86 excluding VAT, listed in stock; nominal 8 V DC / 1 A / 8 W, 100–240 V AC input, centre-positive 5.5 × 2.1 mm plug, 1 m cable, IP22. The page's shipping display is tied to its selected destination, not a Singapore landed quote. Ripple, regulation tolerance and noise are not adequately specified for engineering qualification. Keep it a candidate only; use a current-limited 8.0 V bench supply for initial bring-up. Source: https://ampul.eu/en/plug-in-power-adapters/3857-power-supply-socket-8v-1a-55x21mm
- DigiKey Singapore PJ-202AH page: Same Sky PJ-202AH / CP-202AH-ND; SGD 1.18 excluding VAT at quantity 1 (SGD 1.2862 including VAT), displayed stock 33,477, standard lead time 17 weeks. The page confirms 5.5 × 2.1 mm mating standard, 2.00 mm actual centre diameter, 5 A rating and kinked THT pins. Stock is a snapshot, not reserved. Source: https://www.digikey.sg/en/products/detail/same-sky-formerly-cui-devices/PJ-202AH/408450
- Yuzu custom keycaps current official page: US$1.10 per 1u below 45u, so 20 × 1u arithmetic is US$22 before shipping/import. Official FAQ clarifies custom sets require at least 10 keys; the homepage's “no minimums” is a broad headline and does not remove the custom-set minimum. Twenty keys qualify. KAM remains preferred; the MX cross mount is documented. Custom production is up to 9 working days with photo approval before dispatch. Shipping page says US$15 to most destinations and Singapore is usually under a week after dispatch, but exact checkout cost/import charges remain unverified. Yuzu Pte Ltd is registered in Singapore; manufacturing/dispatch is from Shandong, China. Sources: https://yuzukeycaps.com/custom-keycaps ; https://yuzukeycaps.com/faq ; https://yuzukeycaps.com/guides/orders/shipping ; https://yuzukeycaps.com/about
- Growerks remains research-only: no verified 1u geometry, MX stem, profile, material durability or exact 20-piece quotation. It is not an approved substitute.

## Enclosure and manufacturing
- PCBKit project status still records dated enclosure output with 28/28 CAD checks passed, but this is not physical validation.
- U10 predicted hotspot remains 91.8 °C at 50 °C ambient against the stated PETG softening limit of 70 °C. Do not print until thermal mitigation/material choice and physical tests are completed.
- Factory preflight remains blocked by J1; 69 placement previews and H1–H4 mounting-hole/BOM treatment remain unresolved. No quote, upload or submission was made.
- Y2 remains user-owned; its physical manufacturer marking and 1 MHz / 5 V TTL output and pinout must be verified on the bench.

## Disposition
**ENGINEERING CANDIDATE — FABRICATION HOLD.** No orders, payments, supplier contact, factory upload, manufacturing submission or printing. No active electrical source or BOM quantities changed.
