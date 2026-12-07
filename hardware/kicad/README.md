# KiCad source backup

The full KiCad 10 project is in the reconstructed release archive under releases/.

After reconstructing and extracting the archive, open 04_design/board.kicad_pro in KiCad 10. The active files are board.kicad_pcb and board.kicad_sch, accompanied by the project-local fp-lib-table, sym-lib-table, parts.kicad_sym and parts.pretty library.

The 7 December baseline uses the user's 1.000 MHz oscillator directly on 6502 PHI0. The separate 1.8432 MHz oscillator is divided by four to 460.8 kHz for the MC68B50 ACIA. Do not use historical 2 MHz / CPU divide-by-two notes.

See REV_P_STATUS.md and the engineering audit for verification and open prototype risks.
