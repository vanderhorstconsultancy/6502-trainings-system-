# Rev P scheduled verification — 31 December 2026, 19:15 SGT

## Scope and authoritative source

Reopened the GitHub repository `vanderhorstconsultancy/6502-trainings-system-` on `main` and the three PCBKit projects. The latest GitHub commit before this audit was `d9e878dd8a16a423a894b6eb78af2f930c4db258`.

The authoritative electrical source remains the root of PCBKit project `pvooy7m2oxmlqdp6v`:
- `board.kicad_pcb` SHA-256: `b3192b4f94b8a2668e24fae9b9d55e2ff1f2d84f5d1ee61320d606884d0c42d1`
- `board.kicad_sch` SHA-256: `bf033066faba014465c290d1facb69e90345a60f03bc9e676d98d172c6c877a8`
- current PCBKit `DESIGN.md` SHA-256: `425969c1d9a5014a9f92b7d746fd41e584aaccde33dc4873c341b87de1229d9b`

No active schematic, PCB, BOM quantity, order quantity, workbook or manufacturing geometry was changed.

## Electrical verification

Fresh `pcbkit check board.kicad_sch board.kicad_pcb --json --all`:
- PCB: **1 error**, type `footprint_holes`, at J1; **0 warnings**.
- Schematic: **0 errors, 0 warnings**.
- PCB DRC coverage: **41/41 evaluated**.
- VIN_PROTECTED track-width check remains partial because the design current is unspecified.
- Parts-card/pinout evidence coverage remains incomplete (68 component evidence gaps).

KiCad CLI 10.0.9 was also run directly:
- DRC: **0 unconnected items, 0 footprint errors**, plus 22 warnings that the project-local `parts` footprint library is not enabled in the current headless configuration.
- ERC: **0 electrical errors**, plus 23 corresponding project-local footprint-library configuration warnings.
- CLI returned its violations exit code because of those warnings. This is not a clean configured-library sign-off.

### Power requirement correction

The active electrical `DESIGN.md` explicitly specifies **regulated 8.0 V DC** for first bring-up and preferred adapter output. The documented first test is a current-limited 8.0 V bench supply, with JP1 on pins 1–2 and J4 disconnected. The previous 17:18 claim that the active electrical design specified 9 V was incorrect and is withdrawn. Older notes in the separate enclosure project and historical source comments are not the active electrical power specification.

### J1 footprint evidence

Active J1 is `parts:BarrelJack_Pin2mm_PJ-202AH`, at (225.0, 175.0) mm, rotation 180°. Its current pad drills are:
- pad 1: 1.60 × 1.00 mm, net VIN_RAW;
- pad 2: 1.60 × 1.00 mm, net GND;
- pad 3: 1.00 × 1.60 mm, no-connect.

The Same Sky PJ-202AH datasheet rev 1.05 (24 July 2025) confirms a 5.5 mm OD / 2.1 mm ID mating-plug class, 2.0 mm actual centre pin, kinked THT terminals and a recommended PCB layout. The dimension labels visible in the datasheet's recommended layout describe terminal positions/spacings; they do **not**, by themselves, establish the plated-slot drill sizes. Therefore, previous reports that inferred exact slot dimensions directly from those layout labels should not be treated as independently verified drill specifications.

Keep J1 unchanged until the manufacturer's downloadable PCB footprint/CAD is obtained and overlaid, or a physical sample is measured. Then make an isolated board-copy trial and verify hole fit, annular rings, copper clearance, solder-mask and board-edge clearance before considering any active-board change.

## Current sourcing snapshot

Prices and stock are public-page snapshots, not a cart, landed quote or purchase approval.

- **J1 — Same Sky PJ-202AH:** DigiKey Singapore currently displays S$1.18 ex-GST (S$1.2862 including displayed GST) at quantity 1, with 33,487 shown in stock and a 17-week manufacturer standard lead time. JLCPCB lists C7435395 at US$1.306 at quantity 1 and 136 in stock / 107 available order quantity; its page says parts are held for PCBA and cannot be shipped separately. Neither listing resolves the active footprint-hole error.
- **Adapter — AMPUL AM4262:** current supplier page lists €5.86 ex-VAT, in stock, 8 V DC / 1 A, centre-positive, 5.5 × 2.1 mm plug, 1 m cable. Nominal voltage, polarity and plug class align with the active 8 V requirement and PJ-202AH. Loaded regulation/ripple, safety/compliance evidence and Singapore landed cost remain unverified. It remains a candidate, not an approved supply. Use the current-limited 8.0 V bench supply for first bring-up.
- **Keycaps — Yuzu custom:** current official pricing is US$1.10 per 1U below 45U; 20 individual 1U caps therefore calculate to US$22 base before shipping/tax/import. KAM is an available profile. The FAQ says custom sets are made from 10 keys; the homepage also advertises no minimums. Exact checkout/shipping, artwork/photo proof and physical MX-stem/plate/case clearance remain open. Required legends remain 0–9, A–F, R, G, S and X. Do not substitute a generic 143-key set without confirming exact legends and 1U count.

## Enclosure provenance and thermal risk

The separate PCBKit enclosure project `pd3g6keqbojt7i36j` has a dated output at `enclosure/out_active_20261227`. Its manifest records:
- board source hash `b3192b4f94b8a2668e24fae9b9d55e2ff1f2d84f5d1ee61320d606884d0c42d1`, exactly matching the active electrical PCB;
- program source hash `e295fde612b6627b3e8309fbf2b6aa7347c2129349e9b81f1a3147e807440d46`, exactly matching the current `enclosure/enclosure.py`;
- 28 geometry checks passed, 0 failed.

This corrects the earlier statement that the dated output was based on a stale PCB. However, the generated output is **PETG**, not ASA. The saved thermal model reports U10 board hotspot 91.8 °C against an 85 °C model limit, heatsink envelope 90 °C, and PETG base 63 °C against a 70 °C material reference. Geometry passing does not clear thermal performance. Physical printer fit, insert/heatsink fit and loaded thermal measurements remain outstanding; do not treat the saved PETG files as print-approved. The enclosure project's older DESIGN/PRINT_NOTES still contain a 9 V statement and must be reconciled to the active 8 V electrical specification before release.

## Release disposition

**ENGINEERING CANDIDATE — FABRICATION HOLD.**

Next gates:
1. obtain/verify J1 manufacturer's CAD or physical sample and clear the isolated footprint trial;
2. specify the continuous VIN_PROTECTED design current and close current-dependent track-width qualification;
3. configure the project-local KiCad `parts` library and rerun target-workstation DRC/ERC;
4. close the 68 component-card/pinout evidence gaps and inspect factory placement/BOM previews;
5. qualify adapter loaded regulation/ripple and compliance, and approve keycap proof/fit;
6. reconcile enclosure material/power notes and perform physical thermal/fit testing;
7. compare workbook copies and reconcile BOM, order lists and inventory records before treating any file as an order document.

No orders, payments, supplier communications, factory uploads, fabrication submissions or paid print jobs were made.

## Sources checked 31 December 2026

- Same Sky [PJ-202AH datasheet](https://www.sameskydevices.com/product/resource/pj-202ah.pdf) and [DigiKey Singapore listing](https://www.digikey.sg/en/products/detail/same-sky-formerly-cui-devices/PJ-202AH/408450).
- JLCPCB [PJ-202AH / C7435395](https://jlcpcb.com/partdetail/CUI-PJ202AH/C7435395).
- AMPUL [AM4262 8 V / 1 A adapter](https://ampul.eu/en/plug-in-power-adapters/3857-power-supply-socket-8v-1a-55x21mm).
- Yuzu [custom keycaps and current pricing](https://yuzukeycaps.com/custom-keycaps), [FAQ](https://yuzukeycaps.com/faq), and [KAM profile collection](https://yuzukeycaps.com/keycap-sets/kam).
