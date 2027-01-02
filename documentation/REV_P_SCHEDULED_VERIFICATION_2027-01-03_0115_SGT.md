# Rev P scheduled verification — 3 January 2027, 01:15 SGT

## Source identity and native check
Reopened PCBKit project `pvooy7m2oxmlqdp6v` (Single Board Rev P) and the separate enclosure project. GitHub `main` was at `a880a18e4353e830300ad3903d4763a0cad9d329` before this run.

Active electrical source hashes are unchanged:
- `board.kicad_pcb`: `2fcd7493a73f66b056b4a8533d7c3fd1c31d3c19a64379705928dbab45b43b92`
- `board.kicad_sch`: `bf033066faba014465c290d1facb69e90345a60f03bc9e676d98d172c6c877a8`
- `DESIGN.md`: `1bfa577eeb32da6e957ad6269135affd5cb851862c93f89286f925083cdaa3ce`

Fresh `pcbkit check board.kicad_pcb board.kicad_sch --json`:
- 0 errors.
- 2 warnings: U8/C17 bypass-distance warning and 35 parts-set footprint differences.
- Standard DRC: 41/41 evaluated, zero unresolved.
- VIN_PROTECTED automatic track-width coverage remains partial because its current is not declared in the parts/check metadata.
- Component proximity coverage remains partial: 4 evaluated and 66 unresolved due to missing component cards. U8 pin 14 to C17 remains a named +5V supply-bypass relationship.

No schematic or PCB edits were made.

## New VIN_PROTECTED copper analysis
The design notes contain a 192 mA modelled input-current estimate for the 8 V external-input case and a 400 mA conservative initial full-board bench-test ceiling. These are different quantities; the 400 mA figure is a test ceiling, not a measured operating current.

Ran the native copper solver on the active board for both explicit scenarios, D1 pin 1 to U10 pin 1:
- At 192 mA: 2.46 mV calculated drop; 12.8 mΩ path resistance; 472 µW copper loss.
- At the 400 mA bench-test ceiling: 5.12 mV calculated drop; 12.8 mΩ path resistance; 2.05 mW copper loss.
- The narrowest segment is 0.8 mm B.Cu over 21 mm. The solver's IPC-2221 long-track width estimate at 400 mA is 0.0849 mm under its stated assumptions.

This provides a useful quantitative check of the active VIN_PROTECTED path at the documented bench ceiling. It does **not** close the automatic coverage item: the current remains absent from the design/check metadata, the result is a model rather than a physical measurement, and it does not qualify the upstream connector, fuse, diode, regulator, thermal behaviour or all other current paths. Preserve the 400 mA bench supply limit for staged first power-up; do not raise it merely because this copper path calculation has margin.

## J1 mating terminology — corrected interpretation
Same Sky PJ-202AH has a Ø2.0 mm internal centre contact, while distributor mating classification specifies the common 5.5 mm OD × 2.1 mm ID barrel-plug standard. The 2.0 mm value describes the jack's centre contact, not the nominal plug ID. AMPUL AM4262's 5.5 × 2.1 mm centre-positive plug is therefore nominally the correct mating size for PJ-202AH. This resolves contradictory older release-note wording that called for a 5.5 × 2.00 mm plug. It does not qualify the adapter's loaded regulation, ripple/noise, safety documentation or Singapore landed cost, nor does it replace a physical insertion check.

Fresh public listing: AMPUL AM4262 €5.86 excluding VAT, marked in stock, 8 V DC / 1 A, centre-positive, 1 m cable, IP22. The listing shows shipping from €2.05 to some destinations but does not establish Singapore delivery cost. Do not treat that as a Singapore landed quote.

## Keycaps and purchasing
Yuzu's current official custom page gives US$1.10 per 1U for orders below 45U; 20 × 1U is US$22 base. Its shipping guide says US$15 to most countries and Singapore usually under a week after dispatch; exact checkout shipping and Singapore import charges remain unconfirmed. Production is up to nine working days, with photo approval before custom orders ship. KAM is still a candidate profile, not a final fit approval.

No BOM quantities, ownership/inventory quantities, purchasing records or workbook cells were changed. Existing factory package remains 112 fitted references / 81 grouped BOM lines; 45 references lack factory assembly codes and nine catalogue entries are zero-stock (R3 and DS1–DS8). Placement files are not a populated turnkey PCBA release. Full landed cost below S$250 remains unproven.

## Enclosure and release boundary
The separate enclosure project's last verified CAD report remains 28/28 geometry checks. This is not a fresh thermal or physical test. The historical U10 hotspot is not current-board thermal evidence. Full enclosure print remains held pending a current-board thermal run and physical fit/temperature testing. Current enclosure script/manifest material and older notes must remain reconciled before printing.

**Disposition: BARE-BOARD PROTOTYPE CANDIDATE — FULL ASSEMBLY AND ENCLOSURE HOLD.**

Open gates: declare VIN_PROTECTED design/check current; review U8/C17 bypass; resolve missing component cards, pinout and supply-rating evidence; resolve 45 assembly-code gaps and nine zero-stock entries; qualify adapter and Singapore landed cost; approve 20-key legends and physical fit; rerun current-board enclosure thermal analysis; prove the complete S$250 budget.

No orders, payments, supplier contact, factory submission, printing or irreversible changes occurred.
