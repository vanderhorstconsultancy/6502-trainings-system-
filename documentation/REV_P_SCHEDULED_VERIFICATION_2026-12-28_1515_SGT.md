# Rev P scheduled verification — 28 December 2026, 15:15 SGT

## Source state reviewed first

- GitHub `main` latest commit before this audit: `2d9c3ddac2228ded3b9b2c76f717b168c65e0a5a`.
- Active PCBKit electrical project: `pvooy7m2oxmlqdp6v`; saved status and root files reviewed.
- Active PCB SHA-256: `b3192b4f94b8a2668e24fae9b9d55e2ff1f2d84f5d1ee61320d606884d0c42d1`.
- Active schematic SHA-256: `bf033066faba014465c290d1facb69e90345a60f03bc9e676d98d172c6c877a8`.
- Active project file SHA-256: `09baea276ff0b1b6ddcf11efdf7227b40e87f8d51f1f4787b139eaab7e4c3513`.
- No electrical source file was modified.

## Fresh native electrical check

Ran `pcbkit check --errors --json board.kicad_pcb board.kicad_sch` against the active files.

- PCB: **1 error, 0 warnings**.
- Sole error type: `footprint_holes`, at J1.
- J1 PJ-202AH lead 1 has a 3.01 mm corner-to-corner envelope in a 1.60 × 1.00 mm hole; the part-set recommendation is 3.50 × 1.00 mm. Leads 2 and 3 also exceed the current 1.60 × 1.00 mm slots (recommended 3.00 × 1.00 mm each).
- PCBKit recommends `pcbkit:BarrelJack_CUI_PJ-202AH_Horizontal`. Do not apply blindly: prior isolated replacement attempts introduced copper/mask/clearance conflicts. Redesign the local copper and zones around the manufacturer land pattern, then re-run complete DRC and inspect the result.
- Schematic: **0 electrical errors, 0 electrical warnings**.
- The 68 `not_in_the_set` coverage notices are not 68 verified shortages. They include exact MPNs not represented in the parts set; Y2 is a special unresolved case with no MPN/LCSC field recorded. Procurement evidence must be checked separately.
- Independent KiCad CLI 10.0.9 DRC returned 22 messages, all `lib_footprint_issues`: project-local `parts` library not enabled in the CLI configuration. It reported 0 unconnected items and 0 footprint errors. ERC returned 23 messages, all footprint-library configuration/link warnings (22 `parts`, one empty library reference), with 0 electrical errors. These are configuration warnings, not 22/23 independent board/electrical defects; nevertheless configured-library sign-off remains open.

## Enclosure

Reopened enclosure project `pd3g6keqbojt7i36j` and read `enclosure/out_active_20261227/manifest.json` and `report.json`.

- Manifest source board SHA-256 exactly matches active PCB: `b3192b4f94b8a2668e24fae9b9d55e2ff1f2d84f5d1ee61320d606884d0c42d1`.
- CAD report: **28 findings, all passed**.
- Current material is PETG; the manifest lists a 70 °C softening limit. Prior U10 modelled hotspot is 91.8 °C at 50 °C ambient. This is not thermally qualified; no physical print or thermal test was performed.
- CAD envelopes include 20 standard 18 mm 1U keycaps with 1 mm clearance and a 5.5 mm barrel-plug/cable approach. These are envelope checks, not physical Yuzu KAM keycap or adapter fit tests.
- The older default enclosure output remains stale; use only the dated `out_active_20261227` set for current-board CAD reference.

## Current public sourcing checked 28 Dec 2026

- **AMPUL AM4262:** official product page currently shows **€5.86 excl. VAT**, in stock; 8 V DC, 1 A, centre-positive, 5.5 × 2.1 mm plug, 100–240 V AC input, 1 m cable and IP22. The page does not establish Singapore shipping/landed cost or publish adequate output regulation/ripple/noise data for qualification. Keep it as a candidate, not an approved adapter. Use a current-limited 8.0 V bench supply for first bring-up. Source: https://ampul.eu/en/plug-in-power-adapters/3857-power-supply-socket-8v-1a-55x21mm
- **Same Sky PJ-202AH:** official datasheet dated 24 Jul 2025 confirms a 2.0 mm actual centre pin, 5.5 × 2.1 mm mating standard, right-angle THT kinked pins and terminal geometry. DigiKey Singapore's current search result still shows S$1.18 ex-GST / S$1.2862 incl. GST at quantity one, with 17-week standard lead time; stock snapshot is volatile and not reserved. Sources: https://www.sameskydevices.com/product/resource/pj-202ah.pdf and https://www.digikey.sg/en/products/detail/same-sky-formerly-cui-devices/PJ-202AH/408450
- **Yuzu custom keycaps:** official custom pricing is US$1.10 per 1U below 45U, so 20 × 1U calculates to **US$22** before shipping/tax. Shipping page says US$15 to most countries, but directs buyers to country lookup/checkout for the exact amount and warns of possible local import charges. Homepage says no minimums; FAQ wording should be treated as a conflicting public statement, but 20 keys satisfy the previously stated 10-key threshold as well. KAM profile, final legends, artwork/photo proof and installed fit remain open. Sources: https://yuzukeycaps.com/custom-keycaps and https://yuzukeycaps.com/guides/orders/shipping

## Release and actions

**ENGINEERING CANDIDATE — FABRICATION HOLD.**

Next useful engineering work is J1 copper-aware footprint redesign, with a full DRC and board inspection. Separately close configured KiCad library checks, Y2 exact identity/1 MHz measurement, adapter electrical and Singapore delivery qualification, keycap proof/fit, 69 factory placement previews, and enclosure thermal/physical testing. The canonical planning workbook remains in GitHub and PCBKit; this run made no BOM quantities or workbook changes.

No purchases, payments, supplier contact, factory upload, manufacturing submission, printing or irreversible external changes occurred.
