"""BT-H20 lane trigger hood (R5): parametric 2.5D model, STL export, fit and leak checks.

The hood is an open-top box under the tray around the prep trigger, retainer and switch. Every
pixel of the part is one solid Z interval [b, t] (a heightfield solid), which keeps the rim exact:
each wall's top edge follows the measured underside of the tray (ribs, pocket ceilings, the front
rail) minus the compressed gasket thickness, so the rim seals into the LDO underside lattice
instead of bridging it.

Coordinates: R2 assembly frame, lane 1 (tray underside Z 57). Env HOOD_RES (mesh pixel, default
0.5), HOOD_TAG (output name suffix).
"""
import sys, os; sys.path.insert(0, os.path.dirname(os.path.abspath(__file__))); import r5paths  # noqa: E401,F401
import os, json, numpy as np
from scipy import ndimage
import geom5 as g

# ---------------------------------------------------------------- parameters (mm, R2 frame)
# 2026-12-11 LDO re-cut. Unchanged from R5: the floor, the open-top box enclosing the full arm swing, the PTFE and lead
# ports (TPU grommets), the tall front wall to the rail with 3x1 EPDM to the panel, the 1.8 mm gasket gap. Re-cut where
# the hood meets the tray (geom5.LDO): the rim now lands on the flat LDO underside with no towers, the outline spans both
# leg pockets (the bracket sits under the right one, so a wall can't cross that open pocket mouth) with the side walls on
# the outer leg-wall bottoms, and the rear wall sits behind the two heat-set inserts. The retainer post and the rail jacks
# are gone: two M3x20 from below into the tray's own inserts pull the rim up, with the boss tops as hard stops.
L = g.LDO
WALL = 2.4
_SIDE = (L['pocket_u'][1] + 45.0) / 2               # centre of the outer leg-wall bottom (|X - xc|)
_XC = L['xc'] + L['pocket_shift']                   # outline centre: follows the legs (owner's gauge: 1.5 mm -X), not the slot
XO = (_XC - _SIDE - WALL / 2, _XC + _SIDE + WALL / 2)   # outer X: side walls centred on the outer lands
YO = (180.85, 236.0)         # outer Y: rear wall centred on the cross-rib (Y 180.9-183.2) under the inserts; front 1.5 mm off Hex_Front
# (2026-12-12, owner: the rib is flat right across the lane, so no towers. The three tray holes on it are partly behind the
# wall; the owner tapes their uncovered parts)
# (moved back 1 mm on 2026-12-12 at the owner's request, clear of the skirt bracket on the extrusion)
Z_BOT = 37.0                 # floor underside (print bed face)
Z_FLOOR = 39.0               # floor top: trigger lowest 41.2 (0 deg), switch hinge 43.4, bracket 44.0
GAP = 1.8                    # rim top sits this far below the tray: 3x3 mm EPDM sponge strip at 40 % compression
FOAM = 3.0                   # rim strip thickness (3 mm wide x 3 mm EPDM), on wall tops
FRONT_FOAM = 0.0             # no front-face strip: the gap to the panel is 1.5 mm since 2026-12-12 (the trace seals without it)
RAIL_UNDERSIDE = 70.0
LATERAL = 0.5                # the tall front-corner steps stay 0.5 mm off the tray end wall: room for 3x1 EPDM on the step face
STEP_FOAM = 1.0              # 3 mm wide x 1 mm EPDM on the vertical step faces (about 40 % compression)
TONGUE_DROP = 3.0            # 2026-12-12, owner: the tall tongue walls (in front of the tray) come 3 mm lower, clear of
TONGUE_FOAM = 6.0            # the front skirt bracket; two 3x3 strips stacked on those tops bridge the 4.8 mm to the rail
                             # (20 % compression)
OPEN_MIN = 1.0               # narrowest step the rim top may form
UNDER = L['under']           # flat LDO underside
INSERTS = [tuple(c) for c in L['inserts']]
BOSS = dict(r=4.5, clr=1.7, cbore=3.1, z_cb=42.0, z_top=UNDER - GAP, web=6.0)   # since the rear wall sits on the rib, the bosses
# are part of it: their tops are at rim height and the 3x3 strip runs over them (the screws clamp through it; no hard stop)   # web: rib to the rear wall, top at the rim height   # M3x20 SHCS from below: head in the counterbore, 15 mm
# through the boss, 5 mm into the insert; the boss top bears on the tray (hard stop that sets the 1.8 mm gasket gap)
# Front tongue: only the slot needs closing in front of the tray (the end wall is solid and the pockets are closed), so the
# tall front wall to the rail spans just the slot, with its side walls on the end-wall bottom either side of the slot.
# Elsewhere the outline closes along the 2.5 mm end-wall bottom (Y 227.5-230). This also keeps the end lanes clear of the
# enclosure's side skirt mounts, which fill the front corners (X < -19.4 on L4) below the rail.
TONGUE_X = (L['xc'] - L['slot_w'] / 2 - 0.2 - WALL, L['xc'] + L['slot_w'] / 2 + 0.2 + WALL)
# Rear jog (2026-12-12, owner): behind the three tray holes on the rib, the solid bar runs back to Y 177.1, so the rear wall
# steps back over it and encloses the holes. Outer edge follows the bar's tapered sides (upstream tray geometry).
REAR_JOG = [(-2.55, YO[0]), (-0.45, 177.15), (31.3, 177.15), (32.3, 178.75), (35.8, 179.05), (35.8, YO[0])]
OUTLINE = [(XO[0], YO[0])] + REAR_JOG + [(XO[1], YO[0]), (XO[1], L['front']), (TONGUE_X[1], L['front']), (TONGUE_X[1], YO[1]),
           (TONGUE_X[0], YO[1]), (TONGUE_X[0], L['front']), (XO[0], L['front'])]
OUTLINES = {}                # per-V1-lane outline overrides (none for the LDO cut; see README for L1)
TUBE_PORT = dict(ax=3.2, ay=5.0)          # floor port for the PTFE (ellipse semi-axes), centred on the CAD tube at the floor;
# sealed by the TPU split grommet BT-H22 (grommets5.py)
WIRE_PORT = dict(c=(29.0, 189.0), ax=6.5, ay=3.8)  # floor port for the switch + LED leads (passes a JST-SM 3-pin housing);
# moved from (30.5, 188.2) on 2026-12-12 so the BT-H21 lip clears the right insert boss (was 0.64 mm, now about 2 mm);
# sealed by the TPU split grommet BT-H21 (grommets5.py)
CHAMFER = 0.6                # bed-edge chamfer (outer bottom edge)
GAUGE_Z = 42.0               # BT-H20G rim gauge: the rim band and the insert bosses above Z 42
# No seam strips, seam-end patches or rib-notch plugs: the LDO tray has no front seam, lip or rib notch.
SEAM_STRIPS = []
PUTTY = {}                   # (name kept for the code; every entry is an EPDM piece) boxes (x0, x1, y0, y1, z0, z1)
EPDM_KIND = {}


def _mount_patches():
    """L2/L3: the enclosure's centre skirt mount sits under the rail across a tongue side wall. Its top rear edge is
    chamfered against the rail, leaving a sliver channel along the rail that no wall can reach. A 3x1 EPDM piece pressed
    into that corner over the wall closes it."""
    from slicer import raster
    xs, ys = g.grid(0.25); X, Y = np.meshgrid(xs, ys)
    mounts = [b for n, b in g.under_parts() if n.startswith('skirt_mount')]
    out = {}
    for side, (x0, x1) in (('left', (TONGUE_X[0], TONGUE_X[0] + WALL)), ('right', (TONGUE_X[1] - WALL, TONGUE_X[1]))):
        m = np.zeros(X.shape, bool)
        for b in mounts: m |= raster(b.section(69.5), *g.W, 0.25)[0]
        if (m & (X > x0) & (X < x1) & (Y > 233.0) & (Y < 234.0)).any():
            out[f'mount_rail_corner_{side}'] = (x0 - 0.5, x1 + 0.5, 232.75, 234.25, 68.5, 70.0)
            EPDM_KIND[f'mount_rail_corner_{side}'] = '3x1 piece, about 3.5 mm long, pressed into the mount-to-rail corner over the tongue wall'
    # where the tongue front wall crosses the end of a mount (2026-12-12: the front wall is 1.5 mm off the panel now, so
    # no front-face strip closes that end of the sliver)
    m = np.zeros(X.shape, bool)
    for b in mounts: m |= raster(b.section(69.5), *g.W, 0.25)[0]
    j = int(np.argmin(np.abs(ys - (YO[1] - WALL / 2))))
    row = m[j]; inx = (xs > TONGUE_X[0]) & (xs < TONGUE_X[1])
    for i in np.nonzero(inx[1:] & inx[:-1] & (row[1:] != row[:-1]))[0]:
        xe = float(xs[i] + 0.125)
        out[f'mount_end_front_{xe:.0f}'] = (xe - 1.75, xe + 1.75, YO[1] - WALL - 0.5, YO[1] + 0.5, 68.5, 70.0)
        EPDM_KIND[f'mount_end_front_{xe:.0f}'] = '3x1 piece, about 3.5 mm long, pressed into the corner of the mount end and the rail, over the tongue front wall'
    return out


PUTTY.update(_mount_patches())


def mount_patches_for(lane):
    """The mount-corner EPDM pieces of another V1 lane (for the Fusion kit, which places all four lanes)."""
    keep = g.LANE; g.LANE = lane
    try:
        return _mount_patches()
    finally:
        g.LANE = keep


def tube_floor_point():
    c = g.tube_centreline(); zf = 0.5 * (Z_BOT + Z_FLOOR)
    for a, b in zip(c[:-1], c[1:]):
        if (a[2] - zf) * (b[2] - zf) <= 0:
            t = (zf - a[2]) / (b[2] - a[2]); return a + t * (b - a)
    raise RuntimeError('tube does not cross the floor')


def ceiling_at(r):
    C = g.ceiling()
    f = int(round(r / g.RC))
    if f == 1: return C
    ny, nx = C.shape
    return C[:ny // f * f, :nx // f * f].reshape(ny // f, f, nx // f, f).min(axis=(1, 3))


def build(r):
    """Return xs, ys, b, t (NaN where empty) and labelled regions for reporting."""
    xs, ys = g.grid(r); X, Y = np.meshgrid(xs, ys)
    C = ceiling_at(r); C_tray = C.copy()
    # anything below the tray that a wall passes under is its ceiling too
    O = g.obstacles(); F = O['fixed']; zc = g.ZO
    low = np.full(X.shape, 99.0)
    for k in range(len(zc) - 1, -1, -1):
        if zc[k] - g.RO / 2 > Z_FLOOR + 0.5: low[F[k]] = zc[k] - g.RO / 2
    C = np.minimum(C, low)
    from matplotlib.path import Path
    poly = OUTLINES.get(g.LANE, OUTLINE)
    inside_o = Path(poly).contains_points(np.c_[X.ravel(), Y.ravel()]).reshape(X.shape)
    inner = inside_o & (ndimage.distance_transform_edt(inside_o) * r > WALL)
    xi = (XO[0] + WALL, XO[1] - WALL); yi = (YO[0] + WALL, YO[1] - WALL)
    wall = inside_o & ~inner
    b = np.full(X.shape, np.nan); t = np.full(X.shape, np.nan)
    # wall tops: per pixel, the tray ceiling (capped at the front rail underside) after a grey opening
    # restricted to the wall footprint, so no tower or fin narrower than OPEN_MIN is formed
    k = 2 * int(round(OPEN_MIN / 2 / r)) + 1
    kl = 2 * int(round(LATERAL / r)) + 1                 # keep towers LATERAL mm off pocket walls (print tolerance)
    Cl = ndimage.grey_erosion(np.minimum(C, RAIL_UNDERSIDE), size=(kl, kl))
    under = (Y < L['front'] + LATERAL) & (Y >= L['lattice_y'] + LATERAL)   # flat underside: rim flat, no towers
    # the rear wall (Y < lattice_y) follows the cross-hatch: towers rise into the cells it crosses, 0.5 mm off the ribs
    Cl = np.where(under, UNDER, Cl)
    # the towers follow the tray alone (the V1-CAD AFC board under L1 would otherwise pull L1's rear wall down; L1 is
    # meant to be L4's shape until the board's real position is known)
    rear = Y < L['lattice_y'] + LATERAL
    Cl = np.where(rear, ndimage.grey_erosion(np.minimum(C_tray, RAIL_UNDERSIDE), size=(kl, kl)), Cl)
    Cw = np.where(wall, Cl, -1e3)
    top = ndimage.grey_opening(Cw, size=(k, k))
    t[wall] = top[wall] - GAP; b[wall] = Z_BOT
    tall = wall & (Y >= L['front'] + LATERAL)            # the tongue walls in front of the tray, up toward the rail
    t[tall] -= TONGUE_DROP
    # floor
    b[inner] = Z_BOT; t[inner] = Z_FLOOR
    # tube port and wire port
    tp = tube_floor_point()
    port = ((X - tp[0]) / TUBE_PORT['ax']) ** 2 + ((Y - tp[1]) / TUBE_PORT['ay']) ** 2 <= 1
    wp = ((X - WIRE_PORT['c'][0]) / WIRE_PORT['ax']) ** 2 + ((Y - WIRE_PORT['c'][1]) / WIRE_PORT['ay']) ** 2 <= 1
    for m in (port, wp):
        m &= inner; b[m] = np.nan; t[m] = np.nan
    # webs tying each insert boss to the rear wall (without them the gauge's bosses print as loose tubes)
    for (cx, cy) in INSERTS:
        m = (np.abs(X - cx) <= BOSS['web'] / 2) & (Y >= YO[0] + WALL - 0.25) & (Y <= cy) & inside_o
        b[m] = Z_BOT; t[m] = UNDER - GAP
    # insert bosses (the switch bracket and its bolt are inside the hood and untouched)
    for (cx, cy) in INSERTS:
        R = np.hypot(X - cx, Y - cy)
        m = (R <= BOSS['r']) & inside_o; b[m] = Z_BOT; t[m] = BOSS['z_top']
        m = R <= BOSS['cbore']; b[m] = BOSS['z_cb']
        m = R <= BOSS['clr']; b[m] = np.nan; t[m] = np.nan
    # bed-edge chamfer
    solid = ~np.isnan(t)
    d = ndimage.distance_transform_edt(ndimage.binary_fill_holes(solid)) * r - r / 2   # outer edge only
    m = solid & (d < CHAMFER); b[m] = Z_BOT + (CHAMFER - d[m]) * 0.5
    info = dict(tube_floor_point=[round(float(v), 2) for v in tp], inner_x=xi, inner_y=yi, inner_mask=inner,
                v1_lane=g.LANE, door_lane=g.DOOR, outline=poly, lead_port=list(WIRE_PORT['c']))
    return xs, ys, b, t, C, info


# ---------------------------------------------------------------- heightfield -> conforming mesh
def mesh(xs, ys, b, t):
    """Watertight triangle mesh of a single-interval heightfield solid. Side faces are split at every
    interval end met at each vertical grid edge, so there are no T-junctions."""
    r = xs[1] - xs[0]; ny, nx = t.shape
    x0, y0 = xs[0] - r / 2, ys[0] - r / 2
    S = ~np.isnan(t)
    tris = []
    def V(i, j, z): return (x0 + i * r, y0 + j * r, z)
    # heights present at each corner (i, j) = grid vertex between pixels
    corner = {}
    for j in range(ny):
        for i in range(nx):
            if not S[j, i]: continue
            for (ci, cj) in ((i, j), (i + 1, j), (i, j + 1), (i + 1, j + 1)):
                corner.setdefault((ci, cj), set()).update((float(b[j, i]), float(t[j, i])))
    def split(ci, cj, z0, z1):
        hs = sorted(h for h in corner[(ci, cj)] if z0 < h < z1)
        return [z0] + hs + [z1]
    for j in range(ny):
        for i in range(nx):
            if not S[j, i]: continue
            z0, z1 = float(b[j, i]), float(t[j, i])
            a, bb, c, d = V(i, j, z1), V(i + 1, j, z1), V(i + 1, j + 1, z1), V(i, j + 1, z1)
            tris += [(a, bb, c), (a, c, d)]
            a, bb, c, d = V(i, j, z0), V(i + 1, j, z0), V(i + 1, j + 1, z0), V(i, j + 1, z0)
            tris += [(a, c, bb), (a, d, c)]
            # four sides: (neighbour offset, edge corners in CCW order seen from outside)
            for (di, dj), (p, q) in (((0, -1), ((i, j), (i + 1, j))), ((1, 0), ((i + 1, j), (i + 1, j + 1))),
                                     ((0, 1), ((i + 1, j + 1), (i, j + 1))), ((-1, 0), ((i, j + 1), (i, j)))):
                ni, nj = i + di, j + dj
                segs = [(z0, z1)]
                if 0 <= ni < nx and 0 <= nj < ny and S[nj, ni]:
                    n0, n1 = float(b[nj, ni]), float(t[nj, ni]); segs = []
                    if n0 > z0: segs.append((z0, min(z1, n0)))
                    if n1 < z1: segs.append((max(z0, n1), z1))
                for s0, s1 in segs:
                    if s1 - s0 <= 1e-9: continue
                    hp = split(*p, s0, s1); hq = split(*q, s0, s1)
                    # fan the side quad as a polygon: p-bottom..p-top, q-top..q-bottom
                    poly = [V(*p, h) for h in hp] + [V(*q, h) for h in hq[::-1]]
                    # polygon is convex (rectangle with extra collinear vertices): fan from its centroid-free
                    # split: triangulate by walking both columns
                    P = [V(*p, h) for h in hp]; Q = [V(*q, h) for h in hq]
                    ip = iq = 0
                    while ip < len(P) - 1 or iq < len(Q) - 1:
                        if iq < len(Q) - 1 and (ip == len(P) - 1 or Q[iq + 1][2] <= P[ip + 1][2]):
                            tris.append((P[ip], Q[iq], Q[iq + 1])); iq += 1
                        else:
                            tris.append((P[ip], Q[iq], P[ip + 1])); ip += 1
                    del poly
    return np.array(tris, float)


def check_mesh(T):
    from collections import Counter
    key = lambda p: tuple(np.round(p, 5))
    E = Counter()
    for tri in T:
        k = [key(p) for p in tri]
        for a, b2 in ((0, 1), (1, 2), (2, 0)): E[(k[a], k[b2])] += 1
    bad = sum(1 for (a, b2), n in E.items() if n != 1 or E.get((b2, a), 0) != 1)
    v = np.einsum('ij,ij->i', T[:, 0], np.cross(T[:, 1], T[:, 2])).sum() / 6
    return dict(triangles=len(T), unpaired_or_dup_edges=bad, volume_mm3=round(float(v), 1))


def write_stl(path, T, name):
    import struct
    with open(path, 'wb') as f:
        f.write(name.encode()[:80].ljust(80, b' ')); f.write(struct.pack('<I', len(T)))
        for tri in T:
            n = np.cross(tri[1] - tri[0], tri[2] - tri[0]); n = n / (np.linalg.norm(n) or 1)
            f.write(struct.pack('<12fH', *n, *tri[0], *tri[1], *tri[2], 0))


if __name__ == '__main__':
    r = float(os.environ.get('HOOD_RES', 0.5)); tag = os.environ.get('HOOD_TAG', '')
    xs, ys, b, t, C, info = build(r)
    gauge = os.environ.get('HOOD_GAUGE') == '1'
    if gauge:   # BT-H20G rim gauge: only the rim band above GAUGE_Z, to check the rim against the real tray before the full print
        X, Y = np.meshgrid(xs, ys)
        keep = ~np.isnan(t) & (t > GAUGE_Z + 2.0)            # walls and insert bosses: the floor (39) drops out
        b = np.where(keep, np.maximum(GAUGE_Z, np.nan_to_num(b, nan=GAUGE_Z)), np.nan); t = np.where(keep, t, np.nan)
    T = mesh(xs, ys, b, t)
    rep = check_mesh(T); rep.update({k: v for k, v in info.items() if k != 'inner_mask'})
    name = 'BT-H20G_rim_gauge_PLA' if gauge else f'BT-H20_L{g.DOOR}_trigger_hood_ABS{tag}'
    write_stl(f'{name}_assembly.stl', T, f'{name} R5, R2 assembly coords')
    Tp = T.copy(); Tp[..., 2] -= GAUGE_Z if gauge else Z_BOT   # print orientation: flat face on the bed (Z 0)
    write_stl(f'{name}_print.stl', Tp, f'{name} R5, print orientation')
    if not gauge:
        np.savez_compressed(f'hood_hf_{r}{g.SFX}{tag}.npz', xs=xs, ys=ys, b=b, t=t, inner=info['inner_mask'])
    json.dump(rep, open(f'{name}_mesh.json', 'w'), indent=1)
    print(json.dumps({k: rep[k] for k in ('triangles', 'unpaired_or_dup_edges', 'volume_mm3', 'door_lane', 'v1_lane')}), [round(v, 2) for v in XO], YO)
