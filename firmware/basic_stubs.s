; Microsoft BASIC KERNAL compatibility calls that remain useful on Rev P.
; GET reads one serial byte; CLOSE ALL is a no-op because no disk channels exist.
.setcpu "6502"
.import BIOS_GETC
.segment "BASIC_STUBS"
CZGETL: JMP BIOS_GETC       ; $FFE4 — BASIC GET statement input
CQCALL: RTS                 ; $FFE7 — no file channels to close