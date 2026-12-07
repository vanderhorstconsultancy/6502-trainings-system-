# Rev P KiCad source archive — refreshed 7 December 2026

The active editable KiCad sources are stored as XZ-compressed multipart files in this folder. From the repository root, run `hardware/kicad/source/reassemble_sources.sh` to reconstruct the PCB, schematic and design notes.

Current source checksums (SHA-256 of the complete XZ stream):
- `board.kicad_pcb.xz`: `dc105656506c1fc6baa5c0e0f53ef0217cb33bb6547e763aa4c15b8873be5228` (board source unchanged)
- `board.kicad_sch.xz`: `e05cea3462d12f80b065b97184b6f28cfd412ed603404c671f8ad33f08d9369e`
- `DESIGN.md.xz`: `3e344d992d99cd3feb8453672878c1f2c6ff8ceba1b2bb8169a028e454cab203`

The schematic text note now recommends a regulated 8 V DC adapter (9 V fallback) to reduce L7805 dissipation; no electrical nets or PCB copper were changed by this documentation update. The active ACIA clock remains Y1 1.8432 MHz divided by four to 460.8 kHz, and the 1 MHz CPU oscillator drives PHI0 directly.

This remains a first-prototype engineering candidate, not a production release. See `manufacturing/RELEASE_STATUS.md` for current DRC/ERC, PDN and first-article checks.
