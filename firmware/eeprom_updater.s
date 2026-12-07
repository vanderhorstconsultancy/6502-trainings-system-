; Rev P SRAM-resident AT28C256E page programmer.
; Entry/bootstrap lives in ROM. The page engine is linked to run at $4000
; and copied to SRAM before any EEPROM write is attempted.
.setcpu "6502"

VIA_ORB   = $8000
VIA_ORA   = $8001
VIA_DDRB  = $8002
VIA_DDRA  = $8003
ACIA_DATA = $8011
BIOS_PUTC = $F020
BIOS_GETC = $F060
BIOS_PUTS = $F120
MONITOR   = $A000
RESET     = $F000

; Reserved zero-page scratch, outside BASIC ($00-$8B), BIOS ($90-$9D)
; and monitor ($A0-$A8).
UP_SRC       = $B0
UP_SRC_HI    = $B1
UP_DST       = $B2
UP_DST_HI    = $B3
UP_LEN       = $B4
UP_LEN_HI    = $B5
UP_CRC_HI    = $B6
UP_CRC_LO    = $B7
UP_PAGE_HI   = $B8
UP_PAGE_LO   = $B9
UP_RX_HI     = $BA
UP_RX_LO     = $BB
UP_PTR       = $BC
UP_PTR_HI    = $BD
UP_TIMEOUT   = $BE
UP_TIMEOUT_HI= $BF
UP_EXPECT    = $C0
UP_SAVE_DDRA = $C1
UP_SAVE_DDRB = $C2
UP_RX_CRC_HI = $C3
UP_RX_CRC_LO = $C4
UP_MSG_PTR   = $C5
UP_MSG_HI    = $C6
UP_SAVE_ORA  = $C7

BUFFER = $4F00

.export EEPROM_ENTRY
.import __EEPROM_UPDATER_LOAD__
.import __EEPROM_UPDATER_RUN__
.import __EEPROM_UPDATER_SIZE__

.segment "EEPROM_BOOTSTRAP"
EEPROM_ENTRY:
        SEI
        CLD
        LDX #$FF
        TXS
        LDA #<__EEPROM_UPDATER_LOAD__
        STA UP_SRC
        LDA #>__EEPROM_UPDATER_LOAD__
        STA UP_SRC_HI
        LDA #<__EEPROM_UPDATER_RUN__
        STA UP_DST
        LDA #>__EEPROM_UPDATER_RUN__
        STA UP_DST_HI
        LDA #<__EEPROM_UPDATER_SIZE__
        STA UP_LEN
        LDA #>__EEPROM_UPDATER_SIZE__
        STA UP_LEN_HI
EEPROM_COPY:
        LDY #$00
        LDA (UP_SRC),Y
        STA (UP_DST),Y
        INC UP_SRC
        BNE EEPROM_COPY_SRC_OK
        INC UP_SRC_HI
EEPROM_COPY_SRC_OK:
        INC UP_DST
        BNE EEPROM_COPY_DST_OK
        INC UP_DST_HI
EEPROM_COPY_DST_OK:
        LDA UP_LEN
        BNE EEPROM_COPY_DEC_LOW
        DEC UP_LEN_HI
EEPROM_COPY_DEC_LOW:
        DEC UP_LEN
        LDA UP_LEN
        ORA UP_LEN_HI
        BNE EEPROM_COPY
        JMP __EEPROM_UPDATER_RUN__

.segment "EEPROM_UPDATER"
EEPROM_UPDATER_START:
        ; Keep writes inhibited until the user has started a valid session.
        LDA VIA_ORB
        ORA #$80
        STA VIA_ORB
        LDA VIA_DDRB
        STA UP_SAVE_DDRB
        ORA #$80
        STA VIA_DDRB
        LDA VIA_DDRA
        STA UP_SAVE_DDRA
        LDA VIA_ORA
        STA UP_SAVE_ORA
        LDA #$00
        STA VIA_DDRA             ; ORA can be used as a data-bus latch only
        LDA #$00
        STA UP_PAGE_HI
        STA UP_PAGE_LO
        LDA #<UP_READY_TEXT
        STA UP_MSG_PTR
        LDA #>UP_READY_TEXT
        STA UP_MSG_HI
        JSR UP_PUTS

UP_PAGE_LOOP:
        LDA #$FF
        STA UP_CRC_HI
        STA UP_CRC_LO
        JSR UP_GETC
        STA UP_RX_HI
        JSR UP_CRC_BYTE
        JSR UP_GETC
        STA UP_RX_LO
        JSR UP_CRC_BYTE
        LDA UP_RX_HI
        CMP UP_PAGE_HI
        BEQ UP_PAGE_HI_OK
        JMP UP_SEQUENCE_ERROR
UP_PAGE_HI_OK:
        LDA UP_RX_LO
        CMP UP_PAGE_LO
        BEQ UP_PAGE_LO_OK
        JMP UP_SEQUENCE_ERROR
UP_PAGE_LO_OK:

        LDY #$00
UP_RX_DATA:
        JSR UP_GETC
        STA BUFFER,Y
        JSR UP_CRC_BYTE
        INY
        CPY #$40
        BNE UP_RX_DATA

        JSR UP_GETC
        STA UP_RX_CRC_HI
        JSR UP_GETC
        STA UP_RX_CRC_LO
        LDA UP_CRC_HI
        CMP UP_RX_CRC_HI
        BEQ UP_CRC_HI_OK
        JMP UP_CRC_ERROR
UP_CRC_HI_OK:
        LDA UP_CRC_LO
        CMP UP_RX_CRC_LO
        BEQ UP_CRC_OK
        JMP UP_CRC_ERROR
UP_CRC_OK:

        ; The first 18 physical EEPROM addresses are overlaid by I/O.
        ; They must remain erased ($FF); the remaining 46 bytes of page 0
        ; are programmable. All other pages contain 64 writable bytes.
        LDA UP_PAGE_HI
        ORA UP_PAGE_LO
        BNE UP_PREFIX_OK
        LDY #$00
UP_PREFIX_CHECK:
        LDA BUFFER,Y
        CMP #$FF
        BEQ UP_PREFIX_BYTE_OK
        JMP UP_PREFIX_ERROR
UP_PREFIX_BYTE_OK:
        INY
        CPY #$12
        BNE UP_PREFIX_CHECK
UP_PREFIX_OK:
        ; Compute page base = $8000 + page_number * 64.
        LDA UP_PAGE_LO
        STA UP_PTR
        LDA UP_PAGE_HI
        STA UP_PTR_HI
        ASL UP_PTR
        ROL UP_PTR_HI
        ASL UP_PTR
        ROL UP_PTR_HI
        ASL UP_PTR
        ROL UP_PTR_HI
        ASL UP_PTR
        ROL UP_PTR_HI
        ASL UP_PTR
        ROL UP_PTR_HI
        ASL UP_PTR
        ROL UP_PTR_HI
        CLC
        LDA UP_PTR_HI
        ADC #$80
        STA UP_PTR_HI

        ; Page-mode write using CE-controlled pulses. PB7 holds /WE low.
        ; For each byte, write the EEPROM address, then write the same data
        ; byte to VIA ORA ($8001). DDRA=0, so this does not drive PA pins;
        ; it raises ROM_CE while preserving the data bus value for the
        ; AT28C256 page latch. A6-A14 remain on the same 64-byte page.
        LDA VIA_ORB
        AND #$7F
        STA VIA_ORB
        LDY #$00
        LDA UP_PAGE_HI
        ORA UP_PAGE_LO
        BNE UP_WRITE_START
        LDY #$12
UP_WRITE_START:
UP_WRITE_BYTE:
        LDA BUFFER,Y
        STA (UP_PTR),Y
        STA VIA_ORA
        INY
        CPY #$40
        BNE UP_WRITE_BYTE

        ; End the page-load window. /WE rises while CE is inactive.
        LDA VIA_ORB
        ORA #$80
        STA VIA_ORB

        ; Data polling on DQ7 of the last byte, with a bounded timeout.
        LDY #$3F
        LDA BUFFER,Y
        AND #$80
        STA UP_EXPECT
        LDA #$00
        STA UP_TIMEOUT
        LDA #$08
        STA UP_TIMEOUT_HI
UP_POLL:
        LDA (UP_PTR),Y
        AND #$80
        CMP UP_EXPECT
        BEQ UP_POLL_READY
        DEC UP_TIMEOUT
        BNE UP_POLL
        DEC UP_TIMEOUT_HI
        BNE UP_POLL
        JMP UP_WRITE_ERROR

UP_POLL_READY:
        ; Read back the complete writable part of this page.
        LDY #$00
        LDA UP_PAGE_HI
        ORA UP_PAGE_LO
        BNE UP_VERIFY_BYTE
        LDY #$12
UP_VERIFY_BYTE:
        LDA (UP_PTR),Y
        CMP BUFFER,Y
        BNE UP_VERIFY_ERROR
        INY
        CPY #$40
        BNE UP_VERIFY_BYTE

        LDA #'+'
        JSR UP_PUTC
        INC UP_PAGE_LO
        BNE UP_NEXT_PAGE
        INC UP_PAGE_HI
UP_NEXT_PAGE:
        LDA UP_PAGE_HI
        CMP #$02
        BEQ UP_ALL_DONE
        JMP UP_PAGE_LOOP

UP_ALL_DONE:
        ; All 512 pages accepted and read back.
        JSR UP_RESTORE_PROTECTION
        LDA #<UP_DONE_TEXT
        STA UP_MSG_PTR
        LDA #>UP_DONE_TEXT
        STA UP_MSG_HI
        JSR UP_PUTS
        JMP RESET

UP_CRC_ERROR:
        LDA #'N'                ; host may retransmit this page
        JSR UP_PUTC
        JMP UP_PAGE_LOOP
UP_SEQUENCE_ERROR:
        LDA #'S'
        JSR UP_PUTC
        JMP UP_ABORT
UP_PREFIX_ERROR:
        LDA #'F'
        JSR UP_PUTC
        JMP UP_ABORT
UP_WRITE_ERROR:
        LDA #'E'
        JSR UP_PUTC
        JMP UP_ABORT
UP_VERIFY_ERROR:
        LDA #'V'
        JSR UP_PUTC
UP_ABORT:
        JSR UP_RESTORE_PROTECTION
        LDA #<UP_ABORT_TEXT
        STA UP_MSG_PTR
        LDA #>UP_ABORT_TEXT
        STA UP_MSG_HI
        JSR UP_PUTS
        JMP MONITOR

UP_RESTORE_PROTECTION:
        LDA VIA_ORB
        ORA #$80
        STA VIA_ORB
        LDA UP_SAVE_ORA
        STA VIA_ORA
        LDA UP_SAVE_DDRB
        STA VIA_DDRB
        LDA UP_SAVE_DDRA
        STA VIA_DDRA
        RTS


; Local UART routines: the updater must not call ROM BIOS code because it
; overwrites the BIOS page near the end of the EEPROM programming run.
; A=character for UP_PUTC; A=received byte for UP_GETC.
UP_PUTC:
        PHA
UP_PUTC_WAIT:
        LDA $8010
        AND #$02
        BEQ UP_PUTC_WAIT
        PLA
        STA ACIA_DATA
        RTS

UP_GETC:
        LDA $8010
        AND #$01
        BEQ UP_GETC
        LDA $8010
        AND #$70
        BEQ UP_GETC_GOOD
        LDA ACIA_DATA
        JMP UP_GETC
UP_GETC_GOOD:
        LDA ACIA_DATA
        RTS

; NUL-terminated string at UP_MSG_PTR/UP_MSG_HI.
UP_PUTS:
        LDY #$00
UP_PUTS_NEXT:
        LDA (UP_MSG_PTR),Y
        BEQ UP_PUTS_DONE
        JSR UP_PUTC
        INC UP_MSG_PTR
        BNE UP_PUTS_NEXT
        INC UP_MSG_HI
        JMP UP_PUTS_NEXT
UP_PUTS_DONE:
        RTS

; CRC-16/CCITT-FALSE: poly $1021, initial $FFFF, no reflection/xorout.
; Input A=byte; updates UP_CRC_HI:UP_CRC_LO. Preserves Y.
UP_CRC_BYTE:
        EOR UP_CRC_HI
        STA UP_CRC_HI
        LDX #$08
UP_CRC_BIT:
        ASL UP_CRC_LO
        ROL UP_CRC_HI
        BCC UP_CRC_NO_XOR
        LDA UP_CRC_HI
        EOR #$10
        STA UP_CRC_HI
        LDA UP_CRC_LO
        EOR #$21
        STA UP_CRC_LO
UP_CRC_NO_XOR:
        DEX
        BNE UP_CRC_BIT
        RTS

UP_READY_TEXT:
        .byte 13,10,"EEPROM 28C256 PAGE PROGRAMMER",13,10
        .byte "Send 512 blocks: page BE16 + 64 bytes + CRC16 CCITT-FALSE.",13,10
        .byte "READY",13,10,0
UP_DONE_TEXT:
        .byte 13,10,"DONE - EEPROM READBACK VERIFIED; RESETTING",13,10,0
UP_ABORT_TEXT:
        .byte 13,10,"PROGRAM ABORTED - /WE RESTORED HIGH",13,10,0