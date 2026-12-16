# Rev P active-board and enclosure recheck — 16 Dec 2026, 17:19 SGT

## Scope and source
- Reopened PCBKit project `pvooy7m2oxmlqdp6v`, “6502 Hexadecimal Microcomputer Trainer — Single Board Rev P”.
- Explicitly selected the authoritative root files: `board.kicad_pcb`, `board.kicad_sch`, and root enclosure definition. The project contains 148 PCB files, including trials and archives; implicit board selection is unsafe.
- Reviewed GitHub `main` at prior head `f127300e6a1442e2c24a0cd4a56c86ef3187b6d3`, plus `REV_P_STATUS.md`, `manufacturing/RELEASE_STATUS.md`, and `purchasing/README.md`.

## Fresh results
- Active PCB: 240.0 × 200.0 mm, 1.6 mm; four M3 mounting holes at (6,6), (229,6), (6,194), (229,194), diameter 3.2 mm.
- Direct KiCad CLI rerun wrote `board-erc.rpt` and `board-drc.rpt`: schematic reports 23 violations; board reports 22 warnings/violations and zero unconnected items. The DRC process exceeded the host's 20-second command limit after writing its report. Do not describe this run as clean or equate these findings with proven electrical defects; inspect the detailed reports and resolve the local custom-library warning configuration before sign-off.
- PCBKit `check` endpoint was retried but the project host returned “Your computer went away”; no successful PCBKit comparison result in this run.
- Fresh explicit enclosure check against `board.kicad_pcb`: **ALL 36 CHECKS PASS**. Base 245.7 × 205.7 × 14.1 mm; top 250.0 × 210.0 × 40.0 mm; both fit 256 mm printer envelope. 10 placed parts against 135 board solids: 0.0000 mm³ largest overlap; 13 near pairs also 0.0000 mm³ overlap. Minimum top-to-Aavid 523002B00000G heatsink gap 2.50 mm. Display sightlines, ZIF lever, connectors, barrel-plug body/cable envelope, 1U 18 mm keycap clearance, M3 inserts and M3×8 screws all pass CAD checks. This is a CAD check, not physical fit, strength, thermal or print validation.

## Sourcing review
- Power target remains regulated 8 V DC, ≥1 A, centre-positive, 5.5 mm OD / 2.0 mm ID plug for CUI PJ-102A. Current Singapore RS adapter catalogue search showed common 5.5×2.1 mm options (e.g. 12 V/1 A at S$19.09 ex-GST), not a qualified 8 V / 2.0 mm solution. Unicell safety-marked examples found in this search use 5.5×2.5 mm plugs and incorrect output voltages. No adapter approved. Do not substitute 2.1 or 2.5 mm plugs. Singapore's Consumer Product Safety Office lists AC adaptors as controlled goods subject to applicable safety standards; verify the exact model's Safety Mark/registration before use.
- Krome custom cap listings and historical prices are not a confirmed order quotation. Keep the required 20 legends exactly `0–9, A–F, R, G, S, X`; obtain a complete 1U keycap proof, profile/stem confirmation, and Singapore shipping quote before updating order totals.
- U5 DIP-24 socket remains open: exact tail diameter/tolerance against the PCB's 0.80 mm finished drill and a sensible low-quantity source/price are still required.

## Cross-file / release disposition
- No BOM, CSV order list, inventory checklist, workbook, schematic, PCB, enclosure source or release package was changed. The project/release records contain older dated snapshots and known unresolved procurement/thermal/PDN issues; no unverified price or candidate has been promoted into purchasing authority.
- Existing documented risks remain: 46/112 placement codes unresolved for turnkey assembly; thermal model concern around U10/7805 and +5 V PDN at MAX7219 require physical measurement; factory placement/rotation preview, enclosure print/fit/strength, clocks/UART/keypad/display/EEPROM tests remain outstanding.
- Disposition: controlled first-prototype engineering candidate only; not manufacturing-approved. No orders, payments, supplier commitments or irreversible external actions.
