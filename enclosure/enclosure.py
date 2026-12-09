"""Rev P 6502 trainer enclosure — two-piece printable prototype.

Uses the active two-layer TTL board, not an evaluation/backup board.
FDM/ASA thermal prototype: 0.4 mm nozzle, 2.4 mm walls, 0.5 mm board clearance.
All component heights are conservative envelopes; verify purchased parts and the
clip-on heatsink before printing the full case. The board remains unmodified.
"""
from pathlib import Path
import pcbnew
from pcbkit import Board, Enclosure, fdm, hardware, locate
from pcbkit.shapes import box, cyl, prism

ROOT = Path(__file__).resolve().parents[1]
BOARD = ROOT / 'board.kicad_pcb'
board = Board.load(BOARD)
raw = pcbnew.LoadBoard(str(BOARD))
from pcbkit.process import Process
# 0.45 mm PCB edge clearance; 2.4 mm nominal main walls; thicker 2.0 mm lid skirt.
process = Process('FDM', 'ASA', 2.4, 0.8, 0.45, 0.3, 0.15, (256, 256, 256), 45.0, '#d8d4cc', 0.2)

# Verified from board file: eight Kingbright SC56-11EWA displays; 15.24 mm body height.
for i in range(1, 9):
    board.set_height(f'DS{i}', 15.24)
# Cherry MX switch housing and actuator envelope; keycaps are not included.
for i in range(1, 21):
    ref = f'SW{i}'
    board.set_height(ref, 11.6)
    board.button(ref, top=15.2, travel=0.25)
# Reset pushbutton, Omron B3F-1000; access is through a 6 mm stylus hole in the lid.
board.set_height('SW21', 4.3)
board.button('SW21', top=6.0, travel=0.25)

# Tall components and connectors. Values are physical envelope assumptions where
# supplier-specific body height has not been verified; listed in PRINT_NOTES.md.
heights = {
    'J1': 11.0, 'J3': 8.6, 'J4': 8.6, 'JP1': 8.6,
    'Y1': 4.5, 'Y2': 8.0, 'U10': 29.97, 'U6': 8.0, 'U3': 18.0,
    'F1': 8.0, 'F2': 8.0, 'D1': 2.4, 'D3': 2.4,
    'C1': 12.5, 'C2': 11.0, 'C22': 8.0, 'C23': 8.0,
}
for ref, height in heights.items():
    board.set_height(ref, height)
for fp in raw.GetFootprints():
    ref = fp.GetReference()
    if ref.startswith('U') and ref not in heights:
        board.set_height(ref, 8.0)  # socket plus fitted DIP IC envelope
    elif ref.startswith('DK'):
        board.set_height(ref, 2.0)
    elif ref.startswith('F') and ref not in heights:
        board.set_height(ref, 8.0)
    elif ref.startswith(('R', 'RP')):
        board.set_height(ref, 2.5)
    elif ref.startswith('C') and ref not in heights:
        name = str(fp.GetFPID().GetLibItemName())
        board.set_height(ref, 2.3 if 'L3.6-W2.3' in name else 5.0)
    elif ref.startswith('D') and ref not in heights:
        board.set_height(ref, 2.4)

# Improved TO-220 heatsink for the linear 7805 regulator.
# Aavid 523002B00000G: 13.6 C/W, 25.4 x 12.7 x 29.97 mm.
# This replaces the earlier 21 C/W MC33282 clip-on model. The finned sink
# is exposed through the enlarged roof opening; the TO-220 tab is fastened
# to it with the manufacturer's mounting hardware and thermal compound.
reg = board['U10']
hs_w, hs_d, hs_h = 25.4, 12.7, 29.97
heatsink = box(reg.x - hs_w/2, reg.x + hs_w/2,
               reg.y - hs_d/2, reg.y + hs_d/2, 0.0, 1.2)
# Seven radial-fin envelopes; conservative, open channels allow airflow.
for i in range(7):
    fx = reg.x - 10.8 + i * 3.6
    heatsink += box(fx, fx + 1.0,
                    reg.y - hs_d/2, reg.y + hs_d/2,
                    1.2, hs_h)
# Keep the central TO-220 body/clip access clear as on the previous model.
heatsink_slot = box(reg.x - 2.71, reg.x + 7.79,
                    reg.y + 2.0, reg.y + hs_d/2 + 0.01,
                    0.0, hs_h)
heatsink = heatsink.cut(heatsink_slot)
board.add('Aavid 523002B00000G 13.6 C/W TO-220 heatsink', heatsink,
          material='aluminium', colour='#b8b8b8')

enc = Enclosure(board, process)
T = board.thickness
wall = process.wall
# Bottom tray: 2.0 mm floor, 2.4 mm walls, 0.5 mm clearance around board.
outer = prism(board.sketch(process.gap + wall), -T - 12.0, 0.5)
inner = prism(board.sketch(process.gap), -T - 10.0, 0.7)
base = outer - inner
# Four 8 mm diameter support posts from tray floor to the board underside.
holes = board.holes()
assert len(holes) == 4, f'Expected four board mounting holes, got {len(holes)}'
# Real metric M3 hardware: four 5.7 mm heat-set inserts in the support posts,
# with low-profile M3 x 8 button-head machine screws through the PCB.
screw = hardware.screw('M3x8', head='button')
insert = hardware.insert('M3', length=5.7)
for h in holes:
    base += cyl(h.x, h.y, 4.0, -T - 10.0, -T)
    # Keep the 4.6 mm insert 2.0 mm below the PCB underside. A 4.6 mm
    # access bore through the post's top cap lets the insert be heat-set from
    # above; its 4.0 mm pocket below provides the interference fit.
    base -= cyl(h.x, h.y, 2.3, -T - 2.0, -T)
    base -= locate((h.x, h.y, -T - 2.0), (0, 0, -1)) * insert.pocket()
# Side tunnel for the actual J1 barrel jack. Its y opening follows the active
# board courtyard; only the side-wall x span is a case dimension.
jack = board['J1']
jx0, jy0, jx1, jy1 = jack.box('courtyard')
case_outer_right = board.width + process.gap + wall + 2.15
jack_tunnel = box(board.width - 1.0, case_outer_right + 10.0,
                  jy0 - 3.5, jy1 + 3.5, -3.0, jack.height + 3.0)
base = base - jack_tunnel
# Larger, rib-separated floor vents directly below U10 and the heatsink. The
# pattern is centred on U10 and leaves the four corner posts untouched.
for i in range(9):
    x0 = reg.x - 17.1 + i * 4.0
    vent = box(x0, x0 + 2.2, reg.y - 13.0, reg.y + 13.0,
               -T - 12.1, -T - 9.9)
    base = base - vent
enc.part('base', base, colour='#343a40', material='ASA')

# Two-piece top shell: a reinforced 2.0 mm locating skirt slips over the tray, and a 2.4 mm roof
# has generous openings for the display row, keypad, reset plunger and connectors.
# The roof sits above the separately purchased MC33282 heatsink; a large vent
# opening leaves the heatsink exposed rather than trapping it under PETG.
roof_bottom = 26.0
roof_top = 28.4
lid_outer = prism(board.sketch(process.gap + wall + 2.15), -T - 10.0, roof_top)
lid_inner = prism(board.sketch(process.gap + wall + process.snug), -T - 10.1, roof_bottom)
lid = lid_outer - lid_inner

# Inward locating lip seats on the top edge of the base walls. The sleeve has
# 0.3 mm nominal clearance per side, matching PCBKit's PETG FDM moving fit.
lip_outer = prism(board.sketch(process.gap + wall + process.snug), 0.5, 2.5)
lip_inner = prism(board.sketch(process.gap + 0.6), 0.4, 2.6)
lid += lip_outer - lip_inner

# Display row: one long viewing aperture derived from the eight actual
# SC56-11EWA courtyard boxes, not manually re-entered board coordinates.
display_boxes = [board[f'DS{i}'].box('courtyard') for i in range(1, 9)]
dx0 = min(b[0] for b in display_boxes) - 1.0
dy0 = min(b[1] for b in display_boxes) - 1.5
dx1 = max(b[2] for b in display_boxes) + 1.0
dy1 = max(b[3] for b in display_boxes) + 1.5
lid -= box(dx0, dx1, dy0, dy1, roof_bottom - 0.1, roof_top + 0.1)

# Keypad: size the opening from the actual switch origins (the MX stem centres),
# not the asymmetric switch courtyards. A 20 mm envelope allows an 18 mm 1U
# keycap plus 1 mm radial clearance; the 19.05 mm pitch leaves the keys separate.
key_switches = [board[f'SW{i}'] for i in range(1, 21)]
keycap_half = 10.0
kx0 = min(s.x for s in key_switches) - keycap_half
kx1 = max(s.x for s in key_switches) + keycap_half
ky0 = min(s.y for s in key_switches) - keycap_half
ky1 = max(s.y for s in key_switches) + keycap_half
lid -= box(kx0, kx1, ky0, ky1, roof_bottom - 0.1, roof_top + 0.1)

# Reset switch: 6 mm access hole above the actual Omron B3F button.
# A small blunt stylus/pin reaches the recessed switch through this opening.
reset = board['SW21']
lid -= cyl(reset.x, reset.y, 3.0, roof_bottom - 0.1, roof_top + 0.1)

# Top access windows for the actual J3 TTL UART, J4 5 V input and JP1 selector.
# These are vertical pin headers, so the openings clear their housings and the
# insertion/removal path for normal Dupont-style wire connectors.
connector_windows = {}
for ref in ('J3', 'J4', 'JP1'):
    part = board[ref]
    x0, y0, x1, y1 = part.box('courtyard')
    window = (x0 - 4.0, y0 - 4.0, x1 + 4.0, y1 + 4.0)
    connector_windows[ref] = window
    lid -= box(window[0], window[2], window[1], window[3],
               roof_bottom - 0.1, roof_top + 0.1)

# Open roof window for the larger 25.4 x 12.7 mm heatsink. It projects
# 1.57 mm above the nominal roof, so the fins are exposed to ambient air.
hx0, hx1 = reg.x - hs_w/2, reg.x + hs_w/2
hy0, hy1 = reg.y - hs_d/2, reg.y + hs_d/2
lid -= box(hx0 - 2.5, hx1 + 2.5, hy0 - 2.5, hy1 + 2.5,
           roof_bottom - 0.1, roof_top + 0.1)

# Service opening above the AT28C256E 28-pin ZIF socket. The lever must be
# reachable to release and replace the EEPROM without removing the PCB. The
# opening follows the custom ZIF courtyard, with a 1.0 mm margin.
zif = board['U3']
zx0, zy0, zx1, zy1 = zif.box('courtyard')
lid -= box(zx0 - 1.0, zx1 + 1.0, zy0 - 1.0, zy1 + 1.0,
           roof_bottom - 0.1, roof_top + 0.1)

# Roof vents above the warmer ICs and power parts. Each pattern is derived from
# that part's active courtyard; no board placement is re-entered by hand.
def roof_vents(ref, count, length, width, pitch):
    x0, y0, x1, y1 = board[ref].box('courtyard')
    cx, cy = (x0 + x1) / 2.0, (y0 + y1) / 2.0
    for i in range(count):
        yy = cy + (i - (count - 1) / 2.0) * pitch
        slot = box(cx - length / 2.0, cx + length / 2.0,
                   yy - width / 2.0, yy + width / 2.0,
                   roof_bottom - 0.1, roof_top + 0.1)
        return_slots.append(slot)

return_slots = []
roof_vents('U6', count=5, length=14.0, width=1.8, pitch=4.5)
roof_vents('U3', count=4, length=18.0, width=1.8, pitch=4.5)
roof_vents('D1', count=3, length=8.0, width=1.8, pitch=3.5)
for slot in return_slots:
    lid -= slot

# Confirm the EEPROM ZIF lever and the user's fingers can reach the socket
# through the top access aperture while the board remains mounted.
enc.clear('EEPROM ZIF lever and service access',
          box(zx0 - 1.0, zx1 + 1.0, zy0 - 1.0, zy1 + 1.0,
              17.0, roof_top + 0.1),
          'leave the AT28C256E ZIF lever accessible for EEPROM replacement',
          skip=('U3',))

# Four vertical cooling slots through the right wall, spaced from the J1
# barrel tunnel and derived from the regulator's y position.
right_outer = case_outer_right
for i in range(4):
    y0 = reg.y + 2.0 + i * 4.5
    lid -= box(right_outer - 2.8, right_outer + 0.2,
               y0, y0 + 2.0, 3.0, 17.0)

# Four 9 mm driver-access wells let the M3 board screws be installed from
# above before the top shell is fitted, and remain serviceable afterwards.
for h in holes:
    lid -= cyl(h.x, h.y, 4.5, roof_bottom - 0.1, roof_top + 0.1)

# Clear the barrel-jack tunnel through the right wall of both halves.
lid -= jack_tunnel
enc.part('top', lid, up=(0, 0, -1), colour='#59636e', material='ASA')

# Straight-on sight-line checks for all eight displays.
for i, b in enumerate(display_boxes, 1):
    enc.view(f'DS{i} display sight line', b[0], b[1], b[2], b[3], 15.24, reach=30.0)

# Check the three connector insertion paths above their physical courtyard boxes.
for ref, w in connector_windows.items():
    part = board[ref]
    enc.clear(f'{ref} top-side access',
              box(w[0], w[2], w[1], w[3], part.height - 0.2, 45.0),
              f'leave room to insert and remove {ref}', skip=(ref,))

# The keycap envelope is 20 x 20 mm around each real switch origin. It verifies
# that standard 18 mm 1U caps have room above the switches and do not hit the lid.
enc.clear('20 MX 1U keycap envelopes',
          box(kx0, kx1, ky0, ky1, 14.0, 32.0),
          'leave 1 mm clearance around standard 18 mm 1U keycaps',
          skip=tuple(f'SW{i}' for i in range(1, 21)))

# Side-entry barrel plug and cable approach to the actual J1 socket.
enc.clear('J1 barrel plug body and cable approach',
          box(jack.x - 2.0, case_outer_right + 10.0,
              jy0 - 3.0, jy1 + 3.0, 1.0, jack.height + 3.0),
          'clear the right-hand side for the 5.5 mm barrel plug body and cable',
          skip=('J1',))

# Four M3 inserts are heat-set into the tray posts; M3 x 8 button-head screws
# pass down through the PCB's real 3.2 mm mounting holes into those inserts.
# The top-shell driver wells remain open for a hex key after assembly.
enc.use(insert, at={h.ref: (h.x, h.y, -T - 2.0) for h in holes},
        axis=(0, 0, -1), into='base', name='board_inserts')
enc.use(screw, at={h.ref: (h.x, h.y, 0.0) for h in holes},
        axis=(0, 0, -1), into='board_inserts', name='board_screws')
enc.press('SW21', pin=2.4, reach=40.0)

enc.step('Set the lower tray on the bench. Heat-set the four M3 inserts through the 4.6 mm access bores into the 4.0 mm post pockets, then lower the populated PCB onto the four support shoulders and align its mounting holes. Fit four M3 x 8 button-head screws through the PCB and into the inserts; tighten gently.', 'base', 'board_inserts', 'board', 'board_screws', leaves=(0, 0, 1))
enc.step('Lower the removable top shell over the assembled tray until its locating lip seats. The four driver wells remain open so the board screws can be checked after the shell is fitted.', 'top')
print(f'Active board: {BOARD.name}; {board.width:.1f} x {board.height:.1f} mm; thickness {T:.1f} mm')
print(f'Mounting holes: {[(round(h.x,2), round(h.y,2), round(h.diameter,2)) for h in holes]}')
print(f'Regulator vent reference: U10 at ({reg.x:.2f}, {reg.y:.2f}) mm; nine floor slots plus open heatsink window.')
print('Material/process: ASA FDM; two-piece top/bottom case; 2.4 mm roof; M3 x 8 screws into M3 heat-set inserts; removable slip-fit lid.')
enc.build()