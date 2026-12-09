# Rev P case wall-thickness review — 9 December 2026

## Result
The previous top lid locating skirt was nominally 1.65 mm thick. This is the most likely reason a 3D-print upload service flagged a thin wall. The active enclosure source was revised to 2.0 mm nominal skirt thickness, with the cooling-slot/side-tunnel position moved to the new outer edge.

## Fresh mechanical checks
PCBKit rebuilt from active `board.kicad_pcb`: 36 checks passed, 0 failed. Base 245.7 × 205.7 × 14.1 mm; top 250.0 × 210.0 × 40.0 mm. Both fit the 256 × 256 × 256 mm bed using 3 mm edge margins. Minimum heatsink clearance 2.50 mm. Four M3 inserts and M3 × 8 screws pass hardware checks. Board/parts overlap 0.0000 mm³; all component courtyards have at least 0.1 mm clearance.

## STL mesh check
Both revised STL files are watertight and consistently wound. A 40,000-point sampled opposing-surface ray analysis measured: base minimum 1.719 mm, 1% quantile 2.019 mm, median 2.020 mm; top minimum 1.720 mm, 1% quantile 2.019 mm, median 2.420 mm. The remaining minima are localized corner/transition regions, not long stretches of the shell. This is a sampling-based estimate and not a certified thickness map.

## Strength assessment
The 2.4 mm nominal main walls/roof, 2.0 mm lid skirt, 2.0 mm nominal floor, four 8 mm support posts and four M3 fasteners form a reasonable protective enclosure for careful bench use and normal handling. The 0.45 mm PCB edge gap and 2.50 mm heatsink clearance are checked in CAD. It has not been subjected to FEA, load testing, vibration or drop testing; do not describe it as rugged or drop-proof.

## Remaining user input
If the upload site still warns, provide its name and screenshot showing the highlighted region. Its minimum wall rule may be 2.0 mm or higher, and the 1.72 mm local corner transitions may still be flagged. Do not raise the whole case wall thickness blindly: the top is already at the 250 mm usable width of the 256 mm printer bed.
