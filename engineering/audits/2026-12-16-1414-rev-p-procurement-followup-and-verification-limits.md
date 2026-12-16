# Rev P procurement follow-up — 2026-12-16 14:14 SGT

## Repository baseline
Reviewed branch `main` at `f8ffd0e75b30e2e1b8a8536c55d42243dff3bc68` before this audit. No PCB, schematic, BOM, workbook, inventory, or manufacturing output was changed in this update.

## Keycaps — price clarified, not finalized
Krome's current indexed listing for **Create Your Own Custom OEM Text Keycap** is £3.00 each; 20 pieces are £60 before shipping. The listing describes individually sold 1U text keycaps. A separate Krome 1U PBT Design Builder is listed at £9.60, so these are distinct products and the £9.60 price must not be applied to the £3 text-cap listing. Krome's collection page also surfaced £3.60 for a related text-cap product; therefore the exact selected listing, row/profile, colour and mock-up must be confirmed before treating £60 as a final quote. The seller's product page says shipping is calculated at checkout and custom orders are non-returnable.
- £3 text cap listing: https://www.kromekeycaps.com/products/customise-your-own-pbt-keycaps-any-row-lots-of-colours
- £9.60 builder listing: https://www.kromekeycaps.com/collections/cyo-individual-keycaps/products/create-your-own-custom-keycap
- Collection showing variant listings: https://www.kromekeycaps.com/collections/cyo-individual-keycaps

Required legends remain exactly 20 individual 1U keys: `0 1 2 3 / 4 5 6 7 / 8 9 A B / C D E F / R G S X`. No Shift key or extra letters.

## U5 DIP-24 socket — candidate remains uneconomic for one board
E-TEC LOP-624-S083-95 is a 24-contact, 2.54 mm pitch, 15.24 mm row-width through-hole socket. Enrgtech lists £5.05 each but packaging is a tube of 18, total £90.90 ex VAT; it is pre-order/lead-time enquiry, not a practical confirmed single-unit source. Manufacturer catalogue: https://www.e-tec.cn/documents/catalogs/IC-10.pdf . Enrgtech listing: https://www.enrgtech.co.uk/product/dil-sockets/ET14136318/LOP-624-S083-95 . This listing does not by itself prove the socket tails suit the board's 0.80 mm drill; obtain manufacturer tail dimensions before procurement. Do not enlarge PCB holes to accommodate this candidate.

## Power adapter — no qualified exact match found
Searches of Singapore distributor listings did not identify a currently orderable, fully qualified regulated 8 V DC / >=1 A / centre-positive adapter with the PJ-102A's 5.5 x 2.0 mm plug and verified Singapore Safety Mark details.
Rejected examples:
- Amicus 12 V 1 A, S$12, 5.5 x 2.5 mm: wrong voltage and plug: https://amicus.com.sg/products/wall-adapter-power-supply-12vdc-1a/
- Unicell 5 V 1 A, S$8.04, 5.5 x 2.5 mm: wrong voltage and plug: https://www.battery.com.sg/product/it/led/led-product/5v-1a-singapore-safety-mark-adapter
- RS PRO 12 V 1 A, 2.1 x 5.5 mm output: wrong voltage and centre-pin interface: https://sg.rs-online.com/web/p/ac-dc-adapters/1364896
- Jex 8 V 1 A, 2.1 x 5.5 mm, listed out of stock: wrong plug interface and unavailable: https://www.jex-electronics.com/pa8v1a.html
Retain J1 CUI PJ-102A and its existing PCB footprint. Do not assume a 2.1 mm centre plug is compatible with the 2.0 mm jack. Verify the actual plug mechanically and confirm supply regulation, polarity, current rating and Singapore compliance before use.

## Verification limitations in this run
The PCBKit project sandbox responded to a file inventory request and confirmed that the root active project contains `board.kicad_pcb`, `board.kicad_sch`, procurement CSVs and the workbook. A full KiCad CLI check command exceeded the sandbox's 20-second execution limit; PCBKit's check endpoint also returned a transient "computer went away" error. Therefore this audit makes **no new DRC/ERC/enclosure pass claim**. The last independently recorded completed enclosure result in prior engineering records is 36/36 CAD checks; this was not rerun here.

The sandbox has no Git working tree at its project root, so no local source files were committed. This audit is a GitHub-only engineering note. The current repository head was read before creating it and the branch update uses an expected-head check.

## Prototype holds
1. Confirm exact keycap listing and receive proof of all 20 legends/profile/stems; obtain Singapore shipping and landed cost.
2. Find an exact 5.5 x 2.0 mm regulated 8 V supply with >=1 A and documented local compliance, or separately qualify an alternative power arrangement.
3. Confirm U5 tail diameter against 0.80 mm finished drill and find a practical low-MOQ source.
4. Resolve 46/112 factory placement codes and rotation checks.
5. Reconcile the historical release PCB/workbook variants before issuing a new consolidated order pack.
6. Perform physical regulator-temperature, +5 V rail-ripple, clock-timing, enclosure fit and strength tests.

**Disposition: engineering candidate only; not approved for manufacture. No order, payment, supplier contact, or external purchase action was made.**
