# Rev P active-root verification and sourcing refresh — 22 December 2026, 15:20 SGT

## Scope and source state

- Re-read GitHub `main` before this run. Starting HEAD: `207bc65633e397143987ed52591f08b38ebf4b3f`.
- Reopened PCBKit project `pvooy7m2oxmlqdp6v` (Single Board Rev P). The active root files are `board.kicad_sch` and `board.kicad_pcb`; SHA-256 at this run: schematic `40632c665f4bc92237eb83cdf769eede6056d788be1c8366f0e028274ecebfda`, PCB `dff3cb57e2b802e8406860777159d956a0a90a91e26515cee066771a7b2f798f`.
- PCBKit project `pd3g6keqbojt7i36j` remains a separate enclosure project. Its saved `enclosure/out/build.json`, `manifest.json`, `CHECK_SUMMARY.md` and `PRINT_NOTES.md` still describe a PETG enclosure with 28 geometry checks and a modelled U10 hotspot of 91.8 °C against an 85 °C reference. Do not describe this separate project as the current reinforced ASA package. The GitHub ASA package documentation is a separate artefact.

## Fresh native verification of the active Single Board Rev P root

Command: `pcbkit check board.kicad_sch board.kicad_pcb --json --all`.

- Total: **3 errors, 15 warnings**.
- Schematic: **2 errors**. The canonical PCBKit B3F-1000 part definition explicitly joins pins 1+3 and 2+4. The current custom schematic symbol `parts:PB SPST 12NO-34NO` instead groups 1+2 and 3+4. Current wiring assigns pins 1+2 to `RESET_N` and pins 3+4 to `GND`. This does not match the purchased B3F-1000's internal contact pairs; the checker reports both joined pairs split across `RESET_N` and `GND`.
- PCB: **1 error**. SW21 uses custom footprint `PB_OMRON_B3F-1000`; PCBKit's canonical land comparison says lands 2 and 3 are interchanged. The checker recommends `pcbkit:SW_PUSH_6mm_H4.3mm_PlungerNatural`.
- Warnings: four PCB-only mounting-hole footprints H1–H4 (not represented in the schematic) and eleven overlapping/stacked track segments. The four holes are mechanical features, but their BOM/manufacturing treatment must be explicit.
- No schematic, PCB, symbol, footprint or copper was modified in this run. A safe correction must reconcile the symbol pin-pair definition, the physical B3F pad numbering/orientation, nets and routed copper as one change, then rerun the complete checker. Do not merely swap a footprint without validating the reset circuit.

## Fresh factory-package generation (local only; no upload or quote)

Command: `pcbkit factory board.kicad_pcb -o audit_20261222_1520/factory --through-hole --json`.

- Factory command exits blocked because of the SW21 land error and H1–H4 being on the PCB but absent from the BOM.
- Generated locally: two-layer, 1.6 mm board; 12 output files in the Gerber/drill archive; 112 BOM parts across 81 kinds; 116 placement rows.
- Only 42 placement rows are rotated/placed as known factory footprints; 74 remain in KiCad placement form and need factory preview review. SW21's pin-1/orientation is specifically unresolved.
- The output lists many through-hole parts without LCSC/JLCPCB factory numbers; these are not automatically fitted. Several listed SMD factory codes are currently out of stock. This is not turnkey assembly-ready.
- No JLCPCB quote, upload, order or manufacturing submission was made.

## Current adapter evidence

The authoritative active design notes specify regulated **8 V DC preferred, 9 V fallback**, at least 1 A, centre-positive, exact 5.5 mm OD × 2.0 mm ID plug for CUI/Same Sky PJ-102A. The first bring-up is intended to use a current-limited bench supply; adapter sourcing does not block bench evaluation.

Current supplier checks (22 Dec 2026):
- SoundTeoh SPS-EU8: S$20.40, page shows 5 in stock; selectable outputs 3/5/6/9/12/15 V (no 8 V). Its page does not establish the exact 5.5 × 2.0 mm tip or polarity. Not qualified.
- SoundTeoh SPS-UK15: S$30.60; individual product page says 15 in stock, while the collection page has a conflicting sold-out state. Outputs 5/6/7.5/9/12/13.5/15 V (no 8 V). Exact plug dimensions and polarity not established. Not qualified.
- SoundTeoh SPS-UK5: S$18.30, 15 in stock; outputs 3/4.5/5/6/9/12 V, maximum 1.2 A. It also lacks verified tip dimensions and polarity. Not qualified.
- Do not approve any 5.5 × 2.1 mm or 5.5 × 2.5 mm plug as a substitute. Continue current-limited bench-supply bring-up.

Sources:
- https://soundteoh.sg/collections/ac-dc-adaptor/products/universal-stabilized-ac-dc-adaptor-1
- https://soundteoh.sg/collections/ac-dc-adaptor/products/universal-stabilized-ac-dc-adaptor-sps-uk15
- https://soundteoh.sg/products/universal-stabilized-ac-dc-adaptor-sps-uk5
- PJ-102A 2.00 mm centre-pin datasheet: https://www.supplyshield.com/mm5/graphics/W04/PJ-102A.pdf

## Keycap evidence

- Yuzu's current custom-keycap page prices sets below 45u at US$1.10/u. A 20 × 1u set therefore has a base estimate of **US$22**.
- Yuzu's shipping guide says US$15 to most destinations and Singapore delivery is usually under a week after dispatch; exact country price is calculated at checkout. Production is up to nine working days, followed by photo approval before shipment. Indicative base plus typical shipping: **US$37**, excluding any Singapore import fees that may apply.
- The 20 legends remain `0–9, A–F, R, G, S, X`. The exact profile, stem geometry, underside clearance and actual proof image still need confirmation. Do not call this a confirmed MX-stem fit or a final purchase option until the physical switch/keycap interface is checked.
- Omron's official B32 datasheet explicitly lists B3F-1000 as compatible with B32 key tops. It also states bulk packaging is 1,000 pieces per bag; verify local reseller repack quantity before relying on a one-piece/pack-of-five web listing. B32 is the small reset-switch cap family, not the 20-key custom keypad.
- No keycap purchase or artwork approval was made.

Sources:
- https://yuzukeycaps.com/custom-keycaps
- https://yuzukeycaps.com/guides/orders/shipping
- https://components.omron.com/sites/default/files/datasheet_pdf/A077-E1.pdf

## Release disposition and next work

**Fabrication HOLD — engineering candidate only.** No orders, payments, external uploads, JLCPCB quote requests or fabrication submissions.

Next engineering sequence:
1. Correct SW21 symbol pin-pairing and physical footprint mapping together; reroute affected copper and rerun native schematic/PCB checks.
2. Add/document H1–H4 as mechanical-only items or otherwise reconcile their manufacturing/BOM treatment.
3. Review the 74 unqualified factory placement rows and pin-1 orientation before any factory preview.
4. Reconcile the separate PETG PCBKit case project with the current reinforced ASA enclosure artefact; keep CAD geometry, material and thermal assumptions distinct.
5. Keep the adapter unqualified until a 5.5 × 2.0 mm centre-positive tip and regulated output are evidenced.
6. Confirm custom keycap profile/stem fit, clearance, exact artwork and checkout price before purchasing-document promotion.
7. Do not change the BOM, order CSVs, inventory checklist or workbook based only on indicative sourcing; retain their current conservative U5/keycap/adapter holds until fit and price are verified.

Physical first-article risks remain: +5 V ripple under full display load, U10/heatsink/PCB/case temperature, CPU and ACIA clocks, UART levels, keypad/display operation, EEPROM write timing/readback, and printed ASA fit/strength. The design is not production-approved.
