# Rev P manufacturing records

**FABRICATION HOLD — the existing manufacturing export is not approved for ordering.** Its linked Gerber package is from the 8 December 2026 source snapshot and predates the 25 December active PCBKit PJ-202AH source. The live active PCB SHA-256 is `b3192b4f94b8a2668e24fae9b9d55e2ff1f2d84f5d1ee61320d606884d0c42d1`; no current synchronized Gerber archive is published here. Re-export only after J1 plated-slot geometry is qualified and the active KiCad source archive is synchronized. Inspect the factory preview and review all 116 THT placements before any submission. See [the 25 Dec audit](../documentation/REV_P_SCHEDULED_VERIFICATION_2026-12-25_2311_SGT.md).

# Rev P manufacturing records

The current active-board BOM is `BOM.csv`; `BOM_missing_MPN.csv` is currently empty apart from its header; all 112 PCB BOM references have MPNs. `GERBER_DOWNLOAD.txt` points to the current 8 Dec 2026 PCBKit export. The current first-prototype decision and remaining risks are in `PROTOTYPE_ORDER_READINESS_2026-12-08.md` and `RELEASE_STATUS.md`.

The current Gerber ZIP is a bare-board fabrication candidate, not a turnkey assembly package: 46/112 parts lack LCSC/JLCPCB codes. Always inspect the factory-generated preview before submitting an order. No PCB order or case print job has been submitted.
