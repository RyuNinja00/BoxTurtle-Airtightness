"""Shared R5 geometry: grids, tray-underside ceiling map, below-tray obstacle stack, PTFE centreline.

Coordinates are the R2 assembly frame used since R2/R4 (lane 1; tray underside Z 57).
Caches (in R5 build dir): ceiling{SFX}.npz, obst{SFX}.npz.

R5_LANE=k (V1 lane index, 1 = X -30..60 in the V1 STEP) selects the lane: the geometry is lane-local (shifted by
-90*(k-1) in X) and adds that lane's own parts from lane_extras_*.pkl (extras5.py). Door view: the enclosure door is on
the V1 -Y side after the turn, so standing at the door, lanes read left to right as V1 lane 4, 3, 2, 1; DOOR = 5 - LANE.
"""
import sys, os; sys.path.insert(0, os.path.dirname(os.path.abspath(__file__))); import r5paths  # noqa: E401,F401
import os, json, pickle, numpy as np
from slicer import section, raster, rotx
from brepsec import Brep
from paths import BUILD as R4BUILD, REPO

LANE = int(os.environ.get('R5_LANE', '1'))
DOOR = 5 - LANE                           # lane number seen from the enclosure door, left to right
SFX = ('' if LANE == 1 else f'_L{LANE}') + ('_ldo' if os.environ.get('TRAY_MODEL', 'ldo') == 'ldo' else '')  # cache suffix
W = (-36.0, 66.0, 166.0, 241.0)          # X0, X1, Y0, Y1 (full lane X -30..60 plus 6 mm of each neighbour, for the LDO hood)
RC = 0.25                                 # ceiling map pixel
ZC = np.arange(56.95, 75.0, 0.2)          # ceiling sampling
RO = 0.5                                  # obstacle voxel
ZO = np.arange(20.25, 75.0, RO)           # obstacle layers (cell centres)
ARMS = np.arange(0.0, 10.01, 1.0)         # trigger travel checked (deg); 0 = rest, ~7 = full press
TUBE_OD = 4.0

P = pickle.load(open(str(R4BUILD / 'aligned.pkl'), 'rb'))
IDX = {e['id']: e for e in json.load(open(str(REPO / 'revisions/R2/reference/reference_index.json')))}


class FB:
    def __init__(self, faces): self.faces = faces
    section = Brep.section


def grid(r):
    xs = np.arange(W[0] + r / 2, W[1], r); ys = np.arange(W[2] + r / 2, W[3], r)
    return xs, ys


def boxmask(b, z, r):
    xs, ys = grid(r); X, Y = np.meshgrid(xs, ys)
    if not (b[2] <= z <= b[5]): return np.zeros(X.shape, bool)
    return (X > b[0]) & (X < b[3]) & (Y > b[1]) & (Y < b[4])


def under_parts():
    UF = pickle.load(open('under_faces.pkl', 'rb'))
    EX = pickle.load(open(str(R4BUILD / 'extra_faces.pkl'), 'rb'))
    extra = []
    for src in ('v1', 'bte'):
        # 2026-12-12: the owner is moving the AFC-Lite board out from under L1 (V1 lane 4). Every V1 extra in that lane is
        # part of the board (board, PCBs, TMC2209s, headers, components, its mounting screw), so AFC_MOVED=1 (default)
        # leaves them out; AFC_MOVED=0 checks against the board where the V1 CAD puts it.
        if src == 'v1' and LANE == 4 and os.environ.get('AFC_MOVED', '1') == '1': continue
        if os.path.exists(f'lane_extras_{src}.pkl'):
            extra += pickle.load(open(f'lane_extras_{src}.pkl', 'rb')).get(LANE, [])
    return [(n, FB(f)) for n, f in UF + EX + extra]


EXTRA_CEIL = []
ABOVE = ['tray', 'frame_left', 'frame_right', 'motor_mount', 'gearbox_cover']

# ---------------------------------------------------------------- LDO injection-moulded tray (2026-12-11)
# R5 was first cut to the printed-tray STL (tray_plain_x4). TRAY_MODEL=ldo (default) replaces it, in every lane and its
# neighbours (90 mm pitch, lane centre X 15), with a model of the LDO moulded tray from the owner's measurements:
#  - underside flat at Z 57 (owner: the rim seals on flat underside); no lattice, so the printed tray's floor slab at
#    Z 63.5 is extended down to Z 57. Its only through-holes in this area (X 2.7/15/27.3, Y 183) are kept, open.
#  - slot for the blue switch/PTFE block: 33.73 mm wide, centred on the lane; left open through the tray (the block's
#    joints, the LED lead notch and the block-to-rail gap are all treated as leaks the hood must enclose).
#  - no front lip/U-channel and no seam: nothing of the tray below the rail in front of the end wall (Y > 230).
#  - end wall Y 227.5-230 (2.5 mm) up to the rail tab.
#  - a 22 mm pocket either side of the slot, open from below: back 29.5 mm from the end wall (Y 198-227.5), 30 mm deep,
#    with a curved ceiling rising toward the front (the leg's top surface less a 2.6 mm skin, capped at Z 87). The
#    pockets are assumed centred in the 28.1 mm legs (3.07 mm wall bottoms each side). Closed off from the chamber.
TRAY_MODEL = os.environ.get('TRAY_MODEL', 'ldo')
LDO = dict(xc=15.0, pitch=90.0, slot_w=33.73, pocket_w=22.0, leg_w=28.135, front=230.0, end_wall=2.5,
           pocket_len=29.5, pocket_depth=30.0, slab_z=63.5, skin=2.6, under=57.0,
           inserts=[(15.0 - 26.0, 183.0), (15.0 + 26.0, 183.0)],   # M3 heat-set inserts: 47 mm from the front face, 52 c-c
           bracket_bolt=(37.97, 196.98),                           # switch bracket bolt (printed-tray boss; photo ~33 mm)
           pocket_shift=-1.5,
           lattice_y=180.9)     # behind this Y the underside is the printed tray's cross-hatch (owner: the printed-cut gauge's
                                # towers fit the real lattice). 2026-12-12: the rear wall moved onto the cross-rib at Y 180.9-183.2
                                # (flat across the lane, owner's photo), so the lattice is now outside the hood   # owner's gauge print (2026-12-12): the pockets and outer leg walls sit 1.5 mm further -X
                                # than centred-in-the-leg; the inserts and slot are as measured
LDO['pocket_u'] = (LDO['slot_w'] / 2 + (LDO['leg_w'] - LDO['pocket_w']) / 2,
                   LDO['slot_w'] / 2 + (LDO['leg_w'] + LDO['pocket_w']) / 2)          # |X - xc| range of a pocket
LDO['pocket_y'] = (LDO['front'] - LDO['end_wall'] - LDO['pocket_len'], LDO['front'] - LDO['end_wall'])
_LEGTOP = np.array([(196, 64.6), (204, 64.6), (208, 65.6), (212, 67.1), (216, 69.6), (220, 74.6), (224, 89.1), (230, 89.6)])
LDO_SFX = '_ldo' if TRAY_MODEL == 'ldo' else ''


def pocket_ceiling(y):
    top = np.interp(y, _LEGTOP[:, 0], _LEGTOP[:, 1])
    return np.minimum(LDO['under'] + LDO['pocket_depth'], top - LDO['skin'])


def _printed_periodic(z, r):
    """Printed-tray section at z, repeated at the 90 mm lane pitch over the window W."""
    xs, ys = grid(r)
    m1 = raster(section(P['tray'], z), -30.0, 60.0, W[2], W[3], r)[0]
    i = np.floor(((xs + 30.0) % 90.0) / r).astype(int).clip(0, m1.shape[1] - 1)
    return m1[:, i]


def tray_mask(z, r):
    """Tray solid at height z on the grid of W at pixel r (TRAY_MODEL ldo or printed)."""
    if TRAY_MODEL != 'ldo':
        return _printed_periodic(z, r) if z >= 56.9 else np.zeros(tuple(len(a) for a in grid(r)[::-1]), bool)
    xs, ys = grid(r); X, Y = np.meshgrid(xs, ys)
    if z < LDO['under']: return np.zeros(X.shape, bool)
    m = _printed_periodic(max(z, LDO['slab_z']), r)
    if z < LDO['slab_z']:                                             # rear strip: the real cross-hatch, open cells
        lat = Y < LDO['lattice_y']
        m = np.where(lat, _printed_periodic(z, r), m)
    u = np.abs(((X - LDO['xc'] + 45.0) % 90.0) - 45.0)
    m &= ~((u < LDO['slot_w'] / 2) & (Y > 189.0))                      # blue-block slot (joints treated as open)
    m &= ~((Y > LDO['front']) & (z < 70.0))                            # no lip / U-channel below the rail
    up = np.abs(((X - LDO['xc'] - LDO['pocket_shift'] + 45.0) % 90.0) - 45.0)        # pockets, shifted with the legs
    pk = (up > LDO['pocket_u'][0]) & (up < LDO['pocket_u'][1]) & (Y > LDO['pocket_y'][0]) & (Y < LDO['pocket_y'][1])
    m &= ~(pk & (z < pocket_ceiling(Y)))
    return m


def part_mask(n, z, r):
    return tray_mask(z, r) if n == 'tray' else raster(section(P[n], z), *W, r)[0]


def ceiling():
    """Z of the first solid surface above Z 56.95 at each XY (tray underside, pocket ceilings,
    front rail, panel). Open through-holes reach the cap (75)."""
    try:
        d = np.load(f'ceiling{SFX}.npz'); return d['C']
    except Exception:
        pass
    xs, ys = grid(RC); C = np.full((len(ys), len(xs)), 75.0)
    hf = [b for n, b in under_parts() if n == 'Hex_Front v2'][0]
    global EXTRA_CEIL
    EXTRA_CEIL = [(n, b) for n, b in under_parts() if n.startswith('skirt_mount')]
    for z in ZC[::-1]:
        s = boxmask(IDX[4]['box'], z, RC) | raster(hf.section(z), *W, RC)[0]
        for n in ABOVE: s |= part_mask(n, z, RC)
        for n, b in EXTRA_CEIL: s |= raster(b.section(z), *W, RC)[0]
        C[s] = z
    np.savez_compressed(f'ceiling{SFX}.npz', C=C); return C


def tube_centreline():
    """Smoothed PTFE centreline from the CAD tube solid (tray collet -> extruder inlet collet)."""
    G = pickle.load(open('tube_pts.pkl', 'rb'))
    guide = np.array([(15.2, 156.3, 26.3), (14.7, 183.5, 26.9), (14.3, 194.5, 29.5), (14.1, 201.5, 34.5),
                      (14.1, 205.5, 40.5), (14.3, 208.3, 48.0), (14.6, 209.2, 55.0), (14.7, 209.2, 62.5)])
    for _ in range(3):
        seg = np.diff(guide, axis=0); L = np.linalg.norm(seg, axis=1); cum = np.r_[0, np.cumsum(L)]
        s = np.empty(len(G))
        for k, p in enumerate(G):
            t = np.clip(((p - guide[:-1]) * seg).sum(1) / L ** 2, 0, 1)
            d = np.linalg.norm(p - guide[:-1] - t[:, None] * seg, axis=1); i = d.argmin(); s[k] = cum[i] + t[i] * L[i]
        bins = np.arange(0, cum[-1] + 4, 4.0)
        C = [G[(s >= a) & (s < b)].mean(0) for a, b in zip(bins[:-1], bins[1:]) if ((s >= a) & (s < b)).sum() >= 3]
        guide = np.array(C)
    # ends are the planar end faces of the solid
    e0 = G[np.abs(G[:, 1] - G[:, 1].min()) < 0.3].mean(0); e1 = G[np.abs(G[:, 2] - G[:, 2].max()) < 0.05].mean(0)
    c = np.vstack([e0, guide[1:-1], e1])
    # light smoothing (keeps ends)
    for _ in range(1): c[1:-1] = 0.25 * c[:-2] + 0.5 * c[1:-1] + 0.25 * c[2:]
    return c


def tube_dist(X, Y, Z, c):
    """distance from points to the centreline polyline c."""
    Pq = np.stack([X, Y, Z], -1).reshape(-1, 3); best = np.full(len(Pq), 1e9)
    for a, b in zip(c[:-1], c[1:]):
        v = b - a; t = np.clip((Pq - a) @ v / (v @ v), 0, 1)
        best = np.minimum(best, np.linalg.norm(Pq - a - t[:, None] * v, axis=1))
    return best.reshape(X.shape)


def obstacles():
    """Boolean stacks on (ZO, Y, X) at RO: 'fixed' (all parts below/around the hood, incl. panel and
    rail), 'arm' (trigger + lightbox carrier swept over ARMS), 'tube' (PTFE)."""
    try:
        d = np.load(f'obst{SFX}.npz'); return {k: d[k] for k in d.files}
    except Exception:
        pass
    xs, ys = grid(RO); ny, nx = len(ys), len(xs)
    F = np.zeros((len(ZO), ny, nx), bool); A = np.zeros_like(F); T = np.zeros_like(F)
    parts = under_parts(); c = tube_centreline()
    X, Y = np.meshgrid(xs, ys)
    arms = [rotx(P['trigger'], a) for a in ARMS]
    for k, z in enumerate(ZO):
        s = boxmask(IDX[2]['box'], z, RO) | boxmask(IDX[4]['box'], z, RO)
        for n in ABOVE + ['retainer']: s |= part_mask(n, z, RO)
        for n, b in parts:
            if n in ('Feed-Trigger_Retainer v2',): continue  # = P['retainer'] (aligned STL)
            s |= raster(b.section(z), *W, RO)[0]
        F[k] = s
        for Tt in arms: A[k] |= raster(section(Tt, z), *W, RO)[0]
        T[k] = tube_dist(X, Y, np.full(X.shape, z), c) <= TUBE_OD / 2
        if k % 20 == 0: print('obstacles layer', k, z, flush=True)
    np.savez_compressed(f'obst{SFX}.npz', fixed=F, arm=A, tube=T); return {'fixed': F, 'arm': A, 'tube': T}


if __name__ == '__main__':
    C = ceiling(); print('ceiling', C.shape, np.round(np.percentile(C, [0, 50, 100]), 2))
    c = tube_centreline(); print('tube centreline'); print(np.round(c, 2))
    O = obstacles(); print({k: int(v.sum()) for k, v in O.items()})
