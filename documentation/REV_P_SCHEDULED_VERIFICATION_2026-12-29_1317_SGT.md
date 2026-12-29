# Rev P scheduled verification — 29 December 2026, 13:17 SGT

## Baseline

Started from GitHub `main` (head before this audit: `ba29209e96b29e474ef2711a85132b1826540e68`) and PCBKit electrical project `pvooy7m2oxmlqdp6v`; read the saved project status and reopened the active files before checks.

Active electrical source SHA-256 remains:
- PCB `board.kicad_pcb`: `b3192b4f94b8a2668e24fae9b9d55e2ff1f2d84f5d1ee61320d606884d0c42d1`
- Schematic `board.kicad_sch`: `bf033066faba014465c290d1facb69e90345a60f03bc9e676d98d172c6c877a8`
- PCBKit `DESIGN.md` currently hashes to `ce58483098098d648798353b5852ef4282b2c43079a5bbc8f5d3e03de07eab19` before this audit note.

## Fresh electrical checks

- PCBKit native check: **1 PCB error, 0 warnings**, solely J1 plated-hole/lead geometry; schematic: **0 electrical errors, 0 warnings**.
- KiCad 10.0.9 DRC: **22** custom `parts` library-configuration warnings, **0 unconnected pads**, **0 footprint errors**. ERC: **23** custom `parts` footprint-library configuration warnings, **0 electrical errors**. This is not a configured-library clean sign-off.
- J1 pad-to-net map read directly from the active PCB: pad 1 = `VIN_RAW`; pad 2 = `GND`; pad 3 = no net. KiCad schematic netlist independently marks `unconnected-(J1-Pad3)`. The pin 3 switched contact is intentionally unused. This confirms electrical intent but does not cure the plated-slot geometry error.
- Active J1 centre positions remain 1=(225.0,175.0) mm, 2=(219.0,175.0) mm, 3=(222.0,179.7) mm. Current local drills are 1.6×1.0 mm (pads 1/2) and 1.0×1.6 mm (pad 3); the manufacturer's recommended slots differ. Do not directly substitute the PCBKit library footprint: the prior measured comparison found 0/3 lands/holes matching within 0.03 mm. Use a separate mapped trial and full DRC before touching the active board.
- Manufacturer's current PJ-202AH datasheet confirms 5.5 mm OD / 2.1 mm mating plug standard, 2.0 mm actual centre pin, 3 terminals and normally-closed switched contact. Sources: [datasheet page 1](https://www.sameskydevices.com/product/resource/pj-202ah.pdf#page=1), [mechanical drawing page 2](https://www.sameskydevices.com/product/resource/pj-202ah.pdf#page=2).

## BOM and workbook

- GitHub `manufacturing/BOM.csv` J1 row remains Same Sky PJ-202AH, quantity 1, JLCPCB C7435395; pin 3 unused. No BOM quantity or component selection changed.
- Canonical PCBKit workbook `release/05_purchasing/6502_RevP_Order_and_Inventory_CANONICAL_2026-12-28_1212_SGT.xlsx` reopens with seven sheets. The current workbook copy has SHA-256 `a6cf24071f627b45fcc96a3e250bc3d1717c82412e2c1217ed5631ea5b8bf59d`; its Current PCB BOM, Mouser Search and Inventory Check J1 entries consistently say PJ-202AH / C7435395 / CP-202AH-ND, qty 1, footprint HOLD. An older backup in the same folder still contains PJ-102A; do not use it. GitHub binary workbook synchronization remains unverified and was not attempted.
- H1–H4 are mechanical mounting holes, not electronic BOM parts; retain mechanical hardware as a separate order-list section.

## Current supplier evidence

- DigiKey Singapore PJ-202AH page: S$1.18 each ex-GST at quantity 1 (S$1.2862 incl. GST), displayed stock 33,477, manufacturer standard lead time 17 weeks. Stock is not reserved and J1 is not mechanically released. [DigiKey Singapore](https://www.digikey.sg/en/products/detail/same-sky-formerly-cui-devices/PJ-202AH/408450).
- AMPUL AM4262 remains a nominal candidate only: 8 V DC / 1 A / centre-positive / 5.5×2.1 mm. The prior €5.86 ex-VAT figure is an earlier listing snapshot, not a current Singapore landed quote. Regulation tolerance, ripple/noise and complete safety evidence are still not established. Use current-limited 8.0 V bench supply for first power-up.
- Yuzu custom page currently lists US$1.10 per 1u below 45u; 20 × 1u = US$22 base. Its current FAQ states custom orders from 10 keys; 20 qualifies. Shipping is US$15 to most destinations, but exact Singapore checkout price/import charges remain checkout-dependent. Custom caps are made to order, dye-sublimated PBT, photo approval before dispatch and up to 9 working days production. KAM remains preferred, but artwork, exact MX stem/height and installed fit are not approved. [Custom pricing](https://yuzukeycaps.com/custom-keycaps), [FAQ](https://yuzukeycaps.com/faq), [shipping](https://yuzukeycaps.com/guides/orders/shipping).

## Enclosure and manufacturing

- Separate PCBKit enclosure project `pd3g6keqbojt7i36j` still records the dated PETG output with 28/28 CAD geometry checks and 245.8×205.8×14.1 mm base / 249.4×209.4×40.0 mm top. This is CAD-only; physical fit and strength are untested.
- The enclosure project's model warning remains U10 board hotspot 91.8 °C at 50 °C ambient (85 °C model limit), heatsink envelope 90 °C and PETG base 63 °C against a 70 °C material reference. Do not print until physical thermal and fit tests, and the PETG-versus-ASA output decision, are resolved. The separate enclosure project is not interchangeable with any distinct ASA package without source-hash confirmation.
- 69 factory placement previews, H1–H4 treatment in factory outputs, Y2 physical marking/1 MHz TTL test and KiCad custom-library configuration remain open.

## Disposition

**ENGINEERING CANDIDATE — FABRICATION HOLD.** No active electrical source, BOM quantity, workbook cell, Gerber, placement file or enclosure geometry changed. No purchase, payment, supplier contact, factory quote/upload, manufacturing submission or printing occurred.
