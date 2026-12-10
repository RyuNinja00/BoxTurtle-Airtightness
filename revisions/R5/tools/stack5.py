"""0.25 mm air/solid stack of the lane-1 front region for leak (connectivity) checks.

Cache stack5.npz: S (static solids, Z,Y,X), A0/A7 (trigger at 0 and 7 deg), grid metadata.
Static = tray, frames, motor mount, gearbox cover, retainer, STEP under-tray parts, lightbox/LED
parts, collets, PTFE tube, front rails, Hex_Front panel.
"""
import sys, os; sys.path.insert(0, os.path.dirname(os.path.abspath(__file__))); import r5paths  # noqa: E401,F401
import numpy as np
from slicer import section, raster, rotx
import geom5 as g

R = 0.25
ZS = np.arange(30.125, 75.0, R)


def build():
    try:
        d = np.load(f'stack5{g.SFX}.npz'); return {k: d[k] for k in d.files}
    except Exception:
        pass
    xs, ys = g.grid(R); X, Y = np.meshgrid(xs, ys)
    parts = g.under_parts(); c = g.tube_centreline()
    arms = {a: rotx(g.P['trigger'], a) for a in (0, 7)}
    S = np.zeros((len(ZS), len(ys), len(xs)), bool); A0 = np.zeros_like(S); A7 = np.zeros_like(S)
    for k, z in enumerate(ZS):
        s = g.boxmask(g.IDX[2]['box'], z, R) | g.boxmask(g.IDX[4]['box'], z, R)
        for n in g.ABOVE + ['retainer']: s |= raster(section(g.P[n], z), *g.W, R)[0]
        for n, b in parts:
            if n == 'Feed-Trigger_Retainer v2': continue
            s |= raster(b.section(z), *g.W, R)[0]
        s |= g.tube_dist(X, Y, np.full(X.shape, z), c) <= g.TUBE_OD / 2
        S[k] = s
        A0[k] = raster(section(arms[0], z), *g.W, R)[0]; A7[k] = raster(section(arms[7], z), *g.W, R)[0]
        if k % 30 == 0: print('stack layer', k, round(z, 2), flush=True)
    np.savez_compressed(f'stack5{g.SFX}.npz', S=S, A0=A0, A7=A7, xs=xs, ys=ys, zs=ZS)
    return dict(S=S, A0=A0, A7=A7, xs=xs, ys=ys, zs=ZS)


if __name__ == '__main__':
    d = build(); print({k: v.shape for k, v in d.items()})
