# Rev P scheduled verification — 28 December 2026, 17:14 SGT

## Scope and source identity

Reopened PCBKit electrical project `pvooy7m2oxmlqdp6v` and enclosure project `pd3g6keqbojt7i36j`; read both saved project statuses before checks. GitHub branch `main` exists. No active electrical source was changed.

Active PCBKit root SHA-256:
- PCB `b3192b4f94b8a2668e24fae9b9d55e2ff1f2d84f5d1ee61320d606884d0c42d1`
- Schematic `bf033066faba014465c290d1facb69e90345a60f03bc9e676d98d172c6c877a8`
- Project `09baea276ff0b1b6ddcf11efdf7227b40e87f8d51f1f4787b139eaab7e4c3513`
- Design notes `b677a7334068ff9997dbfb5cfcf7edcb28415aae65fd669aca5ee5d7657bf580`

## Fresh checks

KiCad CLI 10.0.9 was run on the active board and schematic. DRC reports 22 project-local `parts` library-not-enabled warnings, zero unconnected pads and zero footprint errors. ERC reports 23 project-local footprint-library configuration warnings and zero electrical errors. These are configuration warnings, not a clean configured-library sign-off.

PCBKit's fresh `pcbkit check board.kicad_pcb board.kicad_sch --errors --json` reports exactly one design error and zero warnings:
- J1 `PJ-202AH` footprint-hole mismatch. The existing three holes are 1.60 × 1.00 mm; the part's stated terminal requirements are 3.50 × 1.00 mm for lead 1 and 3.00 × 1.00 mm for leads 2 and 3.
- The checker suggests `pcbkit:BarrelJack_CUI_PJ-202AH_Horizontal`, but previous isolated substitution testing produced copper, solder-mask and clearance errors. Do not substitute it directly. A copper-aware pad/zone/track redesign and full DRC are required.

The native check reports 68 part-set coverage notices. They are not 68 confirmed sourcing shortages.

## New oscillator finding

The active schematic's Y2 fields were read directly:
- Value: `1.000 MHz TTL CPU oscillator (user-owned)`
- Footprint: `Package_DIP:DIP-14_W7.62mm_Socket`
- MPN: blank
- Manufacturer: blank

The design note describes Y2 as a user-owned 1 MHz TTL oscillator driving R65C02 PHI0 directly, without a CPU divider. This confirms that Y2 is not a priced purchase line, but its exact physical identity is not recorded in the schematic. Before fitting, read the package marking and confirm 5 V TTL compatibility, DIP-14 pinout and output frequency on the bench. Do not infer an ECS-100A-010 identity from older design text alone.

## Current public sourcing cross-check

- AMPUL AM4262 listing: €5.86 excluding VAT, displayed in stock; 8 V DC, 1 A, centre-positive, 5.5 × 2.1 mm, 100–240 V AC input, 1 m cable and IP22. The page does not establish ripple, regulation tolerance or Singapore landed cost. Keep as a nominal candidate only; first bring-up should use a current-limited 8.0 V bench supply. Source: https://ampul.eu/en/plug-in-power-adapters/3857-power-supply-socket-8v-1a-55x21mm
- Same Sky PJ-202AH datasheet confirms 2.0 mm actual centre pin, right-angle kinked through-hole terminals and the 5.5 × 2.1 mm mating-plug standard. Source: https://www.sameskydevices.com/product/resource/pj-202ah.pdf
- Yuzu custom keycaps remain a provisional route: prior official pricing record gives US$1.10 per 1U below 45 units (20-key arithmetic US$22), and the official shipping guide previously indicated US$15 to most destinations. Exact configured Singapore checkout, 20 legends, artwork proof and physical clearance are not verified. The KAM uniform profile and MX cross mount remain preferred, not final-approved. Sources: https://yuzukeycaps.com/custom-keycaps ; https://yuzukeycaps.com/faq ; https://yuzukeycaps.com/guides/keycap-profiles/kam ; https://yuzukeycaps.com/guides/orders/shipping

## Enclosure and manufacturing

The enclosure project status still identifies `enclosure/out_active_20261227` as the only dated output matched to active PCB SHA `b3192b4f…`, with 28/28 CAD checks passed. The older default `enclosure/out` is stale. These are CAD checks only. Physical print/fit and thermal tests remain open. U10 model hotspot is 91.8 °C at 50 °C ambient, above the stated PETG 70 °C softening limit; material decision and thermal mitigation/testing are still required.

Prior factory preflight records 112 placements, 43 factory-oriented and 69 requiring preview review, and remains blocked by J1. No Gerber upload, factory quote or manufacturing submission was made.

## Purchasing records and release

The canonical workbook remains the versioned workbook created at 12:12 SGT; this run did not change its binary contents or BOM quantities. The procurement addendum now records Y2 as user-owned/no purchase line while explicitly flagging the blank MPN/manufacturer fields. The release status is updated with this finding.

## Disposition

**ENGINEERING CANDIDATE — FABRICATION HOLD.**

No PCB/schematic edit, purchase, payment, supplier contact, factory upload, manufacturing submission or enclosure print was made. Outstanding gates: J1 copper-aware redesign; configured-library DRC/ERC; Y2 physical marking and waveform; adapter electrical and Singapore delivery qualification; KAM artwork/cart/fit; 69 placement previews; enclosure thermal and physical tests.
