#!/usr/bin/env python3
"""Current Rev P release guard for the saved 240 x 200 mm two-layer board."""
import math, re, sys
import pcbnew
PATH = sys.argv[1] if len(sys.argv) > 1 else 'board.kicad_pcb'
b = pcbnew.LoadBoard(PATH)
errors = []
def pad(ref, number):
    fp = b.FindFootprintByReference(ref)
    if fp is None:
        errors.append(f'missing footprint {ref}')
        return '<MISSING>'
    for p in fp.Pads():
        if p.GetNumber() == str(number):
            return p.GetNetname()
    errors.append(f'missing pad {ref}.{number}')
    return '<MISSING>'
def expect(label, actual, wanted):
    if actual != wanted:
        errors.append(f'{label}: expected {wanted or "NC"}, got {actual or "NC"}')
    else:
        print('PASS', label)

# Board construction and dimensions.
expect('two copper layers', b.GetCopperLayerCount(), 2)
box = b.GetBoardEdgesBoundingBox()
stroke = max((pcbnew.ToMM(d.GetWidth()) for d in b.GetDrawings()
              if d.GetLayer() == pcbnew.Edge_Cuts), default=0.0)
w = pcbnew.ToMM(box.GetWidth()) - stroke
h = pcbnew.ToMM(box.GetHeight()) - stroke
if abs(w - 240.0) > 0.15 or abs(h - 200.0) > 0.15:
    errors.append(f'board outline {w:.2f} x {h:.2f} mm; expected 240 x 200 mm')
else:
    print(f'PASS board outline {w:.2f} x {h:.2f} mm')

# Independent clock domains: the owner's 1 MHz oscillator drives CPU PHI0 directly;
# the separate 1.8432 MHz oscillator is divided by four for the MC68B50 ACIA.
for ref, pin, net in [
    ('Y2', 8, 'PHI0_IN'), ('U1', 37, 'PHI0_IN'),
    ('Y1', 5, 'OSC_1M8432'), ('U11', 3, 'OSC_1M8432'),
    ('U11', 2, 'ACIA_DIV2_N'), ('U11', 6, 'ACIA_DIV2_N'),
    ('U11', 5, 'ACIA_DIV2'), ('U11', 11, 'ACIA_DIV2'),
    ('U11', 12, 'ACIA_DIV4_N'), ('U11', 8, 'ACIA_DIV4_N'),
    ('U11', 9, 'ACIA_CLK'), ('U5', 3, 'ACIA_CLK'), ('U5', 4, 'ACIA_CLK'),
]: expect(f'{ref}.{pin} clock net', pad(ref, pin), net)

# EEPROM write-enable interlock and pull-up.
for ref, pin, net in [('U3',27,'EEPROM_WE_N'),('U4',17,'EEPROM_WE_N'),
                      ('R11',1,'EEPROM_WE_N'),('R11',2,'+5V')]:
    expect(f'{ref}.{pin} EEPROM write protection', pad(ref,pin), net)

# 9 V DC input: fuse, series Schottky, then 7805. Regulated and TTL power are selectable.
for ref, pin, net in [('J1',1,'VIN_RAW'),('F1',1,'VIN_RAW'),('F1',2,'VIN_FUSED'),
                      ('D1',2,'VIN_FUSED'),('D1',1,'VIN_PROTECTED'),
                      ('U10',1,'VIN_PROTECTED'),('U10',2,'GND'),
                      ('U10',3,'+5V_REG'),('JP1',1,'+5V_REG'),
                      ('JP1',3,'+5V_TTL')]:
    expect(f'{ref}.{pin} power path', pad(ref,pin), net)
# TTL serial header is 3-wire and deliberately has no VCC pin.
for pin, net in [(1,'GND'),(2,'ACIA_TX'),(3,'ACIA_RX')]:
    expect(f'J3.{pin} TTL UART', pad('J3',pin), net)

# All ordinary passives are through-hole; no hidden SMD passives.
passives = []
for fp in b.GetFootprints():
    ref = fp.GetReference()
    if re.fullmatch(r'(?:R|RP|C|L|F)\d+', ref):
        passives.append(ref)
        for p in fp.Pads():
            if p.GetAttribute() != pcbnew.PAD_ATTRIB_PTH:
                errors.append(f'{ref}.{p.GetNumber()} is not plated through-hole')
print(f'PASS {len(passives)} passive/fuse references inspected for plated through-hole pads')

if errors:
    print(f'REV P CURRENT GUARD: FAIL ({len(errors)} issues)')
    for e in errors: print('FAIL', e)
    sys.exit(1)
print(f'REV P CURRENT GUARD: PASS ({PATH})')