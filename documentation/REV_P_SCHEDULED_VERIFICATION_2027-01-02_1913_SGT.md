# Rev P scheduled verification — 2 January 2027, 19:13 SGT

## Scope and source identity

Reopened the active PCBKit Single Board Rev P project and the enclosure project before checking current outputs. GitHub `main` was checked first; its latest prior commit was `34ddbefa89d08b2d1afac4c798b40085e6057c01`.

Active electrical source SHA-256:
- `board.kicad_pcb`: `2fcd7493a73f66b056b4a8533d7c3fd1c31d3c19a64379705928dbab45b43b92`
- `board.kicad_sch`: `bf033066faba014465c290d1facb69e90345a60f03bc9e676d98d172c6c877a8`
- `DESIGN.md`: `1bfa577eeb32da6e957ad6269135affd5cb851862c93f89286f925083cdaa3ce`

No electrical source, BOM quantity, order quantity or inventory value was changed.

## Fresh electrical checks

KiCad 10.0.9 command-line checks:
- PCB DRC: exit 0; 0 violations, 0 unconnected pads, 0 footprint errors.
- Schematic ERC: exit 0; 0 electrical errors, 23 warnings. The warnings are custom `parts` symbol/footprint library links not enabled in the current CLI configuration. Project-local `sym-lib-table` and `fp-lib-table` do contain the `parts` entries; configure and verify the workstation library environment before treating this as a clean workstation sign-off.

PCBKit native check:
- 0 errors, 2 warnings, no blocks.
- Warning 1: 35 board footprints differ from the PCBKit parts-set footprints. The check describes these board footprints as retained manufacturer-drawing footprints with 3D bodies; this is a parts-set consistency warning, not a DRC short/open.
- Warning 2: U8 supply bypass C17 is 6.8 mm from U8.14; reported return distance is 22.0 mm and loop length 54.1 mm. This is an actual decoupling-layout review item; no reroute was attempted in this run.
- Standard DRC coverage: 41/41 evaluated, zero unresolved.
- Current-dependent track-width coverage: partial; +5V_REG evaluated, VIN_PROTECTED is unresolved because its design current is not specified.
- Proximity coverage: partial; 66 component-card checks unresolved due to missing cards (four checks evaluated).
- Pinout coverage: partial; 3/76 evaluated, 73 unresolved.
- Supply-rating coverage: partial; 5/17 evaluated, 12 unresolved.

The missing current requirement and incomplete evidence are not silently treated as passes.

## Bare-board manufacturing output

PCBKit factory status reports the package as current for the active board. The actual archive was hashed in this run:
- `build/factory/board/gerbers.zip`: SHA-256 `cbbe713ac700a28a1e6c6a70acfad256c4a37b13dc44ad0f9395f1b1abca055c`
- ZIP contains 12 Gerber/drill/job files and passes integrity checks.
- 2-layer, 1.6 mm board.
- BOM: 112 references in 81 grouped lines.
- Placement CSV: header only, zero placement rows. All 112 components are through-hole and require hand soldering.
- 45 references lack factory assembly codes.
- Nine zero-stock catalogue references: R3 and DS1–DS8.

This is a bare-board prototype candidate, not an assembled-PCBA package. No factory quote or submission was made.

## Purchasing workbook reconciliation

The canonical workbook `release/05_purchasing/6502_RevP_Order_and_Inventory_CANONICAL_2027-01-01_J1_FIXED.xlsx` opens successfully and has seven sheets:
- Current PCB BOM
- Mouser Search
- Other Suppliers
- Inventory Check
- Read Me
- Assembly Socket BOM
- Reconciliation Log

Its Current PCB BOM contains 112 per-reference rows covering the 112 active BOM references. Existing Other Suppliers entries already record the 20 switches, 20 custom keycaps and adapter candidate. No workbook or CSV purchasing edits were justified by this verification.

## Adapter — current public listing

AMPUL AM4262 remains a nominally compatible candidate:
- €5.86 excluding VAT; listed in stock on the current product page.
- 8 V DC, 1 A, 8 W; centre-positive 5.5 × 2.1 mm plug; 1 m cable; IP22.
- Its nominal connector standard matches the active Same Sky PJ-202AH.
- Loaded regulation, ripple/noise, sufficient safety/compliance evidence and Singapore landed cost are not established.

Keep first power-up on a current-limited 8.0 V bench supply. Do not treat the adapter as qualified or ordered.
Source: https://ampul.eu/en/plug-in-power-adapters/3857-power-supply-socket-8v-1a-55x21mm

## Keycaps — new compatibility confirmation

The active BOM uses 20 CHERRY MX2A-11NW PCB-mount MX keyswitches (SW1–SW20). CHERRY's current MX2A datasheet identifies MX2A-11NW as the 5-pin PCB-mount variant; the product family uses the MX stem. Mouser Singapore also identifies MX2A-11NW as a PCB-mount mechanical keyswitch.
Yuzu's current FAQ documents KAM as an MX-compatible profile and says custom sets can be made from 10 keys. Its custom pricing is US$1.10 per 1u below 45u, so 20 × 1u = US$22. Its shipping guide lists US$15 to most countries and says Singapore usually receives parcels in under a week after dispatch; production can take up to nine working days. Indicative total is US$37 before any Singapore import/local charges.

This verifies the nominal MX stem interface and the 20-key custom-order quantity, but not exact artwork, keycap top profile clearance in the enclosure, colour proof or checkout/import total. Do not order before the actual 20-key proof and physical clearance are approved.
Sources:
- https://www.cherry.de/fileadmin/media/Industrial/Switch/MX_BLACK/Data_sheet_MX2A_Black.pdf
- https://www.mouser.sg/en/ProductDetail/CHERRY/MX2A-11NW
- https://yuzukeycaps.com/custom-keycaps
- https://yuzukeycaps.com/faq
- https://yuzukeycaps.com/guides/orders/shipping

## Enclosure

The separate enclosure project's current `enclosure/out/report.json` reports `ok: true` and 28/28 geometry checks. Current source board and schematic hashes match the active electrical project. Current STEP exports exist:
- `enclosure/out/base.step`: SHA-256 `0ff75f735f4ad6df1f2d71a411bd6158d09096e7b92cc89860545306a1ce3278`
- `enclosure/out/top.step`: SHA-256 `b585441e52fb18de9bc653cb82536efea2d4a654d752620d021fcbaa9334f109`

The manifest specifies PETG. The prior still-air thermal model warning (U10 board hotspot 91.8 °C at 50 °C ambient, above the 85 °C model limit) was not rerun against the current J1-synchronized board. It remains an open risk, not a current-board thermal result. Do not print the full enclosure until the thermal model is rerun, PETG/ASA notes are reconciled, and physical fit/thermal checks are completed.

## Release disposition

**BARE-BOARD PROTOTYPE CANDIDATE — FULL ASSEMBLY AND ENCLOSURE HOLD.**

Open gates:
1. Define VIN_PROTECTED design current and complete current-dependent track-width review.
2. Resolve the U8/C17 bypass distance and review the 35 parts-set footprint differences.
3. Configure custom KiCad libraries and clear the 23 ERC library warnings.
4. Complete missing pinout, component-card and supply-rating evidence.
5. Source/qualify the 45 assembly-code gaps and nine zero-stock items for hand assembly.
6. Qualify adapter output and Singapore landed cost.
7. Approve the exact 20-key artwork/proof and enclosure clearance.
8. Rerun enclosure thermal analysis and physically validate fit/temperature.
9. Prove the complete first-prototype landed total remains below S$250.

No orders, payments, supplier contact, factory submission, printing or irreversible changes occurred.
