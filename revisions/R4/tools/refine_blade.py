"""Refine a BT-S10 voxel blade into a smooth lofted solid with chamfered edges.

Input : blade_vol_c{N}.pkl (per-X-slice YZ masks at 0.2 mm, from blade_build.py)
Output: BT-S10_c{N}_refined_{assembly,print}.stl and blade_ref_c{N}.pkl (station polygons)

Steps per X station:
  1. conservative mask = AND of the slice and its neighbours (no intrusion between stations)
  2. remove slivers thinner than SLIVER mm (morphological opening), keep the main body
  3. contour (contourpy), Douglas-Peucker simplify, chamfer convex corners by CH_PROFILE mm
     (material is only ever removed, so clearances can only grow)
  4. resample to N points, align start index to the previous station
Ends: 45 deg chamfer CH_END mm (end station eroded by CH_END, full profile CH_END inboard).
Loft consecutive stations with quads, ear-clip the end caps -> watertight manifold mesh.
"""
import sys, os; sys.path.insert(0, os.path.dirname(os.path.abspath(__file__))); from paths import *
import pickle, numpy as np
from scipy import ndimage
import contourpy
from vox2stl import write_stl
from steppts import mesh_report

TAG = os.environ.get('BLADE_TAG', '_c3')
SLIVER = float(os.environ.get('SLIVER', '0.4'))        # mm, thinnest feature kept (about one 0.4 mm extrusion)
CH_PROFILE = float(os.environ.get('CH_PROFILE', '0.4'))  # mm, convex profile-corner chamfer
CH_END = float(os.environ.get('CH_END', '0.5'))          # mm, 45 deg chamfer on the two X-end faces
NPTS = int(os.environ.get('NPTS', '120'))
RS = 0.2
ARM_CLEAR = float(os.environ.get('ARM_CLEAR', '0.6'))   # mm, TRUE edge-to-edge clearance to the arm swept 0-8 deg
FIX_RELIEF = float(os.environ.get('FIX_RELIEF', '0.2'))  # mm, TRUE gap to fixed parts (drop-in fit)
D = pickle.load(open('blade_vol_c2.pkl', 'rb')); XSB = list(D['XSB']); yy, zz = D['yy'], D['zz']; XW = D['XW']
from profile import static_yz, arm_yz
def fields(x0):
    f = f'fields2_{x0:.2f}.npz'
    if os.path.exists(f): z = np.load(f); return z['w'], z['s']
    w = np.zeros(D['vol'][x0].shape, bool)
    for a in np.arange(0, 8.001, 0.25): w |= arm_yz(x0, a)
    s = np.zeros_like(w)
    for xs_ in np.arange(x0 - 0.4, x0 + 0.401, 0.1):   # fixed parts sampled across the slab and neighbours
        s |= static_yz(round(float(xs_), 3))
    np.savez_compressed(f, w=w, s=s); return w, s
masks = []
for x in XSB:
    w, s = fields(x)
    # pixel centres: part edge = centre + 0.1 (contour at half pixel), arm/fixed edge = their centre + 0.1
    da = ndimage.distance_transform_edt(~w) * RS; ds = ndimage.distance_transform_edt(~s) * RS
    masks.append(D['vol'][x] & (da >= ARM_CLEAR + 2 * RS / 2 + 1e-6) & (ds >= FIX_RELIEF + 2 * RS / 2 + 1e-6))

def clean(m):
    r = max(1, int(round(SLIVER / 2 / RS)))
    st = ndimage.generate_binary_structure(2, 1)
    m = ndimage.binary_opening(m, structure=st, iterations=r)
    lab, n = ndimage.label(m)
    if n: m = lab == (1 + int(np.argmax(ndimage.sum(m, lab, range(1, n + 1)))))
    return ndimage.binary_fill_holes(m)

def contour(m):
    f = np.pad(m.astype(float), 1)
    g = contourpy.contour_generator(z=ndimage.gaussian_filter(f, 0.0) if False else f)
    lines = g.lines(0.5)
    L = max(lines, key=len)
    jj, ii = L[:, 0] - 1, L[:, 1] - 1           # contourpy: x=col, y=row
    pts = np.c_[yy[0] + jj * RS, zz[0] + ii * RS]
    if np.allclose(pts[0], pts[-1]): pts = pts[:-1]
    return pts

def cross2(a, b): return a[..., 0] * b[..., 1] - a[..., 1] * b[..., 0]
def area(P): x, y = P[:, 0], P[:, 1]; return 0.5 * (np.dot(x, np.roll(y, -1)) - np.dot(y, np.roll(x, -1)))

def dp(P, tol):
    def rec(a, b, idx):
        A, B = P[a], P[b % len(P)]; seg = P[a + 1:b] if b <= len(P) else np.r_[P[a + 1:], P[:b % len(P)]]
        if len(seg) == 0: return [a]
        d = np.abs(cross2(B - A, seg - A)) / (np.linalg.norm(B - A) + 1e-12)
        k = int(np.argmax(d))
        if d[k] > tol: m = a + 1 + k; return rec(a, m, idx) + rec(m, b, idx)
        return [a]
    i0 = int(np.argmax(P[:, 1])); i1 = (i0 + len(P) // 2)
    Q = np.r_[P[i0:], P[:i0]]; P = Q
    keep = rec(0, len(P) // 2, None) + rec(len(P) // 2, len(P), None)
    return P[sorted(set(keep))]

def chamfer(P, c):
    """cut convex corners (CCW polygon) by c along both edges; concave corners untouched"""
    out = []; n = len(P)
    for i in range(n):
        a, b, d = P[i - 1], P[i], P[(i + 1) % n]
        u = b - a; v = d - b; lu, lv = np.linalg.norm(u), np.linalg.norm(v)
        turn = cross2(u, v)
        ang = np.degrees(np.arccos(np.clip(np.dot(u, v) / (lu * lv + 1e-12), -1, 1)))
        if turn > 0 and ang > 25 and lu > 1e-6 and lv > 1e-6:   # convex for CCW
            cc = min(c, 0.4 * lu, 0.4 * lv)
            out += [b - u / lu * cc, b + v / lv * cc]
        else: out.append(b)
    return np.array(out)

def resample(P, n):
    Q = np.r_[P, P[:1]]; s = np.r_[0, np.cumsum(np.linalg.norm(np.diff(Q, axis=0), axis=1))]
    t = np.linspace(0, s[-1], n, endpoint=False)
    return np.c_[np.interp(t, s, Q[:, 0]), np.interp(t, s, Q[:, 1])]

def profile(m):
    P = contour(m)
    if area(P) < 0: P = P[::-1]
    P = dp(P, 0.06)
    if area(P) < 0: P = P[::-1]
    P = chamfer(P, CH_PROFILE)
    return P

def erode_mm(m, mm):
    dt = ndimage.distance_transform_edt(m) * RS
    return clean(dt > mm)

# conservative per-slice masks
cons = []
for i in range(len(masks)):
    m = masks[i].copy()
    for j in (i - 1, i + 1):
        if 0 <= j < len(masks): m &= masks[j]
    cons.append(clean(m))
x_lo, x_hi = XSB[0] - XW / 2, XSB[-1] + XW / 2
stations = [(x_lo, erode_mm(cons[0], CH_END)), (x_lo + CH_END, cons[0])]
for x, m in zip(XSB, cons):
    if x_lo + CH_END + 0.15 < x < x_hi - CH_END - 0.15: stations.append((x, m))
stations += [(x_hi - CH_END, cons[-1]), (x_hi, erode_mm(cons[-1], CH_END))]

rings = []
for x, m in stations:
    R = profile(m)                                  # simplified, chamfered, CCW polygon (crisp corners kept)
    if rings:                                       # start at the vertex nearest the previous ring's start
        k = int(np.argmin(np.sum((R - rings[-1][1][0]) ** 2, 1))); R = np.roll(R, -k, 0)
    else:
        k = int(np.argmax(R[:, 1] * 10 - R[:, 0])); R = np.roll(R, -k, 0)
    rings.append((x, R))

def ring3(x, R): return np.c_[np.full(len(R), x), R]
def stitch(x0, A, x1, B):
    """greedy shortest-diagonal stitching (Christiansen) between two closed contours"""
    A3, B3 = ring3(x0, A), ring3(x1, B); na, nb = len(A), len(B); i = j = 0; out = []
    while i < na or j < nb:
        ia, ia1 = i % na, (i + 1) % na; jb, jb1 = j % nb, (j + 1) % nb
        if i >= na: adv_a = False
        elif j >= nb: adv_a = True
        else: adv_a = np.linalg.norm(A3[ia1] - B3[jb]) <= np.linalg.norm(A3[ia] - B3[jb1])
        if adv_a: out.append([A3[ia], A3[ia1], B3[jb]]); i += 1
        else: out.append([A3[ia], B3[jb1], B3[jb]]); j += 1
    return out
tris = []
for (x0, A), (x1, B) in zip(rings[:-1], rings[1:]):
    tris += stitch(x0, A, x1, B)

def earclip(P):
    idx = list(range(len(P))); T = []
    def inside(p, a, b, c):
        d1 = cross2(b - a, p - a); d2 = cross2(c - b, p - b); d3 = cross2(a - c, p - c)
        return (d1 >= 0) & (d2 >= 0) & (d3 >= 0)
    guard = 0
    while len(idx) > 3 and guard < 100000:
        guard += 1; n = len(idx); found = False
        for k in range(n):
            ia, ib, ic = idx[k - 1], idx[k], idx[(k + 1) % n]
            a, b, c = P[ia], P[ib], P[ic]
            if cross2(b - a, c - b) <= 1e-12: continue
            others = [P[t] for t in idx if t not in (ia, ib, ic)]
            if others and inside(np.array(others), a, b, c).any(): continue
            T.append((ia, ib, ic)); idx.pop(k); found = True; break
        if not found: raise RuntimeError('ear clipping failed')
    T.append(tuple(idx)); return T
for (x, R), flip in ((rings[0], True), (rings[-1], False)):
    R3 = ring3(x, R)
    for a, b, c in earclip(R):
        tris.append([R3[a], R3[c], R3[b]] if flip else [R3[a], R3[b], R3[c]])
T = np.array(tris, float)
vol = np.einsum('ij,ij->i', T[:, 0], np.cross(T[:, 1], T[:, 2])).sum() / 6
assert vol > 0, 'mesh orientation inverted'
expected = sum(0.5 * (abs(area(a)) + abs(area(b))) * (x1 - x0) for (x0, a), (x1, b) in zip(rings[:-1], rings[1:]))
print(f'signed volume {vol:.1f} mm3 vs trapezoid estimate {expected:.1f} mm3')
write_stl(f'BT-S10{TAG}_refined_assembly.stl', T, f'BT-S10{TAG} refined (R2 assembly coords)')
Pp = T[..., [1, 2, 0]].copy(); Pp -= Pp.reshape(-1, 3).min(0)
write_stl(f'BT-S10{TAG}_refined_print.stl', Pp, f'BT-S10{TAG} refined, print orientation')
pickle.dump(dict(rings=rings, stations=[s[0] for s in stations]), open(f'blade_ref{TAG}.pkl', 'wb'))
print(TAG, 'stations', len(rings), mesh_report(T))
