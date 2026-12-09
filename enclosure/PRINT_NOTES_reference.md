# Rev P enclosure print and thermal notes — 9 December 2026

## Current reinforced case
- Two-piece top/base enclosure for the active 240 × 200 mm PCB.
- ASA FDM, 0.4 mm nozzle, 0.2 mm layers, 256 × 256 × 256 mm bed.
- Main walls/roof 2.4 mm nominal; lid locating skirt strengthened from 1.65 mm to 2.0 mm nominal. PCB edge clearance is 0.45 mm per side.
- Base 245.7 × 205.7 × 14.1 mm; top 250.0 × 210.0 × 40.0 mm. The top is at the 250 mm usable bed limit (3 mm margin each side); avoid a brim extending beyond the plate.
- Four 8 mm diameter PCB support posts, four M3 × 5.7 mm heat-set inserts, four M3 × 8 mm button-head screws.
- PCBKit mechanical build: 36/36 checks passed, including fit, clearances, display sight lines, connector access, EEPROM ZIF access, mounting hardware and assembly sequence.

## Thin-wall warning investigation
The original lid locating skirt was approximately 1.65 mm thick and was a likely cause of the upload site's warning. The revised skirt is 2.0 mm nominal. Cooling-slot placement was updated to follow the new outer wall. The new top remains 250.0 × 210.0 mm and passes the 256 mm bed check.

A sampled opposing-surface ray analysis of the revised STL found a 1.72 mm minimum at localized corner/transition regions; 1% of sampled values were at least 2.019 mm. The base also has a 1.72 mm localized minimum at corner transitions. Most sampled shell thickness is approximately 2.02 mm (base) and 2.42 mm (top). This is a sampling estimate, not an exhaustive CAD thickness map. A service with a strict 2.0 mm threshold may still flag the isolated corner transitions. Ask for the highlighted thin-wall region before changing geometry further.

## Regulator heatsink
- U10 is ST L7805ABV, TO-220.
- Aavid 523002B00000G, 13.6 °C/W, 25.4 × 12.7 × 29.97 mm.
- The heatsink projects approximately 1.57 mm above the 28.4 mm roof and is exposed through the roof opening. Do not cover the fins.
- Aavid 4880G mounting kit remains a candidate; verify exact fit and insulating washer. U10 tab is GND; ensure heatsink cannot contact non-ground metalwork. Use thermal compound as required by mounting hardware.

## Print guidance
- Use ASA manufacturer's temperature profile, enclosed printer and controlled cooling to limit warping on this large part.
- Print a small fit coupon for the lid locating skirt and connector openings first. Check slicer's perimeter preview at all corners and around the vents.
- If ASA cannot be printed reliably, use PA12 service printing rather than reverting to PETG without thermal review.
- The top is exactly at the 250 mm usable width allowed by PCBKit's 256 mm bed check. Do not add a brim that exceeds the plate.

## Measurements still required
The thermal analysis is a simulation, not a bench measurement. On the assembled prototype, measure U10 case/heatsink, PCB under U10, case base and roof at full display load; also measure 5 V ripple at U6. No impact/drop test or formal mechanical stress analysis has been performed. Do not approve a production batch until physical tests are recorded.
