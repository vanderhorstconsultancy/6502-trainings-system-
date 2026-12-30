# Rev P scheduled engineering verification — 31 December 2026, 07:10 SGT

## Scope and source identity

Reopened the PCBKit Single Board Rev P project `pvooy7m2oxmlqdp6v`, read its saved status, inspected the active root schematic, PCB, local J1 footprint and manufacturing records, and ran a fresh native check:

```bash
pcbkit check board.kicad_sch board.kicad_pcb --json --all
```

The check completed with exit status 1 because of one hard PCB finding. This is a current native result, not a carry-forward of an earlier audit.

## Current electrical and PCB result

- Native PCB hard errors: **1**.
- Native PCB warnings: **0**.
- PCB DRC coverage: **41/41 evaluated**.
- Schematic ERC: **0 errors, 0 warnings** in the native result.
- `VIN_PROTECTED` track-width check: partial; the check explicitly reports `missing_current`.
- Component evidence/proximity check: partial with **68 unresolved** entries, primarily missing component cards plus two proximity checks.
- The active schematic documents a 400 mA initial full-board bench-test ceiling. This is a bring-up limit, **not** an established continuous design-current rating for `VIN_PROTECTED`; no track-current value has been invented.

### J1 exact native finding

The sole hard error is `footprint_holes` on J1, Same Sky PJ-202AH. The native checker compares the component's terminal lead geometry with the active footprint and reports:

- Lead 1: part requirement 3.50 × 1.00 mm; footprint hole 1.60 × 1.00 mm.
- Lead 2: part requirement 3.00 × 1.00 mm; footprint hole 1.60 × 1.00 mm.
- Lead 3: part requirement 3.00 × 1.00 mm; footprint hole 1.00 × 1.60 mm.

The local footprint is `parts.pretty/BarrelJack_Pin2mm_PJ-202AH.kicad_mod`; its three current oval drills were inspected directly. The checker suggests `pcbkit:BarrelJack_CUI_PJ-202AH_Horizontal`. No matching set footprint was confirmed in the active project's local library during this run. Do not simply enlarge holes: previous isolated trials produced copper/mask clearance conflicts. A manufacturer-CAD-backed replacement must preserve pad numbering and net assignment and pass complete DRC, copper, mask, edge and assembly checks before adoption.

## Public sourcing refresh

### J1 — Same Sky PJ-202AH

The official Same Sky datasheet revision 1.05 is dated 24 July 2025. It confirms the 2.0 mm centre contact, 5.0 A rating, right-angle through-hole construction and the manufacturer recommended PCB layout. The drawing is the mechanical authority; the jack's Ø2.0 mm centre-contact dimension is not a PCB drill dimension.

DigiKey Singapore's current public listing identifies exact MPN PJ-202AH / CP-202AH-ND, 5.5 mm OD and 2.10 mm ID mating family, 5 A, 24 V, 17-week standard manufacturer lead time, listed stock 33,547 and S$1.18 ex-GST at quantity one (S$1.2862 including GST). Stock and price are live listing snapshots, not reserved inventory or a landed quotation.

### Adapter — AMPUL AM4262

The supplier listing currently shows €5.86 ex-VAT and in-stock status. Published output is 8 V DC, 1 A, 8 W, centre-positive, 5.5 × 2.1 mm plug, 1 m cable and IP22. This plug is dimensionally compatible with the PJ-202AH mating specification. The supplier page displays shipping options whose costs depend on destination; Singapore delivery price, applicable import charges, output regulation/ripple under load and safety-document suitability remain unverified. Keep it as a **candidate**, not an approved adapter. Initial board bring-up remains on a current-limited regulated 8.0 V bench supply as specified in DESIGN.md.

### Keycaps — Yuzu custom KAM candidate

The current Yuzu custom page lists US$1.10 per 1u for orders below 45u. Twenty custom 1u keys therefore have a US$22 base estimate before shipping and applicable charges. The current FAQ confirms custom sets are made from 10 keys and standard MX cross-mount compatibility; the custom process includes a photo preview/approval before dispatch and production up to nine working days. KAM is available as a uniform profile. The exact 20 legends remain 0–9, A–F, R, G, S and X. No artwork proof, installed clearance measurement or Singapore checkout total was obtained; keycaps remain unapproved.

## Enclosure and manufacturing disposition

The separate enclosure PCBKit project remains on hold. Its saved status records 28/28 CAD geometry checks, but its U10 thermal model is 91.8°C at 50°C ambient against a 70°C PETG reference, and saved manufacturing exports are not tied to the exact active source hashes. Do not print the saved PETG enclosure. Rebase/re-export and physical fit/thermal qualification are still required.

The canonical manufacturing BOM, procurement addendum, pick-and-place files, inventory checklist and workbook were not regenerated or overwritten. The active source and purchasing records need a controlled, hash-linked reconciliation after the J1 and electrical current questions are closed.

## Release disposition

**ENGINEERING CANDIDATE — FABRICATION HOLD.**

Blocking/unfinished items:
1. Resolve J1 with manufacturer-qualified terminal geometry and copper-aware full DRC.
2. Establish the design current for `VIN_PROTECTED` (do not confuse the 400 mA initial bench-test ceiling with a rated design current).
3. Close the 68 component-card/proximity evidence gaps.
4. Resolve KiCad custom-library configuration on the target workstation.
5. Tie enclosure exports to exact current sources and validate material/thermal behaviour physically.
6. Qualify the adapter electrically and obtain Singapore landed cost.
7. Complete keycap artwork proof and installed fit verification.

No active schematic/PCB geometry, BOM quantities, order lists, inventory quantities, workbook cells, Gerbers, enclosure geometry or release approval were changed. No order, payment, supplier contact, factory submission or print job was made.

## Sources checked 31 December 2026

- Same Sky [PJ-202AH datasheet, rev 1.05](https://www.sameskydevices.com/product/resource/pj-202ah.pdf)
- Same Sky [mechanical drawing and recommended PCB layout, page 2](https://jp.sameskydevices.com/product/resource/pj-202ah.pdf#page=2)
- DigiKey Singapore [PJ-202AH listing](https://www.digikey.sg/en/products/detail/same-sky-formerly-cui-devices/PJ-202AH/408450)
- AMPUL [AM4262 8 V / 1 A adapter listing](https://ampul.eu/en/plug-in-power-adapters/3857-power-supply-socket-8v-1a-55x21mm)
- Yuzu [custom keycap pricing](https://yuzukeycaps.com/custom-keycaps)
- Yuzu [compatibility and ordering FAQ](https://yuzukeycaps.com/faq)
