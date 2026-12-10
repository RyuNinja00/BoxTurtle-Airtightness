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
SFX = '' if LANE == 1 else f'_L{LANE}'      # cache / output suffix (V1 lane index)
W = (-12.0, 62.0, 166.0, 241.0)          # X0, X1, Y0, Y1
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
        if os.path.exists(f'lane_extras_{src}.pkl'):
            extra += pickle.load(open(f'lane_extras_{src}.pkl', 'rb')).get(LANE, [])
    return [(n, FB(f)) for n, f in UF + EX + extra]


EXTRA_CEIL = []
ABOVE = ['tray', 'frame_left', 'frame_right', 'motor_mount', 'gearbox_cover']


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
        for n in ABOVE: s |= raster(section(P[n], z), *W, RC)[0]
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
        for n in ABOVE + ['retainer']: s |= raster(section(P[n], z), *W, RO)[0]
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
