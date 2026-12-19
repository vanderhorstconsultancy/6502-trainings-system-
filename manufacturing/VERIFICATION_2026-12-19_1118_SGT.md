# Rev P scheduled verification — 19 December 2026, 11:18 SGT

Fresh run against PCBKit project `pvooy7m2oxmlqdp6v` and GitHub `main`. No design or purchasing files were modified.

## Active source and checks

- Active `board.kicad_sch` SHA-256: `e6393636eb9bfc07950441f93089445abc416f66726ce607cb98021238dd0427`.
- Active `board.kicad_pcb` SHA-256: `dff3cb57e2b802e8406860777159d956a0a90a91e26515cee066771a7b2f798f`.
- PCBKit schematic syntax: pass; ERC: no violations.
- PCBKit active PCB syntax: pass; DRC: no violations, nothing unconnected.
- PCBKit schematic/PCB comparison: only four PCB-only footprints H1–H4 at the corner mounting positions.
- Independent Rev P CLI warnings/library configuration are not re-audited in this run; do not infer their resolution from the PCBKit result.

## Enclosure

Fresh explicit check of `board.kicad_pcb`: **36/36 checks pass**.
- Board 240.0 × 200.0 × 1.6 mm.
- ASA base 245.7 × 205.7 × 14.1 mm; top 250.0 × 210.0 × 40.0 mm.
- Both fit 256 mm printer envelope; zero modelled overlap.
- Minimum roof-to-Aavid 523002B00000G heatsink gap: 2.50 mm.
- ZIF lever, eight display sightlines, J3/J4/JP1, keycap envelope, barrel plug and M3 inserts/screws pass.
- CAD only; no physical fit, strength, airflow or thermal certification.

## Fresh thermal and PDN simulation

Normal-detail PCBKit analyses were rerun on the active PCB:
- U10 L7805ABV board-under-part temperature: **93.2 °C** at 50 °C still-air scenario, against 85 °C model reference; regulator dissipation 1.13 W. The heatsink exterior is modelled at about 93 °C. This is a serious first-article thermal hold, not a measured temperature.
- +5 V impedance at MAX7219 U6 peaks at **3.2 Ω at 37.6 MHz**, 1.9× the 1.64 Ω target. A modelled 152 mA load step implies 487 mV movement.
- Model flags distant decoupling at U1 (9.39 mm), U8 (8.39 mm), U9 (10.8 mm), U7 (8.39 mm), U13 (28.4 mm), U3 (13 mm) and U5 (9.94 mm). C29's 2.2 nF path is modelled with 4.6 nH and resonance at 50 MHz.
- These simulations need bench confirmation. Do not change copper or capacitor placement without a reviewed design change and a new ERC/DRC/PDN analysis.

## Sourcing recheck

### U5 — E-TEC LOP-624-S083-95
RS Taiwan's live E-TEC category page (opened 19 Dec 2026) explicitly labels RS stock 615-4967 / LOP-624-S083-95 **Currently unavailable** at lines 303–319, despite displaying a tube price of TWD 2,206.80 ex GST / TWD 122.60 each for 18. A separate DIL category listing calls it temporarily out of stock. Therefore the earlier interpretation of this as confirmed Taiwan stock was incorrect. Treat the price as indicative only and U5 as HOLD. Do not update procurement status or quantities. [RS Taiwan E-TEC listing](https://twen.rs-online.com/web/b/e-tec/?pn=3).

### Keycaps
Yuzu current custom page: US$1.10 per 1u below 45u; 20 × 1u = US$22. Published shipping is US$15 to most destinations, but checkout computes the exact destination price. Singapore generally receives parcels in under a week after dispatch; overall published range is 4–18 days. Production up to 9 working days and custom photo approval before shipping. Singapore import fees may apply. Indicative subtotal plus typical shipping: US$37, not a confirmed Singapore delivered total. Exact 20 legends remain `0–9, A–F, R, G, S, X`; still verify MX stem, profile and proof. [Pricing](https://yuzukeycaps.com/custom-keycaps) · [Shipping](https://yuzukeycaps.com/guides/orders/shipping).

### Power adapter
Fresh Singapore-focused search did not find a qualified exact unit. Requirement remains regulated 8 V DC, ≥1 A, centre-positive, 5.5 mm OD × 2.0 mm ID for CUI PJ-102A. 2.1 mm and 2.5 mm substitutes are rejected. Continue current-limited bench supply for initial bring-up.

## Release disposition and actions

- No changes to schematic, PCB, BOM, order lists, inventory ownership, workbook, enclosure or manufacturing outputs.
- No purchase, payment or irreversible action.
- No new manufacturing export in this run.
- First-prototype candidate only; not production-approved and not turnkey-assembly-ready.

Next gates: resolve U10 thermal and +5 V PDN concerns with engineering review and bench measurements; secure a deliverable U5 source; qualify exact adapter; approve keycap proof; visually inspect factory polarity/orientation preview; physically print/fit enclosure; complete clock, UART, keypad, display and EEPROM tests.
