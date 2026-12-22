# Rev P active-root and procurement audit — 22 December 2026, 08:15 SGT

## Scope and identity

Reopened the GitHub `main` baseline and PCBKit projects before this review. Active electrical project: `pvooy7m2oxmlqdp6v` (Single Board Rev P). Separate enclosure project: `pd3g6keqbojt7i36j`.

Active PCB SHA-256: `dff3cb57e2b802e8406860777159d956a0a90a91e26515cee066771a7b2f798f`.
Active schematic SHA-256: `40632c665f4bc92237eb83cdf769eede6056d788be1c8366f0e028274ecebfda`.

GitHub main's latest commit at review start was `b757f74e01ec5543d5f6cc1dfd98d64e3ebaa64d`. PCBKit is a separate project workspace and is not automatically synchronized with GitHub.

## Active-root native check

Ran `pcbkit check board.kicad_pcb board.kicad_sch --json` in the active Single Board Rev P project.

- **3 errors:** 2 schematic `joined_apart` errors and 1 PCB `footprint_lands` error, all at SW21.
- **15 warnings:** 4 board-only H1–H4 mounting-hole exceptions and 11 stacked/overlapping same-net track segments.
- The native checker reported 2 electrical checks passed and no scenario run (skipped).

### SW21 pin mapping diagnosis

The PCBKit B3F-1000 component card identifies the actual internal contacts as pins **1+3** and **2+4**. Its canonical footprint `pcbkit:SW_PUSH_6mm_H4.3mm` places pad 1 top-left, pad 3 top-right, pad 2 bottom-left and pad 4 bottom-right.

The active board's custom footprint instead places pad 1 top-left, pad 2 top-right, pad 3 bottom-left and pad 4 bottom-right. The checker correctly flags pads 2 and 3 as interchanged.

The active schematic uses custom symbol `parts:PB SPST 12NO-34NO`. Its graphical pin grouping is 1+2 on one side and 3+4 on the other, which does not match the B3F-1000 component card's 1+3 and 2+4 contact pairs. The active instance currently assigns pins 1 and 2 to RESET_N, and pins 3 and 4 to GND; therefore both actual internal contact pairs are split across the two nets.

**Electrical correction target:** use the canonical B3F-1000 symbol/footprint mapping and assign one physical contact pair to RESET_N and the other to GND (for example 1+3 to RESET_N and 2+4 to GND), while preserving the intended normally-open reset action. Reconcile the symbol, schematic wires/labels, pad numbering, pad coordinates and connected copper as one change. Then rerun PCBKit check, KiCad ERC/DRC, connectivity/parity and factory preview. Do not fix only the footprint or only the schematic. No SW21 files were changed in this review.

## Manufacturing candidate

Ran `pcbkit factory board.kicad_pcb --json` against the active PCB.

- Gerber ZIP and drill/job outputs regenerated locally under `build/factory/board/`.
- BOM: 112 parts across 81 kinds.
- Automated placement file: 0 placements; 116 through-hole components remain for manual soldering.
- Factory blocks: the PCB-level SW21 footprint error and four board-only mounting-hole footprints H1–H4.
- The package is a local candidate only. No quote, upload, fabrication submission or order was made.

## Enclosure recheck

The saved enclosure project still has a PETG manifest, PETG source/process and PETG print notes. Its saved report says 28 checks pass, but its thermal model reports the PCB under U10 at 91.8 °C against an 85 °C model limit, the heatsink envelope at 90 °C, and PETG base at 63 °C against a 70 °C reference. These are simulations, not measurements, and the U10 model warning remains.

Hash comparison:
- Enclosure project's `board.kicad_pcb`: `dff3cb57e2b802e8406860777159d956a0a90a91e26515cee066771a7b2f798f` (matches active PCB).
- Enclosure project's `board.kicad_sch`: `fa03841cb660ebbfe56d6220f3287d30bc4998961af4bae1a659331967e943a8` (does not match active schematic).

Thus the enclosure board geometry is based on the active PCB, but the case project is still PETG and its schematic copy is stale. Do not print the saved PETG outputs as the current ASA enclosure. Rebase the enclosure source and schematic on the authoritative Rev P files, change the process/material assumptions to ASA, regenerate STEP/STL/3MF and rerun geometry and thermal checks. Physical fit, strength, insert installation, airflow and temperature still require a test print and first-article measurement.

## Procurement refresh — 22 Dec 2026

### 20 MX keypad keycaps (SW1–SW20)

Yuzu's current custom keycap page lists US$1.10 per 1u for sets under 45u. A 20-key custom set therefore indicates US$22. Its shipping guide lists US$15 to most destinations, giving a **US$37 indicative subtotal**, not a confirmed Singapore checkout total. Yuzu allows custom layouts and legends; custom orders have a 10-key minimum and photo approval before shipment. Confirm exact MX stem/profile, 1u layout, all legends and Singapore checkout/import charges before approval.

Required legends remain: `0–9, A–F, R, G, S, X`.

- [Yuzu custom pricing and layout](https://yuzukeycaps.com/custom-keycaps)
- [Yuzu shipping](https://yuzukeycaps.com/guides/orders/shipping)
- [Yuzu custom order FAQ](https://yuzukeycaps.com/faq)

Krome remains an alternative at £9.60 per individual key (£192 for 20 before shipping); Yuzu is the lower-price candidate, subject to the mechanical and artwork checks above.

### Reset cap for SW21

The official ARATAS/Omron B32 datasheet explicitly lists B32-1000 as a 4 × 4 mm cap for B3F-1000. The datasheet states factory packaging is 1,000 per bag; RS Singapore lists a distributor pack of five B32-1000 at S$2.70 incl. GST, with 110 units ready to ship in the surfaced listing. This is an accessory for SW21 only, not a replacement for the 20 MX keypad caps.

- [Official B32 datasheet](https://components.omron.com/us-en/system/files/2023-01/datasheet_pdf/A077-E1.pdf)
- [RS Singapore B32-1000 pack of five](https://sg.rs-online.com/web/p/tactile-switch-caps/7944036)

### PCB barrel jack

Same Sky PJ-102A is confirmed as the 5.5 mm OD / 2.0 mm ID PCB jack. Element14 Singapore listing 4814477 shows S$0.715 each before GST / S$0.7794 incl. GST at 10+, minimum 10, and deliveries starting 31 Aug 2026. DigiKey Singapore listing CP-102A-ND shows S$0.96 each before GST / S$1.0464 incl. GST at quantity 1, with 17-week standard lead time. These are socket prices, not external adapter prices.

- [Element14 Singapore PJ-102A](https://sg.element14.com/same-sky/pj-102a/dc-power-jack-r-a-2mm-2-5a-24vdc/dp/4814477)
- [DigiKey Singapore PJ-102A](https://www.digikey.sg/en/products/detail/same-sky-formerly-cui-devices/PJ-102A/275425)

### External adapter and U5 socket

No exact adapter SKU was verified: regulated 8 V DC preferred (9 V fallback), at least 1 A, centre-positive, 5.5 × 2.0 mm plug. Surfaced 5.5 × 2.1 mm and 5.5 × 2.5 mm options are incompatible. The active DESIGN.md specifies current-limited bench-supply bring-up, so adapter sourcing is not a blocker for initial bench tests. U5 socket supply/landed price remains unresolved.

## Release disposition

No schematic, PCB, BOM, inventory checklist, supplier order list, workbook, enclosure source, or manufacturing archive was changed. No purchase, payment, quote request, fabrication submission or other irreversible action was made.

Release remains **first-prototype candidate only; not approved for fabrication or production**.

Outstanding gates:
1. Correct SW21 symbol, contact nets, footprint pad numbering and copper together.
2. Decide/record the treatment of H1–H4 as explicit mechanical items or intentional board-only exceptions.
3. Remove or formally accept the 11 stacked-track warnings after inspection.
4. Rebuild the enclosure against the active schematic/PCB using ASA and rerun geometry/thermal checks.
5. Verify Yuzu's exact MX stem/profile and proof of all 20 legends; confirm Singapore checkout price.
6. Qualify the external adapter and U5 socket supply.
7. Inspect factory Gerber/placement preview and complete physical clock, UART, keypad, display, EEPROM, +5 V ripple and regulator/heatsink/case temperature tests.
