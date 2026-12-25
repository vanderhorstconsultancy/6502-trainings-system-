# Rev P scheduled verification — 25 December 2026, 13:19 SGT

**Disposition: HOLD — first-prototype engineering candidate only; not approved for fabrication or production.**

## Starting state and active design
- Read the saved status for the active Single Board Rev P project and enclosure project before work.
- GitHub `main` head at start: `55cfe4fbab9aa25b2f7b56eb558afeddc72e4e61`.
- Read the prior 12:12 audit from GitHub.
- Re-ran `pcbkit check board.kicad_sch board.kicad_pcb --json --all`: exit 0, zero errors, four warnings. All four are board-only mechanical mounting holes H1–H4; schematic findings are zero.
- 69 `not_in_the_set` entries remain catalogue/MPN coverage gaps, not electrical errors.
- Active source hashes unchanged:
  - PCB `4eaaace22a321bbe30ee69dd5a4a62bd7e5b4d2112c8d7f6041a17a2cf00e99c`
  - Schematic `05e2f122ebe6eba134ada10c132b145ec6fd07dd3119cbcad928a12cb5b5fd5b`

## New 3D-model root-cause finding
Inspected actual KiCad footprint model references and tested the resolved paths for U5, R3, DS1, J1 and SW1.
- U5 references the standard KiCad DIP-24 socket STEP model; R3 references the standard DIN0207 resistor STEP model. J1 and SW1 also reference standard KiCad 3D libraries.
- Those standard model files are absent from this PCBKit sandbox. The expected files were not found under `/usr/share/kicad`; the per-user model directory `/home/user/.local/share/kicad/10.0/3dmodels` contains only two custom files. `KICAD10_3DMODEL_DIR` is unset.
- DS1 references `parts.3dshapes/SC56-11EWA_THT.step`, but the active project contains only a WRL file. A STEP file exists in an older candidate subfolder, but was not copied because revision/provenance equivalence was not established.
- This explains why the previous 3D render lacked most component bodies. It is a missing-assets blocker, not evidence that the footprints themselves are wrong. No model references or board files were changed. U5/R3 physical clearance remains unverified.

## Manufacturing and procurement
- Candidate placement file remains `audit_20261225_0513/factory_tht/positions.csv`: 116 rows, previously verified unique; the older `manufacturing/PICKPLACE_ALL_FRONT.csv` remains stale at 109 entries. Do not promote the candidate until visual review and H1–H4 mechanical-record treatment are complete.
- Current lookup did not establish a Singapore landed quote for TruConnect 22-1727. Historical catalogue pricing is stale and was not used to overwrite the current quote record.
- Exact adapter remains unqualified: regulated 8 V DC, at least 1 A, centre-positive, 5.5 mm OD × 2.00 mm ID.
- Yuzu 20-key KAM remains a candidate; final artwork, Singapore checkout cost and installed case clearance remain open.
- BOM, order lists, inventory and workbook were not altered because no new component/order facts were sufficiently verified.

## Enclosure
The enclosure project remains on a different PCB hash. OCP/CadQuery remain unavailable in that project's environment; no current-board STEP/STL/GLB was generated. Historical enclosure outputs remain unqualified.

## Next gates
1. Restore the matching KiCad 3D model library or supply revision-controlled component models; rerender and inspect U5/R3, jack and switch clearances.
2. Review all 116 placement entries and separate H1–H4 mechanical records.
3. Reconcile R3 and display sourcing.
4. Complete the Yuzu 20-key KAM artwork proof and case clearance.
5. Qualify the exact 8 V adapter.
6. Rebase enclosure to the active PCB and repeat mechanical/thermal checks.
7. Reconcile workbook/BOM/order/inventory only after facts are verified.

No orders, payments, quote uploads or fabrication submissions. **Release remains HOLD.**
