# Rev P budget and sourcing review — 1 January 2027, 05:13 SGT

## Scope and source state

Reviewed GitHub repository `vanderhorstconsultancy/6502-trainings-system-` on `main`, latest known commit before this note `eda7b48a400641b6652f762d0f300c91bd5de9db`, and the active PCBKit electrical project `pvooy7m2oxmlqdp6v` (Single Board Rev P). The separate enclosure project `pd3g6keqbojt7i36j` was inspected only to compare enclosure status; it is not the active electrical source.

Active PCBKit source hashes still match the previous audit:
- Schematic: `bf033066faba014465c290d1facb69e90345a60f03bc9e676d98d172c6c877a8`
- PCB: `b3192b4f94b8a2668e24fae9b9d55e2ff1f2d84f5d1ee61320d606884d0c42d1`

The PCBKit sandbox snapshot is dated 29 December 2026 and must not be assumed identical to every file on GitHub `main` without a fresh repository-wide comparison. No electrical or manufacturing source file was edited.

## Current native checks

A fresh KiCad 10.0.9 run on the active PCBKit project reproduced:
- ERC: 0 errors, 23 footprint-link/library-configuration warnings.
- DRC: 22 footprint-library configuration warnings, 0 unconnected pads and 0 footprint errors.
- The custom `parts` library is present in the project-local `fp-lib-table`, but the CLI run still reports it as not enabled. These warnings are not evidence of electrical errors, but the configuration must be resolved and reports reviewed before release.

## S$250 total-project budget gate

The user has set a strict total project ceiling of **less than S$250**, including all components, PCB fabrication, enclosure/hardware, adapter, keycaps, shipping and contingency. The earlier illustrative allocation (S$240 target) is not a verified cost roll-up. There is still no evidence-backed consolidated landed-cost total for the complete project, so the budget is **not yet demonstrated**.

Keep the following provisional ceilings as planning controls only, not quotations:
- PCB and electronics: S$140
- Enclosure and hardware: S$35
- Power adapter: S$15
- Keycaps: S$15
- Shipping and contingency: S$35
- Planning total: S$240; nominal headroom: S$10

Any complete sourced list at or above S$250 fails the user's requirement. No purchase or supplier contact was made.

## Current adapter findings

The active Rev P first-bring-up notes specify a regulated **8.0 V DC** bench input, current-limited, centre-positive at J1. Do not substitute a 9 V adapter based only on connector fit: the active first-test instruction explicitly says not to start at 9 V or 12 V.

- AMPUL AM4262 public listing checked 1 January 2027: 8 V DC, 1 A, 100–240 V AC input, centre-positive, 5.5 × 2.1 mm, €5.86 excluding VAT. The listing gives no adequate output regulation/ripple data for qualification and no confirmed Singapore landed shipping or local safety-compliance evidence. It remains a low-price candidate only, not approved.
  - https://ampul.eu/en/plug-in-power-adapters/3857-power-supply-socket-8v-1a-55x21mm
- A Singapore 9 V / 1 A centre-positive supply was found at S$9.80, but it is not the specified 8 V first-test input and is not accepted as a substitute.
  - https://robot-r-us.com.sg/p/9v-1a-ac-dc-power-adapter-with-barrel-connector

Continue to use the current-limited bench supply for first bring-up. A low adapter price must not override voltage, regulation, polarity, plug dimensions or safety qualification.

## Current keycap findings

- Akko Love Keycaps (21-key) is listed at S$11.51 on Akko's SGD store. The maker describes 21 blank transparent PC keycaps, Cherry profile and MX-style compatibility. The blank/no-legend format is potentially economical for the 20-key keypad if the exact profile/row geometry and fit are confirmed; printed legends or stickers could be considered. This is a candidate, not an approved order.
  - https://en.akkogear.com/product/akko-love-keycaps/
  - https://en.akkogear.com/store/keycap/
- Ktechs Singapore's full sets are generally listed at S$35, exceeding the S$15 keycap planning ceiling and including many keys not required. Do not prefer this unless no lower-cost compatible option works.
  - https://ktechs.store/pages/build-your-own-keyboard
- Krome's custom-keycap option remains unsuitable for the budget: 20 at £9.60 each is far above the target before shipping.

## Enclosure and manufacturing

The separate enclosure project still reports 28 geometry checks passing, but its PETG model has a modelled U10 hotspot of 91.8 °C against an 85 °C model limit, heatsink envelope 90 °C, and PETG base 63 °C against a 70 °C reference. The active electrical design package instead describes an ASA enclosure. Do not use the PETG output as the release enclosure or print it; material provenance and thermal performance must be reconciled and physically tested.

The previously verified front/back placement exports (109 front + 3 back) and 112-reference BOM reconciliation remain useful evidence, but they do not prove supplier assembly codes, rotations, J1 land pattern, full procurement cost or manufacturing release. No fresh Gerber/drill/package release was verified in this run.

## Disposition

**ENGINEERING CANDIDATE — FABRICATION HOLD.**

No BOM, order list, inventory checklist, workbook, design source, Gerbers, enclosure geometry or release-status file was changed because the full landed-cost roll-up and component-level sourcing evidence are not yet available. No orders, payments, supplier contact, factory submission or printing were made.

Next work should produce a single evidence-backed procurement roll-up against the S$250 hard ceiling, check the 21-key blank keycap set against the actual switch/row geometry, obtain an 8.0 V adapter's regulation/ripple and Singapore compliance evidence, and reconcile all records together before any order-ready claim.
