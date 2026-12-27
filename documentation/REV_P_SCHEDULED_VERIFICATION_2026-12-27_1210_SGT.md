# Rev P scheduled verification — 27 December 2026, 12:10 SGT

## Baseline reviewed
- Repository: `vanderhorstconsultancy/6502-trainings-system-`, branch `main`.
- GitHub latest commit before this audit: `386e624aeff383002d481609b45f7563d3d41380`.
- Authoritative PCBKit electrical project: `pvooy7m2oxmlqdp6v`.
- Active source SHA-256: PCB `b3192b4f94b8a2668e24fae9b9d55e2ff1f2d84f5d1ee61320d606884d0c42d1`; schematic `bf033066faba014465c290d1facb69e90345a60f03bc9e676d98d172c6c877a8`; DESIGN.md `b677a7334068ff9997dbfb5cfcf7edcb28415aae65fd669aca5ee5d7657bf580`. No electrical source changed.

## New J1 finding
A fresh explicit `pcbkit check board.kicad_sch board.kicad_pcb --json --all` reports **one design error and zero warnings**. The single error is `footprint_holes` on J1 PJ-202AH: its present drilled slots are 1.60 × 1.00 mm (pads 1/2) and 1.00 × 1.60 mm (pad 3), while the PJ-202AH lead geometry requires 3.50 × 1.00 mm and 3.00 × 1.00 mm (two leads).

The PCBKit parts set supplies `BarrelJack_CUI_PJ-202AH_Horizontal`, with elongated drills 3.50 × 1.00 mm, 3.00 × 1.00 mm and 1.00 × 3.00 mm. A temporary board copy was built using that footprint, preserving the original three pad centres and nets (VIN_RAW, GND, NC). The candidate is **not accepted**: KiCad DRC reports 17 errors, including copper-clearance, hole-clearance, GND/VIN_RAW shorting and solder-mask bridge findings. The active board remains untouched. J1 needs a purpose-designed land/copper-clearance solution, not a blind footprint swap. Do not fabricate.

## Other source and enclosure checks
- PCBKit schematic report has no electrical findings; 68 parts-set coverage notices remain. Y2 is documented in `DESIGN.md` as the user's 1.000 MHz TTL oscillator and is not a procurement item. Verify the physical marking and electrical compatibility before fitting; do not demand a purchase MPN.
- Saved enclosure project `pd3g6keqbojt7i36j` still contains the active-board-derived PETG outputs under `enclosure/out_active_20261227`: base/top STEP, GLB, STL, two 3MF plates, manifest and report. This is prior CAD evidence only; no physical fit or thermal test was done. PETG versus the older ASA archive remains unresolved.
- The GitHub workbook `purchasing/6502_RevP_Order_and_Inventory.xlsx` exists. Its binary content was fetched, but not edited or reconciled in this run. Do not claim purchasing workbook reconciliation.

## Current public sourcing check — 27 Dec 2026
- AMPUL AM4262 listing: €5.86 excl. VAT, listed in stock, 8 V DC / 1 A / 8 W, centre-positive, 5.5 × 2.1 mm, 1 m cable, IP22. The page does not publish output tolerance/ripple or enough safety test evidence to qualify it; Singapore landed shipping/fees remain unconfirmed. Candidate only. Source: https://ampul.eu/en/plug-in-power-adapters/3857-power-supply-socket-8v-1a-55x21mm
- Yuzu custom-keycap page currently lists US$1.10 per 1U for sets under 45u. A 20 × 1U set therefore has a current base estimate of US$22 before shipping. The page confirms customizable profile/colours/legends and photo approval; FAQ confirms made-to-order custom sets from 10 keys. KAM is listed as a supported themed profile. Exact configured quote, proof, delivery and physical clearance remain pending. Sources: https://yuzukeycaps.com/custom-keycaps and https://yuzukeycaps.com/faq
- Same Sky PJ-202AH datasheet identifies a 2.0 mm actual centre pin; DigiKey describes the mating standard as 5.5 mm OD × 2.1 mm ID. The 2.1 mm adapter plug is nominally correct for this jack; this does not resolve the PCB land-pattern error. Source: https://jp.sameskydevices.com/product/resource/pj-202ah.pdf

## Disposition
**ENGINEERING CANDIDATE — FABRICATION HOLD.** No PCB/schematic edits, BOM/order quantity changes, workbook edits, purchases, payments, supplier contact, factory submissions or printing. The J1 temporary candidate was confined to `/tmp` and failed DRC, so it was not promoted.
