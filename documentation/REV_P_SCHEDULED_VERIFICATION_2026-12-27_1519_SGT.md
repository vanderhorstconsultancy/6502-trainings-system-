# Rev P scheduled verification — 27 December 2026, 15:19 SGT

## Sources reviewed

- GitHub `main` was reviewed before work; latest prior head was `be1fb89e4d72dbefc0fe9978b480d94f180cc4e0`.
- PCBKit active electrical project: `pvooy7m2oxmlqdp6v` (Single Board Rev P).
- PCBKit enclosure project: `pd3g6keqbojt7i36j`.
- PCBKit saved status was read before inspection. Electrical sandbox was asleep and was woken by the non-destructive shell audit.
- Active electrical source hashes remain:
  - PCB `b3192b4f94b8a2668e24fae9b9d55e2ff1f2d84f5d1ee61320d606884d0c42d1`
  - schematic `bf033066faba014465c290d1facb69e90345a60f03bc9e676d98d172c6c877a8`
  - project `09baea276ff0b1b6ddcf11efdf7227b40e87f8d51f1f4787b139eaab7e4c3513`
- No electrical source files were changed.

## Fresh local factory preflight

Ran `pcbkit factory board.kicad_pcb --through-hole -o <temporary-folder> --json`. This was local-only; no `--quote`, upload, order or spend.

- Exit code 1: blocked by the active board check.
- Gerber archive generated: 747,523 bytes; 11 fabrication/drill/job files.
- Board is rigid, 2 copper layers, 1.6 mm nominal thickness, lead-free HASL default.
- BOM: 81 grouped rows, 112 total component quantity.
- Placement file: 112 component records.
- 43 placements were oriented using factory footprint data; 69 are pass-through placements requiring review in the manufacturer's preview.
- H1–H4 are omitted from the assembly BOM/placement files as board mounting holes.
- One board-check error: J1 PJ-202AH lead holes do not match the part's stated lead envelope. Current footprint is `BarrelJack_Pin2mm_PJ-202AH`; checker recommends the set footprint `pcbkit:BarrelJack_CUI_PJ-202AH_Horizontal`, but no substitution was made because a prior temporary replacement produced 17 DRC findings. J1 still requires a mechanically and electrically safe land-pattern redesign.
- 46 designator groups have no LCSC factory number. This is a factory-assembly classification, not proof that all are unsourced or must be purchased from LCSC.
- Eight factory stock blockers remain: R3 (C1371014) and DS1–DS8 (C6671987), all reported zero stock by the current factory parts lookup.
- The default factory mode without `--through-hole` produced no component placement rows, so it is not suitable for this predominantly THT board.

## Procurement interpretation — important distinction

The existing committed `manufacturing/PROCUREMENT_ADDENDUM.csv` and `purchasing/Full_BOM_with_Sourcing.csv` already identify external distributor routes for the exact existing parts:
- DS1–DS8: Kingbright SC56-11EWA, external element14/DigiKey/Mouser sourcing; no PCB substitution. The current addendum records element14 as the lowest surfaced route for the required quantity, subject to checkout confirmation.
- R3: Yageo MFR-25FTE52-63K4, external DigiKey Singapore sourcing; no MPN or footprint change.

Therefore, the eight zero-stock findings are a JLCPCB factory assembly availability problem, not necessarily an inability to source the exact components for a manually assembled prototype. Keep them out of a factory-assembly promise; retain manual procurement/fit status until stock and checkout are reconfirmed. Do not replace the display or resistor merely to clear a factory stock flag.

The same committed procurement records retain:
- J1 Same Sky PJ-202AH / DigiKey Singapore, pending footprint qualification.
- Adapter AMPUL AM4262 as a nominal candidate only; regulation, ripple/noise, safety documentation and Singapore landed cost are not qualified.
- Yuzu 20 × 1U custom keycaps at the recorded US$22 base estimate before shipping; exact artwork, KAM proof, MX stem and installed fit remain unapproved.
No supplier price was re-queried for this run; previously recorded prices remain snapshots, not live quotes.

## Enclosure recheck

The separate enclosure project contains `enclosure/out_active_20261227` with base/top STEP, STL, GLB and two 3MF plates plus manifest/report. The report says `ok: true`, 28 findings and no failed findings. Manifest material is PETG and board dimensions are 240 × 200 × 1.6 mm. The manifest/source PCB hash was checked against the active PCB and matches. Its generic keycap-envelope check leaves 1 mm around standard 18 mm 1U keycaps; this does not replace approval of the final custom keycap proof. ZIF lever and display sight-line checks pass in the CAD report. Physical print, fit, strength and thermal tests remain unperformed. PETG versus the older ASA archive remains a decision.

## Release disposition

**FABRICATION HOLD — engineering candidate only.** The immediate PCB blocker remains J1. Other release work includes configured-library KiCad DRC/ERC sign-off, full placement preview, reconciling workbook and release copies, refreshing the stale KiCad archive, verifying user-owned Y2, qualifying the adapter, approving custom keycaps, and physical enclosure/thermal testing.

No PCB, schematic, BOM, workbook, inventory or order quantities were modified. No purchase, payment, supplier contact, factory quote/upload, manufacturing submission or print was made.
