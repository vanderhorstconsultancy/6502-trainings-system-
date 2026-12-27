# Rev P scheduled verification — 27 December 2026, 16:11 SGT

## Starting state and sources

- GitHub repository `vanderhorstconsultancy/6502-trainings-system-`, branch `main`, was reviewed before this run. Starting head: `3862f18c3450ed092ba59b67b744569b080dbe81`.
- PCBKit active electrical project: `pvooy7m2oxmlqdp6v` (Single Board Rev P).
- PCBKit enclosure project: `pd3g6keqbojt7i36j`.
- Read both PCBKit saved statuses before running checks.
- Active electrical source SHA-256, recomputed from the project root:
  - `board.kicad_pcb`: `b3192b4f94b8a2668e24fae9b9d55e2ff1f2d84f5d1ee61320d606884d0c42d1`
  - `board.kicad_sch`: `bf033066faba014465c290d1facb69e90345a60f03bc9e676d98d172c6c877a8`
  - `DESIGN.md`: `b677a7334068ff9997dbfb5cfcf7edcb28415aae65fd669aca5ee5d7657bf580`
- No electrical source was modified.

## Fresh native PCBKit check

Ran `pcbkit check board.kicad_sch board.kicad_pcb --json --all` against the explicit active root files.

- Exit code 1, exactly **one design error**, zero design warnings.
- The single error is J1 footprint hole geometry. PCBKit reports lead 1 diagonal envelope 3.01 mm against a 1.60 × 1.00 mm current hole, where the part lead envelope is 3.50 × 1.00 mm; leads 2 and 3 have 2.52/2.53 mm diagonal envelopes against 1.60 × 1.00 mm holes, versus 3.00 × 1.00 mm part envelopes.
- The schematic electrical check returned zero errors and zero warnings.
- The native checker recommends `pcbkit:BarrelJack_CUI_PJ-202AH_Horizontal`. Do not blindly substitute: a prior temporary replacement created 17 DRC findings, including electrical/copper-clearance concerns. The active board remains unchanged.

## Fresh through-hole factory preflight

Ran `pcbkit factory board.kicad_pcb --through-hole -o <temporary-folder> --json`. This was local-only; no quote, upload, order or spend.

- Exit code 1 because the board check still finds the J1 hole mismatch.
- Gerber archive freshly generated: **747,526 bytes**.
- The archive contains 12 named fabrication/drill/job entries: front/back copper, solder mask, paste, silkscreen, Edge.Cuts, NPTH drill, PTH drill and the Gerber job file.
- BOM: **81 grouped rows / 112 component quantity**.
- Placement file: **112 component records**; 43 are transformed/oriented using factory footprint data and 69 remain pass-through placements requiring factory-preview inspection.
- H1–H4 are intentionally excluded from assembly BOM and placement.
- 46 groups have no factory/LCSC number. This is not equivalent to 46 missing manual purchases: the set includes user-owned and hand-sourced components. Classify individually.
- Factory stock flags remain: R3 (C1371014) and DS1–DS8 (C6671987) at zero. Existing purchasing records specify external distributor routes for the exact current MPNs; retain them for manual sourcing rather than substituting solely to satisfy JLCPCB library stock.

The 747,526-byte archive size is this run's fresh local output. The temporary output was not copied into the release tree or committed as a manufacturing artifact because J1 blocks the package and 69 placement records still require preview.

## J1 manufacturer evidence

The current [Same Sky PJ-202AH datasheet](https://www.sameskydevices.com/product/resource/pj-202ah.pdf) (revision 1.05, dated 24 July 2025) confirms:
- right-angle, kinked-terminal, through-hole DC jack;
- actual centre contact Ø2.00 mm and nominal mating convention 5.5 × 2.1 mm;
- 5 A / 24 V rating;
- manufacturer recommended PCB layout shown on page 2.

The active board's measured pad centres/orientation were recorded in the prior 15:19 audit and remain unchanged. The problem is the current plated-hole/land pattern, not a reason to change the connector MPN. Obtain the native manufacturer footprint/3D CAD and overlay it, or inspect a physical sample, before redesigning lands. Then check copper, mask, drill and mechanical fit together.

## Enclosure recheck

Re-read `enclosure/out_active_20261227/manifest.json` and `report.json` in the separate enclosure project.

- Manifest material: PETG.
- Board envelope: 240 × 200 × 1.6 mm.
- Base and top STEP, GLB and STL; two 3MF print plates; manifest and report are present.
- Base print size 245.8 × 205.8 × 14.1 mm; top 249.4 × 209.4 × 40.0 mm. Both fit the declared 256 × 256 × 256 mm printer envelope.
- Report says `ok: true`; 28 checks, no failed findings.
- CAD checks include ZIF lever access, all eight display sight lines, barrel-plug/cable approach, standard 18 mm 1U keycap envelope and four M3 heat-set inserts.
- These are CAD results only. Physical print, actual connector/plug fit, custom keycap proof/fit, strength and thermal tests remain open. PETG versus older ASA release archive is not resolved.

## Current public supplier evidence checked this run

- [Same Sky PJ-202AH datasheet](https://www.sameskydevices.com/product/resource/pj-202ah.pdf): official current mechanical/electrical source. [DigiKey Singapore PJ-202AH listing](https://www.digikey.sg/en/products/detail/same-sky-formerly-cui-devices/PJ-202AH/408450) identifies CP-202AH-ND and a 17-week standard lead-time snapshot. Earlier recorded price/stock snapshots are not reserved; no new reliable price was surfaced in this run.
- [JLCPCB PJ-202AH listing C7435395](https://jlcpcb.com/partdetail/CUI-PJ202AH/C7435395) still shows the exact MPN and a parts-library stock snapshot. Its own notice says parts bought into the JLCPCB library are for PCBA orders and cannot be shipped separately.
- [Yuzu custom keycap pricing](https://yuzukeycaps.com/custom-keycaps), checked 27 December 2026: below 45u is US$1.10/u, so 20 × 1U = **US$22 base**. The page confirms customizable legends/profile/colours, made-to-order production up to nine working days and photo approval before dispatch. Shipping is destination-specific; do not treat the older US$15 estimate as a confirmed Singapore checkout total. The 20 legends remain 0–9, A–F, R, G, S, X. Exact KAM configuration/proof, MX cross-stem and installed clearance still require approval.
- AMPUL AM4262 remains only a nominal 8 V / 1 A, centre-positive, 5.5 × 2.1 mm candidate based on the previously recorded listing. This run did not establish fresh price, regulation tolerance, ripple/noise, safety documentation or Singapore landed cost. Do not mark it qualified.

## Procurement and release consistency

- Re-fetched `manufacturing/PROCUREMENT_ADDENDUM.csv`: current entries retain J1 HOLD, AMPUL adapter candidate, Yuzu custom caps provisional, and external distributor routes for SC56-11EWA displays and Yageo R3.
- Re-fetched `purchasing/6502_RevP_Order_and_Inventory.xlsx`: it exists on `main`; blob SHA `deb84f7c74b09a8c5cf0ab2bf2c8d4861125a0f0`. This run did not decode or edit it, and did not claim workbook/BOM/order/inventory reconciliation.
- The stale KiCad source archive was not refreshed. No Gerber, BOM, positions, workbook, order list, inventory quantities or active electrical files were changed.

## Disposition

**ENGINEERING CANDIDATE — FABRICATION HOLD.** Immediate blocker remains J1's unqualified plated-hole/land geometry. Additional blockers: 69 placement previews, configured-library KiCad DRC/ERC sign-off, stale KiCad archive, workbook/release-copy reconciliation, exact Y2 marking/output verification, adapter qualification, keycap proof/fit, and physical enclosure/thermal testing.

No purchases, payments, supplier contact, factory quote/upload, manufacturing submission or printing were made.
