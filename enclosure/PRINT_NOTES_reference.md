# Rev P enclosure print and thermal notes — 7 December 2026

## Current case
- Two-piece top/base enclosure for the 240 x 200 mm PCB.
- Material changed from PETG to ASA after the 50 °C ambient heat model placed the PETG base at approximately 68 °C, leaving only 2 °C margin to the 70 °C softening limit.
- ASA softening design limit used by the model: 95 °C. The modelled base and roof temperatures remain below this limit with useful margin.
- FDM 0.4 mm nozzle, 2.4 mm walls, 0.5 mm board clearance, 256 x 256 mm bed.
- Four M3 x 8 button-head screws and M3 heat-set inserts.
- The EEPROM ZIF lever, reset button, displays, keypad and connectors remain accessible.

## Regulator heatsink
- U10 is ST L7805ABV, TO-220.
- The previous MC33282 clip-on heatsink (about 21 °C/W) is replaced in the enclosure model by Aavid 523002B00000G, 13.6 °C/W, 25.4 x 12.7 x 29.97 mm.
- The heatsink projects approximately 1.57 mm above the 28.4 mm roof and is exposed through the enlarged roof opening. Do not cover the fins.
- The Aavid 5230-series datasheet states that a TO-220 mounting kit is required. Aavid 4880G is the candidate kit listed in purchasing; verify its exact fit and included insulating washer before assembly. U10 tab is GND, so do not isolate it unnecessarily; ensure the heatsink cannot contact any non-ground metalwork. Use a thin layer of thermal compound as specified by the mounting kit.
- Keep fingers and wires clear of the exposed heatsink when powered; it may become hot.

## Print guidance
- ASA requires an enclosed, ventilated printer and controlled cooling to limit warping on this large 240 x 200 mm case. Use the filament manufacturer's temperature profile.
- If the printer cannot reliably print ASA at this size, order the case in PA12 nylon from a print service rather than reverting to PETG without a thermal re-test.
- Print the smallest fit-critical test first (connector openings and lid locating lip), then the full base and top.
- The 3D case model is a mechanical envelope; verify the actual purchased heatsink dimensions and mounting hardware before printing the final case.

## Measurements still required
The thermal analysis is a simulation at 50 °C still-air ambient, not a bench measurement. On the assembled prototype, measure U10 case/heatsink, PCB under U10, case base and case roof at full display load. Also measure 5 V ripple at U6. Do not approve a production batch until these measurements are recorded.