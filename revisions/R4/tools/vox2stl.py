import sys, os; sys.path.insert(0, os.path.dirname(os.path.abspath(__file__))); from paths import *
import numpy as np
def voxels_to_tris(V, x0, y0, z0, dx, dy, dz):
    """V[i,j,k] over (x,y,z) -> watertight surface triangles of the voxel union (outward normals)"""
    V = np.pad(V, 1); tris = []
    for ax in range(3):
        for sgn in (1, -1):
            a = V; b = np.roll(V, -sgn, axis=ax)
            face = a & ~b
            idx = np.argwhere(face)
            if not len(idx): continue
            idx = idx - 1
            o = np.array([x0, y0, z0], float); d = np.array([dx, dy, dz], float)
            lo = o + idx * d
            # face plane at +d (sgn=1) or at 0 (sgn=-1) along ax
            base = lo.copy(); base[:, ax] += d[ax] if sgn == 1 else 0
            u = (ax + 1) % 3; v = (ax + 2) % 3
            du = np.zeros(3); du[u] = d[u]; dv = np.zeros(3); dv[v] = d[v]
            p0 = base; p1 = base + du; p2 = base + du + dv; p3 = base + dv
            if sgn == 1: t1 = np.stack([p0, p1, p2], 1); t2 = np.stack([p0, p2, p3], 1)
            else: t1 = np.stack([p0, p2, p1], 1); t2 = np.stack([p0, p3, p2], 1)
            tris += [t1, t2]
    return np.concatenate(tris)
def write_stl(path, tris, name='part'):
    n = np.cross(tris[:, 1] - tris[:, 0], tris[:, 2] - tris[:, 0]); n /= np.linalg.norm(n, axis=1, keepdims=True) + 1e-12
    rec = np.zeros(len(tris), dtype=np.dtype([('n', '<f4', 3), ('v', '<f4', (3, 3)), ('a', '<u2')]))
    rec['n'] = n; rec['v'] = tris
    with open(path, 'wb') as f:
        f.write(name.encode()[:80].ljust(80, b' ')); f.write(np.uint32(len(tris)).tobytes()); f.write(rec.tobytes())
