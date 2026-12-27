# Rev P scheduled verification — 28 December 2026, 06:18 SGT

## Starting state and source identity

- Reopened GitHub `main` and the three PCBKit projects. Latest GitHub commit observed before this run: `5f35c26c44b6b8cc35bc7c5851572308116e31df`.
- Active electrical PCBKit project: `pvooy7m2oxmlqdp6v`; enclosure project: `pd3g6keqbojt7i36j`; separate TTL candidate: `pznub46agzekyzja2`.
- Active root source SHA-256 values, independently recomputed: PCB `b3192b4f94b8a2668e24fae9b9d55e2ff1f2d84f5d1ee61320d606884d0c42d1`; schematic `bf033066faba014465c290d1facb69e90345a60f03bc9e676d98d172c6c877a8`; DESIGN.md `b677a7334068ff9997dbfb5cfcf7edcb28415aae65fd669aca5ee5d7657bf580`. No electrical source was changed.

## Fresh electrical checks

- Explicit native PCBKit check of `board.kicad_sch board.kicad_pcb --json --all`: exactly 1 PCB error, 0 PCB warnings; schematic electrical errors 0 and warnings 0. The only native PCB error is J1 `footprint_holes`: pads 1/2/3 have undersized drills relative to the component lead envelopes and set-specified slots. Pad centres are unchanged at the previously recorded J1 location (225,175 mm footprint origin).
- The checker still lists 68 schematic parts-set coverage notices (missing set entries/MPN coverage); these are not 68 electrical ERC errors.
- Independent KiCad CLI 10 DRC: 22 warnings, 0 unconnected pads and 0 footprint errors. ERC: 23 warnings, 0 errors. The warnings all concern the project-specific `parts` library not being enabled in the active KiCad configuration.
- The local `fp-lib-table` maps `parts` to `${KIPRJMOD}/parts.pretty`, and that directory exists. Despite this, KiCad CLI reports the library is not enabled in its current configuration. This is an environment/library-resolution blocker, not evidence of clean configured-library DRC/ERC. Do not suppress these warnings or alter the active design to hide them.
- J1 must remain unchanged until a copper-aware slot/land redesign passes full DRC and mechanical review. The set's suggested replacement footprint is not an automatic safe substitution.

## Procurement refresh

- AMPUL AM4262 current product page rechecked 28 Dec 2026: €5.86 excl. VAT, listed in stock; nominal 8 V DC / 1 A / 8 W, 100–240 V AC input, centre-positive 5.5 × 2.1 mm plug, 1 m lead, IP22. This confirms the listing and nominal match, but not output regulation tolerance, ripple/noise, independent safety evidence or Singapore landed delivery. Keep current-limited 8.0 V bench bring-up; adapter remains unqualified. Source: https://ampul.eu/en/plug-in-power-adapters/3857-power-supply-socket-8v-1a-55x21mm
- Yuzu custom pricing page freshly checked 28 Dec 2026: US$1.10 per 1U below 45U; 20 × 1U = US$22 base before shipping/tax/import. Homepage says no minimum, FAQ says custom sets from 10 keys; 20 keys is eligible under both. Official page says made to order, photo approval and up to 9 working days production. KAM and MX cross-stem fit are supported in the prior technical review; exact 20-key legend artwork, proof, physical installed clearance and Singapore checkout remain unapproved. Sources: https://yuzukeycaps.com/custom-keycaps ; https://yuzukeycaps.com/ ; https://yuzukeycaps.com/faq
- Existing procurement addendum already records the 28 Dec adapter price and the 20-key US$22 calculation; no procurement row required changing this run.

## Workbook identity check

- Located ten workbook copies in the active PCBKit project. Four files under `old-disk/` are byte-identical (31,057 bytes; SHA-256 `e7a4d1005b9dc0f9d07d646c119feef69dcdc07af9b25a6a0f708ee1792599b3`). Four copies under `old-disk-2026-12-19/` are byte-identical to each other but differ from the first group (33,430 bytes; SHA-256 `e4e688f82ef1db0d7e41620b0cf2ab45d48dd4d7f87d260bb09c521af2ced991`). A 26,372-byte 7 Dec workbook and a 31,391-byte 9 Dec order-pack workbook also exist.
- The 31,057-byte workbook contains six sheets: Current PCB BOM, Mouser Search, Other Suppliers, Inventory Check, Read Me, Assembly Socket BOM. No workbook was edited because the canonical version and cell-level reconciliation with current BOM/order/inventory records are not yet established. Do not silently overwrite or treat the differing dated workbook snapshots as identical.

## Enclosure and release disposition

- Enclosure project status still identifies `enclosure/out_active_20261227` as the dated active-board-derived output with matching PCB hash and 28/28 CAD checks; older default `enclosure/out` remains stale. CAD pass is not physical fit or thermal qualification. U10 model hotspot 91.8 °C at 50 °C ambient remains above the stated PETG 70 °C softening limit. PETG versus ASA and physical tests remain open.
- Factory placement review, Y2 physical identity/output, stale KiCad archive, full BOM/order/inventory/workbook reconciliation and adapter/keycap physical qualification remain open.
- **Disposition: ENGINEERING CANDIDATE — FABRICATION HOLD.** No active PCB/schematic change, workbook edit, purchase, payment, supplier contact, factory upload, manufacturing submission or printing was made.
