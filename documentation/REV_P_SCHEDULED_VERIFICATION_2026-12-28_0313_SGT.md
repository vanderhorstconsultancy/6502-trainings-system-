# Rev P scheduled verification — 28 December 2026, 03:13 SGT

## Scope and starting state
Reopened PCBKit projects before work:
- Active electrical source: `pvooy7m2oxmlqdp6v` — Single Board Rev P.
- Enclosure project: `pd3g6keqbojt7i36j`.
- Separate TTL 0.20 mm release-candidate project: `pznub46agzekyzja2` (no saved status was present; it was not promoted or modified).
- GitHub `main` starting head: `f3ab526eba4339fc1c250c5d10adbf64a3eb42e6`.

## Active schematic and PCB
The active electrical root files are unchanged:
- PCB SHA-256: `b3192b4f94b8a2668e24fae9b9d55e2ff1f2d84f5d1ee61320d606884d0c42d1`
- Schematic SHA-256: `bf033066faba014465c290d1facb69e90345a60f03bc9e676d98d172c6c877a8`
- DESIGN.md SHA-256: `b677a7334068ff9997dbfb5cfcf7edcb28415aae65fd669aca5ee5d7657bf580`

A fresh `pcbkit check board.kicad_pcb board.kicad_sch --json --all` found:
- PCB: 1 design error, 0 warnings. The sole error is J1 PJ-202AH terminal lead/hole mismatch.
- Schematic electrical check: 0 errors, 0 warnings.
- Parts-set coverage: 68 notices; these are sourcing/library coverage notices, not 68 electrical errors.
No active electrical source was changed.

## Local through-hole factory preflight
Ran `pcbkit factory board.kicad_pcb --through-hole --json` locally only. It exited 1 and explicitly blocks release because of the J1 hole mismatch. It generated local preview artifacts only:
- 2-layer, 1.6 mm board; Gerber ZIP lists copper, mask, paste, silkscreen, outline, PTH/NPTH drill and job files.
- BOM: 112 physical parts grouped into 81 kinds.
- Placement file: 112 entries; 43 factory-footprint orientations were auto-oriented, while 69 placements require review in the factory preview.
- 46 BOM groups have no factory/LCSC number and will not be factory-fitted by that route. This is not equivalent to 46 unpurchased parts: several have separate/manual sourcing.
- Factory stock blockers: R3 (C1371014) and DS1–DS8 (C6671987) are currently shown at zero in the factory parts library. The procurement addendum has separate external distributor routes for these exact existing MPNs; do not substitute on the basis of the factory-library stock flag alone.
- Four intentional PCB-only mounting holes H1–H4 are omitted from the assembly BOM/placement file.
No factory upload, quote request or manufacturing submission was made. The local Gerber ZIP is not a released fabrication package.

## Enclosure source/manifest reconciliation
The enclosure project has two output generations:
- `enclosure/out_active_20261227/manifest.json` references board SHA-256 `b3192b4f94b8a2668e24fae9b9d55e2ff1f2d84f5d1ee61320d606884d0c42d1`, exactly matching the active electrical PCB. Its report records 28 passed checks and 0 failed.
- The older default `enclosure/out/manifest.json` references `dff3cb57e2b802e8406860777159d956a0a90a91e26515cee066771a7b2f798f`, which does not match the active PCB. The enclosure project also contains an `authoritative_board.kicad_pcb` with that older hash.
Therefore, use only the dated `out_active_20261227` outputs as the active-board-derived CAD check; the default `out` directory is stale relative to current Rev P. Do not describe all enclosure outputs as synchronized.
The 28/28 result is CAD geometry only, not physical fit, strength or thermal qualification. The prior thermal model's U10 hotspot of 91.8 °C at 50 °C ambient remains a serious risk against the PETG manifest's 70 °C softening limit. PETG versus ASA and physical print/fit/thermal tests remain unresolved.

## Current public sourcing check — 28 December 2026
- J1 Same Sky PJ-202AH: DigiKey Singapore currently surfaced S$1.18 ex-GST / S$1.2862 incl. GST at qty 1, 33,259 listed in stock, and 17-week standard manufacturer lead time. The official Same Sky datasheet rev 1.05 (24 Jul 2025) specifies 5 A, 24 VDC, 2.0 mm actual centre pin and the 5.5 × 2.1 mm mating standard. Price/stock are snapshots, not reserved. J1 remains on hold until the correct plated lead holes, copper, mask and clearances pass full DRC.
- Adapter AMPUL AM4262: current product page lists €5.86 excl. VAT and in stock; 8 V DC, 1 A, 8 W, 5.5 × 2.1 mm, inner positive, 100–240 VAC input and IP22. It does not publish adequate output regulation/ripple/noise data for this design, and the displayed delivery estimate is not a Singapore landed quotation. Candidate only; keep current-limited 8.0 V bench supply for first bring-up.
- Yuzu custom keycaps: current pricing is US$1.10 per 1U below 45U; 20 × 1U arithmetic is US$22 before shipping/tax/import. FAQ says custom sets start at 10 keys; MX cross-mount is supported; KAM is an available uniform-height profile. Production is stated as up to 9 working days, with photo approval before shipping. Exact 20-legend cart proof, installed clearance and Singapore shipping total remain unconfirmed.
No supplier order, payment, supplier contact or external commitment was made.

## Remaining release gates
1. Redesign J1 plated lands/slots and adjacent copper/mask, then obtain a clean full DRC and inspect the result.
2. Resolve local KiCad `parts` library configuration warnings before configured-library DRC/ERC sign-off (prior CLI record: 22 DRC and 23 ERC library/link warnings).
3. Review all 69 factory placement previews and decide manual assembly versus factory assembly for no-code THT items.
4. Reconcile the canonical workbook, duplicate copies, BOM, order list and inventory checklist; this run did not decode/edit the workbook.
5. Refresh the stale KiCad source archive only after the source design is approved.
6. Verify Y2's physical marking and 1 MHz output.
7. Qualify the adapter's output tolerance, ripple/noise, safety documentation and Singapore delivery.
8. Approve the exact 20-key artwork/proof and verify physical keycap fit.
9. Perform physical enclosure fit and thermal testing; decide PETG versus ASA.

**Disposition: ENGINEERING CANDIDATE — FABRICATION HOLD.** No electrical design source, BOM quantity, workbook, Gerber release or manufacturing output was promoted. No purchases, payments, factory uploads, manufacturing submissions or printing.
