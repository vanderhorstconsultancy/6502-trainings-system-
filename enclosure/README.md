# Rev P enclosure — reinforced ASA case, 9 December 2026

The current active-board enclosure is a two-piece ASA FDM case. PCBKit rebuilt the case from the active root board `board.kicad_pcb`; the mechanical report records **36 checks passed, 0 failed**.

- Base: 245.7 × 205.7 × 14.1 mm; one closed solid.
- Top: 250.0 × 210.0 × 40.0 mm; one closed solid.
- Both fit the 256 × 256 × 256 mm printer using PCBKit's 3 mm minimum edge margin. Top is exactly at the 250 mm usable-bed limit; do not add a brim unless the slicer can keep it within the bed.
- Main side walls and roof: 2.4 mm nominal. Lid locating skirt increased from 1.65 mm to 2.0 mm nominal to address a thin-wall warning.
- PCB edge clearance: 0.45 mm per side. Moving-fit clearance: 0.3 mm per side.
- Hardware: 4 × M3 × 5.7 mm heat-set inserts and 4 × M3 × 8 mm button-head screws.
- Heatsink: Aavid 523002B00000G; minimum top clearance remains 2.50 mm.
- Cooling slots and side tunnel were shifted with the reinforced outside edge so they do not cut a thin strip into the lid wall.

## Wall-thickness review

A sampled opposing-surface ray analysis of the exported STL meshes found: base minimum 1.72 mm (localized corner transitions), 1% quantile 2.019 mm; top minimum 1.72 mm (localized transitions), 1% quantile 2.019 mm. Median sampled thickness was 2.02 mm for the base and 2.42 mm for the top. This is a geometric sampling check, not a formal minimum-thickness certification or mechanical stress test. The former top skirt was approximately 1.65 mm; the revised skirt is nominally 2.0 mm. A strict upload service may still flag isolated 1.72 mm corner transitions. If so, share its screenshot and highlighted region before further changes.

Before full printing, inspect the slicer's wall preview and print a small fit coupon for the locating lip. Verify the actual heatsink, mounting kit and display heights against purchased parts. ASA printing on a large bed needs an enclosed printer and controlled cooling; use PA12 service printing if the home printer cannot reliably handle ASA.

The CAD checks prove fit/clearance and assembly geometry only. They do not prove impact/drop resistance. This is a protective bench enclosure for a first prototype, not a certified rugged enclosure.
