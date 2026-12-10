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
WALL = 2.5
XO = (-4.2, 47.4)            # outer X: left wall on the tray rib X -4.25..-1.7, right wall clears retainer (X 43.8)
YO = (180.7, 237.0)          # outer Y: rear wall on the transverse rib (Y 180.75-183.25); front 0.5 mm off Hex_Front (237.5)
Z_BOT = 37.0                 # floor underside (print bed face)
Z_FLOOR = 39.0               # floor top: trigger lowest 41.2 (0 deg), switch hinge 43.4, retainer 44.0
GAP = 1.8                    # rim top sits this far below the tray: 3x3 mm EPDM sponge strip at 40 % compression
FOAM = 3.0                   # rim strip thickness (3 mm wide x 3 mm EPDM), on wall tops
FRONT_FOAM = 1.0             # 3x1 mm EPDM strips on the front face, into the 0.5 mm gap to the panel
RAIL_UNDERSIDE = 70.0
LATERAL = 0.5                # towers stay ~0.6 mm (voxel-measured) off the pocket walls: room for a 3x1 EPDM strip on each step face
STEP_FOAM = 1.0              # 3 mm wide x 1 mm EPDM on the vertical step faces (about 40 % compression)
OPEN_MIN = 1.0               # narrowest tower/fin the rim top may form (narrower ceiling features -> putty)
POST = dict(c=(37.95, 196.95), r=4.0, bore=1.7, cbore=3.1, z_cb=40.6, z_top=53.9)  # retainer screw post; the counterbore
# holds the M3 head + the 1.2 mm TPU washer BT-H24, so an M3x20 ends at Z 59.4 like the stock M3x8
JACKS = [(0.75, 232.25), (41.5, 232.25)]  # M3 heat-set insert bosses; M3x30 SHCS heads bear on the lower 2020 rail
if os.environ.get('HOOD_JACKS', 'both') == 'none': JACKS = []   # optional variant without the front jacks
# Outline per V1 lane (lane-local X). The V1 STEP puts the AFC-Lite board on the lane-4 side with its TMC2209 drivers
# reaching into lane 4 at X 28.5-56.6, Y 169-189.6, Z 34-56 (lane-local), so that hood steps forward behind them and
# its rear wall crosses under the retainer (whose underside becomes the wall's ceiling there).
OUTLINES = {4: [(XO[0], YO[0]), (27.6, YO[0]), (27.6, 190.4), (XO[1], 190.4), (XO[1], YO[1]), (XO[0], YO[1])]}
JACK = dict(r=3.5, ins=2.0, clr=1.7, z_ledge=38.3, z_top=44.0)
TUBE_PORT = dict(ax=3.2, ay=5.0)          # floor port for the PTFE (ellipse semi-axes), centred on the CAD tube at the floor;
# sealed by the TPU split grommet BT-H22 (grommets5.py)
WIRE_PORT = dict(c=(30.5, 188.2) if g.LANE != 4 else (17.6, 190.8), ax=6.5, ay=3.8)  # lane 4 = LEAD_PORT_LANE4  # floor port for the switch + LED leads (passes a JST-SM 3-pin housing);
# sealed by the TPU split grommet BT-H21 (grommets5.py)
CHAMFER = 0.6                # bed-edge chamfer
GAUGE_Z = 42.0               # BT-H20G rim gauge: bottom of the rim band (below the wire-section notch, 44.6)
# Sealing aids found necessary by the leak trace (check5.py), all in the owner's EPDM sponge strip (3 mm wide; 1 mm
# or 3 mm thick, adhesive back) so nothing below the tray needs putty or tape. Boxes are (x0, x1, y0, y1, z0, z1).
# 1) 3x1 strip stuck under the tray front edge across the hood span: the CAD shows a 0.3 mm seam (Y 230.1-230.4)
#    between the tray front wall and the front U-channel, open at the bottom. The side-wall rim foam lands on it.
# Only where the tray front exists: the trigger window (X -2..32) is open and the arm swings through it.
SEAM_STRIPS = [(XO[0], -2.0, 229.0, 232.0, 56.0, 57.0), (32.0, XO[1], 229.0, 232.0, 56.0, 57.0)]
PUTTY = {   # (name kept for the code; every entry is an EPDM piece)
    'rib_notch_rear_right': (39.5, 45.0, 180.5, 183.5, 57.0, 63.5),   # 3x3 piece pushed into the notch through the rear rib web
    'seam_end_left': (-2.3, -1.0, 229.0, 232.0, 57.0, 70.0),          # 3x1 patch stuck upright on the trigger-window side
    'seam_end_right': (31.0, 32.3, 229.0, 232.0, 57.0, 70.0),         # faces, over the ends of the same seam
}
EPDM_KIND = {'rib_notch_rear_right': '3x3 plug, about 5 mm long', 'seam_end_left': '3x1 patch, 13 mm long, upright',
             'seam_end_right': '3x1 patch, 13 mm long, upright', 'retainer_crossing_left': '3x3 plug, about 3 mm long',
             'retainer_crossing_right': '3x3 plug, about 4 mm long'}
# AFC-end hood (V1 lane 4): its rear wall passes under the retainer flange. Seal where the wall meets the flange edges,
# and the tray pocket above the flange edge that bridges the wall line (pack 3x3 pieces in while the retainer screw is out).
PUTTY_LANE4 = {'retainer_crossing_left': (28.6, 31.0, 190.2, 193.1, 51.5, 63.5),
               'retainer_crossing_right': (41.5, 45.2, 190.2, 193.1, 51.5, 63.5)}
LEAD_PORT_LANE4 = (17.6, 190.8)
if g.LANE == 4:
    PUTTY.update(PUTTY_LANE4)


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
    C = ceiling_at(r)
    # anything below the tray that a wall passes under (e.g. the retainer on lane 4) is its ceiling too
    O = g.obstacles(); F = O['fixed']; zc = g.ZO
    low = np.full(X.shape, 99.0)
    for k in range(len(zc) - 1, -1, -1):
        if zc[k] - g.RO / 2 > Z_FLOOR + 0.5: low[F[k]] = zc[k] - g.RO / 2
    C = np.minimum(C, low)
    from matplotlib.path import Path
    poly = OUTLINES.get(g.LANE, [(XO[0], YO[0]), (XO[1], YO[0]), (XO[1], YO[1]), (XO[0], YO[1])])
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
    Cw = np.where(wall, Cl, -1e3)
    top = ndimage.grey_opening(Cw, size=(k, k))
    t[wall] = top[wall] - GAP; b[wall] = Z_BOT
    # floor
    b[inner] = Z_BOT; t[inner] = Z_FLOOR
    # tube port and wire port
    tp = tube_floor_point()
    port = ((X - tp[0]) / TUBE_PORT['ax']) ** 2 + ((Y - tp[1]) / TUBE_PORT['ay']) ** 2 <= 1
    wp = ((X - WIRE_PORT['c'][0]) / WIRE_PORT['ax']) ** 2 + ((Y - WIRE_PORT['c'][1]) / WIRE_PORT['ay']) ** 2 <= 1
    for m in (port, wp):
        m &= inner; b[m] = np.nan; t[m] = np.nan
    # retainer screw post (replaces the retainer's M3x8 + washer with M3x20 from below)
    R = np.hypot(X - POST['c'][0], Y - POST['c'][1])
    m = R <= POST['r']; b[m] = Z_BOT; t[m] = POST['z_top']
    m = R <= POST['cbore']; b[m] = POST['z_cb']
    m = R <= POST['bore']; b[m] = np.nan; t[m] = np.nan
    # jack bosses
    for (cx, cy) in JACKS:
        R = np.hypot(X - cx, Y - cy)
        m = (R <= JACK['r']) & inside_o; b[m] = Z_BOT; t[m] = np.maximum(np.nan_to_num(t[m], nan=0), JACK['z_top'])
        m = R <= JACK['ins']; t[m] = JACK['z_ledge']
        m = R <= JACK['clr']; b[m] = np.nan; t[m] = np.nan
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
        keep = ~np.isnan(t) & (t > GAUGE_Z + 2.0)            # walls only: floor (39) and jack bosses (44) drop out
        keep &= np.hypot(X - POST['c'][0], Y - POST['c'][1]) > POST['r'] + 0.1
        b = np.where(keep, GAUGE_Z, np.nan); t = np.where(keep, t, np.nan)
    T = mesh(xs, ys, b, t)
    rep = check_mesh(T); rep.update({k: v for k, v in info.items() if k != 'inner_mask'})
    name = 'BT-H20G_rim_gauge_PLA' if gauge else f'BT-H20_L{g.DOOR}_trigger_hood_ABS{tag}'
    write_stl(f'{name}_assembly.stl', T, f'{name} R5, R2 assembly coords')
    Tp = T.copy(); Tp[..., 2] -= GAUGE_Z if gauge else Z_BOT   # print orientation: flat face on the bed (Z 0)
    write_stl(f'{name}_print.stl', Tp, f'{name} R5, print orientation')
    if not gauge:
        np.savez_compressed(f'hood_hf_{r}{g.SFX}{tag}.npz', xs=xs, ys=ys, b=b, t=t, inner=info['inner_mask'])
    json.dump(rep, open(f'{name}_mesh.json', 'w'), indent=1)
    print(json.dumps({k: rep[k] for k in ('triangles', 'unpaired_or_dup_edges', 'volume_mm3', 'door_lane', 'v1_lane')}))
