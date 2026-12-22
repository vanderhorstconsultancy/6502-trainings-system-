# Rev P sourcing refresh — 22 December 2026, 20:14 SGT

## Baseline reviewed
- GitHub `main` before this report: `27426ac9c21353bedd0b43ccc2d906cb54741064`.
- Authoritative PCBKit project: `pvooy7m2oxmlqdp6v`, Single Board Rev P.
- Active PCBKit root source hashes remain schematic `40632c665f4bc92237eb83cdf769eede6056d788be1c8366f0e028274ecebfda` and PCB `dff3cb57e2b802e8406860777159d956a0a90a91e26515cee066771a7b2f798f`; no electrical source edits made.

## New same-MPN distributor sourcing
The prior factory-library report of zero LCSC stock for DS1–DS8 and R3 did not mean those exact parts were globally unavailable. Fresh public distributor listings found the existing MPNs:

| References | Existing MPN | Fresh supplier finding | Indicative price |
|---|---|---|---:|
| DS1–DS8 | Kingbright SC56-11EWA | DigiKey Singapore 9,748 listed in stock; 8-week manufacturer lead time. Mouser Singapore 1,220 listed in stock. | DigiKey SGD 3.62 each before GST; SGD 3.9458 incl. GST. Eight pieces ≈ SGD 31.57 incl. GST before shipping. |
| R3 | Yageo MFR-25FTE52-63K4 | DigiKey Singapore 1,010 listed in stock; 18-week manufacturer lead time. | SGD 0.14 before GST; SGD 0.1526 incl. GST. |

Sources:
- Kingbright official datasheet: https://www.kingbrightusa.com/images/catalog/spec/sc56-11ewa.pdf
- DigiKey Singapore SC56-11EWA: https://www.digikey.sg/en/products/detail/kingbright/SC56-11EWA/2163728
- Mouser Singapore SC56-11EWA: https://www.mouser.sg/en/ProductDetail/Kingbright/SC56-11EWA
- DigiKey Singapore Yageo resistor: https://www.digikey.sg/en/products/detail/yageo/MFR-25FTE52-63K4/9140339

These are same-MPN sourcing leads, not factory-library/LCSC stock fixes. Preserve current schematic, PCB, footprints and BOM MPNs. Confirm live stock, shipping, GST and order quantities at checkout. Verify resistor lead spacing and display physical fit before purchasing.

## Keycaps and adapter
- Yuzu custom page currently prices 1U keys below 45U at US$1.10 each; 20 = US$22. Shipping page says US$15 to most destinations, with actual destination price calculated at checkout. Production up to 9 working days; photo approval before dispatch. KAM remains a profile candidate, not a completed selection: final 20-legend proof and installed clearance are still open.
- https://yuzukeycaps.com/custom-keycaps
- https://yuzukeycaps.com/guides/orders/shipping
- No exact regulated 8 V DC, >=1 A, centre-positive adapter with the CUI PJ-102A's 5.5 x 2.00 mm plug was qualified. Continue current-limited 8.0 V bench-supply bring-up; reject 2.1/2.5 mm plugs.

## Hardware and release status
The current PCBKit project status remains 3 semantic errors / 15 warnings from the recorded active-root check: two SW21 internal-contact net errors and one SW21 footprint-pad mapping error; H1–H4 and eleven stacked-track findings remain. KiCad's prior 0 ERC/DRC errors do not erase the PCBKit findings or local footprint-library warnings. No new warning-free target-workstation sign-off was performed in this run.

The separate PCBKit PETG enclosure is not the GitHub ASA enclosure. Do not use the PETG project as the ASA print package. Factory placement preview, H1–H4 BOM treatment, enclosure rebase/fit, thermal/ripple tests and EEPROM/clock/UART first-article tests remain open.

PCBKit `manufacturing/PROCUREMENT_ADDENDUM.csv` now includes two explicit same-MPN external-supplier sourcing rows. PCBKit `DESIGN.md` and `manufacturing/RELEASE_STATUS.md` received this dated addendum. No schematic, PCB, BOM MPN/quantity, order list, inventory ownership, workbook, Gerber or enclosure geometry was changed. No purchases, payments, quote submissions or manufacturing uploads.

**Disposition: FABRICATION HOLD. First-prototype engineering candidate only; not production-approved.**
