# Rev P scheduled verification — 31 December 2026, 14:15 SGT

## Repository and active project review

Reviewed GitHub repository `vanderhorstconsultancy/6502-trainings-system-` on `main`. Latest existing commit before this audit: `dc2b43f4f630da345989cd866350448a45dbc05c`. Reopened PCBKit Single Board Rev P project `pvooy7m2oxmlqdp6v` and enclosure project `pd3g6keqbojt7i36j`.

Active Single Board Rev P source hashes remain:
- PCB `board.kicad_pcb`: `b3192b4f94b8a2668e24fae9b9d55e2ff1f2d84f5d1ee61320d606884d0c42d1`
- Schematic `board.kicad_sch`: `bf033066faba014465c290d1facb69e90345a60f03bc9e676d98d172c6c877a8`
- Local candidate footprint `parts.pretty/BarrelJack_Pin2mm_PJ-202AH.kicad_mod`: `4e6f8bf60be9f50bcc50fc5ee1f5371fb7bb24b32fbe93680ff2236535e85f89`

Fresh native command: `pcbkit check board.kicad_sch board.kicad_pcb --json --all`.
- PCB: 1 hard error, 0 warnings. Sole error: J1 `footprint_holes`.
- Schematic ERC: 0 errors, 0 warnings.
- DRC coverage: 41/41 evaluated.
- VIN_PROTECTED track-width check remains partial because the continuous current input is missing.
- The existing local PJ-202AH footprint file is present in the active project; the earlier wording that the candidate footprint was absent was inaccurate. The active J1 still does not pass the checker. The parts-set footprint's larger lands/slots were previously tried in an isolated copy and caused copper/zone and mask/silkscreen clearance conflicts. Do not apply it to the active board without a successful full mechanical and DRC redesign.
- Evidence gaps remain: 68 PCB component/proximity items, 74 schematic pinout items and 14 supply-rating items.

## Corrected power requirement and adapter status

Important correction to the 13:14 report: it incorrectly said the active design preferred 9 V. The current root `DESIGN.md` specifies regulated **8.0 V DC** for first bring-up and as the preferred adapter output. It explicitly says 9 V fallback is not approved and not to start at 9 V or 12 V. A dated 17 December user decision says to retain the existing power circuit and use a current-limited bench supply for first article; no new adapter is required for initial bench evaluation.

The bench procedure is documented, not yet performed: 8.0 V at J1, centre positive, conservative 100 mA initial limit with ICs absent, then staged full-board test with 400 mA as an initial ceiling. The 400 mA ceiling is not a continuous VIN_PROTECTED design-current declaration or a measured operating current. No board power-up or thermal result is implied.

AMPUL AM4262 matches the stated connector and nominal electrical target on paper: 8 V DC, 1 A, centre-positive, 5.5 × 2.1 mm, 1 m cable; current listing €5.86 ex-VAT and in stock. This is a candidate only. Loaded regulation/ripple, output tolerance, safety documentation applicable to Singapore, and Singapore landed cost have not been qualified. Keep bench supply as first-article source; do not mark the adapter final.

## J1 sourcing and footprint

Same Sky PJ-202AH remains the specified 5 A, 24 V through-hole right-angle jack. DigiKey Singapore current page snapshot: S$1.18 ex-GST / S$1.2862 displayed including GST at quantity one; listed stock 33,477; 17-week standard lead time. The connector's actual centre contact pin is 2.0 mm; the mating plug classification is 5.5 mm OD × 2.1 mm ID. This stock/lead-time snapshot is not a delivery guarantee.

The active project contains a local PJ-202AH footprint file, but active J1 still fails plated-slot validation. The rejected trial demonstrates that slot dimensions alone are not sufficient; pad geometry, copper, zones, solder mask, silkscreen and physical insertion all need to be resolved together. Keep J1 sourcing on hold pending qualified footprint/physical sample and full check.

## Keycaps

Yuzu official custom keycap page, checked 31 December 2026, shows US$1.10 per 1u for sets below 45u. Twenty 1u keys therefore have a US$22 base estimate. The official page confirms custom legends/profile selection, made-to-order production and photo approval before dispatch. The exact legend artwork (0–9, A–F, R, G, S, X), selected profile, shipping/import total, and installed clearance against the MX switch, plate and enclosure are not approved. Keep this as the preferred sourcing route, not a finalized order.

## Enclosure and manufacturing

Enclosure project remains tied to the active PCB/program in its saved provenance and reports 28/28 CAD geometry checks. That does not establish physical fit or thermal qualification. The project status still records U10 modelled at 91.8 °C at 50 °C ambient, with the heatsink envelope at 90 °C and a prior PETG base estimate of 63 °C versus a 70 °C reference. Root `DESIGN.md` also describes an ASA case, so material/report consistency needs review before print. No enclosure print or factory export was authorized.

## Purchasing records and release

The canonical BOM, order lists, inventory checklist and seven-sheet workbook were not changed. The generator remains flagged for metadata reconciliation; no regeneration was performed. Existing factory Gerber packages are historical audit outputs and were not treated as a current release package.

**Disposition: ENGINEERING CANDIDATE — FABRICATION HOLD.**

Next actions:
1. Resolve J1 pad/slot/copper/mask/silkscreen clearances in an isolated copy, then re-run complete native checks and physical insertion assessment.
2. Carry out the documented 8.0 V bench bring-up; record actual current, rail voltage, ripple and temperatures before setting any continuous VIN_PROTECTED current.
3. Qualify adapter loaded output and Singapore delivery if an external adapter is still wanted after bench validation.
4. Complete Yuzu legends/profile proof and mechanical clearance.
5. Reconcile enclosure material, schematic provenance, physical fit and thermal evidence before printing.
6. Close component evidence gaps and only then reconcile canonical BOM/workbook/order/inventory outputs.

No schematic, active PCB, canonical BOM, order list, inventory checklist, workbook, Gerber, enclosure geometry or manufacturing output was changed. No purchase, payment, supplier contact, factory submission or print job was made.
