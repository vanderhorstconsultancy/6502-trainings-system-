# Rev P scheduled recheck — 31 December 2026, 03:20 SGT

**Disposition: ENGINEERING CANDIDATE — FABRICATION HOLD.**

This run started from GitHub main at `f99526b4d4391d4854438f307bc7be8b767f2e5a` and reopened the PCBKit Single Board Rev P project (`pvooy7m2oxmlqdp6v`) and enclosure project (`pd3g6keqbojt7i36j`).

## Active schematic and PCB

A fresh explicit native check of `board.kicad_sch` and `board.kicad_pcb` in the active Single Board project reports:

- PCB: **1 hard error, 0 warnings**. The sole error is J1 `footprint_holes`: PJ-202AH lead slots are specified as 3.50 × 1.00 mm and 3.00 × 1.00 mm for the other two terminals; the active footprint remains undersized.
- Schematic ERC: **0 errors, 0 warnings**.
- Enabled PCB DRC coverage: **41/41**. Footprint-type mismatch and missing-courtyard checks are disabled by project policy.
- Track-width evidence is partial: +5V_REG evaluated; VIN_PROTECTED is unresolved because the design current is not specified.
- Parts-card evidence remains partial with **68 unresolved missing-card checks**. These are library/evidence gaps, not proof that 68 components are unavailable.
- `pcbkit factory board.kicad_pcb --status --json` returns `{"state":"missing"}`: no current factory package is registered for this active board.

The active board and schematic were not modified. The previous isolated qualified-footprint trial remains non-qualifying because it introduced local copper, hole-clearance, solder-mask and shorting findings. Do not substitute it without a full local redesign and clean checks.

## Enclosure source reconciliation

A new exact-hash comparison establishes that the enclosure project's root `board.kicad_pcb` and `board.kicad_sch` are byte-identical to the active Single Board Rev P source files:

- PCB SHA-256: `b3192b4f94b8a2668e24fae9b9d55e2ff1f2d84f5d1ee61320d606884d0c42d1`
- Schematic SHA-256: `bf033066faba014465c290d1facb69e90345a60f03bc9e676d98d172c6c877a8`

This corrects the older enclosure note that said the root copies differed. It proves the current source copies match; it does **not** by itself prove the saved CAD exports were regenerated from these exact hashes. The dated `enclosure/out_active_20261227` report records **28 geometry checks passed**, including closed solids, bed fit, board clearances, display sight lines, connector access, keycap envelope and insert/screw checks. The report is CAD-only, not a physical fit test.

The saved thermal model remains a warning: U10 board hotspot 91.8 °C at 50 °C still-air ambient against an 85 °C model limit; the PETG base is 63 °C against a stated 70 °C softening reference. Do not print until the model is reconciled to the exact source hashes and physical fit/thermal tests are completed. PETG versus ASA remains undecided.

## Current public sourcing snapshot

- **J1 — Same Sky PJ-202AH:** DigiKey Singapore displays S$1.18 ex-GST (S$1.2862 including displayed GST) at quantity one and 17-week manufacturer standard lead time. The listing's stock count is only a snapshot. [DigiKey Singapore](https://www.digikey.sg/en/products/detail/same-sky-formerly-cui-devices/PJ-202AH/408450).
- **Adapter — AMPUL AM4262:** supplier page displays €5.86 ex-VAT and in-stock; 8 V DC, 1 A, 8 W, centre-positive 5.5 × 2.1 mm, 1 m cable, IP22. Singapore landed cost is not shown as a confirmed quote and loaded regulation/ripple are not qualified. Use a current-limited 8.0 V bench supply for first bring-up; keep AM4262 as a candidate only. [AMPUL AM4262](https://ampul.eu/en/plug-in-power-adapters/3857-power-supply-socket-8v-1a-55x21mm).
- **Keycaps — Yuzu custom:** current official pricing is US$1.10 per 1U below 45U; 20 × 1U = US$22. Shipping is US$15 to most destinations; the published delivery range is 4–18 days after dispatch and Singapore is usually under a week. Production may take up to nine working days, with photo approval before shipping. Exact Singapore checkout/import charges, KAM/MX stem fit, the 20 legends and physical clearance remain unapproved. [Yuzu pricing](https://yuzukeycaps.com/custom-keycaps) · [Yuzu shipping](https://yuzukeycaps.com/guides/orders/shipping) · [Yuzu FAQ](https://yuzukeycaps.com/faq).

## Records and next gates

The canonical BOM, procurement addendum, pick/place files and seven-sheet workbook were not changed. No order quantities or inventory ownership entries were changed. No Gerbers or factory package were generated or submitted.

Next gates:
1. Specify VIN_PROTECTED maximum design current and complete its track-width qualification.
2. Resolve J1 slot/copper/mask/edge geometry on a disposable board; require clean complete DRC before active-board changes.
3. Close component-card evidence gaps and verify MPN, footprint and ratings.
4. Record CAD export provenance against the exact board/schematic hashes; reconcile enclosure thermal design and physically validate fit/temperature before printing.
5. Test adapter loaded regulation/ripple and obtain Singapore landed cost; approve keycap artwork and physical fit.

No purchases, payments, supplier contact, factory uploads, manufacturing submissions or print jobs were made.
