# Rev P KiCad source archive — refreshed 8 December 2026

The editable KiCad sources were regenerated from live PCBKit project `pvooy7m2oxmlqdp6v` and are stored as 18,000-byte XZ multipart files in this folder. From the repository root, run `hardware/kicad/source/reassemble_sources.sh` to reconstruct `board.kicad_pcb`, `board.kicad_sch` and `DESIGN.md`.

The current board has the user's confirmed keypad labels in 4×5 order `0123 / 4567 / 89AB / CDEF / RGSX`. The active schematic specifies C29 = 2.2 nF and R11 = Yageo MFR-25FBF52-10K (LCSC C1519255), matching R9/R10. R11 price snapshot: USD $0.020 each, stock 16,313 on 8 Dec 2026; recheck at order time. The current ACIA clock is 460.8 kHz from the 1.8432 MHz Y1 source divided by four. The 1 MHz Y2 oscillator directly clocks CPU PHI0.

SHA-256 of the reassembled XZ streams:
6643dfdee73187341a291caa91b9f1c54bf018bddd79dde1cbd4ae06344b05bb  board.kicad_pcb.xz
4f2958431f55e2985fed8db8d6df90843d8668b3113bfd4922659d07806939f7  board.kicad_sch.xz
300c2876a48b6a2e7c5437b8aa87e899f58b31e38c1595c5e9786eac12b39d38  DESIGN.md.xz

This source refresh does not imply production approval. The user accepts the 2.50 mm heatsink clearance and 5 V PDN model concern for first-prototype evaluation only. See `hardware/kicad/REV_P_STATUS.md` and `manufacturing/PROTOTYPE_ORDER_READINESS_2026-12-08.md`.
