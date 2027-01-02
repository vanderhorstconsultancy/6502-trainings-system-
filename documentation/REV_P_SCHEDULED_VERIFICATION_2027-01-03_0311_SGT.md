# Rev P scheduled verification — 3 January 2027, 03:11 SGT

## Current source re-opened

- Reopened PCBKit Single Board Rev P project `pvooy7m2oxmlqdp6v`, project status, active root schematic and PCB, factory package, and GitHub `main`.
- Active source SHA-256: schematic `677f061dd71de24e059740697b6fc31c842264615fec8faa1642688547f4b78f`; PCB `71482f6c39ab047b5a683c5b355a1f320f7d941f4ea55b6fe6442945485a277c`. These match the source hashes recorded in the 02:12 verification report.
- Native `pcbkit check board.kicad_pcb board.kicad_sch --json`: 0 errors, 0 blocks, 2 warnings; all 41 enabled DRC checks evaluated. The two warnings are (1) C17/U8 bypass placement (6.8 mm from U8.14; 54.1 mm loop) and (2) 34 parts-set footprint comparisons where the project retains maker-drawing footprints. No board or schematic source was changed.
- KiCad CLI DRC: 0 unconnected pads and 0 footprint errors; 22 warnings are local `parts` library configuration warnings. ERC: 0 electrical errors; 23 warnings are local footprint-library configuration warnings. This is not a configured-library sign-off.

## Important verification-script discrepancy

- The legacy `scripts/verify_rev_p.py` currently exits FAIL, but its assertions are stale relative to the active design: it expects an older 1.8432 MHz ACIA clock network and older U11 pin/net mapping, a 235 × 205 mm outline, and obsolete serial-hardware rules. The current design notes specify the integrated TTL ACIA path and the current 240 × 200 mm board. Its failure must not be represented as a native DRC failure, but the script should be updated/replaced against current design requirements before it is used as a release gate.
- The script also flags SW21 contact-net orientation and U3 pin 27. These require a current manufacturer pin-map review; do not “fix” them by swapping nets based solely on the stale script.
- The 400 mA first bench-test ceiling remains a documented limit; the earlier copper calculation is modelled, not physical qualification. VIN_PROTECTED automatic current coverage remains partial because no design current is declared in the check metadata.

## Factory package revalidation

- `pcbkit factory board.kicad_pcb --status --json` reports package state `current`, with no factory blocks or made-file faults. This is a local status check only; no quote or upload was made.
- Package includes 12 Gerber/drill/job members in the ZIP, 112 BOM references in 81 grouped lines, and 112 placements. Current placement breakdown is 109 front + 3 back rows. Factory status currently reports 42 placements oriented to factory footprints and 70 needing preview inspection (the prior 02:12 report recorded 43/69; use this fresh status for the current package).
- 46 references have no factory code. Nine zero-stock entries remain: R3 (C1371014) and DS1–DS8 (C6671987). The factory preview has not been reviewed; no PCBA readiness is claimed.
- No BOM quantity, inventory, order quantity, or workbook cell was changed.

## Current public sourcing snapshot

- AMPUL AM4262 product page still specifies 8 V DC, 1 A, centre-positive 5.5 × 2.1 mm, 1 m cable and IP22. The page did not provide a verifiable current Singapore landed quote in this run; retain the previous €5.86 ex-VAT as a prior listing snapshot, not a newly verified price. Loaded regulation, ripple, safety/compliance evidence and physical insertion remain open. Source: https://ampul.eu/en/plug-in-power-adapters/3857-power-supply-socket-8v-1a-55x21mm
- Yuzu's current custom page lists US$1.10 per 1U below 45U; 20 × 1U therefore calculates to US$22 before shipping/tax. Its shipping guide says US$15 to most destinations, Singapore usually under a week after dispatch, and 4–18 days for most destinations overall. Singapore customs/import charges remain possible. Production is up to nine working days and photo approval precedes dispatch. Exact configured checkout and keycap artwork/fit remain open. Sources: https://yuzukeycaps.com/custom-keycaps and https://yuzukeycaps.com/guides/orders/shipping
- DigiKey's current public page for Panasonic EEU-FR1E681 still shows 2,341 in stock and 37-week standard lead time; its displayed single-unit price is S$1.58 ex-GST. This is a listing snapshot, not reserved stock. Source: https://www.digikey.sg/en/products/detail/panasonic-industry/EEU-FR1E681/2433556

## Disposition

**BARE-BOARD PROTOTYPE CANDIDATE — PCBA AND ENCLOSURE HOLD.** Next engineering task is to replace the stale custom guard with checks derived from the current schematic/PCB and manufacturer pin maps, then inspect the 70 current factory placement previews. C17/U8, adapter qualification, keycap proof/clearance, enclosure thermal/physical testing and total landed cost below S$250 remain open. No purchase, payment, supplier contact, factory quote/upload, manufacturing submission or printing.
