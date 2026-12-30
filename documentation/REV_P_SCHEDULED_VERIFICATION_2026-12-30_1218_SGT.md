# Rev P scheduled verification — 30 December 2026, 12:18 SGT

**Disposition: ENGINEERING CANDIDATE — FABRICATION HOLD.** This run reopened the PCBKit Single Board Rev P project, enclosure project status, GitHub `main`, manufacturing records and canonical purchasing workbook before any change.

## Active schematic and PCB

- Active root source files remain unchanged: PCB SHA-256 `b3192b4f94b8a2668e24fae9b9d55e2ff1f2d84f5d1ee61320d606884d0c42d1`; schematic SHA-256 `bf033066faba014465c290d1facb69e90345a60f03bc9e676d98d172c6c877a8`.
- Fresh `pcbkit check board.kicad_pcb board.kicad_sch --json`: **1 error, 0 warnings**. The sole error is `footprint_holes` at J1 (PJ-202AH). The checker states the active holes are 1.60 × 1.00 mm while the part's required slots are 3.50 × 1.00 mm, 3.00 × 1.00 mm and 3.00 × 1.00 mm. Pad/net mapping is not changed. Do not substitute the parts-set footprint directly: its earlier disposable-board trial produced additional copper/mask clearance findings.
- Full semantic DRC coverage: 41/41 enabled checks evaluated; 0 unconnected items reported. Two checks remain disabled by project policy (footprint-type mismatch and missing courtyard).
- Track-width coverage is partial: +5V_REG evaluated; VIN_PROTECTED remains unresolved because the design current is not specified.
- Parts-set coverage reports 68 missing-card items in the far-from-pin check, plus related pinout/supply evidence gaps. These are evidence/library coverage gaps, not proof that all 68 physical parts are unsourced.
- Fresh KiCad 10.0.9 CLI: PCB DRC 22 warnings, 0 unconnected items and 0 footprint errors; schematic ERC 23 warnings, 0 errors. All reported warnings are local custom `parts` footprint-library configuration/link warnings in this sandbox. This is not target-workstation configured-library sign-off.

## Manufacturing outputs and purchasing records

- `pcbkit factory board.kicad_pcb --status --json` returned `{"state":"missing"}`: no current root factory package is registered against this active board. Existing files under `final_020_revision` are a separate dated package and were not assumed current. No Gerbers or factory package were regenerated or submitted.
- Current root manufacturing records remain present: `manufacturing/BOM.csv`, `PROCUREMENT_ADDENDUM.csv`, `PICKPLACE_ALL_FRONT.csv`, `PICKPLACE_SMD_FRONT.csv`, `BOM_NOTES.md`, and `RELEASE_STATUS.md`. They were not edited because the active board remains held and factory output is not qualified.
- Canonical seven-sheet workbook: `release/05_purchasing/6502_RevP_Order_and_Inventory_CANONICAL_2026-12-28_1212_SGT.xlsx`, SHA-256 `a6cf24071f627b45fcc96a3e250bc3d1717c82412e2c1217ed5631ea5b8bf59d`. The pre-reconciliation backup is distinct and was not used. GitHub workbook byte sync was not re-established in this run.

## Enclosure and sourcing

- Separate enclosure project status still records STEP/GLB/STL/3MF outputs and 28/28 CAD checks, but the U10 model hotspot is 91.8°C at 50°C ambient versus the stated 70°C PETG reference. Physical fit/thermal checks and PETG-versus-ASA decision remain open. Do not print.
- AMPUL AM4262 remains a nominally matching 8 V / 1 A centre-positive 5.5 × 2.1 mm adapter candidate at €5.86 ex-VAT on the last verified public listing. Loaded regulation/ripple, compliance evidence and Singapore landed cost are unqualified.
- Yuzu custom 20 × 1U keycaps remain a candidate at US$1.10/unit (US$22 base arithmetic); exact configured checkout/shipping to Singapore, 20-legend artwork/photo proof and installed clearance remain open. Do not treat indicative shipping as a landed quote.

## Next actions

1. Redesign J1 only in a disposable PCB copy, preserving pad centres and nets while resolving plated-slot geometry, copper, solder-mask, edge and enclosure clearances; require a clean complete check before touching the active board.
2. Specify VIN_PROTECTED design current and finish the track-width check.
3. Resolve the missing parts-card evidence and verify exact MPN/footprint/supply ratings rather than treating the coverage count as a sourcing count.
4. Regenerate factory outputs only after board qualification; then compare Gerbers, drills, BOM and placement files against the active source.
5. Complete adapter electrical testing and keycap artwork/fit proof; resolve enclosure thermal and physical validation.

No electrical source, footprint, BOM quantity, workbook cell, order list, inventory item, Gerber, enclosure geometry or release output was changed. No orders, payments, factory uploads, manufacturing submissions or printing were made.
