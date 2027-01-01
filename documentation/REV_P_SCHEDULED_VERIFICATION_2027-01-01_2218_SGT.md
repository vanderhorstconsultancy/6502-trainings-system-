# Rev P verification and sourcing refresh — 1 January 2027, 22:18 SGT

## Sources reopened

- GitHub `main` at start: `5d0c1009ebbcf8cddd572e547f92e3cecd86f038`.
- PCBKit authoritative electrical project: `pvooy7m2oxmlqdp6v`, root `board.kicad_pcb`, `board.kicad_sch`, `DESIGN.md`.
- Active source hashes remain:
  - PCB `b3192b4f94b8a2668e24fae9b9d55e2ff1f2d84f5d1ee61320d606884d0c42d1`
  - schematic `bf033066faba014465c290d1facb69e90345a60f03bc9e676d98d172c6c877a8`
  - DESIGN.md `8c6928f9730296edff09d9bcff42d449786ccce0626f69b94a8bd2bb6fe0c8c5`
- No active electrical source changed.

## Fresh native verification and important distinction

KiCad 10 CLI was run directly against the active root board and schematic:

- PCB DRC: 22 warnings, all `lib_footprint_issues` because the project-specific `parts` footprint library is not enabled in the CLI's current library configuration. No native DRC errors were reported; 0 unconnected pads and 0 footprint errors were reported.
- Schematic ERC: 0 errors, 23 warnings, all project-specific footprint-library lookup warnings.
- These CLI results are not a clean, fully configured library sign-off. The warnings should be removed by using the project-local library configuration before relying on the native report.

PCBKit's own part-aware checker was also run fresh with `pcbkit check board.kicad_pcb board.kicad_sch --json --all`:

- 1 hard error, 0 warnings: J1 PJ-202AH `footprint_holes` mismatch. The active holes are smaller than the part model's required plated slots.
- DRC coverage: 41/41 enabled checks evaluated.
- `VIN_PROTECTED` track-width check is partial because design current is unspecified; `+5V_REG` was evaluated.
- 68 component-card proximity checks remain unresolved because the relevant part cards are absent from the current local parts set.
- The canonical `BarrelJack_CUI_PJ-202AH_Horizontal` footprint has the manufacturer slot geometry, but the previous disposable placement trial had copper/zone/mask conflicts and did not preserve net assignments. Do not promote it to the active PCB without a corrected net-preserving local redesign and full recheck.

The active schematic's previously exported net mapping remains J1 pin 1 = VIN_RAW, pin 2 = GND, pin 3 = no-connect. Do not infer a changed contact map from the rejected trial.

## Enclosure output review

The separate enclosure project `pd3g6keqbojt7i36j` has dated output under `enclosure/out_active_20261227`. Its manifest identifies PETG, 240 x 200 x 1.6 mm board, base and top STEP/GLB exports, and four M3 heat-set inserts. The report is marked `ok: true` and its CAD fit/solid/clearance checks pass, including the 20 standard 18 mm 1U keycap envelopes and J1 plug access. These checks do not qualify thermal safety or prove physical fit.
- The stored thermal model remains U10 hotspot 91.8°C at 50°C ambient versus an 85°C model limit. PETG/ASA documentation conflict remains. Do not print until material and power assumptions are reconciled and physical fit/thermal checks pass.
- The dated output set does not by itself establish a released manufacturing package.

## Sourcing refresh (public listings checked 1 January 2027)

- J1: DigiKey Singapore lists Same Sky PJ-202AH at S$1.18 each ex-GST (S$1.2862 including displayed GST), with 33,477 in stock and 17-week standard manufacturer lead time. Stock is a live listing snapshot, not reserved supply or a delivery promise. [DigiKey Singapore](https://www.digikey.sg/en/products/detail/same-sky-formerly-cui-devices/PJ-202AH/408450).
- Keycaps: Akko EU lists Love Keycaps at €7.13 including VAT, in stock, 21 blank transparent PC caps, Cherry profile, and lists Singapore as a supported destination from its default CN warehouse. Shipping cost and actual delivery quote are not shown; its product page does not publish the exact per-cap size composition. Blank caps do not solve the required legends (0–9, A–F, R, G, S, X). MX-stem and installed case/plate clearance still need physical confirmation. [Akko EU product page](https://akkogear.eu/products/love-keycaps).
- Adapter: AMPUL AM4262 is now listed at €5.84 excluding VAT (the earlier €5.86 snapshot is superseded), in stock. Published details: 100–240 V AC input, 8 V DC / 1 A output, centre-positive 5.5 x 2.1 mm plug, 1 m cable, IP22. Its current page does not give loaded regulation/ripple evidence or a confirmed Singapore landed price. Keep as a candidate only; use a current-limited 8.0 V bench supply for first bring-up. [AMPUL listing](https://ampul.eu/en/plug-in-power-adapters/3857-power-supply-socket-8v-1a-55x21mm).

## Records and disposition

- No BOM, procurement/order list, inventory checklist, workbook, active schematic, active PCB, Gerber, pick-and-place, or enclosure geometry was changed. Existing files are not revalidated for release by this audit.
- Complete landed project cost below S$250 remains unproven.
- Outstanding: correct J1 slots/copper/mask while preserving net identities; configure local KiCad libraries for clean native DRC/ERC evidence; set VIN_PROTECTED design current; resolve 68 missing component cards; qualify adapter electrically and landed cost; prove keycap layout/legends/fit; reconcile enclosure material and thermal limits; generate and inspect a complete current factory package.

**Disposition: ENGINEERING CANDIDATE — FABRICATION HOLD.** No orders, payments, print jobs or manufacturing submissions.
