import sys, os; sys.path.insert(0, os.path.dirname(os.path.abspath(__file__))); from paths import *
import numpy as np
def section(tris, z):
    """segments (N,2,2) of mesh cut by plane Z=z"""
    v = tris[:, :, 2] - z
    s = np.sign(v); s[s == 0] = 1e-9
    m = ~((s > 0).all(1) | (s < 0).all(1)); T = tris[m]; d = v[m]
    segs = []
    for a, b, c in [(0, 1, 2), (1, 2, 0), (2, 0, 1)]:
        pass
    out = []
    for tri, dv in zip(T, d):
        pts = []
        for i, j in [(0, 1), (1, 2), (2, 0)]:
            if (dv[i] > 0) != (dv[j] > 0):
                t = dv[i] / (dv[i] - dv[j]); pts.append(tri[i, :2] + t * (tri[j, :2] - tri[i, :2]))
        if len(pts) == 2: out.append(pts)
    return np.array(out).reshape(-1, 2, 2)
def raster(segs, x0, x1, y0, y1, res=0.1):
    """even-odd fill of closed section -> boolean grid [ny, nx] (True = inside solid)"""
    xs = np.arange(x0 + res / 2, x1, res); ys = np.arange(y0 + res / 2, y1, res)
    G = np.zeros((len(ys), len(xs)), bool)
    if len(segs) == 0: return G, xs, ys
    a, b = segs[:, 0], segs[:, 1]
    for k, y in enumerate(ys):
        m = (a[:, 1] > y) != (b[:, 1] > y)
        if not m.any(): continue
        A, B = a[m], b[m]
        x = A[:, 0] + (y - A[:, 1]) * (B[:, 0] - A[:, 0]) / (B[:, 1] - A[:, 1])
        x = np.sort(x)
        for xa, xb in zip(x[0::2], x[1::2]):
            G[k, (xs >= xa) & (xs <= xb)] = True
    return G, xs, ys
def rotx(tris, ang_deg, cy=212.861, cz=101.392):
    a = np.radians(ang_deg); c, s = np.cos(a), np.sin(a)
    T = tris.copy(); y = T[..., 1] - cy; z = T[..., 2] - cz
    T[..., 1] = cy + c * y - s * z; T[..., 2] = cz + s * y + c * z
    return T
