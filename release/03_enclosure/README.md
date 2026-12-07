# Rev P ASA case package — 7 December 2026

Files are generated from the active `board.kicad_pcb` and checked by PCBKit's enclosure checker (36 checks passed, 0 failed).

- `base.step`, `top.step`: exact solids for a print service or CAD inspection.
- `base.stl`, `top.stl`: FDM meshes, already oriented for printing.
- `plate-1.3mf`, `plate-2.3mf`: separate print plates (base and top).
- `manifest.json`, `report.json`: dimensions, hardware and check results.

Material: ASA. Printer envelope: 256 x 256 x 256 mm. Each shell fits individually. Base: 245.8 x 205.8 x 14.1 mm. Top: 249.4 x 209.4 x 40.0 mm. Use 0.2 mm layers, 0.4 mm nozzle, no supports per the generated build. Confirm actual display and heatsink dimensions before printing. Hardware: 4 x M3 x 5.7 mm heat-set inserts and 4 x M3 x 8 mm button-head screws.
