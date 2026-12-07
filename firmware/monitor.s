; Clean-room Woz-style hexadecimal monitor for Rev P.
; Commands: AAAA (examine), AAAA:DD [DD ...] (deposit), AAAA.R (run), B (BASIC), ? (help).
.setcpu "6502"

LINEBUF   = $0300
MON_PTR   = $A0
MON_ADDR  = $A2
MON_IDX   = $A4
MON_HEX   = $A5
MON_BYTE  = $A6
MON_COUNT = $A7
MON_TMP   = $A8

.export MONITOR
.import BIOS_PUTC, BIOS_GETC, BIOS_PUTS
.import INIT
.import EEPROM_ENTRY

.segment "MONITOR"
MONITOR:
        LDX #$FF
        TXS
        LDA #<BANNER
        STA $90
        LDA #>BANNER
        STA $91
        JSR BIOS_PUTS
MON_PROMPT:
        LDA #'*'
        JSR BIOS_PUTC
        JSR READLINE
        LDX #$00
        JSR SKIP_SPACES
        LDA LINEBUF,X
        BEQ MON_PROMPT
        CMP #'B'
        BEQ ENTER_BASIC
        CMP #'P'
        BEQ ENTER_PROGRAMMER
        CMP #'?'
        BEQ MON_HELP
        CMP #'H'
        BNE MON_PARSE
MON_HELP:
        JMP SHOW_HELP
MON_PARSE:
        STX MON_IDX
        JSR GET_HEX16
        BCC MON_ADDRESS_OK
        JMP BAD_COMMAND
MON_ADDRESS_OK:
        LDA MON_PTR
        STA MON_ADDR
        LDA MON_PTR+1
        STA MON_ADDR+1
        LDX MON_IDX
        JSR SKIP_SPACES
        LDA LINEBUF,X
        CMP #':'
        BEQ DEPOSIT
        CMP #'.'
        BEQ DOT_COMMAND
        CMP #'R'
        BEQ RUN_ADDRESS
        CMP #0
        BEQ EXAMINE
        JMP BAD_COMMAND

DOT_COMMAND:
        INX
        JSR SKIP_SPACES
        LDA LINEBUF,X
        CMP #'R'
        BEQ RUN_ADDRESS
        JMP EXAMINE

ENTER_BASIC:
        JMP INIT

ENTER_PROGRAMMER:
        JMP EEPROM_ENTRY

RUN_ADDRESS:
        JMP (MON_ADDR)

EXAMINE:
        LDA MON_ADDR+1
        JSR PRINT_HEX
        LDA MON_ADDR
        JSR PRINT_HEX
        LDA #':'
        JSR BIOS_PUTC
        LDA #' '
        JSR BIOS_PUTC
        LDY #$00
EXAMINE_NEXT_BYTE:
        LDA (MON_ADDR),Y
        JSR PRINT_HEX
        INY
        CPY #$08
        BEQ EXAMINE_DONE
        LDA #' '
        JSR BIOS_PUTC
        JMP EXAMINE_NEXT_BYTE
EXAMINE_DONE:
        JSR CRLF
        JMP MON_PROMPT

DEPOSIT:
        INX
        STX MON_IDX
DEPOSIT_NEXT:
        LDX MON_IDX
        JSR SKIP_SPACES
        LDA LINEBUF,X
        BEQ DEPOSIT_DONE
        ; Keep monitor deposits restricted to RAM and I/O. EEPROM writes require the separate SRAM-resident updater.
        LDA MON_ADDR+1
        CMP #$80
        BCC DEPOSIT_ALLOWED
        BNE DEPOSIT_ROM
        LDA MON_ADDR
        CMP #$12
        BCS DEPOSIT_ROM
DEPOSIT_ALLOWED:
        JSR GET_HEX8
        BCS BAD_COMMAND
        LDY #$00
        LDA MON_BYTE
        STA (MON_ADDR),Y
        INC MON_ADDR
        BNE DEPOSIT_ADVANCE
        INC MON_ADDR+1
DEPOSIT_ADVANCE:
        LDX MON_IDX
        JSR SKIP_SPACES
        STX MON_IDX
        JMP DEPOSIT_NEXT
DEPOSIT_ROM:
        LDA #<ROM_TEXT
        STA $90
        LDA #>ROM_TEXT
        STA $91
        JSR BIOS_PUTS
        JSR CRLF
        JMP MON_PROMPT
DEPOSIT_DONE:
        LDA #<OK_TEXT
        STA $90
        LDA #>OK_TEXT
        STA $91
        JSR BIOS_PUTS
        JSR CRLF
        JMP MON_PROMPT

SHOW_HELP:
        LDA #<HELP_TEXT
        STA $90
        LDA #>HELP_TEXT
        STA $91
        JSR BIOS_PUTS
        JMP MON_PROMPT

BAD_COMMAND:
        LDA #<ERROR_TEXT
        STA $90
        LDA #>ERROR_TEXT
        STA $91
        JSR BIOS_PUTS
        JMP MON_PROMPT

; Read a line, uppercase ASCII, echo, support backspace/delete and CR/LF.
READLINE:
        LDX #$00
READLINE_NEXT:
        JSR BIOS_GETC
        CMP #$0A
        BEQ READLINE_NEXT
        CMP #$0D
        BEQ READLINE_DONE
        CMP #$08
        BEQ READLINE_BACKSPACE
        CMP #$7F
        BEQ READLINE_BACKSPACE
        CMP #$20
        BCC READLINE_NEXT
        CMP #'a'
        BCC READLINE_STORE
        CMP #'z'+1
        BCS READLINE_STORE
        AND #$DF
READLINE_STORE:
        CPX #$3F
        BCS READLINE_NEXT
        STA LINEBUF,X
        JSR BIOS_PUTC
        INX
        JMP READLINE_NEXT
READLINE_BACKSPACE:
        CPX #$00
        BEQ READLINE_NEXT
        DEX
        LDA #$08
        JSR BIOS_PUTC
        LDA #' '
        JSR BIOS_PUTC
        LDA #$08
        JSR BIOS_PUTC
        JMP READLINE_NEXT
READLINE_DONE:
        LDA #$00
        STA LINEBUF,X
        JSR CRLF
        RTS

SKIP_SPACES:
        LDA LINEBUF,X
        CMP #' '
        BNE SKIP_SPACES_DONE
        INX
        JMP SKIP_SPACES
SKIP_SPACES_DONE:
        RTS

; Parse one to four hexadecimal digits at LINEBUF[MON_IDX] into MON_PTR.
; Carry set if no valid digit was present.
GET_HEX16:
        LDA #$00
        STA MON_PTR
        STA MON_PTR+1
        STA MON_COUNT
GET_HEX16_LOOP:
        LDX MON_IDX
        LDA LINEBUF,X
        JSR HEX_NIBBLE
        BCC GET_HEX16_DONE
        STA MON_HEX
        ASL MON_PTR
        ROL MON_PTR+1
        ASL MON_PTR
        ROL MON_PTR+1
        ASL MON_PTR
        ROL MON_PTR+1
        ASL MON_PTR
        ROL MON_PTR+1
        LDA MON_PTR
        ORA MON_HEX
        STA MON_PTR
        INC MON_IDX
        INC MON_COUNT
        LDA MON_COUNT
        CMP #$04
        BCC GET_HEX16_LOOP
GET_HEX16_DONE:
        LDA MON_COUNT
        BEQ GET_HEX16_BAD
        CLC
        RTS
GET_HEX16_BAD:
        SEC
        RTS

; Parse one or two hexadecimal digits into MON_BYTE; carry set on failure.
GET_HEX8:
        LDA #$00
        STA MON_BYTE
        LDX MON_IDX
        LDA LINEBUF,X
        JSR HEX_NIBBLE
        BCC GET_HEX8_BAD
        STA MON_HEX
        ASL A
        ASL A
        ASL A
        ASL A
        STA MON_BYTE
        INC MON_IDX
        LDX MON_IDX
        LDA LINEBUF,X
        JSR HEX_NIBBLE
        BCC GET_HEX8_DONE
        ORA MON_BYTE
        STA MON_BYTE
        INC MON_IDX
GET_HEX8_DONE:
        CLC
        RTS
GET_HEX8_BAD:
        SEC
        RTS

; A=ASCII hex digit; returns nibble in A and carry set if valid.
HEX_NIBBLE:
        CMP #'0'
        BCC HEX_INVALID
        CMP #'9'+1
        BCC HEX_DIGIT
        CMP #'A'
        BCC HEX_INVALID
        CMP #'F'+1
        BCS HEX_INVALID
        SEC
        SBC #'A'-10
        SEC
        RTS
HEX_DIGIT:
        SEC
        SBC #'0'
        SEC
        RTS
HEX_INVALID:
        CLC
        RTS

; Print A as two uppercase hexadecimal digits.
PRINT_HEX:
        PHA
        LSR A
        LSR A
        LSR A
        LSR A
        JSR PRINT_NIBBLE
        PLA
        AND #$0F
        ; fall through
PRINT_NIBBLE:
        CMP #$0A
        BCC PRINT_DIGIT
        CLC
        ADC #'A'-10
        JMP BIOS_PUTC
PRINT_DIGIT:
        CLC
        ADC #'0'
        JMP BIOS_PUTC

CRLF:
        LDA #$0D
        JSR BIOS_PUTC
        LDA #$0A
        JMP BIOS_PUTC

BANNER:
        .byte 13,10,"REV P 6502 HEX MONITOR",13,10
        .byte "28800 8N1  |  B=MICROSOFT BASIC",13,10,0
HELP_TEXT:
        .byte "Woz-style commands:",13,10
        .byte "AAAA       examine eight bytes",13,10
        .byte "AAAA:DD... deposit bytes",13,10
        .byte "AAAA.R     run at address",13,10
        .byte "B          enter Microsoft BASIC",13,10
        .byte "P          SRAM EEPROM programmer",13,10
        .byte "? or H     help",13,10,0
ROM_TEXT:   .byte "ROM",0
OK_TEXT:    .byte "OK",0
ERROR_TEXT: .byte "?",13,10,0