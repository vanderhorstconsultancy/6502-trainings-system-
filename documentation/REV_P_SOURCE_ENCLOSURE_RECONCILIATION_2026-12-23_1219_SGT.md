# Rev P source and enclosure reconciliation — 23 December 2026, 12:19 SGT

**Disposition: HOLD — first-prototype candidate only; not approved for fabrication or production.**

## Starting point
- Repository: `vanderhorstconsultancy/6502-trainings-system-`, branch `main`.
- Latest commit inspected: `42323ff079f1c8b2161deb5fd0c8bbe5c2d01970`.
- PCBKit projects reviewed: authoritative single-board `pvooy7m2oxmlqdp6v`; enclosure `pd3g6keqbojt7i36j`; TTL release candidate `pznub46agzekyzja2`.
- The TTL candidate has no status record and was not treated as authoritative.

## Authoritative electrical source
Re-ran `pcbkit check board.kicad_sch board.kicad_pcb --json --all` against the explicit root files in the authoritative PCBKit project.

SHA-256:
- Schematic: `40632c665f4bc92237eb83cdf769eede6056d788be1c8366f0e028274ecebfda`
- PCB: `ff1c486d436f16d77287ca84c054532d1a3a3a195b5a8e90773e12478d56a5d7`

Result: **3 errors, 4 warnings**.
- Two schematic errors: SW21 B3F-1000 internally joined contacts 1+3 and 2+4 are each assigned across RESET_N and GND.
- One PCB error: SW21 custom footprint pad-to-land mapping is reversed for lands 2 and 3.
- Four warnings: H1–H4 are board-only mounting holes.
- Eleven stacked-track warnings remain cleared.
No electrical source was changed. Physical switch continuity and terminal orientation are still required before coordinated symbol, footprint and copper correction.

## Enclosure source and report reconciliation
Fresh SHA-256 from the separate PCBKit enclosure project:
- `board.kicad_sch`: `fa03841cb660ebbfe56d6220f3287d30bc4998961af4bae1a659331967e943a8`
- `board.kicad_pcb`: `dff3cb57e2b802e8406860777159d956a0a90a91e26515cee066771a7b2f798f`
- `authoritative_board.kicad_pcb`: same old hash `dff3cb57...`.

Both enclosure-project source files differ from the active authoritative electrical files above.

The saved enclosure `report.json` says `ok: true` and lists **28 checks**, while `build.json` says **ALL 28 CHECKS PASS**. The saved `manifest.json` and build log explicitly identify the process/material as **FDM/PETG**, not ASA. These old PETG checks cannot validate the current authoritative PCB or an ASA conversion.

The case project's Python environment cannot import `OCP` (`importlib.util.find_spec('OCP')` returns None). No fresh CAD build, ASA conversion, export or print was attempted.

This also means the older GitHub `enclosure/README.md` statement of 36 ASA checks is not evidence for the files currently present in the separate PCBKit case project. Preserve the historical README as a record; do not reuse its claim as current release verification until its source and generated artifacts are reconciled.

## Procurement and manufacturing
- No new exact 8 V DC, >=1 A, centre-positive 5.5 mm OD x 2.00 mm ID adapter was qualified. Continue with current-limited 8 V bench supply for first bring-up; do not substitute 2.1 or 2.5 mm plugs.
- Kingbright SC56-11EWA and Yuzu KAM pricing remains as recorded in the existing procurement addendum. The Yuzu Singapore shipping amount and final profile/legend/fit approval remain open.
- Binary purchasing workbook and CSV order/inventory records were not reconciled in this run. No BOM quantities, inventory ownership or order quantities changed.
- No orders, payments, checkout, quote uploads, fabrication submission or paid printing.

## Next gates
1. Obtain physical SW21 terminal continuity/orientation evidence; correct symbol, footprint and copper together.
2. Decide how H1–H4 are represented in the schematic/BOM or formally document mechanical-only treatment.
3. Refresh the GitHub KiCad archive and regenerate manufacturing outputs only after electrical correction.
4. Rebase both case-project source files, restore OCP, and regenerate ASA geometry and checks from the active PCB.
5. Reconcile workbook, BOM, order lists and inventory checklist against one verified source.
6. Complete first-article power, clock, UART, keypad, display, EEPROM, thermal and mechanical tests.

No production-ready claim is made.
