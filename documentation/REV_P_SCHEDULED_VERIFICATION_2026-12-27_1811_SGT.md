# Rev P scheduled verification — 27 December 2026, 18:11 SGT

## Starting state reviewed

- GitHub repository: `vanderhorstconsultancy/6502-trainings-system-`, branch `main`; starting head `8e9d14c6045a6910f407cc60f13c54dabd709b7a`.
- Active electrical PCBKit project: `pvooy7m2oxmlqdp6v`; saved goal/waiting status read.
- Enclosure PCBKit project: `pd3g6keqbojt7i36j`; saved goal/waiting status read.
- No electrical source was changed.

## Active source hashes and native checks

- PCB: `b3192b4f94b8a2668e24fae9b9d55e2ff1f2d84f5d1ee61320d606884d0c42d1`.
- Schematic: `bf033066faba014465c290d1facb69e90345a60f03bc9e676d98d172c6c877a8`.
- DESIGN.md: `b677a7334068ff9997dbfb5cfcf7edcb28415aae65fd669aca5ee5d7657bf580`.
- Fresh `pcbkit check board.kicad_pcb board.kicad_sch`: one PCB design error, zero PCB warnings; schematic zero errors and zero warnings. The one error is J1's lead-hole fit. The 68 parts-set coverage notices remain non-DRC notices.

## J1 — exact reference footprint aligned

The PCBKit parts set supplies `pcbkit:BarrelJack_CUI_PJ-202AH_Horizontal`. `pcbkit parts show pj_202ah --footprint` and `pcbkit parts measure pcbkit:BarrelJack_CUI_PJ-202AH_Horizontal` were used to inspect its native footprint:

| Pad | Copper land | Plated oval hole |
|---|---:|---:|
| 1 | 4.50 × 2.00 mm | 3.50 × 1.00 mm |
| 2 | 4.00 × 2.00 mm | 3.00 × 1.00 mm |
| 3 | 2.00 × 4.00 mm | 1.00 × 3.00 mm |

A temporary placement/orientation test found that rotation 90° and translation aligning pad 1 to (225.000, 175.000) mm gives the exact existing centres: pad 2 (219.000, 175.000) mm and pad 3 (222.000, 179.700) mm. Thus the reference footprint's terminal pattern aligns with the existing J1 locations; the current footprint's hole geometry is undersized.

## Scratch-only DRC

The reference footprint was substituted in a disposable board copy only, with the original pad nets retained. KiCad DRC found 16 hard errors:
- 6 solder-mask bridges;
- 1 VIN_RAW-to-GND short;
- 5 copper-clearance violations;
- 4 hole-clearance violations.

The most direct conflict is an existing B.Cu VIN_RAW track adjacent to J1 pad 2. Larger reference lands/slots also collide with current copper-zone clearances around J1. There were 115 CLI library-resolution warnings due to the isolated command-line configuration; these are separate from the 16 hard errors.

**Do not promote the scratch board.** The next J1 task is a controlled local copper reroute/zone-clearance and mask review, followed by full DRC and physical connector insertion verification. No active PCB source was modified.

## Enclosure

The separate enclosure project's `enclosure/out_active_20261227/manifest.json` and `report.json` were reread. PETG CAD report remains `ok: true`, 28 checks, zero failed findings; manifest board hash matches the active PCB. No physical print/fit, strength, connector insertion or thermal testing was performed. The modelled U10 hotspot of 91.8 °C at 50 °C ambient remains a thermal risk. PETG versus the older ASA release archive remains unresolved.

## Procurement and manufacturing

No new verified supplier price evidence justified changing BOM quantities or supplier rows. AMPUL AM4262 remains a nominal, electrically unqualified adapter candidate. Yuzu remains an exact-layout unquoted custom-keycap option. Existing external distributor routes for R3 and DS1–DS8 remain distinct from JLCPCB zero-stock flags. Workbook/BOM/order/inventory reconciliation, 69 placement previews, stale KiCad archive refresh, Y2 physical verification, adapter qualification, keycap artwork proof and physical enclosure/thermal tests remain open.

## Disposition

**ENGINEERING CANDIDATE — FABRICATION HOLD.** No purchase, payment, supplier contact, factory quote/upload, manufacturing submission, printing, workbook edit, BOM quantity change, Gerber release or active electrical source change was made.
