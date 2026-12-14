"""D1 desiccant cartridges: every dimension in one place.

Frame: the official enclosure STEP ('BTE V1.0.step', ArmoredTurtle/BoxTurtle-Enclosure CAD.zip), in mm, as it opens.
  X: left to right standing at the door (L1 at the left).  Y: front (door, Y < -10) to back.  Z: up.
This is NOT the R2/V1 frame the hood tools use; nothing here needs the hood frames.

Reference geometry read from that STEP (see check_d1.py, which re-reads it):
  rear top 2020 extrusion  X -30..330, Y 230..250, Z 330..350 (front face Y 230, slot centre Z 340)
  ceiling (top-panel foam underside) Z 350; bottom-bracket screw heads hang to Z 349.4
  rear panel inner face  Y 238.5;   front top extrusion  Y -10..10, Z 330..350
  dryer port rings  X 1.5-94.5 / 103.5-196.5 / 205.5-298.5,  Y 21.7-70.7 and 169.7-218.7, Z >= 350
  spool cradle  front tyre axis (Y 45.05, Z 90.2, r 21.9), rear roller axis (Y 210.4, Z 86.1, r 9.0)
  lane centres  X 15 + 90 k  (k = 0..3 -> L1..L4)
"""
import math

# ---- enclosure / spool ----
EXT_FACE_Y = 230.0      # rear top extrusion, front face
EXT_Z0, EXT_Z1 = 330.0, 350.0
SLOT_Z = 340.0          # T-slot centre on that face
CEIL_Z = 350.0
PANEL_Y = 238.5         # rear panel inner face
LANE_X = [15.0 + 90.0 * k for k in range(4)]   # L1..L4

TYRE = (45.05, 90.2, 21.9)      # (Y, Z, r) front drive tyre
ROLLER = (210.4, 86.1, 9.0)     # (Y, Z, r) rear roller
SPOOL_D = 200.0                 # largest spool the enclosure takes (its rear rim reaches the rear panel)
SPOOL_W = 80.0                  # widest spool a lane takes (roller shaft length)


def spool_centre(d=SPOOL_D):
    """Resting spool centre (Y, Z) on tyre + roller (two-circle tangency)."""
    R = d / 2
    (y1, z1, r1), (y2, z2, r2) = TYRE, ROLLER
    a, b = R + r1, R + r2
    dy, dz = y2 - y1, z2 - z1
    L = math.hypot(dy, dz)
    x = (a * a - b * b + L * L) / (2 * L)
    h = math.sqrt(a * a - x * x)
    ux, uz = dy / L, dz / L
    # the solution above the support line
    cands = [(y1 + x * ux - h * uz, z1 + x * uz + h * ux), (y1 + x * ux + h * uz, z1 + x * uz - h * ux)]
    return max(cands, key=lambda c: c[1])


SPOOL_C = spool_centre()

# ---- cartridge (BT-D01) ----
L = 84.0                # length along X (closed end to open end); the 2 mm cap flange makes 86
X_OFF = -1.0            # cartridge centre = lane centre - 1, so cap flange and closed end both sit 2 mm from the corner posts
WALL = 1.6              # 4 lines at 0.4
YF, YB = 178.0, 236.0   # front and back faces
ZT = 324.0              # top face (lifted 4.5 mm it is still 1.5 under the extrusion)
ZB_MIN = 274.0          # flat floor height; keeps the cartridge 50 tall so it passes over a full spool
SPOOL_CLEAR = 6.0       # radial clearance to a 200 mm spool ...
SPOOL_LIFT = 25.0       # ... that has also been lifted 25 mm straight up off its rollers
PAD = (278.0, 284.0, 2.0)   # back rib Z range and how far it stands proud (to Y 238.0, 0.5 from the panel)
LIP = (4.0, 320.0)      # front finger lip: depth in -Y, from Z 320 up to ZT

# mesh slots (beads >= 1.6 mm stay in; check yours, see README)
SLOT_W = 1.4
SLOT_RIB = 1.2
SLOT_LEN = 8.0
SLOT_BAR = 1.6
SLOT_W0 = 5.0           # first slot row starts this far from the closed end
SLOT_ROWS = 7
SLOT_EDGE = 3.0         # keep this far from wall corners

# hanger arms (both ends, 10 wide) - riser, bridge over the rail lip, tab into the rail channel
ARM_W = 10.0
RISER_Y = (211.5, 214.5)
BRIDGE_Z = (339.0, 342.0)
TAB_Y = (220.0, 225.0)
TAB_Z0 = 334.0          # tab rests on the rail floor

# ---- rail (BT-D02) ----
RAIL_PLATE_Y = (226.0, 230.0)
RAIL_Z = (331.0, 349.0)
RAIL_FLOOR_Z = 334.0
RAIL_LIP_Y = (215.5, 218.5)
RAIL_LIP_TOP = 337.5
RAIL_HOLE_D, RAIL_CB_D, RAIL_CB_DEPTH = 3.4, 6.5, 2.0
RAIL_HOLE_X = 25.0      # holes at rail centre +/- this (away from the corner joints)
LIFT_OFF = RAIL_LIP_TOP + 1.0 - TAB_Z0   # lift that clears the lip by 1 mm (4.5)

# ---- refill cap (BT-D03) ----
CAP_CLEAR = 0.2
CAP_PLUG = 8.0
CAP_FLANGE = 2.0
SNAP_W0 = 3.0           # snap window starts this far in from the open end
SNAP_LEN_W = 3.0        # window width along the cartridge length
SNAP_SPAN = 20.0        # window length across the top wall
SNAP_H = 0.6            # bump height


def zb(y):
    """Floor height at Y: follows the lifted-spool clearance circle, never below ZB_MIN."""
    cy, cz = SPOOL_C
    r = SPOOL_D / 2 + SPOOL_CLEAR
    dy = y - cy
    if abs(dy) >= r:
        return ZB_MIN
    return max(cz + SPOOL_LIFT + math.sqrt(r * r - dy * dy), ZB_MIN)
