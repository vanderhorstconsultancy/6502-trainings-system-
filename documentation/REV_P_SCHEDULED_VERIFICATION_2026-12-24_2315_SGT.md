# Rev P scheduled verification — 24 December 2026, 23:15 SGT

## Scope and source identity

Reopened the authoritative PCBKit project, `pvooy7m2oxmlqdp6v`, and re-read GitHub `main` before work. GitHub HEAD at start of run: `79c4ee0831ab6c52a932f29df60fe16d57c2281b`.

Active PCBKit root source hashes:
- `board.kicad_sch`: `05e2f122ebe6eba134ada10c132b145ec6fd07dd3119cbcad928a12cb5b5fd5b`
- `board.kicad_pcb`: `4eaaace22a321bbe30ee69dd5a4a62bd7e5b4d2112c8d7f6041a17a2cf00e99c`

Fresh `pcbkit check board.kicad_sch board.kicad_pcb --json --all` completed successfully: **0 errors, 4 warnings**. The four warnings are the intentional board-only mounting holes H1–H4. Schematic semantic findings: 0. No schematic or PCB source was edited. Existing SW21 external-reset arrangement and 0.25 mm clearance requirement remain unchanged; this run did not independently rerun a portable workstation DRC.

## Fresh local-only manufacturing export

Generated a new factory package in `audit_20261224_2315/factory/` without `--quote`. No files were submitted to JLCPCB and no external service received the board.

- Factory BOM: 81 grouped rows representing 112 electrical references.
- Factory BOM rows without LCSC number: **38**.
- Through-hole-inclusive placement export: **116 unique references** (112 electrical + H1–H4).
- C14, C31 and C32 are present in this fresh 116-row export; the older committed 109-row `PICKPLACE_ALL_FRONT.csv` is still incomplete.
- PCBKit transformed 42 placements to the factory's own footprint positions; **74 remain at their KiCad footprint positions for visual review**.
- Factory check exit status: 1, blocked because H1–H4 are present on the PCB but absent from the electrical BOM. This is an expected mechanical/electrical BOM separation issue, not evidence that the assembly package is ready.
- The factory log also marks components with no LCSC number as not fitted. This includes the user-owned Y2 oscillator. It must remain outside purchasing totals, but the assembly process must explicitly handle its user-supplied fitting or exclusion.
- Factory package includes 12 generated Gerber/drill/job files in the ZIP. This is a local candidate only; it has not been visually reviewed or released.

The 74 untransformed placements include no-code THT parts and parts with codes whose factory-footprint transform needs review. Do not assume all 74 are errors; inspect each in the factory preview before approving positions. No candidate placement or BOM was promoted over the committed manufacturing files.

## Enclosure

Rechecked project `pd3g6keqbojt7i36j`. Enclosure PCB and `authoritative_board.kicad_pcb` both hash to `dff3cb57e2b802e8406860777159d956a0a90a91e26515cee066771a7b2f798f`, different from active PCB hash above. Python modules OCP and CadQuery are both unavailable in the current enclosure sandbox. Saved STEP/GLB outputs remain historical and are not qualified against the active PCB. No enclosure rebuild or output promotion was attempted.

## Procurement refresh

A new public search for current Element14 Singapore SC56-11EWA price/stock did not return the exact product listing, so no new price or stock observation is asserted for this run. The latest product-page snapshot recorded in the prior 22:12 audit remains a dated planning reference only: 430 shown in stock; S$2.8885 incl GST at 1+ and S$2.3653 incl GST at 10+, before delivery. Recheck the exact [Element14 product page](https://sg.element14.com/kingbright/sc56-11ewa/display-seven-segment-19-05mm/dp/1142441) before ordering.

The [Yuzu custom keycap page](https://yuzukeycaps.com/custom-keycaps) remains the candidate source; 20 × 1U at US$1.10 each (US$22 base) is the last recorded price, not a newly confirmed checkout quote. Final KAM profile, exact legend proof, MX-stem fit, case clearance and Singapore delivered cost remain open.

No exact regulated 8 V DC, ≥1 A, centre-positive supply with the required 5.5 × 2.00 mm plug was established. Do not substitute 2.1 or 2.5 mm plugs. Continue current-limited bench-supply bring-up.

## Release disposition

**HOLD — first-prototype engineering candidate only; not approved for fabrication or production.**

Next gates:
1. Visually inspect all 74 untransformed placement entries and the four mechanical-hole positions.
2. Define a factory-safe treatment for H1–H4 and user-owned Y2 without corrupting the electrical BOM.
3. Resolve 38 grouped BOM rows lacking LCSC codes and verify current stock/alternatives for all fitted parts.
4. Rebase and revalidate the enclosure against the active PCB.
5. Reconcile the purchasing workbook and inventory checklist from the verified reference-level BOM.
6. Complete first-article power, thermal, clock, UART, display, keypad and EEPROM tests.

No schematic/PCB edits, BOM quantity changes, order-list changes, workbook or inventory updates, purchases, payments, quote uploads or fabrication submissions were made in this run.
