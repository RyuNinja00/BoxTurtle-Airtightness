import sys, os; sys.path.insert(0, os.path.dirname(os.path.abspath(__file__))); from paths import *
import numpy as np, sys

from asm import E, T, R, N, cp, ax, solids_of_pd, instances
from bigstep import dirv
def edge_poly(ec):
    s = E[ec]; r = R(s); v1, v2, cur = r[0], r[1], r[2]
    p1 = cp(E, R(E[v1])[0]); p2 = cp(E, R(E[v2])[0])
    t = T[cur]
    if t == 'SURFACE_CURVE' or t == 'SEAM_CURVE': cur = R(E[cur])[0]; t = T[cur]
    if t == 'CIRCLE':
        o, M = ax(E, R(E[cur])[0]); rad = N(E[cur].split(',')[-1])[0]
        def ang(p): q = M.T @ (p - o); return np.arctan2(q[1], q[0])
        a1, a2 = ang(p1), ang(p2)
        sense = '.T.' in s.split(',')[-1]
        if np.allclose(p1, p2): a2 = a1 + 2 * np.pi
        if a2 <= a1: a2 += 2 * np.pi
        ts = np.linspace(a1, a2, 24)
        pts = np.array([o + M @ np.array([rad * np.cos(a), rad * np.sin(a), 0]) for a in ts])
        return pts if sense else pts  # orientation irrelevant for crossings
    return np.array([p1, p2])
def faces_of(solid):
    seen = set(); st = [solid]; faces = []
    while st:
        i = st.pop()
        if i in seen: continue
        seen.add(i)
        if T[i] == 'ADVANCED_FACE': faces.append(i); continue
        if T[i] in ('BREP_WITH_VOIDS', 'MANIFOLD_SOLID_BREP', 'CLOSED_SHELL', 'ORIENTED_CLOSED_SHELL'): st += R(E[i])
    return faces
def face_loops(f):
    out = []
    for b in R(E[f])[:-1]:
        if T.get(b) not in ('FACE_BOUND', 'FACE_OUTER_BOUND'): continue
        loop = R(E[b])[0]; polys = []
        for oe in R(E[loop]):
            ec = R(E[oe])[-1]; polys.append(edge_poly(ec))
        out.append(polys)
    return out
class Brep:
    def __init__(self, pd, Rm, t):
        self.faces = []
        for s in solids_of_pd(pd):
            for f in faces_of(s):
                loops = [[P @ Rm.T + t for P in L] for L in face_loops(f)]
                self.faces.append(loops)
    def section(self, z):
        segs = []
        for loops in self.faces:
            pts = []
            for L in loops:
                for P in L:
                    d = P[:, 2] - z
                    for i in range(len(P) - 1):
                        if (d[i] > 0) != (d[i + 1] > 0):
                            u = d[i] / (d[i] - d[i + 1]); pts.append(P[i, :2] + u * (P[i + 1, :2] - P[i, :2]))
            if len(pts) < 2: continue
            pts = np.array(pts)
            # order along principal direction and pair
            c = pts - pts.mean(0); w = np.linalg.svd(c, full_matrices=False)[2][0]
            o = np.argsort(c @ w); pts = pts[o]
            for a, b in zip(pts[0::2], pts[1::2]): segs.append([a, b])
        return np.array(segs).reshape(-1, 2, 2)
