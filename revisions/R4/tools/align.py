import sys, os; sys.path.insert(0, os.path.dirname(os.path.abspath(__file__))); from paths import *
import itertools, numpy as np, sys, json

from steppts import stl
from stepgeo import load, pt
from scipy.spatial import cKDTree
def rotations():
    for p in itertools.permutations(range(3)):
        for s in itertools.product([1, -1], repeat=3):
            R = np.zeros((3, 3))
            for i in range(3): R[i, p[i]] = s[i]
            if np.linalg.det(R) > 0: yield R
def vertex_points(path):
    E = load(path)
    return np.array([pt(E, int(a.split('#')[1].split(')')[0].strip().rstrip(','))) if False else pt(E, int(__import__('re').findall(r'#(\d+)', a)[0]))
                     for i, (t, a) in E.items() if t == 'VERTEX_POINT'])
def align(stl_path, step_path, box):
    tris = stl(stl_path); V = tris.reshape(-1, 3)
    P = vertex_points(step_path); box = np.array(box)
    best = None
    for R in rotations():
        W = V @ R.T
        ext = W.max(0) - W.min(0)
        if np.abs(ext - (box[3:] - box[:3])).max() > 1.0: continue
        t = box[:3] - W.min(0); W = W + t
        tree = cKDTree(W); d, _ = tree.query(P)
        # refine translation by median residual of close matches
        sc = np.median(d)
        if best is None or sc < best[0]: best = (sc, R, t, np.mean(d < 0.05))
    sc, R, t, frac = best
    return dict(R=R, t=t, score=sc, frac_exact=frac, tris=tris @ R.T + t)
