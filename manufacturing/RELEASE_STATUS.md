## 3 January 2027, 02:12 SGT — factory placement regeneration and C1 mapping correction

See [02:12 factory and C1 sourcing verification](../documentation/REV_P_SCHEDULED_VERIFICATION_2027-01-03_0212_SGT.md).

- Active source hashes after metadata-only correction: schematic `677f061d…`; PCB `71482f6c…`. PCBKit native check remains 0 errors / 2 warnings. No nets, pads, copper or footprint geometry changed.
- Removed incorrect C1 LCSC C106522 from schematic and PCB because the factory checker identified it as ERF1EM681G16OT, not the specified Panasonic EEU-FR1E681. MPN, manufacturer and DigiKey supplier details are preserved. Canonical BOM and workbook already contain the correct identity.
- Regenerated factory package with `--through-hole`: no factory blocks; 112 BOM references / 81 groups; 112 placement rows; 46 references without factory codes; nine zero-stock entries (R3 and DS1–DS8). 43 placements have factory orientation and 69 need preview inspection. Gerber ZIP integrity passes with 12 members. This is not PCBA sign-off.
- Exact C1 MPN listing snapshots: DigiKey Singapore S$1.58 ex-GST (2,341 shown in stock; 37-week standard lead); element14 Singapore S$1.52 ex-GST (3,217 shown; 32-week lead). Recheck checkout and delivery; no order placed.

**Disposition: BARE-BOARD PROTOTYPE CANDIDATE — PCBA AND ENCLOSURE HOLD.** No purchase, payment, quote upload, factory submission or printing.

## 3 January 2027, 01:15 SGT — VIN_PROTECTED copper and J1 adapter clarification

See [01:15 VIN copper and adapter fit verification](../documentation/REV_P_SCHEDULED_VERIFICATION_2027-01-03_0115_SGT.md).

- Reopened the active PCBKit Single Board Rev P project. PCB/schematic/DESIGN SHA-256 remain `2fcd7493…`, `bf033066…`, `1bfa577e…`. Fresh native check: 0 errors / 2 warnings; standard DRC 41/41. The warnings remain U8/C17 bypass distance and 35 retained parts-set footprint differences. VIN_PROTECTED automatic track-width coverage remains partial (no declared current in check metadata); 66 component proximity checks remain unresolved due to missing cards.
- New explicit copper solver results on active VIN_PROTECTED from D1 pin 1 to U10 pin 1: at the documented 192 mA modelled 8 V input current, 2.46 mV drop / 12.8 mΩ / 472 µW loss; at the documented 400 mA conservative bench-test ceiling, 5.12 mV / 12.8 mΩ / 2.05 mW. Narrowest segment is 0.8 mm B.Cu for 21 mm; IPC-2221 solver estimate at 400 mA is 0.0849 mm under its stated assumptions. This is a modelled path result, not measured current or a full power-system qualification. Keep the documented 400 mA initial full-board bench ceiling; do not raise it on the strength of this copper result.
- J1 terminology corrected: PJ-202AH has a Ø2.0 mm internal centre contact, but its distributor mating classification is 5.5 mm OD × 2.1 mm ID. The 2.0 mm figure is not the required plug ID. AMPUL AM4262's centre-positive 5.5 × 2.1 mm plug is nominally the correct mating standard. This does not qualify adapter ripple, loaded regulation, safety/compliance or Singapore landed cost, nor replace physical insertion check.
- Fresh AMPUL listing: AM4262 €5.86 ex-VAT, marked in stock, 8 V DC / 1 A, centre-positive, 1 m cable, IP22; shipping from €2.05 shown for some destinations, not a Singapore landed quote. Fresh Yuzu custom pricing: US$1.10/1U below 45U (20U = US$22); shipping US$15 to most countries, Singapore usually under a week after dispatch; exact checkout/import charges and artwork/physical fit remain open. Production up to nine working days and photo approval before dispatch.
- No PCB, schematic, BOM, workbook, inventory or order quantities changed. Factory evidence remains 112 references / 81 grouped BOM lines, 45 missing assembly codes, nine zero-stock entries. Enclosure remains CAD-only; current-board thermal and physical tests remain outstanding.

**Disposition: BARE-BOARD PROTOTYPE CANDIDATE — FULL ASSEMBLY AND ENCLOSURE HOLD.** No purchases, payments, factory submission or printing.

## 1 January 2027 — J1 repaired; bare-board prototype package available

**The J1 plated-slot blocker is resolved on the active PCBKit board.** The board now uses the Same Sky PJ-202AH manufacturer slot geometry (pin 1: 3.50 × 1.00 mm; pin 2: 3.00 × 1.00 mm; pin 3: 1.00 × 3.00 mm). Pad centres, connector body position and electrical mapping are preserved: pin 1 VIN_RAW, pin 2 GND, pin 3 unused switched contact. A 0.60 mm local VIN_RAW B.Cu dogleg clears pad 2. The front native pick-and-place export was regenerated for the new footprint origin.

- PCBKit native check: **0 errors / 0 warnings**; 41/41 DRC checks evaluated.
- KiCad 10.0.9 error-level DRC with schematic parity: **0 errors**, 0 unconnected pads; schematic ERC: **0 errors**.
- Factory package and made-file check: 0 blocks/errors/warnings. Gerber ZIP integrity passed. 112 fitted component references / 81 BOM lines; H1–H4 mechanical holes excluded from BOM and placement.
- Gerber ZIP SHA-256: 736e5847e86daae1fd33af146ae01dc74176d914f1efdfcbffc7d0061230891a.

**Downloads (temporary links expire 8 January 2027):**
- [Bare-board Gerber and drill ZIP](https://pcbkit.io/api/download/gerbers.zip?ticket=eyJraW5kIjoiZG93bmxvYWQiLCJ1c2VyIjoiNzcwMDU4ZmEtNGExZS00MzM1LTk0NzQtMjQ1MzAyY2I5YTQ2IiwicHJvamVjdCI6InB2b295N20yb3htbHFkcDZ2IiwicGF0aCI6ImJ1aWxkL2ZhY3RvcnlfajFfdmVyaWZpZWQvZ2VyYmVycy56aXAiLCJleHAiOjE3OTk0MjAxOTd9.cBPZEn_FPYrWH9uog6MiUeQeKD1iK_3UkoGFVmn9B6U)
- [Complete J1-fixed KiCad + Gerber + BOM/placement + workbook package](https://pcbkit.io/api/download/RevP_J1_FIXED_ORDER_PACKAGE_2027-01-01.zip?ticket=eyJraW5kIjoiZG93bmxvYWQiLCJ1c2VyIjoiNzcwMDU4ZmEtNGExZS00MzM1LTk0NzQtMjQ1MzAyY2I5YTQ2IiwicHJvamVjdCI6InB2b295N20yb3htbHFkcDZ2IiwicGF0aCI6ImJ1aWxkL1JldlBfSjFfRklYRURfT1JERVJfUEFDS0FHRV8yMDI3LTAxLTAxLnppcCIsImV4cCI6MTc5OTQyMTE2N30.9N87PEKSj9p4_czk8JRIyBfv8skGLrlnrCiAKeMlVB0)
- [Active KiCad PCB source](https://pcbkit.io/api/download/board.kicad_pcb?ticket=eyJraW5kIjoiZG93bmxvYWQiLCJ1c2VyIjoiNzcwMDU4ZmEtNGExZS00MzM1LTk0NzQtMjQ1MzAyY2I5YTQ2IiwicHJvamVjdCI6InB2b295N20yb3htbHFkcDZ2IiwicGF0aCI6ImJvYXJkLmtpY2FkX3BjYiIsImV4cCI6MTc5OTQyMDIwMX0.yE0-RJG6euOl0_7QYusRjfs7mlaZY0jFtkT7hsclumc)
- [Updated order and inventory workbook](https://pcbkit.io/api/download/6502_RevP_Order_and_Inventory_CANONICAL_2027-01-01_J1_FIXED.xlsx?ticket=eyJraW5kIjoiZG93bmxvYWQiLCJ1c2VyIjoiNzcwMDU4ZmEtNGExZS00MzM1LTk0NzQtMjQ1MzAyY2I5YTQ2IiwicHJvamVjdCI6InB2b295N20yb3htbHFkcDZ2IiwicGF0aCI6InJlbGVhc2UvMDVfcHVyY2hhc2luZy82NTAyX1JldlBfT3JkZXJfYW5kX0ludmVudG9yeV9DQU5PTklDQUxfMjAyNy0wMS0wMV9KMV9GSVhFRC54bHN4IiwiZXhwIjoxNzk5NDIxMTcxfQ.IkPfXihNak_DzIywtXNhC7SEmc5H418Fzi8KwKh-ozE)

**Release boundary:** this is a bare-board prototype candidate, not a production or PCBA release. No order, payment, factory upload or manufacturing submission has been made. PCBA is not ready: 45 references lack factory numbers and 9 catalogue stock entries are zero. VIN_PROTECTED continuous-current bound remains unspecified. Adapter regulation/ripple and Singapore landed cost remain unqualified. Enclosure thermal model still has a 91.8°C U10 hotspot at 50°C ambient; PETG/ASA documentation and physical fit remain unresolved. Total landed project cost below S$250 is not yet proven.

The full unfiltered KiCad reports retain local-library configuration warnings and warning-level parity findings for intentional no-connect pads/mechanical mounting holes; there are no error-level DRC/ERC findings. Earlier J1 HOLD notes below are superseded by this dated verification. All entries below this 1 January 2027 section are historical snapshots; the current bare-board prototype package supersedes older J1 and no-fabrication holds. PCBA/production remains on hold.

PCBKit project: https://pcbkit.io/p/pvooy7m2oxmlqdp6v
Manufacturer reference: https://www.sameskydevices.com/product/resource/pj-202ah.pdf


**Historical record notice:** All dated entries below this 1 January 2027 status block are historical snapshots. Older J1 footprint, no-fabrication and no-workbook-sync holds are superseded for the bare-board prototype by the current J1-fixed Gerber package and synchronized BOM/placement/workbook records. PCBA assembly and production remain on hold; the current status block at the top governs.


---

## Fresh scheduled verification — 1 January 2027, 01:15 SGT

See [01:15 native electrical, sourcing and enclosure audit](../documentation/REV_P_SCHEDULED_VERIFICATION_2027-01-01_0115_SGT.md).

- Reopened active PCBKit Single Board Rev P and enclosure projects. Active PCB/schematic hashes remain `b3192b4f…` and `bf033066…`; neither electrical source changed.
- Fresh native PCBKit check: one hard `footprint_holes` error at J1, zero PCB warnings, all 41 enabled DRC rules evaluated. VIN_PROTECTED track-width check remains partial because design current is unspecified; 68 component-card/pinout checks remain unresolved.
- Corrected stale 9 V barrel-input text in active electrical DESIGN.md and stale 9 V bring-up instructions in enclosure PRINT_NOTES.md and PROGRESS.md. Current first-bring-up supply is regulated 8.0 V DC; 9 V is not approved. No schematic or PCB edits.
- Enclosure saved report: 28/28 CAD geometry checks passed; output remains PETG. Thermal model remains a hold (U10 board hotspot 91.8 °C at 50 °C ambient; PETG base 63 °C vs 70 °C reference). Electrical design notes still describe ASA, so material decision and physical thermal/fit testing remain open.
- Current official sources reconfirm AMPUL AM4262 nominal 8 V/1 A centre-positive 5.5 × 2.1 mm and Yuzu custom keycaps at US$1.10/1U below 45U (20 keys = US$22 before shipping/tax). Adapter loaded regulation/ripple and Singapore landed cost remain unqualified; keycap proof, MX fit and exact checkout shipping/import costs remain open.
- No verified new component price/substitution justified BOM, order-list, inventory or workbook edits. J1 remains unqualified; no footprint replacement made.

**HISTORICAL DISPOSITION — superseded for bare-board prototype fabrication by the 1 January 2027 J1-fixed package. PCBA/production remains on hold.** No orders, payments, supplier communications, factory uploads, manufacturing submissions or print jobs.

---

## Fresh scheduled verification — 31 December 2026, 19:15 SGT

See [19:15 native electrical, enclosure provenance and sourcing audit](../documentation/REV_P_SCHEDULED_VERIFICATION_2026-12-31_1915_SGT.md).

- Active PCBKit electrical `DESIGN.md` confirms regulated **8.0 V DC** for first bring-up; the earlier claim of an active 9 V requirement was incorrect and is withdrawn. Use the documented current-limited 8.0 V bench-supply procedure.
- Fresh PCBKit native check: one PCB `footprint_holes` error at J1, zero PCB warnings; DRC coverage 41/41. The VIN_PROTECTED current-dependent track-width check remains partial because design current is unspecified; 68 component-card evidence gaps remain.
- KiCad 10.0.9: zero unconnected pads and zero footprint errors; 22 DRC and 23 ERC custom `parts` library-configuration warnings; zero ERC electrical errors. Configured-library sign-off remains open.
- Active PCB/schematic hashes remain `b3192b4f…` and `bf033066…`. J1 drill geometry remains unqualified; do not edit or fabricate until manufacturer CAD or a physical sample is verified.
- The dated enclosure output manifest exactly matches the active PCB hash and current enclosure-program hash; 28/28 geometry checks passed. This corrects the earlier stale-provenance claim. It is PETG, and its modelled U10/heatsink temperatures remain a thermal hold; physical testing and enclosure-note reconciliation remain required.
- AMPUL AM4262 is nominally compatible with the active 8 V requirement and PJ-202AH mating plug, but loaded regulation/ripple, compliance evidence and Singapore landed cost are unqualified. Yuzu custom 20 × 1U caps calculate to US$22 base at current pricing; KAM remains a profile candidate pending artwork proof, fit and checkout shipping/import costs.
- BOM quantities, order lists, inventory checklist and workbook were not changed because no verified source-field correction or complete workbook reconciliation was established in this run.

**ENGINEERING CANDIDATE — FABRICATION HOLD.** No orders, payments, supplier communications, factory uploads, manufacturing submissions or print jobs.

---



## Fresh scheduled verification — 29 December 2026, 05:13 SGT

See [05:13 factory and workbook reconciliation audit](../documentation/REV_P_SCHEDULED_VERIFICATION_2026-12-29_0513_SGT.md).

- Active PCB/schematic/DESIGN hashes remain `b3192b4f…`, `bf033066…`, `b677a733…`. PCBKit native check: one PCB error at J1, zero PCB warnings; schematic zero electrical errors/warnings. KiCad 10.0.9: 22 DRC and 23 ERC custom `parts` library configuration warnings, zero unconnected pads, zero footprint errors and zero ERC electrical errors.
- Local-only factory preflight generated Gerbers, BOM and positions but is blocked by J1 and the H1–H4 board/BOM mismatch. 112 placements / 81 BOM groups; 43 factory-oriented and 69 need preview review. R3 and DS1–DS8 show zero JLCPCB-library stock in this snapshot. No quote or upload.
- Canonical workbook opened successfully with openpyxl 3.1.5. Its 112-row Current PCB BOM matches the 112-row manufacturing BOM in count but has a material stale J1 row: workbook PJ-102A/C20518877/old footprint versus active PJ-202AH/C7435395/current footprint. Workbook SHA remains `8b367f91…`; no workbook or BOM was changed. Expanded owner-supplied loose-IC/socket notes in the workbook must be preserved during reconciliation.
- Current AMPUL AM4262 listing €5.86 ex-VAT/in stock; nominal 8 V/1 A centre-positive 5.5 × 2.1 mm, but output ripple/regulation and Singapore landed cost unqualified. Yuzu custom 20 × 1U arithmetic US$22, with US$15 general shipping guidance; exact Singapore checkout, proof and physical fit remain pending.
- Enclosure dated output remains linked to active PCB, 28/28 CAD checks passed, with 18 mm keycap envelopes and 1 mm CAD clearance. Physical keycap/fit/thermal testing remains open; prior U10 hotspot 91.8 °C versus PETG 70 °C softening limit remains a risk.
- **ENGINEERING CANDIDATE — FABRICATION HOLD.** No electrical source, BOM quantity, workbook, Gerber or enclosure geometry changed; no purchases, payments, factory upload, manufacturing submission or printing.
## Fresh scheduled verification — 29 December 2026, 04:14 SGT

See [04:14 current-state and sourcing audit](../documentation/REV_P_SCHEDULED_VERIFICATION_2026-12-29_0414_SGT.md).

- Reopened active PCBKit Single Board Rev P root files. PCB/schematic/DESIGN SHA-256 remain `b3192b4f…`, `bf033066…`, `b677a733…`. Native design check: one PCB error, zero PCB warnings; exact error is J1 PJ-202AH lead geometry versus undersized plated drills. Schematic electrical check: zero errors / zero warnings.
- KiCad CLI 10.0.9: DRC 22 local `parts` library-configuration warnings, zero unconnected pads and zero footprint errors; ERC 23 footprint-library configuration warnings and zero electrical errors. Configured-library sign-off remains open.
- Fresh official sourcing check: AMPUL AM4262 €5.86 ex-VAT/in stock, nominal 8 V / 1 A centre-positive 5.5 × 2.1 mm, but regulation/ripple and Singapore landed cost unqualified. DigiKey PJ-202AH S$1.18 ex-VAT at qty 1; 33,477 stock displayed. Yuzu custom 20 × 1U = US$22 base; KAM and MX cross mount supported, shipping page US$15 to most destinations and Singapore usually under a week after dispatch, import charges/checkout total not confirmed.
- Y2 is marked user-owned 1.000 MHz TTL oscillator but has no exact MPN; physical marking and output measurement remain required. Enclosure remains a PETG candidate with 28/28 CAD checks but 91.8 °C modelled U10 hotspot versus 70 °C stated PETG softening limit. Factory placements and workbook/BOM/order/inventory reconciliation remain open.
- **Disposition: ENGINEERING CANDIDATE — FABRICATION HOLD.** No electrical source, BOM quantity, workbook or manufacturing output changed; no purchases, payments, factory upload, manufacturing submission or printing.

---

## Fresh scheduled verification — 28 December 2026, 10:10 SGT

See [10:10 current-state and sourcing audit](../documentation/REV_P_SCHEDULED_VERIFICATION_2026-12-28_1010_SGT.md) and [refreshed procurement addendum](PROCUREMENT_ADDENDUM.csv).

- Reopened PCBKit electrical project `pvooy7m2oxmlqdp6v` and enclosure project `pd3g6keqbojt7i36j`; read both saved statuses. Active electrical source hashes remain PCB `b3192b4f…`, schematic `bf033066…`, DESIGN `b677a733…`. Fresh native check: 1 PCB error, 0 PCB warnings; sole error is J1 PJ-202AH lead-hole geometry. Schematic electrical check: 0 errors / 0 warnings. 68 parts-set coverage notices remain.
- Factory preflight rerun locally, without upload: 112 placements, 43 factory-footprint oriented and 69 requiring preview review; four mounting holes intentionally excluded. Preflight remains blocked by J1, and zero-stock factory entries for R3 and DS1–DS8 are not equivalent to global distributor unavailability. No manufacturing upload.
- Enclosure manifest reread: `enclosure/out_active_20261227` matches active PCB hash exactly; 28 CAD checks passed, 0 failed. Base/top are PETG, 245.8 × 205.8 × 14.1 mm and 249.4 × 209.4 × 40.0 mm as printed. The 1U keycap clearance is an 18 mm envelope with 1 mm clearance; this is a CAD envelope check, not a physical Yuzu cap fit. U10 prior model hotspot 91.8 °C at 50 °C ambient remains above PETG's stated 70 °C softening limit.
- Fresh Same Sky/DigiKey web result confirms PJ-202AH is the right-angle kinked-pin THT jack, 5.5 × 2.1 mm mating standard, 2.0 mm actual centre pin; DigiKey Singapore snapshot S$1.18 ex-GST / S$1.2862 incl GST at qty 1, S$1.001 ex-GST at qty 10, 33,477 stock and 17-week standard lead time. This does not qualify the active footprint's plated slots. Sources: [DigiKey Singapore](https://www.digikey.sg/en/products/detail/same-sky-formerly-cui-devices/PJ-202AH/408450) and [Same Sky datasheet](https://www.sameskydevices.com/product/resource/pj-202ah.pdf).
- Fresh Yuzu official pages resolve the keycap minimum ambiguity: homepage says no minimums, while FAQ explicitly says custom sets are made to order from 10 keys. Twenty keys qualify either way. Price is US$1.10/u below 45u (20u = US$22); shipping page says US$15 to most destinations, but exact Singapore checkout and import charges remain unverified. Custom photo approval and up to 9 working days production. See [custom pricing](https://yuzukeycaps.com/custom-keycaps), [FAQ](https://yuzukeycaps.com/faq), [shipping](https://yuzukeycaps.com/guides/orders/shipping).
- Workbook reconciliation remains blocked in this PCBKit Python environment because `openpyxl` is not installed; no workbook copy was modified. Canonical workbook selection and BOM/order/inventory cross-check remain open. Y2 physical marking/1 MHz verification, adapter ripple/regulation and Singapore landed cost, 69 placement previews, KiCad library configuration and stale KiCad archive remain open.
- **Disposition: ENGINEERING CANDIDATE — FABRICATION HOLD.** No electrical source, BOM quantity or enclosure output changed; no purchases, payments, supplier contact, factory upload, manufacturing submission or printing.

---

## Fresh scheduled verification — 28 December 2026, 09:15 SGT

See [09:15 electrical and sourcing verification](../documentation/REV_P_SCHEDULED_VERIFICATION_2026-12-28_0915_SGT.md).

- Reopened active PCBKit electrical project and enclosure project; active PCB/schematic/DESIGN hashes remain unchanged (`b3192b4f…`, `bf033066…`, `b677a733…`). Native check: one PCB error at J1 plated-hole/lead fit, zero PCB warnings, schematic zero electrical findings, 68 parts-set coverage notices.
- KiCad CLI 10.0.9: DRC 22 project-local `parts` library-not-enabled warnings, zero unconnected items and zero footprint errors; ERC 23 footprint-library configuration warnings and zero electrical errors. Library directory and project table entry exist, but configured-library sign-off remains unresolved.
- Current Yuzu homepage advertises no minimum for custom keycaps; current FAQ describes per-unit custom pricing and a standard 65% example around US$64, but does not substantiate the older 10-key minimum claim. Pricing page is US$1.10/1U below 45U, so 20U arithmetic is US$22 before shipping/tax/import; configured cart, artwork proof and installed clearance remain pending. Procurement addendum corrected to remove the unsupported minimum claim.
- AMPUL AM4262 page current snapshot: €5.86 excl. VAT/in stock, 8 V DC / 1 A, centre-positive 5.5 × 2.1 mm, 100–240 V AC input, 1 m, IP22, 24-month warranty. Regulation tolerance/ripple/noise and Singapore landed cost remain unqualified.
- DigiKey PJ-202AH page: S$1.18 ex-VAT / S$1.2862 incl. VAT at qty 1; 33,477 stock snapshot, 17-week standard lead time. J1 remains mechanically unqualified.
- Dated enclosure output still matches active PCB and has 28 CAD checks passed; default output stale. Physical fit/thermal tests remain open; prior U10 hotspot 91.8 °C at 50 °C ambient exceeds stated PETG 70 °C softening limit. Workbook reconciliation, Y2 verification, 69 placement previews and stale KiCad archive remain open.
- **Disposition: ENGINEERING CANDIDATE — FABRICATION HOLD.** No electrical source, workbook, BOM quantities or manufacturing outputs changed; no purchases, payments, supplier contact, factory upload, manufacturing submission or printing.

---

## Fresh scheduled verification — 28 December 2026, 07:16 SGT

See [07:16 electrical and sourcing verification](../documentation/REV_P_SCHEDULED_VERIFICATION_2026-12-28_0716_SGT.md).

- Reopened active PCBKit electrical project; PCB/schematic/DESIGN hashes remain unchanged (`b3192b4f…`, `bf033066…`, `b677a733…`). Native check: one PCB error at J1 plated-hole geometry, zero PCB warnings, schematic zero electrical errors/warnings, 68 parts-set coverage notices.
- KiCad CLI 10.0.9 with standard footprint directory explicitly set still reports 22 DRC and 23 ERC custom `parts` library-configuration warnings; zero unconnected pads, zero footprint errors, zero ERC errors. A temporary config test did not resolve these warnings. No clean configured-library sign-off.
- Fresh public sourcing check: DigiKey Singapore PJ-202AH listing S$1.18 ex-VAT / S$1.2862 incl. VAT, displayed stock 33,477, standard lead time 17 weeks; AMPUL AM4262 €5.86 excl. VAT/in stock, nominal 8 V/1 A centre-positive 5.5 × 2.1 mm but output quality/safety evidence/Singapore landed cost unqualified; Yuzu custom keycaps US$1.10/1U under 45U, 20-key base calculation US$22 before shipping/tax, with final proof and fit pending.
- Enclosure remains 28/28 CAD only for dated active-board output; default output stale. Physical fit/thermal testing and PETG-versus-ASA remain unresolved. Workbook copies remain unreconciled; Y2, 69 factory placement previews and stale KiCad archive remain open.
- **Disposition: ENGINEERING CANDIDATE — FABRICATION HOLD.** No electrical source, workbook, BOM quantities or manufacturing outputs changed; no purchases, payments, supplier contact, factory upload or printing.

---

## Fresh scheduled verification — 28 December 2026, 06:18 SGT

See [06:18 electrical, procurement and workbook verification](../documentation/REV_P_SCHEDULED_VERIFICATION_2026-12-28_0618_SGT.md) and [procurement addendum](PROCUREMENT_ADDENDUM.csv).

- Reopened active PCBKit root project and recomputed source hashes: PCB `b3192b4f…`, schematic `bf033066…`, DESIGN `b677a733…`; unchanged. Native PCBKit check: one PCB error, J1 plated-hole/lead-envelope mismatch; zero PCB warnings; schematic zero electrical findings; 68 parts-set coverage notices.
- Independent KiCad CLI: DRC 22 custom `parts` library-not-enabled warnings, 0 unconnected pads and 0 footprint errors; ERC 23 corresponding footprint-library warnings, 0 errors. Local `parts.pretty` directory and project table entry exist, but KiCad's active configuration still does not enable the library. No clean configured-library sign-off.
- Workbook inventory found four byte-identical 31,057-byte copies (SHA `e7a4d100…`) and four byte-identical 33,430-byte copies (SHA `e4e688f8…`), plus older 7 Dec and 9 Dec snapshots. The two groups differ; canonical workbook and cell-level reconciliation remain unresolved. No workbook was edited.
- AMPUL AM4262 current listing reconfirmed at €5.86 excl. VAT/in stock with nominal 8 V / 1 A, centre-positive 5.5 × 2.1 mm; output quality, safety evidence and Singapore landed cost remain unqualified. Yuzu current custom page reconfirmed US$1.10/1U under 45U, making 20 keys US$22 before shipping/tax; homepage says no minimum, FAQ says 10-key minimum. Exact art/proof and physical fit remain pending.
- Dated active-board enclosure output remains 28/28 CAD checks; physical fit/thermal tests remain open. Prior U10 hotspot 91.8 °C at 50 °C ambient remains above PETG's stated 70 °C softening limit.
- **Disposition: ENGINEERING CANDIDATE — FABRICATION HOLD.** No electrical source, workbook, purchase or manufacturing output changed; no orders, payments, supplier contact, factory upload, submission or printing.

---

## Fresh scheduled verification — 28 December 2026, 03:13 SGT

See [03:13 source, factory and enclosure audit](../documentation/REV_P_SCHEDULED_VERIFICATION_2026-12-28_0313_SGT.md) and [current procurement addendum](PROCUREMENT_ADDENDUM.csv).

- Reopened PCBKit active electrical project `pvooy7m2oxmlqdp6v`, enclosure project `pd3g6keqbojt7i36j`, and reviewed the TTL 0.20 mm candidate separately. Active PCB/schematic/DESIGN hashes remain `b3192b4f…`, `bf033066…`, `b677a733…`; native PCBKit check remains 1 PCB error (J1 PJ-202AH plated-hole mismatch), 0 PCB warnings, schematic 0 electrical findings, 68 parts-set coverage notices. No active electrical source changed.
- Fresh local-only through-hole factory preflight: exit 1 due J1. It reports 112 parts / 81 BOM groups, 112 placements, 43 factory-oriented placements and 69 requiring preview review; 46 BOM groups lack factory numbers. R3 and DS1–DS8 have zero stock in the factory parts library, while separate exact-MPN distributor routes remain in the procurement addendum. Four intentional PCB-only mounting holes are omitted from the assembly BOM. No factory upload or manufacturing submission.
- Enclosure output reconciliation: `enclosure/out_active_20261227/manifest.json` matches active PCB hash `b3192b4f…` and its CAD report is 28 passed / 0 failed. Older default `enclosure/out/manifest.json` instead references `dff3cb57…` and is stale relative to active Rev P. Use only the dated active output set for current-board CAD reference. Physical fit/thermal qualification remains open; prior U10 thermal model hotspot 91.8 °C at 50 °C ambient remains a serious risk against PETG's stated 70 °C softening limit.
- Current public sourcing refresh: DigiKey Singapore PJ-202AH listing S$1.18 ex-GST / S$1.2862 incl. GST at qty 1, stock snapshot 33,259 and 17-week standard lead time; AMPUL AM4262 €5.86 excl. VAT/in stock with nominal 8 V, 1 A, centre-positive 5.5 × 2.1 mm but no sufficient ripple/regulation evidence or Singapore landed quote; Yuzu custom 20 × 1U base calculation US$22, KAM/MX compatibility supported, exact artwork and Singapore checkout pending.
- Workbook was not decoded or edited; BOM/order/inventory reconciliation remains open. KiCad archive remains stale; Y2 identity/output, 69 placement previews, configured-library DRC/ERC and physical enclosure tests remain open.
- **Disposition: ENGINEERING CANDIDATE — FABRICATION HOLD.** No purchases, payments, supplier contact, factory upload, manufacturing submission or printing.

---

## Fresh scheduled verification — 28 December 2026, 02:10 SGT

See [current procurement addendum](PROCUREMENT_ADDENDUM.csv).

- Reopened PCBKit active project `pvooy7m2oxmlqdp6v`; root hashes unchanged: PCB `b3192b4f94b8a2668e24fae9b9d55e2ff1f2d84f5d1ee61320d606884d0c42d1`, schematic `bf033066faba014465c290d1facb69e90345a60f03bc9e676d98d172c6c877a8`, DESIGN.md `b677a7334068ff9997dbfb5cfcf7edcb28415aae65fd669aca5ee5d7657bf580`.
- Explicit PCBKit check of the active root files: 1 PCB error, 0 PCB warnings; the sole error is J1 PJ-202AH lead-hole mismatch on all three terminals. Schematic electrical check: 0 errors / 0 warnings. 68 parts-set coverage notices remain. KiCad CLI 10.0.9 DRC: 22 local `parts` library-configuration warnings; ERC: 23 corresponding footprint-library warnings, 0 electrical errors. These are not a configured-library sign-off.
- J1 manufacturer datasheet (rev 1.05, 24 Jul 2025) confirms 2.0 mm actual centre pin and 5.5 × 2.1 mm mating plug. Current PCBKit local footprint has undersized drills (1.60 × 1.00 mm on pads 1/2 and 1.00 × 1.60 mm on pad 3). The set recommends a different PJ-202AH footprint; no substitution was made because surrounding copper, mask and full DRC must first be verified.
- Yuzu custom pricing page currently gives US$1.10/1U below 45U, so 20 keys have a US$22 base-price calculation before shipping/tax/import. Current FAQ says custom orders start at 10 keys (20 is eligible); no exact Singapore checkout total is published in retrieved material. KAM and MX cross stem, artwork proof and installed clearance remain to be confirmed.
- Adapter remains unqualified: AMPUL AM4262 is a nominal 8 V / 1 A centre-positive 5.5 × 2.1 mm candidate, but ripple/regulation and Singapore landed cost remain unverified. Keep current-limited 8.0 V bench supply for first bring-up.
- Enclosure project status remains 28/28 CAD checks; physical fit and thermal qualification remain open, and PETG versus ASA is not decided. Purchasing workbook copies remain unreconciled; the canonical workbook was not edited. 69 factory placement previews, Y2 physical identity/output, stale KiCad archive and BOM/order/inventory reconciliation remain open.
- Disposition: ENGINEERING CANDIDATE — FABRICATION HOLD. No purchases, payments, supplier contact, factory upload, manufacturing submission or printing.


---
## Fresh scheduled verification — 27 December 2026, 13:17 SGT

See [13:17 engineering and sourcing audit](../documentation/REV_P_SCHEDULED_VERIFICATION_2026-12-27_1317_SGT.md) and [current procurement addendum](PROCUREMENT_ADDENDUM.csv).

- Active PCBKit electrical source remains unchanged: PCB SHA-256 `b3192b4f94b8a2668e24fae9b9d55e2ff1f2d84f5d1ee61320d606884d0c42d1`; schematic SHA-256 `bf033066faba014465c290d1facb69e90345a60f03bc9e676d98d172c6c877a8`.
- Fresh PCBKit check: 1 PCB error, 0 PCB warnings; the error is J1 lead-hole mismatch. Schematic: 0 electrical findings. 68 parts-set coverage notices remain. KiCad CLI 10.0.9 still reports 22 DRC library configuration warnings and 23 ERC footprint-link warnings, 0 unconnected pads, 0 footprint errors, 0 ERC errors. Temporary isolated config test did not resolve the project-local `parts` library warning.
- J1 measured from active board: pad 1 VIN_RAW at (225,175), pad 2 GND at (219,175), pad 3 unconnected at (222,179.7), board rotation 180°. Manufacturer drawing confirms the 2.0 mm actual centre pin and recommended elongated slots; active drills are not qualified. PCBKit suggested footprint substitution was not adopted because a prior trial caused 17 DRC findings.
- Current sourcing: DigiKey Singapore exact PJ-202AH listing S$1.18 ex-GST at qty 1; AMPUL AM4262 €5.86 excl. VAT, but ripple/regulation and Singapore landed cost unverified; Yuzu custom 20-key price is US$22 base (20 × US$1.10), plus US$15 shipping to most destinations, exact Singapore checkout still pending. See procurement addendum.
- PETG enclosure CAD remains 28/28 with matching active-board manifest; no physical fit/thermal validation. PETG vs ASA unresolved. KiCad source archive remains stale. Workbook and all procurement records remain unreconciled. Y2 remains user-owned and its physical marking/output needs verification.
- **Disposition: ENGINEERING CANDIDATE — FABRICATION HOLD.** No design source, BOM quantity, workbook or manufacturing output changed. No purchases, payments, supplier contact, factory submission or printing.

---

## Fresh verification — 27 December 2026, 11:18 SGT

See [11:18 scheduled verification audit](../documentation/REV_P_SCHEDULED_VERIFICATION_2026-12-27_1118_SGT.md).

- GitHub `main` starting head for this run was `e4b5646bc008ae7e8f484beaaeb60c7ab8a2b6de`; audit and procurement addendum were updated and subsequently rechecked.
- Active PCBKit source hashes remain PCB `b3192b4f94b8a2668e24fae9b9d55e2ff1f2d84f5d1ee61320d606884d0c42d1`, schematic `bf033066faba014465c290d1facb69e90345a60f03bc9e676d98d172c6c877a8`. No electrical source changed.
- J1 Same Sky PJ-202AH datasheet confirms Ø2.0 mm jack centre pin and 5.5×2.1 mm mating-plug standard. Existing custom footprint drill geometry remains unqualified pending manufacturer CAD overlay or physical sample. JLCPCB exact-MPN listing surfaced US$1.3060 at qty 1 and stock snapshot 136; parts in its library are for PCBA only, not separately shipped.
- KiCad CLI still reports 22 DRC library-configuration warnings and 23 ERC footprint-link warnings; 0 unconnected pads, 0 footprint errors and 0 ERC errors. A temporary configuration test did not clear them. No clean configured-library sign-off.
- Yuzu current homepage/FAQ checked 27 Dec: advertises US$64 for a standard 65% custom set, not a verified price for this exact 20-key keypad. The prior US$22 estimate is now marked unconfirmed by current pricing. KAM, custom legends, MX cross-mount and photo approval remain feasible; exact quote, proof and installed clearance pending.
- AMPUL AM4262 price was not freshly verified this run; prior €5.86 is a dated indicative observation only. Regulation/ripple, safety evidence and Singapore landed cost remain unqualified.
- PETG enclosure outputs remain in PCBKit with prior 28/28 CAD checks and matching active-board manifest; no physical print/fit/thermal test was done. PETG versus ASA remains undecided.
- KiCad source archive remains stale; workbook/BOM/order/inventory reconciliation remains open. Y2 exact MPN remains unrecorded.
- **Disposition: ENGINEERING CANDIDATE — FABRICATION HOLD.** No purchase, payment, supplier contact, factory submission or printing.

---

## Fresh verification — 27 December 2026, 09:17 SGT

See [scheduled verification audit](../documentation/REV_P_SCHEDULED_VERIFICATION_2026-12-27_0917_SGT.md) and [adapter/keycap sourcing refresh](../purchasing/PRICE_CHECK_2026-12-27_0917_SGT.md).

- Actual GitHub main starting head was a354c29c0d3a68824f478fd9ceacb44b77272a15; subsequent audit and sourcing commits were added after review.
- Active PCBKit electrical project remains pvooy7m2oxmlqdp6v. Root PCB SHA-256 b3192b4f94b8a2668e24fae9b9d55e2ff1f2d84f5d1ee61320d606884d0c42d1; schematic SHA-256 bf033066faba014465c290d1facb69e90345a60f03bc9e676d98d172c6c877a8. Explicit PCBKit check of these two files: 0 native errors, 0 native warnings, 0 PCB design findings, 0 schematic electrical findings. 68 parts-set coverage notices remain, including Y2 without exact MPN.
- Independent KiCad CLI 10: DRC 22 warnings, 0 unconnected pads, 0 footprint errors; ERC 23 warnings, 0 errors. Warnings are unresolved project-local parts library configuration. No configured-library sign-off.
- PJ-202AH mates nominally with 5.5×2.1 mm plug; 2.0 mm is jack centre-pin diameter. AMPUL AM4262 is now the preferred nominal adapter candidate (8 V/1 A, centre-positive, €5.86 ex VAT), but output quality, safety/compliance and Singapore landed cost remain unverified.
- Yuzu is the preferred custom 20×1U keycap route: KAM profile, standard MX cross-mount, 10-key minimum, indicative US$22 plus shipping for 20 keys. Exact proof and installed clearance remain pending.
- GitHub multipart KiCad source archive is explicitly marked STALE. Workbook copies under purchasing, release/01 and release/04 share one blob; release/05 workbook has a different blob. Canonical workbook and BOM/order/inventory reconciliation remain open.
- PETG enclosure CAD report remains 28/28, but physical fit/thermal testing and PETG-versus-ASA choice remain open.
- **Disposition: ENGINEERING CANDIDATE — FABRICATION HOLD.** No purchases, payments, supplier contact, factory submissions or printing.

---

## Fresh authoritative check — 27 December 2026, 08:12 SGT

See [current engineering audit](../documentation/REV_P_CURRENT_AUDIT_2026-12-27_0812_SGT.md). This section supersedes conflicting earlier statements below.

- GitHub `main` starting head for this run: `f5687c20092d7f1de18e5acbb9e8e143c9f67565`.
- Active PCBKit root source hashes remain PCB `b3192b4f94b8a2668e24fae9b9d55e2ff1f2d84f5d1ee61320d606884d0c42d1`, schematic `bf033066faba014465c290d1facb69e90345a60f03bc9e676d98d172c6c877a8`; no electrical source changed.
- PCBKit native check: 0 semantic errors / 0 native warnings; 68 parts-set coverage notices remain (Y2 has no exact MPN). KiCad CLI 10.0.9 separately reports 22 DRC violations, 0 unconnected items, 0 footprint errors, and 23 ERC warnings / 0 errors, all still associated with project-local footprint library/link configuration. No clean configured-library DRC/ERC sign-off.
- J1 Same Sky PJ-202AH pad-centre pattern matches the published recommended layout, but existing oval drills are not qualified against the recommended elongated plated slots. Keep footprint unchanged; obtain native CAD or measure a physical sample before fabrication.
- The current workbook `purchasing/6502_RevP_Order_and_Inventory.xlsx` **does exist** on GitHub. Its relationship to other workbook copies and all order/inventory records remains to be reconciled; do not call it absent or fully reconciled.
- Enclosure project `pd3g6keqbojt7i36j` contains PETG active-board-derived outputs. Manifest board hash matches active PCB; report is 28/28 passed; base/top STEP, GLB, STL and two 3MF plates exist. This is CAD verification only. Physical fit and thermal tests remain open; PETG versus ASA is undecided.
- Adapter AMPUL AM4262 remains a candidate at €5.86 excl. VAT; published specs list 8 V / 1 A, centre-positive and 5.5 × 2.1 mm. Output tolerance/ripple, safety evidence and Singapore landed cost remain unqualified. Yuzu custom 20 × 1U keycaps list at US$22 before shipping; KAM/custom legends are feasible, but exact proof, installed fit and exact Singapore checkout shipping remain unapproved.
- **Disposition: HOLD — first-prototype engineering candidate only; not approved for fabrication or production.** No purchase, payment, factory submission or paid print was made.

---

# Rev P release and order status — refreshed 25 December 2026, 19:15 SGT

**Current disposition: BARE-BOARD PROTOTYPE ORDER CANDIDATE — the 1 January 2027 J1-fixed Gerber ZIP may be used for a first prototype PCB order after the user reviews the layer/drill mapping. Not approved for PCBA assembly or production.** Latest explicit active-root PCBKit check: 0 errors and four warnings, all intentional board-only mounting-hole footprints H1–H4. KiCad DRC: 0 unconnected pads and no reported copper-clearance violations; 22 custom-library configuration warnings. ERC: no errors and 23 custom-library configuration warnings. SW21 is retained with pads 1+3 = RESET_N and pads 2+4 = GND for external momentary switch wiring. This current check supersedes older historical SW21 error counts below.

The active PCBKit root is still not synchronized to the GitHub KiCad source archive. The current local PCBKit J1 source identifies Same Sky PJ-202AH; manufacturing BOM and placement records have been updated, but the compressed KiCad archive remains stale. J1 terminal orientation is now confirmed to match the manufacturer drawing; the existing oval drills and lands do not match the specified elongated plated slots. Enclosure source remains stale relative to the active PCB and cannot be freshly rebuilt in the current case-project environment because OCP and CadQuery are unavailable. The previous placement review still has 74 of 116 entries flagged. AMPUL AM4262 is a candidate adapter only; regulation/ripple and Singapore delivery are unverified. Yuzu custom keycap proof and physical fit remain pending. See [21:15 scheduled audit](../documentation/REV_P_SCHEDULED_REFRESH_2026-12-23_2115_SGT.md).

No orders, payments, quote uploads, fabrication submissions or paid print jobs have been made.

## Current source and board verification
- Authoritative KiCad source is the live PCBKit project `pvooy7m2oxmlqdp6v`; the GitHub source archive was refreshed on 8 Dec 2026. The earlier GitHub backup was stale (function labels RESET/GO/STEP/EXAM and C29=3.9 nF); the current source is 0–9, A–F, R/G/S/X and C29=2.2 nF.
- Integrated two-layer through-hole PCB, 240 × 200 mm, 1.6 mm FR-4. CPU Y2 1 MHz directly clocks PHI0; separate 1.8432 MHz Y1 divided by four to 460.8 kHz for ACIA.
- KiCad 10 DRC: zero errors, zero unconnected pads and zero footprint errors; 22 warnings are custom `parts` library configuration only. ERC: zero errors; 23 local footprint-link configuration warnings for the same custom library setup.
- Schematic/PCB parity: zero connected-pad net mismatches; 34 explicit NC pins and four intentional PCB-only mounting holes. Address decoder passes all 65,536 addresses.
- Current PCBKit Gerber export: 10 Gerber files, closed outline, 1,012 plated holes (including three slots), 64 non-plated holes, 112 placements (109 top / 3 bottom), 81 BOM lines. 46/112 parts lack LCSC/JLCPCB codes; this is bare-board fabrication, not turnkey assembly.
- Current one-week PCB fabrication download is in `manufacturing/GERBER_DOWNLOAD.txt`. Inspect the factory preview before submitting any order.

## Enclosure
- Current board-derived ASA case: 36 mechanical checks passed, zero failed. Base 245.8 × 205.8 × 14.1 mm; top 249.4 × 209.4 × 40.0 mm; both fit a 256 mm bed separately.
- Displays, ZIF lever, connectors, barrel plug access, 1U MX keycap envelope, four M3 × 5.7 mm heat-set inserts and four M3 × 8 mm screws pass CAD checks.
- User accepts 2.50 mm roof-to-heatsink CAD clearance for the first prototype. Verify actual heatsink and mounting hardware before assembly.
- Current case package: `release/03_enclosure/RevP_ASA_Case_2026-12-08.zip.xz`; run `release/03_enclosure/reassemble_case.sh` to recover the ZIP and verify its SHA-256.

## User decisions and remaining procurement
- User accepts the modelled 5 V PDN concern for first-prototype evaluation; do not delay the prototype solely for the 2.52 Ω / 100 MHz model result. Measure ripple at MAX7219 U6 under full display load; this is not production sign-off.
- Key legends confirmed: `0 1 2 3 / 4 5 6 7 / 8 9 A B / C D E F / R G S X`. Use standard 1U MX-cross-stem caps; exact profile/supplier remains open.
- Switches provisionally CHERRY MX2A-11NW linear 5-pin PCB mount; confirm feel before buying, but it does not block bare-board fabrication.
- Adapter target: regulated 8 V DC, 1 A, centre-positive 5.5 mm OD × 2.00 mm ID plug for CUI PJ-102A. No exact SKU confirmed; 5.5 × 2.1 and 5.5 × 2.5 mm plugs are not approved substitutes. J4 offers separate regulated 5 V bring-up input via JP1.
- R11 is sourced as Yageo MFR-25FBF52-10K, 10 kΩ, 1%, 250 mW axial THT; LCSC C1519255. Recheck live price and stock at order time.

## First-article tests
Measure 5 V ripple, regulator/heatsink temperature, CPU/ACIA clocks, UART levels, keypad, MAX7219 and EEPROM CE/OE/WE timing and full-image readback. Do not describe the design as production-ready until physical validation is complete.

## Fresh scheduled verification — 23 December 2026, 10:16 SGT
- Reopened PCBKit projects and GitHub `main`. Current GitHub HEAD before this correction was `7cc176a55c6f180176c1b45e7cdef699916416b7`.
- Recomputed authoritative PCBKit source hashes: `board.kicad_sch` = `40632c665f4bc92237eb83cdf769eede6056d788be1c8366f0e028274ecebfda`; `board.kicad_pcb` = `ff1c486d436f16d77287ca84c054532d1a3a3a195b5a8e90773e12478d56a5d7`.
- Ran `pcbkit check board.kicad_sch board.kicad_pcb --json --all` against those explicit root files. Result: **3 errors and 4 warnings**, not 3 errors and 15 warnings. The 3 errors remain two SW21 joined-contact schematic errors and one SW21 footprint-land mapping error. The 4 warnings are H1–H4 board-only mechanical mounting holes. The eleven stacked-track warnings are still cleared. No schematic or PCB source was modified.
- The earlier 08:14 release-status header and older historical entries still contain pre-cleanup counts; this 10:16 section is the latest authoritative native check and supersedes those older warning counts.
- Separate enclosure project remains blocked: its board SHA-256 is `dff3cb57e2b802e8406860777159d956a0a90a91e26515cee066771a7b2f798f`, not the active cleaned board hash above; its schematic also differs. Existing outputs are PETG and the sandbox lacks Python `OCP`. No enclosure outputs were regenerated.
- Current public supplier refresh: element14 Singapore lists exact Kingbright SC56-11EWA, 430 in stock, S$2.650 incl GST each at qty 1 and S$2.170 incl GST each at qty 10. Eight at qty-1 tier = S$21.20 incl GST before delivery; 10 at qty-10 tier = S$21.70 incl GST before delivery (two spares). DigiKey lists 9,748 at S$3.62 ex-VAT; Mouser lists 1,220 at S$3.45. No MPN substitution. Sources: https://sg.element14.com/kingbright/sc56-11ewa/display-seven-segment-19-05mm/dp/1142441 ; https://www.digikey.sg/en/products/detail/kingbright/SC56-11EWA/2163728 ; https://www.mouser.sg/en/ProductDetail/Kingbright/SC56-11EWA
- Yuzu's current custom keycap page prices orders below 45u at US$1.10/u, so 20 × 1u remains US$22 before shipping. The page confirms made-to-order customization and photo approval; the current public page does not confirm a fixed US$15 Singapore shipping amount. Treat US$37 delivered as an older indicative estimate only, not a current checkout quote. KAM remains preferred but exact profile, legends, clearance and final delivered cost are not approved. Source: https://yuzukeycaps.com/custom-keycaps
- No exact regulated 8 V DC, ≥1 A, centre-positive 5.5 × 2.00 mm adapter was established. The 5.5 × 2.1 mm and 2.5 mm alternatives remain rejected. Use the current-limited 8.0 V bench supply for initial bring-up.
- BOM quantities, order quantities, inventory ownership, workbook and electrical source were not changed. No order, payment, quote upload, fabrication submission or paid print.
- **Disposition: HOLD — first-prototype candidate only; not production-approved.** Next gates: physical SW21 continuity/orientation and coordinated correction; classify H1–H4; refresh GitHub KiCad binary archive and manufacturing outputs from the cleaned PCB; rebase and revalidate ASA enclosure; reconcile binary purchasing workbook; complete first-article electrical, thermal and mechanical tests.

## Price-display clarification — 23 December 2026, 10:16 SGT
The element14 result labels the main displayed price as S$2.650 at quantity 1 and shows the GST-inclusive equivalent in parentheses as S$2.8885. At quantity 10 the corresponding figures are S$2.170 ex-GST and S$2.3653 incl-GST. Therefore eight at the single-unit tier total S$23.108 incl-GST before delivery; ten at the quantity-10 tier total S$23.653 incl-GST before delivery. This clarification supersedes the incorrectly labelled and calculated figures in the immediately preceding 10:16 sourcing bullet. Source: https://sg.element14.com/kingbright/sc56-11ewa/display-seven-segment-19-05mm/dp/1142441


## Fresh source/enclosure reconciliation — 23 December 2026, 12:19 SGT

See [REV_P_SOURCE_ENCLOSURE_RECONCILIATION_2026-12-23_1219_SGT.md](../documentation/REV_P_SOURCE_ENCLOSURE_RECONCILIATION_2026-12-23_1219_SGT.md) for the fresh PCBKit and GitHub comparison. The authoritative board remains 3 errors/4 warnings (SW21: two schematic joined-contact errors and one footprint-land error; H1–H4: four mechanical warnings). The separate enclosure project has different schematic and PCB hashes from the authoritative source. Its saved 28-check report and build manifest are PETG, not ASA; OCP is unavailable, so no current ASA rebuild has been verified. The older enclosure README's 36-check ASA statement must not be treated as verification of these current case-project files. Adapter remains unqualified; KAM keycaps remain provisional. The workbook and order/inventory records were not reconciled in this run. **Disposition remains HOLD — first-prototype candidate only; not approved for fabrication or production.**


## Scheduled verification — 23 December 2026, 13:17 SGT

See [REV_P_SCHEDULED_VERIFICATION_2026-12-23_1317_SGT.md](../documentation/REV_P_SCHEDULED_VERIFICATION_2026-12-23_1317_SGT.md). A fresh native PCBKit check on the authoritative project confirms **3 errors and 4 warnings**: two SW21 joined-contact schematic errors, one SW21 footprint-land mapping error, and four board-only H1–H4 warnings. Active source hashes remain `40632c665f4bc92237eb83cdf769eede6056d788be1c8366f0e028274ecebfda` (schematic) and `ff1c486d436f16d77287ca84c054532d1a3a3a195b5a8e90773e12478d56a5d7` (PCB). No physical SW21 continuity/orientation evidence was available; no electrical edit was made. Enclosure project remains unsynchronized and OCP remains unavailable, so no fresh ASA output. Current element14 and Yuzu public pricing is recorded in the audit; exact Singapore keycap shipping and an exact 8 V / 1 A / 5.5 × 2.00 mm adapter remain unqualified. Workbook/BOM/order/inventory records were not changed. **HOLD — first-prototype candidate only; not approved for fabrication or production.**


## Active PCBKit correction — 23 December 2026, 16:18 SGT

See [REV_P_ACTIVE_PCBKIT_CORRECTION_2026-12-23_1618_SGT.md](../documentation/REV_P_ACTIVE_PCBKIT_CORRECTION_2026-12-23_1618_SGT.md). In the active PCBKit working copy, SW21's custom symbol contact groups were corrected to B3F-1000's joined pins 1+3 and 2+4; PCB pad numbers 2 and 3 were swapped in place to match the canonical lands. All four physical pads were retained for the user's external wired reset switch. The active-root native check now reports **0 PCB errors, 4 H1–H4 mechanical warnings, 0 schematic errors and 0 schematic warnings**. KiCad reports zero unconnected pads and zero clearance violations; its 22 DRC and 23 ERC warnings are local custom footprint-library configuration/link warnings. All net classes and the global minimum are 0.25 mm. This is not JLCPCB DFM approval. The active PCBKit hashes now differ from the GitHub compressed KiCad archive, which has not yet been rebuilt; no new Gerbers or manufacturing package were released. Adapter remains unqualified; Yuzu's 20-key price remains US$22 before shipping, with exact Singapore checkout total unconfirmed. No BOM quantities, workbook, inventory or order records changed. **HOLD — first-prototype candidate only; not approved for fabrication or production.**


## Active-root verification and sourcing refresh — 23 December 2026, 17:15 SGT

See [REV_P_ACTIVE_ROOT_AUDIT_2026-12-23_1715_SGT.md](../documentation/REV_P_ACTIVE_ROOT_AUDIT_2026-12-23_1715_SGT.md). The active PCBKit source now passes its targeted semantic check with **0 errors**: the schematic has 0 errors/warnings and the PCB has 4 warnings for intentional board-only H1–H4 mounting holes. KiCad DRC reports 0 clearance violations, 0 unconnected pads and 0 footprint errors; 22 DRC warnings and 23 ERC warnings are custom `parts` library configuration/link warnings. The global minimum and all eight net classes are 0.25 mm.

SW21 is retained as a four-pad landing footprint for the external wired momentary reset switch. Verified active pad nets are pad 1 and pad 3 = RESET_N; pad 2 and pad 4 = GND, matching the B3F-1000 internal pairs 1+3 and 2+4.

A local factory package was generated and held against the active board. It contains 12 Gerber/drill/job outputs, 112 BOM references in 81 groups and 116 placements. It remains blocked by H1–H4 not being in the schematic/BOM. 74 placements require visual review; no JLCPCB upload or quote was submitted. Some factory-coded parts are currently zero stock (R3 C1371014 and SC56-11EWA C6671987), and many parts have no factory code, so turnkey assembly is not qualified.

The GitHub ASA enclosure report records 36/36 checks passing but its recorded board hash differs from the current active PCB hash; it is not a fresh enclosure verification. The separate PCBKit enclosure project remains a different PETG artefact. Rebase the ASA case on the current PCB before relying on its outputs.

Current accessory search: Yuzu custom 1U keycaps are US$1.10 each below 45 units (US$22 for 20) plus shipping listed at US$15 to most destinations; exact Singapore checkout amount and import charges remain unconfirmed. A custom KAM profile with the exact 20 legends remains the preferred candidate, pending proof and physical clearance. No exact 8 V / ≥1 A / centre-positive / 5.5 × 2.00 mm adapter was found. 8 V / 1 A and 9 V / 1 A examples with 5.5 × 2.1 mm plugs are rejected; use the current-limited 8.0 V bench supply for initial bring-up.

BOM, supplier order lists, inventory checklist and workbook were not changed because no new adapter SKU or complete keycap quote is approved. **Disposition remains HOLD — first-prototype engineering candidate only; not approved for fabrication or production.** No orders, payments, paid prints, external quote uploads or fabrication submissions.


## Scheduled refresh — 23 December 2026, 19:18 SGT

See [REV_P_SCHEDULED_REFRESH_2026-12-23_1918_SGT.md](../documentation/REV_P_SCHEDULED_REFRESH_2026-12-23_1918_SGT.md). Fresh active PCBKit root hashes are PCB `4eaaace22a321bbe30ee69dd5a4a62bd7e5b4d2112c8d7f6041a17a2cf00e99c`, schematic `05e2f122ebe6eba134ada10c132b145ec6fd07dd3119cbcad928a12cb5b5fd5b`, and project `09baea276ff0b1b6ddcf11efdf7227b40e87f8d51f1f4787b139eaab7e4c3513`. Fresh semantic check: 0 errors, 4 H1–H4 mechanical warnings. KiCad DRC: 22 custom library warnings, zero unconnected pads and no clearance violation reported. ERC: 23 custom library warnings. SW21 remains 4 pads, 1+3 RESET_N and 2+4 GND for external momentary wiring.

Public sourcing refresh: Yuzu custom 1U pricing remains US$1.10 each below 45U; 20 caps = US$22 base, current shipping guidance says US$15 to most destinations and Singapore usually under a week after dispatch, but checkout total and final artwork proof remain pending. Element14 Singapore lists exact Kingbright SC56-11EWA, 430 stock, S$2.650 ex-GST at qty 1 and S$2.170 ex-GST at qty 10; 8 pcs = S$23.108 incl GST before delivery, 10 pcs = S$23.653 incl GST before delivery. These are public snapshots, not reserved stock. No exact 8 V / >=1 A / centre-positive / 5.5 x 2.00 mm adapter was verified.

No BOM/order/inventory/workbook changes: the adapter remains unqualified, keycap proof and checkout remain pending, and factory/enclosure blockers remain. The active PCBKit root still differs from the GitHub KiCad archive; ASA enclosure outputs remain based on an older board hash. **HOLD — first-prototype engineering candidate only; not approved for fabrication or production.** No purchases, payments, external quote uploads or fabrication submissions.


## Scheduled engineering audit — 23 December 2026, 20:15 SGT

See [REV_P_SCHEDULED_AUDIT_2026-12-23_2015_SGT.md](../documentation/REV_P_SCHEDULED_AUDIT_2026-12-23_2015_SGT.md). A fresh targeted check of the active PCBKit root files reports 0 PCBKit errors and four warnings for intentional board-only H1–H4 mounting holes. KiCad DRC reports zero unconnected pads and no copper-clearance violation; its 22 warnings are custom `parts` footprint-library configuration warnings. ERC reports zero errors and 23 custom footprint-library configuration/link warnings. Active PCB, schematic and project SHA-256 values are recorded in the audit. SW21 remains retained with pads 1+3 RESET_N and pads 2+4 GND for the external wired reset switch.

Current public procurement observations: Element14 Singapore lists exact Kingbright SC56-11EWA at S$2.650 ex-GST each for qty 1 and S$2.170 ex-GST each at qty 10; 8 units are S$23.108 incl. GST before delivery, while 10 are S$23.653 incl. GST before delivery. Yuzu confirms custom 1U keycaps at US$1.10/u below 45u and US$15 shipping to most destinations; 20 caps imply a US$37 planning subtotal, but the exact Singapore checkout charge remains unconfirmed. KAM remains preferred pending photo proof and physical fit. No exact regulated 8 V / ≥1 A / centre-positive / 5.5 × 2.00 mm adapter was verified; 2.1 mm and 2.5 mm alternatives remain rejected.

H1–H4 still block clean factory BOM representation; 74/116 placements previously needed visual review; the previous ASA enclosure outputs do not match the active PCB hash. No BOM quantities, order lists, inventory, workbook, PCB, schematic, Gerbers or enclosure files were changed. No orders, payments or fabrication submissions. **HOLD — first-prototype engineering candidate only; not approved for fabrication or production.**


## Scheduled source and procurement refresh — 23 December 2026, 21:15 SGT

- Re-read GitHub `main`; latest commit before this refresh was `51014ec734acbc178f63365340a65b5d1924a771`. Reopened the authoritative PCBKit root project `pvooy7m2oxmlqdp6v` and ran a new explicit check of `board.kicad_sch` and `board.kicad_pcb`.
- Active PCB SHA-256 remains `4eaaace22a321bbe30ee69dd5a4a62bd7e5b4d2112c8d7f6041a17a2cf00e99c`; schematic `05e2f122ebe6eba134ada10c132b145ec6fd07dd3119cbcad928a12cb5b5fd5b`; project `09baea276ff0b1b6ddcf11efdf7227b40e87f8d51f1f4787b139eaab7e4c3513`. Native targeted check: 0 errors and four warnings, all H1–H4 board-only mounting holes. KiCad DRC: 0 unconnected items; 22 local custom-library warnings. ERC: 23 custom-library warnings and no errors. Global and eight net-class clearances remain 0.25 mm. SW21 remains four physical pads with 1+3 RESET_N and 2+4 GND for external momentary switch wiring.
- The root schematic check also reports many part records absent from PCBKit's local electrical parts set (including passives, displays, ICs, switches and connectors). This is a sourcing/library qualification gap, not an ERC error; it remains unsafe to claim turnkey assembly qualification.
- Refreshed public procurement pages: Element14 Singapore exact Kingbright SC56-11EWA listing reports 430 in stock, 9-week manufacturer lead time, S$2.650 incl-GST display at qty 1 and S$2.170 incl-GST at qty 10 (page table's parentheses show the GST-inclusive values: S$2.8885 and S$2.3653 respectively; the base values are ex-GST). Eight at single-unit tier = S$23.108 incl GST before delivery; ten at qty-10 tier = S$23.653 incl GST before delivery. DigiKey Singapore lists same exact MPN at S$3.62 before VAT, 9,748 in stock, 8-week manufacturer lead time. These are unreserved public snapshots.
- Yuzu custom keycaps page still confirms US$1.10 per 1U below 45u; 20 caps = US$22. Yuzu's current shipping page states US$15 to most countries, and Singapore delivery is usually under a week after dispatch; actual country shipping is determined at checkout. Custom keycaps are made to order, with up to 9 working days production and a photo approval before shipping. KAM remains the preferred profile candidate; exact artwork and physical fit against the switch/roof clearance remain unapproved.
- Adapter search did not identify an exact regulated 8 V DC, ≥1 A, centre-positive supply with 5.5 × 2.00 mm plug. Newly surfaced 8 V/1 A options were 5.5 × 2.1 mm, and the 8 V/1 A Jex listing is out of stock and also 2.1 mm; these are not approved. Continue current-limited 8.0 V bench supply for bring-up.
- Separate case project `pd3g6keqbojt7i36j` was rechecked. It still lacks OCP and CadQuery, and its saved board/schematic are not reconciled with the active root; no fresh ASA geometry or print files were generated. The existing case output must not be treated as current-board verification.
- No PCB/schematic, BOM quantities, order lists, inventory ownership, workbook, enclosure outputs, Gerbers or drill files were changed. No orders, payments, quote uploads, fabrication submissions or paid prints. The GitHub KiCad source archive remains unsynchronized to the active PCBKit root.

**Disposition: HOLD — first-prototype engineering candidate only; not approved for fabrication or production.** Next useful gates: resolve H1–H4's mechanical-only representation without polluting the electrical BOM; make custom KiCad libraries portable; rebuild the source archive; visually review the 116-entry factory placement list (74 previously flagged); restore CAD dependencies and rebase the ASA enclosure to the active PCB; verify exact adapter or retain bench supply; approve keycap artwork and fit.


## Scheduled native verification — 24 December 2026, 01:15 SGT

See [REV_P_SCHEDULED_VERIFICATION_2026-12-24_0115_SGT.md](../documentation/REV_P_SCHEDULED_VERIFICATION_2026-12-24_0115_SGT.md). Fresh KiCad CLI rerun on the active PCBKit root: DRC 22 custom `parts` library configuration warnings, zero unconnected items and zero footprint errors; ERC 23 custom-library link warnings and zero errors. Drill export succeeded. Active PCB SHA-256 is `4eaaace22a321bbe30ee69dd5a4a62bd7e5b4d2112c8d7f6041a17a2cf00e99c`; schematic SHA-256 is `05e2f122ebe6eba134ada10c132b145ec6fd07dd3119cbcad928a12cb5b5fd5b`. The 0.25 mm clearance requirement and SW21 four-pad external-reset mapping remain unchanged. The enclosure source remains hash-mismatched and its historical outputs are not qualified against the active PCB. New Singapore adapter listings remain wrong voltage and/or 2.1/2.5 mm plug; exact 8 V / ≥1 A / centre-positive / 5.5 × 2.00 mm supply is still unverified. Keycap proof and fit remain pending. No design or procurement quantities changed. **HOLD — first-prototype candidate only; not approved for fabrication or production.**


## Scheduled verification — 24 December 2026, 02:19 SGT

See [02:19 native verification and sourcing refresh](../documentation/REV_P_SCHEDULED_VERIFICATION_2026-12-24_0219_SGT.md). Reopened authoritative PCBKit project `pvooy7m2oxmlqdp6v` and reran native checks. PCBKit: 0 errors, four H1–H4 board-only mounting-hole warnings. KiCad 10.0.9 DRC: 22 custom `parts` library configuration warnings, zero unconnected pads and zero footprint errors. ERC: 23 custom-library configuration/link warnings, zero errors. Direct footprint inspection confirms SW21 pad nets 1=RESET_N, 2=GND, 3=RESET_N, 4=GND. Active root hashes: PCB `4eaaace22a321bbe30ee69dd5a4a62bd7e5b4d2112c8d7f6041a17a2cf00e99c`; schematic `05e2f122ebe6eba134ada10c132b145ec6fd07dd3119cbcad928a12cb5b5fd5b`. The separate enclosure environment still lacks OCP/CadQuery and its old STEP/STL outputs are not requalified. Current public listings: exact SC56-11EWA at Element14 Singapore 430 stock; 8 units S$23.108 incl GST before delivery at single-unit tier, or 10 units S$23.653 incl GST before delivery at quantity-10 tier; Yuzu 20 custom 1u keycaps US$22 plus destination-dependent shipping, artwork and physical fit still pending. No exact 8 V / >=1 A / centre-positive / 5.5 × 2.00 mm adapter SKU established. No BOM quantities, purchasing workbook, inventory, electrical source or manufacturing outputs changed. **HOLD — first-prototype candidate only; not approved for fabrication or production.**

## Fresh native verification correction — 24 December 2026, 03:12 SGT

See [03:12 scheduled verification](../documentation/REV_P_SCHEDULED_VERIFICATION_2026-12-24_0312_SGT.md). The active PCBKit root was reopened and rechecked. Current root hashes are PCB `4eaaace22a321bbe30ee69dd5a4a62bd7e5b4d2112c8d7f6041a17a2cf00e99c` and schematic `05e2f122ebe6eba134ada10c132b145ec6fd07dd3119cbcad928a12cb5b5fd5b`. PCBKit semantic check: 0 errors, 4 warnings (H1–H4 board-only mounting holes). KiCad DRC: 0 unconnected pads and 0 footprint errors, with 22 custom `parts` library registration warnings. ERC: 0 errors and 23 custom-library link warnings. SW21 remains pads 1+3 = RESET_N and 2+4 = GND. The electrical parts-set report separately identifies numerous MPNs absent from the local PCBKit parts set; this is a procurement/library qualification gap, not an ERC error.

**Important qualification:** the case-project PCB hash remains different from the active board hash, so historical case geometry checks and STEP/STL files are not qualified against this active PCB. The case sandbox lacks OCP/CadQuery and no fresh case rebuild was performed. The 74/116 placement-review flags remain outstanding. A new Singapore adapter search again found only rejected near-matches (9 V / 1 A with 2.1 mm plug; 9 V AC/AC with 2.5 mm plug); no exact 8 V DC / ≥1 A / centre-positive / 5.5 × 2.00 mm SKU was verified. KAM keycaps remain provisional pending proof and physical fit. BOM, order/inventory records and workbook remain unchanged. **HOLD — first-prototype engineering candidate only; not approved for fabrication or production.** No purchase, payment or manufacturing submission.


## Scheduled native and factory audit — 24 December 2026, 04:11 SGT

See [04:11 native and factory audit](../documentation/REV_P_SCHEDULED_NATIVE_FACTORY_AUDIT_2026-12-24_0411_SGT.md). Reopened PCBKit Single Board Rev P project `pvooy7m2oxmlqdp6v`. Current PCBKit source hashes: schematic `05e2f122ebe6eba134ada10c132b145ec6fd07dd3119cbcad928a12cb5b5fd5b`; PCB `4eaaace22a321bbe30ee69dd5a4a62bd7e5b4d2112c8d7f6041a17a2cf00e99c`. Fresh PCBKit semantic check: 0 errors, 4 warnings for H1–H4 board-only mechanical mounting holes. KiCad 10.0.9 DRC: 22 custom-library configuration warnings, 0 unconnected pads and 0 footprint errors. ERC: 23 custom-library link warnings, 0 errors. Global and eight net-class minimum clearance settings are 0.25 mm. SW21 remains the four-pad external reset footprint, pads 1+3 RESET_N and 2+4 GND.

A new local-only `pcbkit factory board.kicad_pcb --through-hole` package was generated and held against the active board; no quote/upload was performed. It contains 10 Gerber files, PTH/NPTH drill files and a job file; BOM has 112 references in 81 groups and placement file has 116 entries. The package is blocked by H1–H4 absent from the schematic-derived BOM. 74 placement entries need visual review; SW21 orientation/pin-1 direction also needs factory-preview confirmation. Forty-seven references lack factory/LCSC codes. The factory availability check reports 0 stock for R3 (C1371014) and DS1–DS8 (C6671987). No substitute was approved. The local package was not copied into release manufacturing files.

Fresh public adapter results again do not qualify an exact match: the surfaced 8 V/1 A Jex unit is out of stock and 5.5 × 2.1 mm; AMPUL’s 8 V/1 A listing is also 5.5 × 2.1 mm. Both remain rejected for the PJ-102A 5.5 × 2.00 mm jack. Continue current-limited 8.0 V bench-supply bring-up. Yuzu currently lists custom keycaps at US$1.10 per 1U below 45U (20 keys = US$22), US$15 shipping to most destinations; Singapore-specific checkout and import charges remain to be confirmed. Made-to-order production is up to 9 working days and custom artwork receives a photo approval before shipping. KAM remains preferred but legends and physical fit are not approved.

The previous enclosure PCB hash `dff3cb57e2b802e8406860777159d956a0a90a91e26515cee066771a7b2f798f` differs from the active PCB hash above. Existing enclosure geometry/STEP/STL outputs are not qualified against the active PCB; no rebuild was performed. BOM, supplier order lists, inventory checklist and workbook remain unchanged. **Disposition remains HOLD — first-prototype engineering candidate only; not approved for fabrication or production.** No orders, payments, external quote uploads, fabrication submissions or paid print jobs.


## Scheduled native verification and sourcing refresh — 24 December 2026, 05:11 SGT

See [REV_P_SCHEDULED_VERIFICATION_2026-12-24_0511_SGT.md](../documentation/REV_P_SCHEDULED_VERIFICATION_2026-12-24_0511_SGT.md). Reopened PCBKit project `pvooy7m2oxmlqdp6v`; current source hashes are PCB `4eaaace22a321bbe30ee69dd5a4a62bd7e5b4d2112c8d7f6041a17a2cf00e99c`, schematic `05e2f122ebe6eba134ada10c132b145ec6fd07dd3119cbcad928a12cb5b5fd5b`, project `09baea276ff0b1b6ddcf11efdf7227b40e87f8d51f1f4787b139eaab7e4c3513`. Fresh `pcbkit check board.kicad_sch board.kicad_pcb --json --all`: 0 errors, 4 warnings, all intentional board-only mechanical mounting holes H1–H4. KiCad 10.0.9 DRC: 22 custom `parts` library configuration warnings, 0 unconnected pads and 0 footprint errors. ERC: 23 custom library link warnings, 0 errors. Active SW21 pad-net mapping was independently read from the PCB: 1=RESET_N, 2=GND, 3=RESET_N, 4=GND. Global and all eight net-class minimum clearances are 0.25 mm.

Current Element14 Singapore listing for exact Kingbright SC56-11EWA: 430 listed in stock, 9-week manufacturer lead time, S$2.650 ex-GST at qty 1 and S$2.170 ex-GST at qty 10; incl-GST values S$2.8885 and S$2.3653. Planning totals before delivery: 8 pcs S$23.108 incl GST; 10 pcs S$23.653 incl GST. Yuzu custom 1U keycaps: US$1.10/u below 45u; 20 caps US$22 base. Current shipping page gives US$15 to most destinations but exact Singapore checkout amount is not fixed by that page; do not mark US$37 delivered as confirmed. Photo approval and physical fit remain pending. No exact 8 V DC / >=1 A / centre-positive / 5.5 x 2.00 mm adapter established.

The separate enclosure remains hash-mismatched to the active PCB; historical STEP/STL outputs are not qualified and no fresh rebuild was run. The last factory package remains blocked by H1–H4 BOM omission, 74/116 placements flagged for visual review, 47 references without factory codes and zero local stock for R3 and DS1–DS8. No PCB, schematic, BOM quantity, purchasing workbook, inventory, order list or released manufacturing file changed. **HOLD — first-prototype engineering candidate only; not approved for fabrication or production.** No orders, payments, quote uploads or manufacturing submissions.


## Scheduled source and procurement check — 24 December 2026, 06:11 SGT

A fresh inspection of the live PCBKit Single Board Rev P project `pvooy7m2oxmlqdp6v` confirmed root files `board.kicad_sch`, `board.kicad_pcb` and `board.kicad_pro`. SHA-256 values remain PCB `4eaaace22a321bbe30ee69dd5a4a62bd7e5b4d2112c8d7f6041a17a2cf00e99c` and schematic `05e2f122ebe6eba134ada10c132b145ec6fd07dd3119cbcad928a12cb5b5fd5b`. A fresh `pcbkit check board.kicad_sch board.kicad_pcb --json --all` again reports **0 errors and 4 warnings**, all four being H1–H4 board-only mounting footprints. It also reports numerous design MPN/LCSC entries absent from PCBKit's local parts set; this is a sourcing/library gap, not an electrical error. Project `fp-lib-table` and `sym-lib-table` are present and the custom entries use `${KIPRJMOD}`, but a clean independent KiCad workstation check has not been demonstrated. The table files alone therefore do not close the portability warning.

The current PCBKit project root contains manufacturing BOM/notes and pick-and-place files, but no current top-level purchasing workbook or inventory checklist. The only workbook found in the inspected project tree is under `old-disk-2026-12-19`; it is an archived copy and must not be represented as the current workbook. Existing manufacturing BOM and placement exports predate the 23 Dec active source correction, so they remain stale pending a controlled regeneration and review. No BOM/order/inventory/workbook files were altered in this check.

Current public Yuzu pages checked 24 Dec: custom 1U keycaps under 45u are US$1.10/u, so 20 individually customized 1U keys are US$22 base; the shipping guide says US$15 to most destinations, with exact amount calculated at checkout. It reports Singapore delivery usually under a week after dispatch. Made-to-order photo approval remains part of the process. A separate ready-designed KAM set page lists sets from US$54, which is not an equivalent quote for the user's custom 20 legends. Links: https://yuzukeycaps.com/custom-keycaps ; https://yuzukeycaps.com/guides/orders/shipping ; https://yuzukeycaps.com/keycap-sets/kam . Thus custom KAM profile remains a candidate, but exact custom 20-key order and checkout total are not finalized.

No new exact adapter SKU was verified in this run. The existing target remains regulated 8 V DC, at least 1 A, centre-positive, 5.5 mm OD × 2.00 mm ID for PJ-102A; 2.1 mm and 2.5 mm plugs remain unapproved. The latest prior exact SC56-11EWA Element14 Singapore snapshot remains 430 listed in stock with a 9-week manufacturer lead time; recheck live price/stock at order time. No new stock claim is made here.

No electrical source, clearance, BOM quantity, order list, inventory, workbook, Gerber, placement or enclosure output was changed. Enclosure source remains hash-mismatched to the active PCB and no reproducible CAD rebuild was performed. **Disposition remains HOLD — first-prototype engineering candidate only; not approved for fabrication or production.** No orders, payments, quotes, fabrication submissions or paid prints.


## Scheduled native/factory audit — 24 December 2026, 07:16 SGT

See [REV_P_SCHEDULED_ENGINEERING_AUDIT_2026-12-24_0716_SGT.md](../documentation/REV_P_SCHEDULED_ENGINEERING_AUDIT_2026-12-24_0716_SGT.md). Reopened active PCBKit project `pvooy7m2oxmlqdp6v`; current source SHA-256 values are schematic `05e2f122ebe6eba134ada10c132b145ec6fd07dd3119cbcad928a12cb5b5fd5b`, PCB `4eaaace22a321bbe30ee69dd5a4a62bd7e5b4d2112c8d7f6041a17a2cf00e99c`, project `09baea276ff0b1b6ddcf11efdf7227b40e87f8d51f1f4787b139eaab7e4c3513`. Fresh native check: 0 errors, 4 H1–H4 board-only mounting-hole warnings. KiCad 10.0.9 DRC: 22 custom `parts` library configuration warnings, 0 unconnected pads and 0 footprint errors; ERC: 23 custom footprint-library configuration warnings, 0 errors. SW21 directly rechecked: pads 1+3 RESET_N, pads 2+4 GND.

Generated local-only factory package from the active board: 12 Gerber/drill/job files, 2-layer, 1.6 mm; BOM 112 references / 81 groups. Default position export contains 0 placements because parts are through-hole. With `--through-hole`, 116 placements are generated: 42 transformed to factory footprints and 74 left for visual review. Factory check remains blocked by H1–H4 missing from BOM, 46/112 references without factory codes, R3 and DS1–DS8 showing zero factory stock, and SW21 orientation/pin-1 review. No manufacturer quote/upload was requested or performed.

Public source refresh: element14 Singapore lists exact Kingbright SC56-11EWA at 430 stock, 9-week lead time, S$2.650 ex-GST qty 1 and S$2.170 ex-GST qty 10; DigiKey lists 9,748 and S$3.62 ex-VAT; Mouser lists 1,220 and S$3.45. Yuzu custom 1U keycaps are US$1.10/u below 45u (20 = US$22); shipping page says US$15 to most destinations but Singapore checkout remains unconfirmed. KAM and legends remain provisional pending proof and physical fit. Exact 8 V DC, >=1 A, centre-positive 5.5 × 2.00 mm adapter remains unqualified.

No electrical source, BOM quantities, purchasing workbook, inventory checklist or enclosure source was changed. Current root still lacks a current purchasing workbook/inventory checklist; the found workbook is archived. Enclosure remains hash-mismatched and requires a fresh CAD environment/rebuild. **HOLD — first-prototype engineering candidate only; not approved for fabrication or production.** No orders, payments, quote uploads or manufacturing submissions.


## Scheduled verification — 24 December 2026, 08:17 SGT

See [08:17 source and procurement verification](../documentation/REV_P_SCHEDULED_VERIFICATION_2026-12-24_0817_SGT.md). Reopened PCBKit Single Board Rev P project `pvooy7m2oxmlqdp6v`; active root hashes remain schematic `05e2f122ebe6eba134ada10c132b145ec6fd07dd3119cbcad928a12cb5b5fd5b`, PCB `4eaaace22a321bbe30ee69dd5a4a62bd7e5b4d2112c8d7f6041a17a2cf00e99c`, project `09baea276ff0b1b6ddcf11efdf7227b40e87f8d51f1f4787b139eaab7e4c3513`. Fresh native check: 0 errors and four warnings, all intentional board-only H1–H4 mounting footprints. Electrical parts-set report still identifies many design MPNs absent from PCBKit's local parts set; this remains a sourcing/library-data gap. No independent workstation library-portability check was completed.

Fresh public Yuzu pages checked 24 Dec: custom 1U caps below 45u are US$1.10/u, so 20 × 1U = US$22 base. Yuzu says custom legends/profile/colors are supported, production takes up to 9 working days and photo approval precedes shipment. Its shipping page says US$15 to most destinations, 4–18 days after dispatch, with exact charge at checkout and possible import fees; Singapore usually under a week after dispatch. Treat this as planning information, not confirmed landed cost or approved keycap order. Sources: https://yuzukeycaps.com/custom-keycaps and https://yuzukeycaps.com/guides/orders/shipping.

No exact regulated 8 V DC, >=1 A, centre-positive 5.5 × 2.00 mm adapter was verified. Existing exact SC56-11EWA selection is retained; the earlier Element14 price/stock observation was not newly re-quoted in this run. Factory package, 74/116 placement review, H1–H4 BOM treatment, missing factory codes, R3/DS1–DS8 stock flags, SW21 orientation, stale enclosure source, and absent current top-level workbook/inventory remain unresolved. No electrical, BOM quantity, procurement, inventory, workbook or manufacturing outputs were changed. **HOLD — first-prototype candidate only; not approved for fabrication or production.** No purchases, payments or manufacturing submissions.


## Scheduled native and procurement verification — 24 December 2026, 09:11 SGT

See [09:11 native and procurement verification](../documentation/REV_P_SCHEDULED_VERIFICATION_2026-12-24_0911_SGT.md). Reopened active PCBKit project `pvooy7m2oxmlqdp6v`. Source hashes remain schematic `05e2f122ebe6eba134ada10c132b145ec6fd07dd3119cbcad928a12cb5b5fd5b`, PCB `4eaaace22a321bbe30ee69dd5a4a62bd7e5b4d2112c8d7f6041a17a2cf00e99c`, project `09baea276ff0b1b6ddcf11efdf7227b40e87f8d51f1f4787b139eaab7e4c3513`. Fresh native check: 0 errors and four H1–H4 board-only mechanical warnings. KiCad 10.0.9 DRC: 22 custom `parts` library configuration warnings, 0 unconnected pads, 0 footprint errors. ERC: 0 errors and 23 custom-library link warnings. The local `parts.pretty` directory and project table entry exist, but the current command environment still reports the library as not enabled; portability is not yet demonstrated. SW21 remains pads 1+3 RESET_N and 2+4 GND; global and all eight net-class minimum clearance settings remain 0.25 mm.

A new separate `manufacturing/MECHANICAL_HARDWARE_SCHEDULE.csv` records H1–H4 as 3.2 mm NPTH M3 mounting holes at the measured PCB coordinates. They are explicitly excluded from the electrical BOM; no fasteners or inserts were added or assumed. Electrical BOM quantities remain unchanged.

Current public sourcing snapshot: Element14 Singapore exact Kingbright SC56-11EWA shows 430 in stock and 9-week manufacturer lead time; displayed pricing is S$2.650 (S$2.8885 incl GST) at 1+ and S$2.170 (S$2.3653 incl GST) at 10+. Planning totals are S$23.108 incl GST for 8 before delivery, or S$23.653 incl GST for 10 before delivery. DigiKey Singapore shows 9,748 at S$3.62 before VAT; Mouser Singapore shows 1,220 at S$3.45. Yuzu custom keycaps remain US$22 base for 20 × 1U at US$1.10/u; exact Singapore shipping is checkout-dependent, production up to 9 working days, photo approval before shipping. KAM artwork and physical fit remain unapproved. The surfaced Jex 8 V / 1 A supply is out of stock and uses a 2.1 mm plug; it is rejected. No exact 8 V DC / >=1 A / centre-positive / 5.5 × 2.00 mm adapter was verified.

No new factory package was regenerated. Previously flagged 74/116 placements, 46/112 missing factory codes, R3 and DS1–DS8 zero-stock check, SW21 factory-preview orientation, and stale enclosure-source mismatch remain unresolved. The active purchasing workbook and inventory checklist remain absent; the archived workbook was not promoted. No schematic/PCB, BOM quantity, order list, inventory, workbook, Gerber, placement or enclosure outputs were changed. **HOLD — first-prototype candidate only; not approved for fabrication or production.** No orders, payments, quotes, fabrication submissions or paid prints.


## Scheduled verification — 24 December 2026, 10:12 SGT

Fresh read of GitHub main and both relevant PCBKit projects completed. Latest GitHub commit at start of this run was `f747a77fb7f593fbed1c4eef51b4ceca15a8566b`. The active single-board PCBKit project remains `pvooy7m2oxmlqdp6v`; its native `pcbkit check board.kicad_sch board.kicad_pcb --json --all` completed with **0 errors and 4 warnings**, all intentional board-only mounting footprints H1–H4 at (6,194), (229,194), (6,6), (229,6) mm. The electrical parts-set audit lists 68 references whose MPN/LCSC entries are absent from PCBKit's local parts set; this is a parts-library/procurement coverage gap, not an electrical-check error. No schematic or PCB changes were made. Previous KiCad DRC/ERC library warnings and 0.25 mm clearance setting remain as last recorded; no independent workstation portability test was performed this run.

The newest PCBKit enclosure project `pd3g6keqbojt7i36j` was also inspected. Its `board.kicad_pcb` and `authoritative_board.kicad_pcb` both hash to `dff3cb57e2b802e8406860777159d956a0a90a91e26515cee066771a7b2f798f`, while the active single-board PCB hash remains `4eaaace22a321bbe30ee69dd5a4a62bd7e5b4d2112c8d7f6041a17a2cf00e99c`. The enclosure project has saved STEP/STL outputs, but both OCP and CadQuery are missing from its current sandbox. These outputs remain historical and are **not qualified** against the active PCB; no rebuild was attempted.

Current supplier refresh (24 Dec): exact Kingbright `SC56-11EWA` at [Element14 Singapore](https://sg.element14.com/kingbright/sc56-11ewa/display-seven-segment-19-05mm/dp/1142441) shows 430 in stock and 9-week manufacturer lead time; displayed prices are S$2.650 (S$2.8885 incl GST) at qty 1 and S$2.170 (S$2.3653 incl GST) at qty 10. Eight units at the single-unit tier total S$23.108 incl GST before delivery; ten at the 10+ tier total S$23.653 incl GST before delivery. [DigiKey Singapore](https://www.digikey.sg/en/products/detail/kingbright/SC56-11EWA/2163728) shows 9,748 in stock at S$3.62 ex VAT; [Mouser Singapore](https://www.mouser.sg/en/ProductDetail/Kingbright/SC56-11EWA) shows 1,220 at S$3.45.

[Yuzu custom keycaps](https://yuzukeycaps.com/custom-keycaps) currently prices 1U custom caps below 45u at US$1.10/u: 20 × 1U = US$22 base. Its [shipping page](https://yuzukeycaps.com/guides/orders/shipping) says US$15 to most destinations, Singapore usually under a week after dispatch, with exact country price at checkout and possible import fees. Photo approval precedes dispatch. This makes US$37 a reasonable indicative subtotal only, not a confirmed landed cost. KAM profile, legend proof and physical clearance remain unapproved.

A fresh Singapore adapter search found no exact qualified supply. Surfaced alternatives are wrong voltage and/or plug size: [Desertcart 9 V / 1 A, 5.5 × 2.1 mm](https://www.desertcart.sg/products/379526680-multibao-9v-1a-1000ma-power-supply-ac-to-dc-power) and [AMPUL 8 V / 1 A, 5.5 × 2.1 mm](https://ampul.eu/en/module/producttopdf/view?id_product=3857). Neither fits the required PJ-102A 5.5 × 2.00 mm input. Continue current-limited 8.0 V bench-supply bring-up; do not substitute either adapter.

No BOM quantities, order list, inventory checklist, workbook, Gerbers, placement files or enclosure outputs were changed. No orders, payments, quote uploads or fabrication submissions. **Disposition remains HOLD — first-prototype engineering candidate only; not approved for fabrication or production.**

## Scheduled verification — 24 December 2026, 11:16 SGT

See [11:16 source and procurement verification](../documentation/REV_P_SCHEDULED_VERIFICATION_2026-12-24_1116_SGT.md). Fresh native PCBKit check on the authoritative single-board project remains 0 errors and four intentional H1–H4 board-only mounting-hole warnings. KiCad CLI 10 DRC produced 22 custom `parts` library configuration warnings, 0 unconnected pads and 0 footprint errors; ERC produced 23 custom-library configuration warnings and 0 errors. The project-local `parts.pretty` (15 footprints), `parts.kicad_sym` (57,860 bytes), and project-local library tables are present; the remaining warning is that the current CLI configuration does not load the local library. Independent workstation portability is still unverified. SW21 remains pads 1+3 RESET_N and 2+4 GND. No electrical source changes.

Fresh public sourcing check: Element14 Singapore lists exact SC56-11EWA at 430 stock and 9-week manufacturer lead time, S$2.650 (S$2.8885 incl GST) at qty 1 and S$2.170 (S$2.3653 incl GST) at qty 10. Yuzu custom 1U keycaps are US$1.10/u below 45u, so 20 = US$22 base; custom legends and photo approval are supported, and the shipping page gives US$15 to most destinations with exact destination pricing at checkout. KAM proof, exact legends and physical clearance remain pending. No exact regulated 8 V DC / ≥1 A / centre-positive / 5.5 × 2.00 mm adapter SKU was established; continue current-limited 8.0 V bench bring-up.

Enclosure board hash remains different from active PCB hash; saved STEP/STL are not qualified and no rebuild was made. Factory placement/BOM review, factory codes, stock issues, current purchasing workbook and inventory checklist remain unresolved. No BOM quantities, order records, inventory, workbook or manufacturing outputs were changed. **HOLD — first-prototype engineering candidate only; not approved for fabrication or production.** No orders, payments or manufacturing submissions.


## Scheduled verification — 24 December 2026, 15:11 SGT

See [15:11 Rev P manufacturing reconciliation](../documentation/REV_P_SCHEDULED_VERIFICATION_2026-12-24_1511_SGT.md). Fresh PCBKit native check remains 0 errors and four intentional H1–H4 board-only mounting-hole warnings; active schematic, PCB and project hashes are unchanged. A new reference-level comparison found `manufacturing/BOM.csv` has 112 unique references while `manufacturing/PICKPLACE_ALL_FRONT.csv` has 109 and omits C14, C31 and C32. The fresh 116-reference through-hole placement export contains exactly four additional mechanical references H1–H4. The 81-row factory BOM is grouped and is not a one-row-per-reference electrical BOM. Therefore the old placement list must not be used as a complete assembly file. No BOM, placement, workbook or inventory file was altered.

Current public listings rechecked: Element14 Singapore SC56-11EWA 430 stock, 9-week manufacturer lead time, S$2.650 ex-GST / S$2.8885 incl. GST at 1+, S$2.170 / S$2.3653 at 10+. Yuzu custom 1U is US$1.10 per key under 45u (20 = US$22 base); shipping page gives US$15 to most destinations, with exact destination price at checkout. The Jex 8 V / 1 A adapter is out of stock and uses a 2.1 mm plug, so it does not fit the confirmed 2.00 mm jack. No exact adapter qualified. Enclosure board hash mismatch and missing OCP/CadQuery remain. **HOLD**; no orders, payments or fabrication submissions.


## Scheduled verification — 24 December 2026, 16:15 SGT

See [16:15 fresh factory export reconciliation](../documentation/REV_P_SCHEDULED_VERIFICATION_2026-12-24_1615_SGT.md). Fresh PCBKit native check on active project `pvooy7m2oxmlqdp6v` remains **0 errors / 4 warnings**, all board-only H1–H4. Source hashes remain schematic `05e2f122ebe6eba134ada10c132b145ec6fd07dd3119cbcad928a12cb5b5fd5b`, PCB `4eaaace22a321bbe30ee69dd5a4a62bd7e5b4d2112c8d7f6041a17a2cf00e99c`, project `09baea276ff0b1b6ddcf11efdf7227b40e87f8d51f1f4787b139eaab7e4c3513`. New local-only PCBKit exports show 81 grouped factory BOM rows / 112 unique electrical references and 116 through-hole placement rows, exactly 112 electrical references plus H1–H4. C14, C31 and C32 are present in the fresh placement; the committed 109-reference `PICKPLACE_ALL_FRONT.csv` is stale and omits those three. 42 placements were transformed to factory footprints; 74 remain at KiCad footprint positions for visual preview. Factory check blocks on H1–H4 being absent from the schematic BOM, reports 38 grouped BOM rows without LCSC codes, and flags R3 (C1371014) plus DS1–DS8 (C6671987) as zero stock. No `--quote`, upload, or external submission was used. Fresh candidate files remain in the PCBKit audit folder and were not promoted to release. Enclosure hash mismatch and missing OCP/CadQuery remain; exact adapter and final keycap proof/fit remain unresolved. No BOM quantities, workbook, inventory, or manufacturing release files were changed. **HOLD**; no orders or payments.


## Supplier price correction — 24 December 2026, 16:15 SGT

Current Element14 Singapore Kingbright category listing identifies SC56-11EWA at S$2.570 before GST (S$2.8013 incl GST) for 1+ and S$2.050 (S$2.2345 incl GST) for 10+. Planning totals: 8 = S$22.4104 incl GST before delivery; 10 = S$22.345 incl GST before delivery. This supersedes older direct-page price observations (S$2.650 / S$2.170). The category listing did not show a fresh stock count for the exact part; the older 430-stock observation is not treated as current confirmation. Source: https://sg.element14.com/c/optoelectronics-displays/displays/led-displays?brand=kingbright.

## Fresh verification correction — 24 December 2026, 19:15 SGT
The active PCBKit root was rechecked: native checker exit 0, 0 errors, 4 intentional board-only H1–H4 warnings. The 69 unmatched schematic-reference messages are library/sourcing coverage notices, not electrical errors.

**Y2 is explicitly user-owned**, not an unfilled procurement line. The active schematic calls it a “1.000 MHz TTL CPU oscillator (user-owned)” and documents it as the direct 5 V CPU PHI0 source. Keep it outside purchase totals unless a replacement is requested. Its actual physical marking/output compatibility should be verified before fitting; no MPN can be inferred. This supersedes the 18:19 report's suggestion that Y2 needs to be identified to complete sourcing. There are 24 distinct MPN sourcing groups plus this intentionally unnumbered user-owned oscillator in the 25-group audit.

A fresh 24 Dec adapter search again found only 5.5 × 2.1 mm 8 V candidates (Jex out of stock; AMPUL listing), not the required 5.5 × 2.00 mm plug. No compliant adapter qualified. Keycap proof/fit, 74 placement visual checks, factory-code/stock reconciliation and enclosure rebase remain open. See [19:15 verification](../documentation/REV_P_SCHEDULED_VERIFICATION_2026-12-24_1915_SGT.md).


## Scheduled verification — 24 December 2026, 21:18 SGT

See [21:18 Rev P source and procurement verification](../documentation/REV_P_SCHEDULED_VERIFICATION_2026-12-24_2118_SGT.md). Fresh native PCBKit root check: 0 errors and four warnings, all intentional board-only H1–H4 mounting footprints. Schematic and PCB hashes are unchanged. SW21 remains pads 1+3 RESET_N and pads 2+4 GND. The 0.25 mm clearance requirement is retained.

A source-record discrepancy was identified for Y2: the schematic and BOM classify it as user-owned and exclude it from purchasing, while the clock-domain section of DESIGN.md names ECS-100A-010. The actual physical can marking was not inspected, so the BOM's exact-MPN-not-recorded field must remain unchanged until the user's oscillator is physically checked. This is a documentation/identity gate, not a new purchase requirement.

Current Element14 Singapore product page for exact Kingbright SC56-11EWA (checked 24 Dec) shows 893 in stock, 400 incoming and 9-week manufacturer lead time. GST-inclusive pricing: S$2.8013 at 1+ and S$2.2345 at 10+; 8 units total S$22.4104 incl GST, 10 units S$22.345 incl GST, delivery extra. Yuzu custom 1U caps remain US$1.10/u below 45u, so 20 = US$22 base; shipping is US$15 to most destinations but exact Singapore checkout is not confirmed. KAM proof and physical fit remain pending. No exact regulated 8 V DC, >=1 A, centre-positive 5.5 x 2.00 mm adapter was qualified; 2.1/2.5 mm plugs remain rejected.

Manufacturing BOM/placement files remain stale (20 Dec timestamps); the older placement file omitted C14, C31 and C32. Current purchasing workbook/inventory are absent at project root. Enclosure PCB hash still differs from active board and OCP/CadQuery are unavailable. No design, BOM quantities, workbook, inventory or manufacturing outputs were changed. **HOLD**; no orders, payments, quote uploads or fabrication submissions.


## Scheduled verification — 2026-12-24 22:12 SGT

See [22:12 source and placement verification](../documentation/REV_P_SCHEDULED_VERIFICATION_2026-12-24_2212_SGT.md). Active PCBKit root hashes rechecked; native semantic check remains 0 errors, 4 intentional H1–H4 mounting-hole warnings, and no schematic findings. The committed 112-reference BOM and 109-reference placement CSV were compared directly: C14, C31 and C32 are missing from the placement CSV. It remains stale and must not be used as a complete assembly file. The 116-row THT candidate is still not releasable because 74 placements need visual review and H1–H4/factory BOM treatment is unresolved. Fresh Element14 Singapore listing for exact SC56-11EWA shows 430 stock, 9-week lead time, S$2.8885 incl GST at 1+ and S$2.3653 at 10+; eight = S$23.108, ten = S$23.653 before delivery. Yuzu proof/fit/checkout and exact 8 V / ≥1 A / centre-positive / 5.5 × 2.00 mm adapter remain unqualified. Enclosure hash mismatch and missing OCP/CadQuery remain. No design, BOM quantities, workbook, inventory or manufacturing outputs changed. **HOLD**; no orders or submissions.


## 25 December 2026, 01:13 SGT — purchasing-file presence correction

The purchasing workbook and inventory checklist are present in the GitHub release tree under `release/05_purchasing/`; they were incorrectly described as absent in earlier chat reports. The purchasing README identifies `purchasing/` as the canonical editable baseline and records a seven-cell U5-related discrepancy between the PCBKit-local workbook and the GitHub workbook copies. Do not overwrite the local conservative U5 assessment with the GitHub snapshot. The blocker is reconciliation, not missing files. See [01:13 connected-app verification](../documentation/REV_P_SCHEDULED_VERIFICATION_2026-12-25_0113_SGT.md).


## 25 December 2026, 17:15 SGT — J1 source and land-pattern recheck

- GitHub `main` was re-read at `3adc42e88e303e4c61622ee4704f55e07400d57c`; the active PCBKit project was reopened and checked. Native PCBKit result: 0 errors, four intentional H1–H4 board-only mounting-hole warnings, and no schematic findings. J1 remains PJ-202AH at (225,175) mm, rotation 180°; pad 1 = VIN_RAW, pad 2 = GND, pad 3 unconnected.
- Same Sky datasheet revision 1.05 dated 24 July 2025 confirms PJ-202AH is right-angle, through-hole, kinked-pin, 5 A / 24 V and has a 2.0 mm actual centre pin. DigiKey Singapore lists the 2.10 mm industry mating standard, S$1.18 each at qty 1 and S$1.001 at qty 10, with 33,040 shown in stock and 17-week standard lead time. JLCPCB lists C7435395 at US$1.306 each at qty 1 and US$1.078 at qty 10, with 136 shown in stock. These are volatile, unreserved snapshots.
- **New mechanical qualification blocker:** the official recommended PCB layout shows land dimensions 1.00 × 3.50 mm and 1.00 × 3.00 mm (two places). The active footprint has matching centre spacing but oval drills 1.6 × 1.0 mm on pads 1/2 and 1.0 × 1.6 mm on pad 3, with different copper pad dimensions. Terminal profile, slot dimensions and solder-land compatibility remain unproven. Do not change drills by inference; obtain official CAD footprint or physical sample and verify the kinked leads. The generic barrel-jack 3D model is not confirmed as exact PJ-202AH.
- Purchasing BOM, inventory checklist, supplier order list and manufacturing BOM now identify PJ-202AH/C7435395. The adapter order row now specifies 5.5 × 2.1 mm but remains HOLD because no complete regulated 8 V DC / ≥1 A / centre-positive SKU is qualified. No adapter is approved for purchase.
- GitHub KiCad source archive and PCBKit active source are still not synchronized; no PCB binary archive, Gerber, placement or enclosure output was promoted. The 74/116 placement review, H1–H4 factory BOM treatment, U5 physical socket fit, keycap artwork/clearance, enclosure rebase and purchasing workbook reconciliation remain open. No orders, payments, quote uploads or manufacturing submissions.

**Disposition remains HOLD — first-prototype engineering candidate only; not approved for fabrication or production.**


## 25 December 2026, 17:20 SGT — adapter and keycap refresh

- AMPUL AM4262 is a new candidate for the revised PJ-202AH: the current listing shows €5.86, in-stock status for the selected delivery region, 8 V DC / 1 A, 5.5 × 2.1 mm and centre-positive inner contact. However, the public details do not specify output tolerance/ripple or explicitly substantiate regulated performance; delivery to Singapore and landed shipping cost are not verified. Keep it HOLD; do not order until output performance and destination shipping are confirmed. Source: https://ampul.eu/en/plug-in-power-adapters/3857-power-supply-socket-8v-1a-55x21mm.
- Yuzu's current custom-keycap page (checked 25 Dec) prices fewer than 45u at US$1.10/u; 20 × 1U = US$22 before shipping. KAM profile is supported; custom colours and per-key legends are configurable. Production takes up to 9 working days and photo approval occurs before shipment. Shipping page says US$15 to most destinations and 4–18 days after dispatch; Singapore is usually under a week after dispatch, but exact Singapore shipping and possible import charges are checkout-dependent. Keep the exact legend proof and final profile/colour/clearance approval open. Sources: https://yuzukeycaps.com/custom-keycaps and https://yuzukeycaps.com/guides/orders/shipping.
- No keycap purchase or adapter purchase has been made. **HOLD** remains in force.


## 25 December 2026, 18:17 SGT — PJ-202AH land-pattern and adapter qualification update

- Same Sky datasheet revision 1.05 (24 July 2025) and its page-2 mechanical drawing were rechecked. PJ-202AH is a right-angle, through-hole, kinked-pin jack; DigiKey Singapore identifies the mating standard as 5.5 mm OD × 2.1 mm ID even though the metal centre pin is Ø2.0 mm. DigiKey snapshot: SGD 1.18 at qty 1 / SGD 1.001 at qty 10, 33,040 listed in stock, 17-week manufacturer lead time. JLCPCB C7435395 snapshot: USD 1.306 at qty 1 / USD 1.078 at qty 10, 136 listed in stock. No stock is reserved.
- **Mechanical blocker clarified:** the manufacturer PCB layout drawing specifies three elongated lands: 1.00 × 3.50 mm and 1.00 × 3.00 mm (two places). The active local J1 footprint still uses substantially different oval drill and copper-pad geometry. The board placement is also at 180°; the datasheet's top-view pin pattern is pin 1 left, pin 2 right, pin 3 above. Current board-coordinate pads are pin 1 right, pin 2 left, pin 3 below. This is a clear orientation mismatch against the recommended layout. Do not release or order the PCB until the footprint's body-facing direction and exact plated-slot dimensions are reconciled to the manufacturer's drawing or a physical sample. No unverified drill change was made.
- Adapter candidate upgraded: AMPUL AM4262 lists 8 V DC, 1 A, 8 W, 5.5 × 2.1 mm, centre-positive, 100–240 V AC input, EUR 5.86, listed in stock on 25 Dec 2026. Its public listing does not state output tolerance, ripple/noise or complete safety certification evidence, and Singapore checkout/shipping is unknown. Candidate only; first power-up remains current-limited 8.0 V bench supply.
- DigiKey Singapore J1 sourcing and the AMPUL adapter candidate have been entered in the purchasing/manufacturing records. The active PCBKit project remains the authoritative electrical source but is not synchronized into the GitHub KiCad archive. No Gerbers, enclosure outputs or workbook were regenerated. Fabrication HOLD.


## Scheduled engineering recheck — 25 December 2026, 19:15 SGT

The live PCBKit project `pvooy7m2oxmlqdp6v` was reopened from its saved state. Current SHA-256: PCB `b3192b4f94b8a2668e24fae9b9d55e2ff1f2d84f5d1ee61320d606884d0c42d1`; schematic `bf033066faba014465c290d1facb69e90345a60f03bc9e676d98d172c6c877a8`; symbol library `cbf979eb88f883423e00518188a070f84729ad9cfe7b9e18ec980e6a73c1d7bf`. PCBKit native check of the explicit board and schematic: **0 errors, 4 warnings**, all four intentional board-only mounting holes H1–H4. KiCad 10.0.9: DRC reports 0 unconnected pads and 0 footprint errors; 22 local custom-library configuration warnings. ERC: 0 errors and 23 local custom-library configuration warnings.

### J1 PJ-202AH mechanical review

The official Same Sky datasheet dated 24 July 2025 confirms PJ-202AH is a 5.5 mm OD / 2.1 mm mating-standard jack (actual centre contact pin Ø2.0 mm), right-angle through-hole with kinked terminals, rated 5 A / 24 V. Its recommended PCB layout specifies three elongated plated slots: terminal 1 = 1.00 × 3.50 mm; terminals 2 and 3 = 1.00 × 3.00 mm. DigiKey identifies the same part as 2.10 mm ID / 5.50 mm OD mating, and lists 33,040 stock with SGD 1.18 at quantity 1 and SGD 1.001 at quantity 10 in its latest surfaced Singapore listing; stock/price are snapshots, not reserved. JLCPCB C7435395 lists 136 in stock and USD 1.306 at quantity 1; its part-library stock is for assembly and cannot be shipped separately.

A fresh pcbnew read of active J1 gives origin (225.0, 175.0) mm, rotation 180°. Absolute pad centres are pin 1 (225.0,175.0), pin 2 (219.0,175.0), pin 3 (222.0,179.7) mm. This **does match the manufacturer's terminal orientation** (pin 1 right, pin 2 left, pin 3 lower); the earlier statement that the 180° rotation reverses the layout was incorrect and is superseded. Electrical mapping is pin 1 VIN_RAW, pin 2 GND, pin 3 intentionally unconnected. However, the active footprint currently has oval drills 1.6 × 1.0 mm for pins 1/2 and 1.0 × 1.6 mm for pin 3, with copper lands 2.6 × 2.0 mm / 2.0 × 2.6 mm. These are not the manufacturer's recommended 1.00 × 3.50 / 1.00 × 3.00 mm slots. Do not release the current land pattern until the official footprint/CAD or a physical sample is checked and the plated-slot design is verified. Do not change it by guesswork.

### Current supplier refresh

- **Adapter:** AMPUL AM4262 is listed at €5.86 for nominal 8 V DC, 1 A, centre-positive, 5.5 × 2.1 mm. The listing does not establish regulation tolerance, ripple/noise or complete safety documentation; Singapore shipping/landed cost is not established. It remains a candidate, not an approved adapter. Use current-limited 8.0 V bench supply for first power.
- **Keycaps:** Yuzu's current custom page prices orders below 45u at US$1.10/u; 20 × 1U = US$22. Its shipping page says US$15 to most destinations and Singapore delivery is usually under a week after dispatch; production can take up to 9 working days and custom sets receive photo approval before shipment. Exact Singapore checkout cost/import charges, KAM profile availability for the exact design, legend proof and installed clearance remain pending.
- **J1 sourcing:** DigiKey Singapore listing shows SGD 1.18 each at quantity 1 / SGD 1.001 at quantity 10, and a 17-week standard lead time. JLCPCB C7435395 lists USD 1.306 at quantity 1. No stock is reserved.

### Cross-file and release status

The local manufacturing BOM has 112 references and its J1 row identifies PJ-202AH / C7435395. The local all-front placement file has 109 rows and its J1 row identifies PJ-202AH at (225,175), rotation 180°. GitHub purchasing Full_BOM_with_Sourcing.csv and Supplier_Order_List.csv also identify PJ-202AH; Inventory_Checklist.csv contains the corresponding J1 sourcing entry. The purchasing workbook binary was located on GitHub but not modified: it was not decoded and reconciled against the current U5 and J1 records in this run. The GitHub compressed KiCad source archive still predates the local PCBKit J1 change; no claim of source synchronization is made.

The separate enclosure project remains stale against the active PCB and its current environment lacks OCP/CadQuery; no new STEP/STL was generated. The previously flagged 74 of 116 placement entries remain unreviewed. No Gerbers were regenerated, no order/payment/quote submission was made, and no fabrication release is authorized. **Disposition remains HOLD — first-prototype engineering candidate only.**

Official sources: Same Sky datasheet https://www.sameskydevices.com/product/resource/pj-202ah.pdf ; DigiKey Singapore https://www.digikey.sg/en/products/detail/same-sky-formerly-cui-devices/PJ-202AH/408450 ; JLCPCB https://jlcpcb.com/partdetail/CUI-PJ202AH/C7435395 ; Yuzu custom keycaps https://yuzukeycaps.com/custom-keycaps ; Yuzu shipping https://yuzukeycaps.com/guides/orders/shipping .


## 27 Dec 2026 05:20 SGT — current PCBKit rebase and purchasing reconciliation

The earlier note that the enclosure could not be regenerated because OCP was missing is superseded. The enclosure project was synchronised to active PCB SHA-256 `b3192b4f94b8a2668e24fae9b9d55e2ff1f2d84f5d1ee61320d606884d0c42d1`; a nanocct-compatible export backend was tested, and 12 fresh STEP/GLB/STL/3MF/report/manifest outputs were generated in PCBKit project `pd3g6keqbojt7i36j`, folder `enclosure/out_active_20261227`. All 28 geometry checks pass and the manifest board hash matches. The current generator uses PETG; the older GitHub ASA archive is separate and not revalidated. Physical fit, strength and thermal testing remain open; modelled U10 hotspot remains 91.8 °C at 50 °C ambient.

The canonical workbook and its matching `release/01_manufacturing` and `release/04_order_pack` copies were reconciled to the current purchasing CSVs. The workbook's J1 supplier-order row now uses PJ-202AH rather than stale PJ-102A. The adapter candidate is AMPUL AM4262 (8 V / 1 A / centre-positive / 5.5 × 2.1 mm, €5.86 ex VAT, listed in stock); regulation, ripple, safety evidence and Singapore landed cost remain unverified. Yuzu KAM custom caps are a quote lead only; 20 × 1U is US$22 plus typical US$15 shipping, with artwork/clearance still pending.

The active J1 pad centres match the manufacturer layout, but its current drill slots do not match the recommended 1.00 × 3.50 / 1.00 × 3.00 mm slots. KiCad CLI still reports 22 DRC library-resolution violations and 23 ERC footprint-link warnings because the custom parts library is not enabled in the CLI configuration. The GitHub KiCad source archive remains stale (last refresh 8 Dec 2026). **Disposition remains FABRICATION HOLD; no orders, payments, factory submissions or printing.**


## Fresh scheduled verification — 27 December 2026, 06:16 SGT

The latest run reopened the active PCBKit electrical project and enclosure project. Active PCB/schematic/DESIGN hashes remain `b3192b4f…`, `bf033066…`, and `b677a733…` respectively; no electrical source was changed. PCBKit native check exited 0 with 0 semantic errors and 0 native warnings, but still lists 68 `not_in_the_set` component/MPN coverage notices, including Y2 without an MPN. This is not a substitute for configured-library KiCad DRC/ERC sign-off; the previously recorded 22 DRC library-resolution issues and 23 ERC footprint-link warnings remain a workstation-configuration caveat.

**Enclosure correction to prior stale-status wording:** the separate PCBKit enclosure project now contains `enclosure/out_active_20261227`; its manifest board hash matches the active PCB SHA-256 exactly. Its report has `ok: true`, 28 findings and zero failed findings. PETG base/top STEP, GLB, STL and 3MF outputs are present. CAD geometry checks passed, but physical print/fit, actual heatsink and insert fit, and thermal validation remain outstanding. The older ASA archive is not the same release. Prior U10 thermal model hotspot of 91.8 °C at 50 °C ambient remains a test risk.

J1 remains on hold: terminal centre arrangement is consistent with the manufacturer drawing, but active oval drills do not match the recommended elongated plated slots. Do not fabricate until official CAD overlay or physical sample qualification. AM4262 remains nominally compatible at 8 V/1 A, centre-positive, 5.5 × 2.1 mm and is listed at €5.86 excl. VAT; regulation/ripple, safety documentation and Singapore landed cost are unverified. Yuzu custom 20-key legend proof/fit remains pending; surfaced local standard keycap sets are not equivalent to the required custom legends.

The GitHub KiCad source archive remains stale and was not refreshed in this run. Full details: [06:16 audit](../hardware/kicad/audits/2026-12-27_0616_SGT.md).

**Disposition remains FABRICATION HOLD.** No purchases, payments, factory submissions, printing or electrical source changes were made.


## Fresh verification — 27 December 2026, 12:10 SGT

See [12:10 scheduled verification audit](../documentation/REV_P_SCHEDULED_VERIFICATION_2026-12-27_1210_SGT.md).

- Active PCBKit root hashes unchanged: PCB `b3192b4f…`, schematic `bf033066…`, DESIGN.md `b677a733…`.
- Fresh PCBKit native check now reports **one design error, zero warnings**: J1 PJ-202AH's current drills do not accommodate the manufacturer's 3.50 × 1.00 mm and 3.00 × 1.00 mm leads.
- The PCBKit parts-set footprint has the elongated holes, but a temporary replacement preserving existing pad centres/nets produces 17 KiCad DRC errors (including GND/VIN_RAW shorting and copper/hole clearances). It was not promoted. A new J1 land-pattern solution is required.
- Y2 is user-owned, a 1.000 MHz TTL oscillator; verify its physical marking/output before fitting. It is not a purchase line.
- Current Yuzu custom pricing is US$1.10/u below 45u, so 20 × 1U has a US$22 base estimate before shipping; exact KAM proof/checkout and installed clearance remain pending. AMPUL AM4262 remains €5.86 excl. VAT, 8 V/1 A centre-positive 5.5 × 2.1 mm; output tolerance/ripple, safety evidence and Singapore landed cost are not established.
- Saved PETG enclosure outputs remain present and match the active PCB manifest, but physical fit/thermal tests and PETG-versus-ASA decision remain open. Workbook exists but was not edited or reconciled this run.
- **Disposition: ENGINEERING CANDIDATE — FABRICATION HOLD.** No design source or purchasing quantities changed; no purchases, payments, supplier contact, factory submission or printing.


## Fresh factory preflight — 27 December 2026, 14:14 SGT

See [through-hole-inclusive factory preflight report](../documentation/REV_P_FACTORY_PREFLIGHT_2026-12-27_1414_SGT.md). A local, non-uploading `pcbkit factory board.kicad_pcb --through-hole` run generated Gerbers, an 81-row/112-quantity BOM and 112 placement entries, but exits blocked: one J1 lead-hole error, 46 BOM groups without LCSC numbers, eight zero-stock part blockers (R3 and DS1–DS8), four mounting holes omitted from the BOM, and 69 placement coordinates not backed by factory footprint data and requiring preview review. The default no-through-hole package has an empty placement file, so it is not suitable for this THT-heavy board. No quote or upload was requested. Active PCB and schematic hashes remain unchanged. FABRICATION HOLD continues.


## Fresh scheduled verification — 27 December 2026, 15:19 SGT

See [15:19 scheduled verification audit](../documentation/REV_P_SCHEDULED_VERIFICATION_2026-12-27_1519_SGT.md).

- Active PCB/schematic/project hashes remain `b3192b4f…`, `bf033066…`, and `09baea27…`; no electrical source changed.
- Fresh local `pcbkit factory board.kicad_pcb --through-hole --json` generated a 747,523-byte Gerber ZIP, an 81-group/112-quantity BOM and 112 placements (43 factory-footprint oriented, 69 pass-through needing preview review). Exit remains blocked by one J1 lead-hole mismatch; H1–H4 are intentionally absent from assembly BOM/placement.
- The 46 no-LCSC-number groups include user-owned and manually sourced items; they must not be read as 46 unsourced purchase lines. The current procurement addendum already records exact external distributor routes for SC56-11EWA displays DS1–DS8 and Yageo R3, so the eight zero-stock factory flags (C6671987 and C1371014) are factory assembly availability issues, not a reason to substitute those parts. Reconfirm stock/checkout before procurement.
- Separate enclosure project rechecked: PETG STEP/STL/GLB/3MF outputs and manifest/report remain present; report says 28 checks, no failures, active PCB hash matches. Generic 18 mm 1U keycap clearance is modelled, but final custom cap proof/fit and physical print/thermal testing remain open.
- Adapter qualification, keycap artwork approval, Y2 physical identity/output, KiCad library configuration, stale KiCad archive and workbook/release-copy reconciliation remain open. **FABRICATION HOLD** continues. No purchase, payment, quote/upload, supplier contact, manufacturing submission or printing.


## Fresh J1 reference-footprint verification — 27 December 2026, 18:11 SGT

The active PCBKit electrical project `pvooy7m2oxmlqdp6v` and enclosure project `pd3g6keqbojt7i36j` were reopened and their saved statuses reviewed before testing. GitHub `main` was at `8e9d14c6045a6910f407cc60f13c54dabd709b7a` at the start of this run.

### Active source and native check

- Active root PCB SHA-256: `b3192b4f94b8a2668e24fae9b9d55e2ff1f2d84f5d1ee61320d606884d0c42d1`.
- Active root schematic SHA-256: `bf033066faba014465c290d1facb69e90345a60f03bc9e676d98d172c6c877a8`.
- Active `DESIGN.md` SHA-256: `b677a7334068ff9997dbfb5cfcf7edcb28415aae65fd669aca5ee5d7657bf580`.
- `pcbkit check board.kicad_pcb board.kicad_sch`: one PCB error, zero PCB warnings; schematic zero errors and zero warnings. The sole native error is J1 lead fit. No active electrical source was modified.

### New exact reference-footprint finding

PCBKit's datasheet-backed part set contains `pcbkit:BarrelJack_CUI_PJ-202AH_Horizontal`. Its footprint data specifies:
- Pad 1: 4.50 × 2.00 mm land, 3.50 × 1.00 mm oval hole.
- Pad 2: 4.00 × 2.00 mm land, 3.00 × 1.00 mm oval hole.
- Pad 3: 2.00 × 4.00 mm land, 1.00 × 3.00 mm oval hole.

A temporary KiCad board copy confirmed that rotating this footprint 90° and translating it so pad 1 remains at (225.000, 175.000) mm reproduces all three existing J1 pad centres exactly: pad 2 at (219.000, 175.000) mm and pad 3 at (222.000, 179.700) mm. This resolves the geometric orientation question; it does not resolve copper compatibility.

### Scratch-only DRC result — not promoted

The reference footprint was substituted only in `/tmp/board-j1-reference-footprint-netmapped.kicad_pcb`, with existing net assignments retained by pad number. KiCad DRC on that disposable copy found 16 hard errors: 6 solder-mask bridges, 1 VIN_RAW-to-GND short, 5 copper-clearance violations and 4 hole-clearance violations. The main identified conflict is an existing B.Cu VIN_RAW track near J1 pad 2; the larger reference lands/slots also overlap the present copper-zone clearances around J1. The scratch report also has 115 library-resolution warnings from the isolated CLI configuration; these are not included in the 16 hard errors.

The experiment demonstrates that simply replacing J1 with the reference footprint is unsafe. The next engineering work is to reroute or remove conflicting copper, define appropriate local zone clearances/mask openings, then rerun full DRC and inspect the board physically. Do not copy the scratch board into the active project.

### Enclosure recheck

The separate enclosure project's `enclosure/out_active_20261227/manifest.json` and `report.json` were read again. The PETG build remains `ok: true`, with 28 checks and zero failed findings, and its board hash matches the active PCB. These are CAD checks only. No physical fit, connector insertion, keycap fit, strength or thermal test was performed; the older ASA package remains a separate unresolved material/release choice. The prior U10 thermal model hotspot of 91.8 °C at 50 °C ambient remains a test risk.

### Procurement and release

No new price evidence justified changing supplier records or quantities. AMPUL AM4262 remains an unqualified nominal adapter candidate; Yuzu remains an unquoted exact 20-key custom keycap option. Existing R3 and DS1–DS8 external distributor sourcing remains separate from JLCPCB zero-stock flags. Workbook/BOM/order/inventory reconciliation, all 69 factory placement previews, archive refresh, Y2 physical marking/output check, adapter electrical qualification, keycap artwork proof and physical enclosure/thermal tests remain open.

**Disposition: ENGINEERING CANDIDATE — FABRICATION HOLD.** No active PCB/schematic edit, BOM quantity change, workbook edit, Gerber release, purchase, payment, supplier contact, factory quote/upload, manufacturing submission or printing was made.

## Fresh scheduled check — 28 December 2026, 04:20 SGT

- Reopened PCBKit active electrical project `pvooy7m2oxmlqdp6v` and its saved hold status. Root source SHA-256 values remain PCB `b3192b4f94b8a2668e24fae9b9d55e2ff1f2d84f5d1ee61320d606884d0c42d1`, schematic `bf033066faba014465c290d1facb69e90345a60f03bc9e676d98d172c6c877a8`, and DESIGN `b677a7334068ff9997dbfb5cfcf7edcb28415aae65fd669aca5ee5d7657bf580`. Fresh native `pcbkit check`: one PCB error, zero PCB warnings; sole error is J1 PJ-202AH lead-hole mismatch. Schematic electrical check: zero errors/warnings. 68 parts-set coverage notices remain. No electrical source changed.
- Reconfirmed the J1 issue is a mechanical lead-to-hole mismatch, not a schematic electrical error. Existing scratch replacement history records copper/mask/clearance conflicts with a straight footprint substitution; retain the active footprint until a copper-aware redesign and full DRC.
- Fresh public Yuzu lookup found an important ordering-term inconsistency: the current homepage says “no minimums”, while the FAQ says custom sets are made to order from 10 keys. The dedicated pricing page confirms US$1.10 per unit below 45u, so 20 × 1u arithmetic is US$22 before shipping/tax/import; no configured Singapore checkout total was verified. The procurement addendum now explicitly records the conflicting minimum statements rather than choosing one. The 20-key requirement qualifies either way. KAM and MX cross-mount are described as supported; exact 20-legend proof and installed clearance remain pending. Sources: https://yuzukeycaps.com/ ; https://yuzukeycaps.com/faq ; https://yuzukeycaps.com/custom-keycaps.
- AMPUL AM4262 product page was freshly checked: €5.86 excl. VAT, in stock, nominal 8 V DC / 1 A, 5.5 × 2.1 mm, centre-positive, 100–240 VAC input. The page does not provide sufficient regulation/ripple/noise evidence or Singapore landed delivery cost. It remains a candidate only; use a current-limited 8.0 V bench supply for first bring-up. Source: https://ampul.eu/en/plug-in-power-adapters/3857-power-supply-socket-8v-1a-55x21mm.
- Enclosure project `pd3g6keqbojt7i36j` status reconfirmed: only dated `out_active_20261227` is matched to active PCB and 28/28 CAD checks; default `out/` remains stale. Physical fit and thermal qualification remain open; modelled U10 hotspot 91.8 °C at 50 °C ambient remains above PETG's stated 70 °C softening limit. No print made.
- The active PCBKit project directory contains the live board/schematic and extensive local audit outputs; the latest GitHub main head before this run was `b33ee174cf0375a6e54966fb6584452a64eb4f33`. No workbook was edited and no BOM quantities, electrical source, Gerbers or manufacturing files were changed. Workbook reconciliation, Y2 physical marking/output, KiCad configured-library DRC/ERC, 69 placement previews and stale archive remain open.

**Disposition: ENGINEERING CANDIDATE — FABRICATION HOLD.** No purchases, payments, supplier contact, factory upload, manufacturing submission or printing.


## Fresh scheduled verification — 28 December 2026, 11:19 SGT

See [11:19 current-state and workbook reconciliation audit](../documentation/REV_P_SCHEDULED_VERIFICATION_2026-12-28_1119_SGT.md).

- Reopened the active PCBKit electrical project and reran native checks: 1 PCB error at J1, 0 PCB warnings; schematic 0 electrical errors/warnings. KiCad CLI 10.0.9 still reports 22 DRC / 23 ERC project-library configuration findings; 0 unconnected items. No electrical source changed.
- Workbook inspection with openpyxl confirms two materially different families: 31,057-byte family contains Ktechs keycaps and current enclosure dimensions/AMPUL candidate; 33,430-byte family contains newer Yuzu keycap and U5 socket rows but stale enclosure-top dimensions and obsolete adapter HOLD note. BOM, Mouser Search and Assembly Socket BOM core sheets match; Other Suppliers, Inventory Check, Read Me and two Assembly Socket BOM cells differ. Neither workbook is a safe canonical whole-file replacement. No workbook changed.
- AMPUL AM4262 current page checked at 11:19 SGT: EUR 5.86 excl. VAT, page says in stock; nominal 8 V/1 A, centre-positive 5.5 × 2.1 mm. Singapore shipping/landed cost and output ripple/regulation remain unqualified. DigiKey PJ-202AH page and Yuzu official pricing/FAQ/shipping pages also refreshed; see report and procurement addendum.
- Enclosure dated output remains the prior 28/28 CAD-only result; thermal/physical tests and 69 factory placement reviews remain open.
- **ENGINEERING CANDIDATE — FABRICATION HOLD.** No electrical source or workbook changed; no orders, payments, supplier contact, factory upload, manufacturing submission or printing.


## Fresh scheduled verification — 28 December 2026, 12:12 SGT

See [12:12 current-state and workbook reconciliation audit](../documentation/REV_P_SCHEDULED_VERIFICATION_2026-12-28_1212_SGT.md). A new canonical planning workbook was created in the PCBKit electrical project at `release/05_purchasing/6502_RevP_Order_and_Inventory_CANONICAL_2026-12-28_1212_SGT.xlsx` (SHA-256 `8b367f91e59845bce6c41812daa0b1061245239ce1bf7550fe1542450e0fa2aa`). It retains the later workbook family’s Yuzu/U5 notes, restores active enclosure dimensions from the earlier family, corrects the adapter row to AMPUL AM4262 / PJ-202AH 5.5 × 2.1 mm nominal match, and adds provenance. Seven sheets reopened and validated; BOM remains 113 rows. No quantities/ownership changed and source workbooks remain intact. Public Yuzu KAM page now explicitly verifies 9.05 mm uniform profile, PBT and MX cross-mount. AMPUL current page lists €5.86 excl. VAT/in stock and nominal 8 V/1 A/centre-positive 5.5 × 2.1 mm. J1 remains the sole native PCB error; schematic remains 0 electrical findings. Enclosure remains 28/28 CAD only with thermal and physical tests open. **ENGINEERING CANDIDATE — FABRICATION HOLD.** No purchases or manufacturing actions.

## Fresh scheduled verification — 28 December 2026, 17:14 SGT

See [17:14 electrical, Y2 identity and sourcing verification](../documentation/REV_P_SCHEDULED_VERIFICATION_2026-12-28_1714_SGT.md). Active PCB/schematic/project/DESIGN hashes were rechecked and remain unchanged. Fresh PCBKit error-only check reports exactly one PCB error: J1 PJ-202AH plated-hole geometry; schematic electrical errors 0 and warnings 0. KiCad CLI 10.0.9 reports 22 DRC and 23 ERC project-local `parts` library-configuration warnings, with 0 unconnected pads and 0 footprint errors; these are not a configured-library sign-off. New direct schematic-field inspection confirms Y2 value is 1.000 MHz TTL CPU oscillator (user-owned), but MPN and Manufacturer are blank. Y2 is not a purchase line; inspect its physical marking and verify 5 V TTL pinout/output before fitting. Enclosure dated active output remains 28/28 CAD-only, with physical/thermal testing open and U10 model hotspot 91.8 °C at 50 °C ambient above stated PETG 70 °C softening limit. AMPUL AM4262 remains a nominal 8 V/1 A centre-positive 5.5 × 2.1 mm candidate at €5.86 excl. VAT, but ripple/regulation and Singapore landed cost are unqualified. Yuzu 20-key KAM remains provisional pending exact checkout, legends, proof and fit. **ENGINEERING CANDIDATE — FABRICATION HOLD.** No design source or BOM quantity changed; no purchase or manufacturing action.


## Fresh scheduled verification — 29 December 2026, 02:13 SGT

See [02:13 Rev P verification and J1 sourcing update](../documentation/REV_P_SCHEDULED_VERIFICATION_2026-12-29_0213_SGT.md). Active PCB/schematic/DESIGN hashes remain `b3192b4f…`, `bf033066…`, `b677a733…`; native PCB check remains one hard J1 plated-hole/lead mismatch and zero PCB warnings, while schematic has zero electrical errors/warnings. The canonical PCBKit purchasing workbook was opened successfully with openpyxl 3.1.5; seven sheets and BOM/inventory row counts were validated; no quantities or ownership changed. New public JLCPCB listing identifies exact PJ-202AH as C7435395, extended/plugin/wave-solder, 136 listed stock, available order quantity 107, US$1.3060 at qty 1. This is a PCBA-only sourcing route, not a mechanical qualification: J1 remains blocked and no footprint change was made. DigiKey Singapore snapshot is S$1.18 ex-GST at qty 1, S$1.001 at qty 10, 33,259 listed stock and 17-week standard lead time. AMPUL AM4262 and Yuzu custom KAM remain provisional pending adapter output qualification/landed cost and keycap proof/fit/checkout. Dated PETG enclosure outputs remain present with 28 CAD checks passed; physical fit/thermal tests remain open and U10 model hotspot 91.8 °C remains above stated PETG 70 °C softening limit. **ENGINEERING CANDIDATE — FABRICATION HOLD.** No purchase or manufacturing action.

## Fresh scheduled verification — 29 December 2026, 03:15 SGT

See [03:15 electrical, factory-preflight and sourcing audit](../documentation/REV_P_SCHEDULED_VERIFICATION_2026-12-29_0315_SGT.md).

- Reopened PCBKit electrical project `pvooy7m2oxmlqdp6v` and enclosure project `pd3g6keqbojt7i36j`; active PCB/schematic/DESIGN hashes remain `b3192b4f…`, `bf033066…`, `b677a733…`. Fresh native check: one PCB hard error at J1, zero PCB warnings; schematic zero electrical errors/warnings. Partial component/rating coverage remains; 68 references are outside the parts set. No electrical source changed.
- Through-hole factory preflight generated local outputs but remains blocked by J1. 112 placements: 43 factory-footprint oriented and 69 require preview review; H1–H4 intentionally omitted. R3 and DS1–DS8 show zero JLCPCB stock in this snapshot, distinct from external distributor sourcing. No quote/upload/submission.
- Current AMPUL AM4262 page confirms €5.86 excl. VAT/in stock and nominal 8 V/1 A centre-positive 5.5 × 2.1 mm; displayed delivery prices reflect its selected/default country, not Singapore. Regulation/ripple and Singapore landed cost remain unqualified. Yuzu current page confirms US$1.10/1U under 45U (20u = US$22); shipping guide says US$15 to most destinations but exact Singapore checkout and import charges remain open. Artwork, photo proof and installed fit remain pending.
- Enclosure remains 28/28 CAD-only, with U10 model hotspot 91.8 °C at 50 °C ambient above stated PETG 70 °C softening limit. Physical fit/thermal tests and PETG-vs-ASA remain open. Workbook and BOM quantities unchanged.
- **ENGINEERING CANDIDATE — FABRICATION HOLD.** No purchases, payments, supplier contact, factory upload, manufacturing submission or printing.


## Fresh scheduled verification — 29 December 2026, 06:20 SGT

See [06:20 current-state and J1 workbook reconciliation audit](../documentation/REV_P_SCHEDULED_VERIFICATION_2026-12-29_0620_SGT.md).

- Reopened PCBKit active electrical project `pvooy7m2oxmlqdp6v`; active PCB/schematic/DESIGN hashes remain unchanged (`b3192b4f…`, `bf033066…`, `b677a733…`). Native check: one PCB error at J1, zero PCB warnings; schematic zero electrical errors/warnings. No electrical source changed.
- Corrected the canonical PCBKit purchasing workbook J1 identity in Current PCB BOM, Mouser Search and Inventory Check to match active `manufacturing/BOM.csv`: Same Sky PJ-202AH, `parts:BarrelJack_Pin2mm_PJ-202AH`, JLCPCB C7435395 and DigiKey CP-202AH-ND. Workbook reopens successfully across seven sheets; quantity 1 and plan-to-buy/verify state preserved. New workbook SHA-256 `a6cf24071f627b45fcc96a3e250bc3d1717c82412e2c1217ed5631ea5b8bf59d`. GitHub binary workbook was not overwritten because the available GitHub file writer is text-only.
- Fresh public sourcing: AMPUL AM4262 €5.86 excl. VAT/listed in stock, nominal 8 V/1 A centre-positive 5.5 × 2.1 mm; output regulation/ripple and Singapore landed cost remain unqualified. Yuzu custom 20 × 1U arithmetic US$22 before shipping/import; current shipping guide says US$15 to most destinations and Singapore usually under a week after dispatch; exact checkout, legends, photo proof and installed fit remain open.
- Enclosure remains CAD-only (previous dated output 28/28 checks); U10 hotspot 91.8 °C versus stated PETG softening limit 70 °C. Factory preflight remains blocked by J1 and H1–H4 BOM policy; 69 placement previews remain.
- **ENGINEERING CANDIDATE — FABRICATION HOLD.** No purchases, payments, supplier contact, factory upload, manufacturing submission or printing.


## Fresh scheduled verification — 29 December 2026, 07:18 SGT

- Reopened PCBKit active electrical project `pvooy7m2oxmlqdp6v` and its saved status before making changes. Root source hashes remain PCB `b3192b4f…`, schematic `bf033066…`, DESIGN `b677a733…`. Native `pcbkit check`: one PCB hard error at J1 (PJ-202AH lead geometry versus undersized plated holes), zero PCB warnings; schematic zero electrical errors/warnings. The set reports 68 parts not represented in the parts catalogue, so component coverage is still partial. No electrical source was changed.
- Reopened and validated the canonical PCBKit workbook `release/05_purchasing/6502_RevP_Order_and_Inventory_CANONICAL_2026-12-28_1212_SGT.xlsx`: seven sheets load; Current PCB BOM 113 rows, Mouser Search 55, Other Suppliers 17, Inventory Check 128, Assembly Socket BOM 9, Reconciliation Log 13. J1 rows in Current PCB BOM, Mouser Search and Inventory Check all match active PJ-202AH / C7435395 / CP-202AH-ND and retain quantity 1 with explicit footprint HOLD. Workbook SHA-256 `a6cf24071f627b45fcc96a3e250bc3d1717c82412e2c1217ed5631ea5b8bf59d`; pre-reconciliation backup remains alongside it. This is PCBKit-only; GitHub binary workbook synchronization remains open because the available GitHub text-file writer cannot safely update XLSX.
- Fresh AMPUL product page check (29 Dec 2026): AM4262 is listed in stock at €5.86 excl. VAT; nominal output 8 V DC / 1 A, 5.5 × 2.1 mm, inner positive, 100–240 V AC input, 1 m cable, IP22. Page's displayed delivery estimate/prices are for its selected destination, not a Singapore landed quote. No sufficient ripple/regulation tolerance or noise specification was found; adapter remains a candidate, not electrically qualified. Keep current-limited 8.0 V bench supply for first bring-up.
- Fresh Yuzu custom keycap page: US$1.10 per 1u below 45u, so 20 keys = US$22 base arithmetic; made-to-order, up to 9 working days, photo approval before dispatch. Exact Singapore shipping/import total and configured 20-legend cart remain unverified. KAM profile and MX cross remain the preferred path pending proof and installed clearance.
- New local sourcing lead: Growerks Singapore advertises 2D-printed logo keycaps from S$1–2 each. Added to procurement addendum as **research lead only**, not a qualified alternative: no verified 1U dimensions, standard MX cross stem, profile, material/durability, exact 20-piece quotation or proof. It must not replace Yuzu or change the board/enclosure without those checks.
- Enclosure project status remains prior dated PETG outputs 28/28 CAD checks, but U10 model hotspot 91.8°C at 50°C ambient remains above the stated PETG 70°C softening limit. No new thermal or physical test occurred; do not print. Y2 remains user-owned with no recorded MPN; physical marking and 1 MHz/5 V TTL output still require bench verification. Factory preflight remains blocked by J1 and H1–H4 BOM treatment; 69 placement previews remain.
- **ENGINEERING CANDIDATE — FABRICATION HOLD.** No electrical source, BOM quantity, workbook cell, Gerber or enclosure geometry changed; no purchase, payment, supplier contact, factory quote/upload, manufacturing submission or printing.


## Fresh scheduled verification — 29 December 2026, 08:14 SGT

See [08:14 Rev P source and supplier verification](../documentation/REV_P_SCHEDULED_VERIFICATION_2026-12-29_0814_SGT.md).

- Reopened PCBKit Single Board Rev P project and read its saved status. Active PCB `board.kicad_pcb` SHA-256 remains `b3192b4f94b8a2668e24fae9b9d55e2ff1f2d84f5d1ee61320d606884d0c42d1`. Fresh native error-only check confirms one hard error at J1: its three plated holes are undersized for PJ-202AH lead geometry. The parts-set footprint suggestion is not adopted without copper/mask/edge and full DRC review. Parts-card coverage remains incomplete for multiple component groups.
- Fresh AMPUL AM4262 page: €5.86 ex-VAT/listed in stock; nominal 8 V/1 A centre-positive 5.5 × 2.1 mm. Singapore landed cost and ripple/regulation/noise qualification remain open. DigiKey PJ-202AH page: S$1.18 ex-VAT at qty 1, S$1.2862 incl VAT, 33,477 stock displayed, 17-week standard lead time. Stock is not reserved.
- Fresh Yuzu official pages: US$1.10/u below 45u (20u = US$22 before shipping/import); FAQ states custom sets have a 10-key minimum, so 20 keys qualify. KAM remains preferred, standard MX cross mount documented, production up to 9 working days with photo approval. Shipping is US$15 to most destinations; Singapore usually under a week after dispatch, but checkout/import total remains unverified. Yuzu is Singapore-registered and produces/ships from Shandong, China. Growerks remains an unqualified research lead.
- Enclosure remains CAD-only at the prior 28/28 result; U10 predicted hotspot 91.8 °C at 50 °C ambient exceeds the stated PETG softening limit of 70 °C. 69 placement previews, H1–H4 BOM treatment, Y2 physical identity/output and thermal/physical tests remain open.
- No active electrical source, BOM quantities or manufacturing outputs changed; no purchase, payment, supplier contact, factory upload, manufacturing submission or printing. **ENGINEERING CANDIDATE — FABRICATION HOLD.**


## Scheduled verification addendum — 29 December 2026, 09:18 SGT

See [09:18 Rev P verification and sourcing refresh](../documentation/REV_P_SCHEDULED_VERIFICATION_2026-12-29_0918_SGT.md).

- Fresh KiCad 10.0.9 CLI DRC: 0 unconnected pads / 0 footprint errors and 22 local `parts` library configuration warnings; ERC: 0 errors / 23 same-class warnings. This does not clear the PCBKit-specific J1 lead-to-plated-hole geometry error. No footprint change made.
- Yuzu current custom page now advertises no minimum; prior 10-key minimum note is stale. 20 × 1U remains US$22 at US$1.10/u, before shipping/import; KAM, legends, MX stem fit and proof still need approval. Singapore shipping estimate remains subject to checkout.
- DigiKey Singapore PJ-202AH listing remains S$1.18 ex-VAT / S$1.2862 incl. VAT, 33,477 stock displayed and 17-week standard lead time; not reserved.
- Active PCB/schematic/BOM hashes unchanged. GitHub binary workbook exists but was not decoded/reconciled in this run; no claim of workbook sync. Adapter remains unqualified; enclosure prior CAD-only result and 91.8°C U10 / 70°C PETG risk unchanged; 69 placement previews, H1–H4 classification and Y2 physical test remain open.
- **ENGINEERING CANDIDATE — FABRICATION HOLD.** No purchases, payments, supplier contact, factory upload, manufacturing submission or printing.


## Fresh scheduled verification — 29 December 2026, 11:20 SGT

See [11:20 Rev P electrical and procurement verification](../documentation/REV_P_SCHEDULED_VERIFICATION_2026-12-29_1120_SGT.md).

- Reopened PCBKit Single Board Rev P project and its saved status. Active source hashes remain PCB `b3192b4f…`, schematic `bf033066…`, DESIGN `b677a733…`. Fresh native check: exactly one PCB error at J1 and zero PCB warnings; schematic zero electrical errors/warnings. J1's existing 1.60 × 1.00 mm holes do not accept the PJ-202AH's 3.50 × 1.00 mm and 3.00 × 1.00 mm lead slots. PCBKit's suggested library footprint was not found in the local project search. No replacement or copper change was attempted. KiCad 10.0.9 separately reports 22 DRC / 23 ERC local `parts` library-configuration warnings, with zero unconnected pads, zero footprint errors and zero ERC electrical errors.
- Reopened the PCBKit canonical workbook with openpyxl 3.1.5: seven sheets load; Current PCB BOM 113 rows, Mouser Search 55, Other Suppliers 17, Inventory Check 128, Assembly Socket BOM 9, Read Me 25, Reconciliation Log 13. J1 is consistent across Current PCB BOM, Mouser Search and Inventory Check as Same Sky PJ-202AH / C7435395 / CP-202AH-ND, quantity 1 and footprint HOLD. PCBKit workbook SHA-256 `a6cf2407…`. GitHub binary workbook synchronization was not performed or verified.
- Current DigiKey Singapore search result for PJ-202AH shows S$1.18 ex-GST / S$1.2862 incl. GST at qty 1, 33,477 listed stock and 17-week standard lead time; stock is not reserved. Yuzu's current custom page confirms US$1.10/u below 45u (20u = US$22 base), photo approval and up to 9 working days production. AMPUL AM4262 remains nominally 8 V / 1 A / centre-positive 5.5 × 2.1 mm, but ripple/regulation and Singapore landed cost remain unqualified.
- Enclosure project still has dated STEP/GLB/STL/3MF outputs; manifest records 28 passed / 0 failed CAD checks and PETG. Its check summary retains U10 model hotspot 91.8 °C at 50 °C ambient against a stated 70 °C PETG softening reference. No print. Factory placement previews, H1–H4 BOM treatment, Y2 physical verification and thermal/fit testing remain open.
- **ENGINEERING CANDIDATE — FABRICATION HOLD.** No electrical source, BOM quantity or workbook cell was changed; no purchase, payment, factory upload, manufacturing submission or printing.


## Fresh scheduled verification — 29 December 2026, 12:18 SGT

See [12:18 J1 footprint comparison and current sourcing audit](../documentation/REV_P_SCHEDULED_VERIFICATION_2026-12-29_1218_SGT.md).

- Reopened the active PCBKit Rev P project and ran a targeted native check. PCB: 1 error / 0 warnings, solely J1 plated-hole geometry. Schematic: 0 electrical errors / 0 warnings. Component-card/placement coverage remains partial, with 68 unresolved board-part checks.
- New finding: the PCBKit parts-set suggested footprint `pcbkit:BarrelJack_CUI_PJ-202AH_Horizontal` is present. A measured comparison against the active local PJ-202AH footprint found 0 of 3 lands/holes matching within 0.03 mm. The recommended footprint has materially different pad coordinates, sizes and slot orientations; it is not a drop-in replacement. No footprint or copper edit was made. Next step is a separate mapped layout trial with pad-number/pin-function verification, board-edge and enclosure clearance, copper reroute, mask/annular checks and full DRC.
- GitHub BOM.csv contains 112 component rows and J1 is recorded as PJ-202AH / CP-202AH-ND, with JLCPCB C7435395 as alternate. H1–H4 remain mechanical mounting holes, separate from electronic BOM; enclosure hardware lists four M3 heat-set inserts and four M3 × 8 screws. Canonical PCBKit workbook's previous verified J1 reconciliation is not a verified GitHub XLSX sync.
- Fresh public pages: Yuzu custom 1u tier US$1.10 below 45u (20u = US$22 base); shipping guide US$15 to most destinations, Singapore typically under a week after dispatch, exact checkout/import still open. AMPUL AM4262 nominal 8 V / 1 A centre-positive 5.5 × 2.1 mm confirmed, but this search did not verify a current Singapore landed price or adequate regulation/ripple/noise. Prior €5.86 is only a previous listing snapshot. JLCPCB C7435395 confirms exact PJ-202AH PCBA-only sourcing, not mechanical qualification.
- Dated enclosure manifest matches active PCB hash and records 28/28 CAD checks; U10 model hotspot 91.8 °C at 50 °C ambient remains above the stated PETG reference. No physical thermal test or printing.
- **ENGINEERING CANDIDATE — FABRICATION HOLD.** No design source, BOM quantity, workbook, manufacturing output or enclosure geometry changed; no orders, payments, factory upload or printing.


## Fresh scheduled verification — 29 December 2026, 13:17 SGT

See [13:17 J1 pin-map, source and enclosure audit](../documentation/REV_P_SCHEDULED_VERIFICATION_2026-12-29_1317_SGT.md).

- Reopened GitHub `main` and PCBKit electrical project. Native PCBKit check remains 1 PCB error / 0 warnings at J1; schematic 0 electrical findings. Independent KiCad 10.0.9 DRC reports 22 custom `parts` library-configuration warnings, 0 unconnected pads and 0 footprint errors; ERC reports 23 corresponding library-configuration warnings and 0 electrical errors.
- Fresh direct board/netlist inspection maps J1 pad 1 to VIN_RAW, pad 2 to GND and pad 3 to intentionally unconnected switched contact. This confirms pin intent, not the footprint's plated-slot fit. Manufacturer PJ-202AH datasheet confirms 2.0 mm actual centre pin and 5.5×2.1 mm mating standard. The active holes remain mechanically unqualified; no footprint/copper change made.
- Canonical PCBKit workbook current copy remains J1-consistent across Current PCB BOM, Mouser Search and Inventory Check; SHA-256 `a6cf2407…`. The pre-reconciliation backup is stale. GitHub binary workbook sync was not verified. BOM quantities unchanged; H1–H4 are mechanical-only.
- Fresh supplier check: DigiKey Singapore PJ-202AH S$1.18 ex-GST / S$1.2862 incl GST at qty 1, stock snapshot 33,477, standard lead time 17 weeks; Yuzu custom 20×1u arithmetic US$22, plus shipping (US$15 to most destinations; exact Singapore checkout/import remains unknown). KAM remains provisional pending exact 20-key proof and physical fit. AMPUL AM4262 is still only a nominal 8 V/1 A/centre-positive/5.5×2.1 mm candidate; the old €5.86 figure is not a new Singapore quote and electrical ripple/regulation/safety qualification is outstanding.
- Separate PCBKit enclosure project still describes PETG CAD outputs with 28/28 geometry checks; modelled U10 board hotspot 91.8 °C at 50 °C ambient, heatsink 90 °C, PETG base 63 °C vs 70 °C material reference. Physical thermal/fit tests and PETG-vs-ASA choice remain open. Do not print.
- 69 factory placement previews, H1–H4 manufacturing treatment, Y2 physical identity/1 MHz TTL test and configured KiCad library sign-off remain open.
- **ENGINEERING CANDIDATE — FABRICATION HOLD.** No design source, BOM quantity, workbook cell or manufacturing output changed; no purchase, payment, supplier contact, factory upload, manufacturing submission or printing.


## Fresh scheduled verification — 29 December 2026, 14:18 SGT

See [14:18 electrical and sourcing audit](../documentation/REV_P_SCHEDULED_VERIFICATION_2026-12-29_1418_SGT.md).

- Active PCB/schematic source hashes remain `b3192b4f…` and `bf033066…`. Native PCBKit reports one hard J1 plated-hole/lead-geometry error and zero PCB warnings. KiCad 10.0.9 reports zero unconnected pads, zero footprint errors and zero ERC electrical errors; 22 DRC / 23 ERC warnings are from the unconfigured local custom `parts` library. No electrical source was changed.
- JLCPCB current PJ-202AH / C7435395 listing: US$1.306 qty 1, US$1.078 qty 10, 136 listed in stock / 107 available order quantity. PCBA-library stock is not separate supply or footprint approval. J1 stays HOLD until its plated-slot geometry is corrected and complete DRC passes.
- AMPUL AM4262 remains nominally compatible (8 V DC, 1 A, centre-positive, 5.5×2.1 mm), listed €5.86 ex-VAT/in stock. Ripple/regulation, Singapore landed cost and real-load behaviour are unqualified. First bring-up remains on a current-limited 8.0 V bench supply.
- Yuzu custom KAM route remains preferred: 20 × 1U = US$22 base; shipping is US$15 to most destinations, but exact Singapore checkout/import fees, exact legends/photo proof and physical clearance are pending.
- Canonical PCBKit workbook: seven sheets, corrected PJ-202AH identity and HOLD state in BOM/search/inventory rows; local SHA-256 `a6cf2407…`. GitHub XLSX byte synchronization remains unverified; old pre-reconciliation workbook is obsolete.
- PETG enclosure CAD: 28/28 geometry checks and dated STEP/GLB/STL/3MF files present; modelled U10 hotspot 91.8°C versus 70°C PETG softening reference. Do not print. 69 placement previews, H1–H4 classification, Y2 physical verification and custom library setup remain open.

**ENGINEERING CANDIDATE — FABRICATION HOLD.** No orders, payments, factory uploads, manufacturing submissions or printing.


## Canonical purchasing workbook synchronized — 29 December 2026, 14:21 SGT

The canonical seven-sheet PCBKit workbook was found to differ from the GitHub binary and has now been synchronized. Commit: `32eed9a29b905881bd928bc65188eb8613130021`. Verified GitHub blob SHA and local `git hash-object` both equal `5293ed3bfa8216a475e2bf203694a7f32ace15cb`. The obsolete pre-reconciliation backup was not uploaded. BOM quantities and owner-supplied inventory notes were preserved. This closes the workbook byte-sync task only; J1 remains a hard PCBKit error, 69 placement previews and other release gates remain open. Fabrication remains on HOLD.


## Fresh scheduled verification — 29 December 2026, 15:17 SGT

See [15:17 verification report](../documentation/REV_P_SCHEDULED_VERIFICATION_2026-12-29_1517_SGT.md).

- Reopened active PCBKit Single Board Rev P project and reran native checks. PCBKit reports 1 hard error (J1 plated-hole/lead geometry), 0 PCB warnings, and 68 unresolved component-card coverage items. KiCad 10.0.9 reports 0 unconnected items, 0 footprint errors, 22 DRC warnings and 23 ERC warnings; the warnings identify the unconfigured local custom `parts` library. No electrical source changed.
- Same Sky PJ-202AH datasheet rev 1.05 explicitly specifies the mating plug as 5.5 mm OD / 2.1 mm ID. This confirms the AMPUL AM4262's nominal plug size is correct; the jack's Ø2.0 mm centre contact is not the mating plug ID. AMPUL remains unqualified for loaded regulation/ripple and Singapore compliance/landed cost. Keep bench-supply bring-up.
- Yuzu current custom pricing is US$1.10/1U below 45U; 20 keys = US$22. Current FAQ says minimum 10 keys; KAM custom profile is available. US$15 shipping is typical, but exact Singapore checkout/import charges, artwork/photo proof and physical fit remain open.
- Canonical workbook remains byte-synchronized to GitHub from the 14:21 audit (Git blob SHA `5293ed3bfa8216a475e2bf203694a7f32ace15cb`); no workbook changes this run.
- Enclosure remains CAD-only at 28/28 geometry checks; U10 model hotspot 91.8°C versus 70°C PETG reference. Do not print. 69 placement previews, H1–H4 manufacturing treatment, Y2 measurement, J1 layout trial and semantic component coverage remain open.

**ENGINEERING CANDIDATE — FABRICATION HOLD.** No purchases, payments, supplier contact, factory uploads, manufacturing submissions or printing.


## Fresh scheduled verification — 29 December 2026, 16:12 SGT

See [16:12 Rev P source and manufacturing verification](../documentation/REV_P_SCHEDULED_VERIFICATION_2026-12-29_1612_SGT.md).

- Reopened active PCBKit Single Board Rev P. PCB/schematic hashes remain `b3192b4f…` / `bf033066…`. Native check: one J1 plated-hole/lead-geometry error, zero PCB warnings, zero schematic electrical findings; 68 component-card coverage items remain unresolved. No electrical source changed.
- J1 remains Same Sky PJ-202AH / C7435395 / CP-202AH-ND. DigiKey Singapore listing is S$1.18 ex-GST at quantity 1, with 17-week standard lead time. Keep HOLD pending separate mapped layout trial, copper/mask/edge/enclosure review and full DRC.
- AMPUL AM4262 is listed at €5.86 ex-VAT, nominal 8 V/1 A centre-positive 5.5×2.1 mm; regulation/ripple, safety evidence and Singapore landed cost remain unqualified. Yuzu's homepage says no minimum while FAQ says 10-key minimum; 20 keys qualify. FAQ confirms MX cross compatibility and KAM availability, but a fresh configured 20-key price, photo proof and physical clearance remain open.
- Enclosure remains CAD-only at 28/28; U10 model hotspot 91.8°C versus 70°C PETG reference. Do not print. Placement reviews, H1–H4, Y2 and KiCad custom-library warning resolution remain open. Canonical workbook unchanged and remains byte-synchronized at Git blob SHA `5293ed3bfa8216a475e2bf203694a7f32ace15cb`.
- **ENGINEERING CANDIDATE — FABRICATION HOLD.** No purchases, payments, supplier contact, factory upload, manufacturing submission or printing.


## Fresh scheduled verification — 29 December 2026, 18:11 SGT

See [18:11 Rev P electrical, sourcing and enclosure verification](../documentation/REV_P_SCHEDULED_VERIFICATION_2026-12-29_1811_SGT.md).

- Reopened the active PCBKit Rev P project and enclosure project. PCB/schematic hashes remain `b3192b4f…` / `bf033066…`. Native PCBKit check: one hard J1 plated-hole/lead-geometry error, zero PCB warnings, zero schematic electrical findings, and 68 unresolved component-card coverage items. KiCad 10.0.9: 22 DRC / 23 ERC library-configuration warnings, zero unconnected pads. No electrical source changed.
- Freshly fetched Same Sky PJ-202AH datasheet rev 1.05. The parts-set suggested footprint is not a drop-in replacement; active J1 geometry remains held pending a separately mapped trial and full copper/mask/edge/enclosure DRC.
- AMPUL AM4262 is currently listed at €5.86 ex-VAT/in stock, nominally 8 V/1 A centre-positive 5.5×2.1 mm. Regulation/ripple and Singapore landed cost remain unqualified. Yuzu homepage and FAQ differ on minimum wording; FAQ specifies 10 keys, so 20 qualify. Current homepage shows about US$64 for a standard 65% custom set; this run did not verify a 20-key cart price, so the older US$22 figure is not a current quote. KAM/MX remain the preferred technical candidate pending proof, exact checkout and fit.
- Dated enclosure STEP/GLB/STL/3MF set remains PETG and its CAD report is marked OK, with keycap/plug/access checks. This does not establish physical fit or thermal qualification; U10 model hotspot 91.8°C versus PETG 70°C reference remains a print hold.
- Canonical seven-sheet workbook remains byte-synchronized at Git blob SHA `5293ed3bfa8216a475e2bf203694a7f32ace15cb`; no workbook cells or BOM quantities changed. 69 placement previews, H1–H4 manufacturing treatment, Y2 physical 1 MHz verification and KiCad custom-library configuration remain open.
- **ENGINEERING CANDIDATE — FABRICATION HOLD.** No purchases, payments, supplier contact, factory upload, manufacturing submission or printing.


## Fresh scheduled verification — 29 December 2026, 19:20 SGT

See [19:20 source and release revalidation](../documentation/REV_P_SCHEDULED_VERIFICATION_2026-12-29_1920_SGT.md).

- Reopened PCBKit Single Board Rev P, enclosure project, canonical workbook and GitHub `main`. GitHub main at run start was `996c67afa4da1d2f406b90ab81fe291e53ac5ee1`. Active PCB/schematic SHA-256 remain `b3192b4f…` / `bf033066…`; manufacturing BOM SHA-256 `f8d0e66d…`; canonical local workbook SHA-256 `a6cf2407…`. No source or workbook edits.
- Official PJ-202AH datasheet drawing was re-opened and visually inspected. Pin/net intent remains 1=VIN_RAW, 2=GND, 3=unused normally-closed contact. The existing plated-hole/terminal geometry remains unqualified. Do not infer slot sizes from terminal-position dimensions or directly substitute the PCBKit parts-set footprint. A separate pin-mapped trial and full copper/mask/edge/enclosure DRC are still required.
- Current JLCPCB page explicitly says C7435395 parts cannot be shipped separately from its PCBA library; the US$1.306 qty-one figure is not a loose component quote. DigiKey Singapore lists PJ-202AH at S$1.18 ex-GST, with 17-week standard lead time; displayed stock is not reserved.
- AMPUL AM4262: €5.86 ex-VAT/listed in stock, 8 V/1 A, centre-positive, 5.5×2.1 mm. Ripple/loaded regulation and Singapore landed cost remain unqualified. Yuzu: US$1.10 per 1u below 45u; 20u = US$22 base; custom FAQ minimum 10 keys; US$15 shipping to most countries. Exact Singapore checkout/import, legend proof, photo approval and physical fit remain open.
- Previous enclosure CAD check remains 28/28, but U10 model hotspot 91.8°C vs PETG 70°C reference remains a print hold. 69 placement previews, H1–H4, Y2 1 MHz physical test, custom library configuration and component coverage remain open. A new whole-project error-only PCBKit check was still running after more than a minute; no fresh completed check result is claimed.
- **ENGINEERING CANDIDATE — FABRICATION HOLD.** No purchase, payment, supplier contact, factory quote/upload, manufacturing submission or printing.


## 1 January 2027, 23:20 SGT — latest verified prototype state

- Active PCBKit board SHA-256: `2fcd7493a73f66b056b4a8533d7c3fd1c31d3c19a64379705928dbab45b43b92`; schematic: `bf033066faba014465c290d1facb69e90345a60f03bc9e676d98d172c6c877a8`; DESIGN.md: `1bfa577eeb32da6e957ad6269135affd5cb851862c93f89286f925083cdaa3ce`.
- PCBKit native board + schematic check: 0 errors / 0 warnings, with 41/41 enabled DRC checks evaluated. J1 uses the PJ-202AH manufacturer plated slots and retains pin 1 VIN_RAW, pin 2 GND, pin 3 unused switched contact; pad centres and the 0.60 mm VIN_RAW dogleg are preserved.
- PCBKit made-file check against `build/factory_j1_verified`: 0 errors / 0 warnings / 0 blocks; 112 placements and 81 BOM lines are held to the current board. Factory preview was not run. 45 references still lack factory numbers and R3 plus DS1–DS8 have zero stock in the factory catalogue.
- Direct KiCad 10.0.9 CLI: PCB DRC 0 errors, 22 local-footprint-library configuration warnings, 0 unconnected pads and 0 footprint errors; schematic ERC 0 errors and 23 local-library warnings. The CLI's active library configuration does not include the project's local `parts` library.
- The separate enclosure project is now rebased to the same PCB/schematic hashes. Rebuilt geometry: 28/28 checks pass; base 245.8 × 205.8 × 14.1 mm and top 249.4 × 209.4 × 40.0 mm. Thermal analysis was not rerun: the previous model's U10 91.8 °C at 50 °C ambient (85 °C model limit), 90 °C heatsink and 63 °C PETG base (70 °C reference) remain unresolved. PETG/ASA notes conflict; no full print is approved.
- AMPUL AM4262 public price refreshed to €5.86 excl. VAT, listed in stock, 8 V DC / 1 A / centre-positive / 5.5 × 2.1 mm, 1 m cable, IP22. Workbook and procurement addendum now show €5.86. Loaded regulation/ripple, safety evidence and Singapore landed cost remain unqualified.
- Yuzu custom KAM keycaps remain provisional: 20 × 1U at US$22 plus US$15 typical shipping (US$37 before local charges); standard MX cross-mount and uniform KAM profile are documented. Growerks advertises 2D printed keycaps from S$1–2 each (S$20–40 indicative for 20), but 1U dimensions, MX stem, finish and exact quote are unverified. No keycap purchase approved.
- Updated canonical workbook and procurement addendum only; no BOM quantity, ownership, inventory quantity or order status changed. Complete handoff ZIP SHA-256: `146d4e5a9738df673906be00132852feeb7b0d299ada3b439bd689391445e91a`; Gerber ZIP remains `736e5847e86daae1fd33af146ae01dc74176d914f1efdfcbffc7d0061230891a`.
- GitHub's multipart KiCad source archive remains a historical pre-J1-repair snapshot and must not be used for fabrication. The current editable board and complete package remain in PCBKit Single Board Rev P; regenerate the multipart archive before treating the repository archive as current.

**Disposition: BARE-BOARD PROTOTYPE CANDIDATE ONLY — NOT PRODUCTION OR PCBA READY.** No order, payment, manufacturing submission or enclosure print was made.


## 3 January 2027, 03:11 SGT — native source and factory status revalidation

See [03:11 current-source and factory status audit](../documentation/REV_P_SCHEDULED_VERIFICATION_2027-01-03_0311_SGT.md).

- Active schematic/PCB hashes match the 02:12 report. Native PCBKit check: 0 errors, 0 blocks, 2 warnings; all 41 enabled DRC checks evaluated. C17/U8 bypass and retained maker-footprint comparisons remain warnings. KiCad CLI's 22 DRC / 23 ERC warnings are local custom-library configuration warnings; zero unconnected pads, zero footprint errors and zero ERC electrical errors.
- The legacy `scripts/verify_rev_p.py` exits FAIL because its hard-coded checks describe older clock/pin mapping and 235 × 205 mm outline assumptions, not the current Rev P design. It is not a valid current release gate. SW21 contact mapping and U3 pin 27 need independent datasheet review; no pin/net changes made.
- Local factory package status reports current, with 112 placements (109 front, 3 back), 112 references / 81 BOM groups, 46 without factory codes, and 9 zero-stock entries (R3, DS1–DS8). Fresh status reports 42 factory-oriented / 70 requiring preview inspection; the 02:12 report recorded 43/69. Factory preview remains unreviewed.
- Current public Yuzu custom pricing remains US$1.10/1U below 45U (20U = US$22) before shipping/tax; shipping guide lists US$15 to most destinations, Singapore usually under a week after dispatch, with possible import charges. AMPUL AM4262 page confirms nominal 8 V/1 A centre-positive 5.5 × 2.1 mm specification, but this run did not establish a new Singapore landed price or loaded electrical qualification. DigiKey's Panasonic EEU-FR1E681 listing shows S$1.58 ex-GST and 37-week standard lead time.

**Disposition: BARE-BOARD PROTOTYPE CANDIDATE — PCBA AND ENCLOSURE HOLD.** No BOM/workbook/order quantities changed; no purchase, payment, quote upload, factory submission or printing.
