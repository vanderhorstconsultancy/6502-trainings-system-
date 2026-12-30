# Rev P targeted source and release audit — 30 December 2026, 13:11 SGT

## Scope and authoritative sources

- PCBKit project: Single Board Rev P, project `pvooy7m2oxmlqdp6v`.
- Active board and schematic: root `board.kicad_pcb` and `board.kicad_sch`, selected by `pcbkit.json`.
- GitHub repository: `vanderhorstconsultancy/6502-trainings-system-`, branch `main`. The latest commit at audit time is `56499e8fb25063a5b23a635593b366cec248abc8`.
- The enclosure is a separate PCBKit project; no enclosure geometry was changed.

## Fresh targeted validation

Ran:

```sh
pcbkit check board.kicad_pcb board.kicad_sch --json
```

Result for the active board/schematic only:

- PCB: **1 hard error**, type `footprint_holes`; **0 warnings**.
- PCB DRC coverage: **41/41 enabled checks evaluated**.
- Schematic ERC coverage: **35/35 checks evaluated**, **0 electrical findings**.
- Track-width qualification remains partial because the current for `VIN_PROTECTED` is unspecified.
- **68 component-card/pinout checks remain unresolved**, chiefly missing part cards rather than a newly demonstrated electrical fault.

The J1 finding is explicit: the active `BarrelJack_Pin2mm_PJ-202AH` footprint has pad 1 and pad 2 slots of 1.60 × 1.00 mm and pad 3 of 1.00 × 1.60 mm. PCBKit reports the terminal leads do not fit those holes. The local `parts.pretty` folder contains no separate `BarrelJack_CUI_PJ-202AH_Horizontal.kicad_mod` file. Do not substitute a library footprint without mapping pad numbers, terminal centres, nets, copper, mask, board edge and enclosure clearance.

A whole-project `pcbkit check` also traversed numerous historical board files and reported 62,684 errors. That result is not the active-board result and must not be represented as such; the targeted command above is the relevant active-source check.

## J1 sourcing evidence

The current Same Sky PJ-202AH datasheet (rev 1.05, dated 24 July 2025) includes a recommended PCB layout and links to a PCB footprint resource. Its electrical/mechanical page confirms the 2.0 mm centre contact and 5 A rating. The recommended layout is the geometry authority; do not infer plated-slot dimensions from the 2.0 mm centre contact.

A 2019 CUI datasheet copy exposes the recommended layout dimensions as 1.00 × 3.50 mm for terminal 1 and 1.00 × 3.00 mm for terminals 2 and 3. Use these only as a cross-check against the current manufacturer drawing, not as permission to bypass a physical sample or current CAD review.

Third-party CAD access:
- Ultra Librarian describes its PJ-202AH symbol/footprint as built and verified, but its download requires registration/login.
- SnapMagic lists CAD but explicitly cautions that its symbol/footprint was not created by SnapMagic. Do not treat that model as qualified manufacturer CAD.
- DigiKey's Singapore model page currently reports download availability but also says its model download failed in the page result.

Next J1 action: obtain the manufacturer-linked CAD or a physical sample, compare its terminal geometry against the official drawing, then test a pad-number/net-mapped footprint and copper redesign on a disposable board copy. Keep the active board unchanged until a full DRC, schematic parity and enclosure clearance check passes.

## Adapter and keycap sourcing refresh

- Yuzu's live custom-keycap pricing page currently lists **US$1.10 per 1u for sets below 45u**. Its FAQ says fully custom sets are made to order from 10 keys. Therefore a 20-key custom set has a current base-price calculation of **US$22**, before shipping and any applicable taxes. The actual configured cart, destination shipping, artwork proof, profile and physical clearance are not verified. KAM and MX compatibility remain candidate choices, not a final fit approval.
- The AMPUL AM4262 remains the previously identified 8 V / 1 A, centre-positive, 5.5 × 2.1 mm adapter candidate. Its earlier listed price was €5.86 ex-VAT. Loaded regulation, ripple, safety documentation and Singapore landed cost remain unqualified; initial power-up should use a current-limited 8.0 V bench supply.

## Enclosure and release disposition

The separate enclosure project previously reported 28/28 CAD checks, but its U10 model hotspot remains 91.8°C at 50°C ambient versus the stated 70°C PETG softening reference. This is a modelled warning, not a physical measurement; do not print the current PETG enclosure before thermal and physical fit review.

**Disposition: ENGINEERING CANDIDATE — FABRICATION HOLD.**

No schematic, active PCB, BOM quantities, purchasing workbook, order list, inventory checklist, Gerbers or enclosure geometry were changed in this audit. No order, payment, supplier contact, manufacturing submission or print job was made.
