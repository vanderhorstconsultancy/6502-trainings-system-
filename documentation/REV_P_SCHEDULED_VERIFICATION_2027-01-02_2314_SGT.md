# Rev P scheduled verification — 2 January 2027, 23:14 SGT

## Source identity and current project
Reopened PCBKit project “6502 Hexadecimal Microcomputer Trainer — Single Board Rev P” and the separate enclosure project. GitHub `main` was checked first; latest prior commit was `e876304c3d8fcd955bb44edeafd714a05a6d437a`.

Active electrical source hashes are unchanged:
- `board.kicad_pcb`: `2fcd7493a73f66b056b4a8533d7c3fd1c31d3c19a64379705928dbab45b43b92`
- `board.kicad_sch`: `bf033066faba014465c290d1facb69e90345a60f03bc9e676d98d172c6c877a8`
- `DESIGN.md`: `1bfa577eeb32da6e957ad6269135affd5cb851862c93f89286f925083cdaa3ce`

No schematic, PCB, BOM, purchasing quantity or inventory value was changed.

## Fresh native PCBKit check
Ran `pcbkit check board.kicad_pcb board.kicad_sch --json` against the active source:
- 0 errors.
- 2 warnings: the parts-set footprint mismatch notice (35 retained manufacturer-drawing footprints) and the U8/C17 bypass-distance warning.
- Standard DRC coverage: 41/41 evaluated, zero unresolved.
- VIN_PROTECTED track-width coverage remains partial because its design current is unspecified.
- Component proximity coverage remains partial: 66 checks unresolved because component cards are missing; four proximity checks evaluated.
- The U8 supply-bypass relationship is explicitly present: U8 pin 14 to C17, net +5V. Prior measured C17-to-U8 distance was 6.8 mm and reported loop length 54.1 mm; this remains a layout review item.
- Pinout and supply-rating coverage remain incomplete as in the prior audit.

The check confirms the two-warning state, not full electrical qualification. No unverified layout edits were attempted.

## Enclosure outputs and geometry
The separate enclosure project’s current `enclosure/out/report.json` is successful with 28 checks passed and zero failed. Current build source-board hash matches the active PCB hash above. Current STEP exports exist:
- `enclosure/out/base.step`
- `enclosure/out/top.step`

The report confirms:
- Base is a single closed solid, 245.8 × 205.8 × 14.1 mm.
- Top is a single closed solid, 249.4 × 209.4 × 40.0 mm.
- Both fit the stated 256 × 256 × 256 mm printer envelope.
- The check includes 20 MX 1U keycap envelopes with a nominal 1 mm clearance around standard 18 mm caps.

Important limitation: the CAD check is a nominal envelope check, not a physical keycap fit or thermal test. The script and manifest specify PETG. The historical U10 thermal result has not been rerun on the current board and must not be treated as current evidence. Full print remains held pending thermal analysis and physical fit.

## Keycaps — current public source check
Yuzu’s live custom-keycap page confirms:
- US$1.10 per 1u for sets below 45u.
- A 20 × 1u custom set therefore has a US$22 base price.
- Custom production is made to order and takes up to nine working days; actual photo approval precedes dispatch.
- The FAQ confirms custom sets from 10 keys and describes KAM as a uniform-height profile.
- Current shipping guide says US$15 to most destinations; Singapore is usually under a week after dispatch, but exact destination shipping and any Singapore import charges must be confirmed at checkout.

Sources checked 2 January 2027:
- https://yuzukeycaps.com/custom-keycaps
- https://yuzukeycaps.com/faq
- https://yuzukeycaps.com/guides/orders/shipping

The nominal MX stem interface is already supported by the CHERRY MX2A-11NW switch evidence in the previous report. The CAD envelope does not prove actual cap underside, profile height, legend layout, switch/plate alignment or lid clearance. Do not order until artwork and physical fit are approved.

## Adapter and purchasing status
AMPUL AM4262 remains a nominal candidate recorded in the prior report at €5.86 excluding VAT, listed in stock, 8 V DC / 1 A, centre-positive 5.5 × 2.1 mm. This run did not independently retrieve a fresh AMPUL page response; therefore price and stock are carried forward as the last checked supplier evidence, not claimed as newly confirmed today. Loaded regulation, ripple/noise, safety/compliance documentation and Singapore landed cost remain unqualified. Use a current-limited 8.0 V bench supply for first power-up.

The prior verified factory package/BOM reconciliation remains the latest evidence: 112 references, 81 grouped BOM lines, zero automated placement rows, 45 references without assembly codes and nine zero-stock references (R3 and DS1–DS8). This run did not regenerate the factory package or change the workbook because no new verified sourcing data was obtained. Complete landed project cost below S$250 remains unproven.

## Release disposition
**BARE-BOARD PROTOTYPE CANDIDATE — FULL ASSEMBLY AND ENCLOSURE HOLD.**

Open gates:
1. Define VIN_PROTECTED design current and finish current-dependent track-width verification.
2. Review U8/C17 bypass placement and the 35 parts-set footprint differences.
3. Complete missing component-card, pinout and supply-rating evidence.
4. Resolve 45 factory assembly-code gaps and nine zero-stock entries for hand assembly.
5. Qualify the adapter electrically and confirm Singapore landed cost.
6. Approve exact 20-key artwork and validate actual keycap/enclosure fit.
7. Rerun current-board enclosure thermal analysis and perform physical fit/temperature checks.
8. Reconcile all landed prototype costs against the strict S$250 ceiling.

No orders, payments, supplier contact, factory submission, printing or irreversible changes occurred.
