# Rev P scheduled verification — 23 December 2026, 11:16 SGT

**Disposition: HOLD — first-prototype candidate only; not approved for fabrication or production.**

## GitHub starting point
- Repository: `vanderhorstconsultancy/6502-trainings-system-`, branch `main`.
- Latest commit inspected before this audit: `4465b7fded8da88d69d57b6c43586374410ec9c0` (`docs: correct element14 display GST totals`).
- Existing `manufacturing/RELEASE_STATUS.md` and `manufacturing/PROCUREMENT_ADDENDUM.csv` were fetched and reviewed before work.

## PCBKit project inventory
- Authoritative single-board project: `pvooy7m2oxmlqdp6v`.
- Separate case project: `pd3g6keqbojt7i36j`.
- TTL 0.20 mm release-candidate project: `pznub46agzekyzja2` (no status record supplied; not treated as authoritative).
- The authoritative project files were checked directly in its sandbox.

## Active electrical source and native check
Authoritative source SHA-256:
- `board.kicad_sch`: `40632c665f4bc92237eb83cdf769eede6056d788be1c8366f0e028274ecebfda`
- `board.kicad_pcb`: `ff1c486d436f16d77287ca84c054532d1a3a3a195b5a8e90773e12478d56a5d7`

Ran `pcbkit check board.kicad_sch board.kicad_pcb --json --all` against those explicit root files. Result: **3 errors, 4 warnings**:
- Schematic: two SW21 joined-contact errors. Pins 1+3 are internally common but assigned RESET_N and GND; pins 2+4 are internally common but likewise assigned RESET_N and GND.
- PCB: one SW21 footprint-land mapping error. The current `PB_OMRON_B3F-1000` mapping places land 3 under pad 2 and land 2 under pad 3. PCBKit recommends `pcbkit:SW_PUSH_6mm_H4.3mm_PlungerNatural`.
- Four warnings are H1–H4 board-only mechanical mounting holes.
- Eleven stacked-track warnings remain cleared.

No schematic, PCB, footprint, BOM quantities or manufacturing files were changed. Do not infer switch rotation solely from the checker: confirm the physical component terminal numbering/orientation and the board's intended RESET_N-to-GND switch function before coordinated symbol, footprint and copper correction.

## Enclosure source discrepancy reconfirmed
The case project was inspected separately:
- Case-project schematic SHA-256: `fa03841cb660ebbfe56d6220f3287d30bc4998961af4bae1a659331967e943a8`
- Case-project PCB SHA-256: `dff3cb57e2b802e8406860777159d956a0a90a91e26515cee066771a7b2f798f`
- Its PCB is not the authoritative cleaned PCB hash above; its schematic differs too.
- Python `OCP` import fails with `ModuleNotFoundError`. Existing case ZIP and saved outputs are not evidence of a current ASA rebuild.
- Existing case material/output state remains PETG per the project status. No case conversion, regeneration or print was attempted.

## Current sourcing lookup
- Adapter search: no exact Singapore-stocked, regulated 8 V DC, at least 1 A, centre-positive, 5.5 mm OD × 2.00 mm ID adapter qualified. Soundteoh SPS-EU8 is S$20.40 incl. tax, but its selectable outputs are 3/5/6/9/12/15 V (no 8 V); reject. A current official distributor search also showed common 2.1 mm plugs, not the required 2.00 mm plug. Continue current-limited 8.0 V bench bring-up; do not substitute 2.1/2.5 mm.
- Kingbright SC56-11EWA display pricing remains recorded in the procurement addendum with corrected element14 GST treatment: eight at single-unit tier S$23.108 incl. GST before delivery; ten at qty-10 tier S$23.653 incl. GST before delivery. These are external distributor purchases, not JLCPCB stock.
- Yuzu custom 1U keycaps remain US$1.10 each below 45 units (20 = US$22 before shipping). Current public information does not confirm fixed Singapore shipping. KAM remains a preference, not final approval; legends, profile proof, MX stem and case clearance still need final confirmation.
- No orders, payments, checkout, quote uploads, fabrication submission or paid print.

## Workbook and release records
The GitHub procurement addendum and release status were inspected. The binary workbook and all order/inventory records were not fully reconciled in this run; do not represent them as synchronized or ready to order. No purchasing record or workbook was changed.

## Next gates
1. Obtain physical SW21 terminal continuity/orientation evidence and correct schematic/footprint/copper together.
2. Decide how H1–H4 are represented in schematic/BOM (or formally classify as mechanical-only board features with documented exclusion).
3. Refresh the GitHub KiCad binary archive and regenerate manufacturing outputs from the verified cleaned source after electrical fixes.
4. Rebase the case project's schematic and PCB, restore a supported CAD dependency, then regenerate and revalidate ASA geometry, clearances and thermal assumptions.
5. Reconcile workbook, BOM, order lists and inventory checklist against one approved source.
6. Complete first-article power, clock, UART, keypad, display, EEPROM, thermal and mechanical tests.

No changes to electrical source or procurement quantities were made in this run.
