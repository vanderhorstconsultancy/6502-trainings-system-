# KiCad source archive status — 1 January 2027

**Warning: the multipart XZ source archive in this directory is a historical pre-J1-repair snapshot and must not be used to fabricate the current board.** It does not contain the active J1-fixed board from 1 January 2027.

The authoritative J1-fixed board is in PCBKit project [Single Board Rev P](https://pcbkit.io/p/pvooy7m2oxmlqdp6v). The active board source and complete project can be downloaded using the temporary links in the repository root README and manufacturing/GERBER_DOWNLOAD.txt.

The manufacturer-correct PJ-202AH slots are 3.50 × 1.00 mm (pin 1), 3.00 × 1.00 mm (pin 2), and 1.00 × 3.00 mm (pin 3). The active board has a 0.60 mm local VIN_RAW routing dogleg, preserves pad centres and net mapping, and passes PCBKit native DRC (0 errors/0 warnings) and KiCad error-level DRC/ERC (0 errors). The current bare-board Gerber ZIP SHA-256 is 736e5847e86daae1fd33af146ae01dc74176d914f1efdfcbffc7d0061230891a.

Do not run the legacy reassembly script below to generate a manufacturing board; it reconstructs the historical snapshot only. Use the temporary current-board download or the complete order package. Links expire 8 January 2027.

---

# Rev P KiCad source archive — STALE as of 27 December 2026, 05:20 SGT

**DO NOT USE THIS ARCHIVE FOR FABRICATION.** The multipart XZ files below were last refreshed on 8 December 2026. They have not been regenerated in this run. The active PCBKit Single Board Rev P source was rechecked on 27 December 2026 and has PCB SHA-256 `b3192b4f94b8a2668e24fae9b9d55e2ff1f2d84f5d1ee61320d606884d0c42d1`, schematic SHA-256 `bf033066faba014465c290d1facb69e90345a60f03bc9e676d98d172c6c877a8`, and DESIGN.md SHA-256 `b677a7334068ff9997dbfb5cfcf7edcb28415aae65fd669aca5ee5d7657bf580`.

The archive below is retained for historical recovery only. Regenerate it from the active PCBKit project, then update every XZ part, SHA256SUMS.txt and this README before it can be used. Do not reassemble or order the archived board until the reconstructed files are independently hash-verified.
