# Rev P KiCad source

The active editable KiCad PCB, schematic and design notes are stored under `hardware/kicad/source/` as direct XZ-compressed files. The archive was refreshed on 8 December 2026 from live PCBKit project `pvooy7m2oxmlqdp6v` after finding that the previous backup still had the old RESET/GO/STEP/EXAM legends and C29=3.9 nF.

From the repository root, run `hardware/kicad/source/reassemble_sources.sh`, then verify the stream checksums in `hardware/kicad/source/SHA256SUMS.txt` and open the reconstructed KiCad files in KiCad 10. Old multipart `.partNNN` files are historical only; the direct `.xz` archives are authoritative.

This remains a first-prototype engineering candidate, not a production approval. See `hardware/kicad/REV_P_STATUS.md` and `manufacturing/PROTOTYPE_ORDER_READINESS_2026-12-08.md`.
