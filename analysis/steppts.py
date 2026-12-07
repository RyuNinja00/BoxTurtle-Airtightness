import re, numpy as np, sys
PT = re.compile(r"CARTESIAN_POINT\s*\(\s*'[^']*'\s*,\s*\(\s*([-\d.eE+]+)\s*,\s*([-\d.eE+]+)\s*,\s*([-\d.eE+]+)\s*\)")
def points(path):
    txt = open(path, errors='ignore').read()
    return np.array([[float(a), float(b), float(c)] for a, b, c in PT.findall(txt)])
def stl(path):
    d = open(path, 'rb').read()
    n = int.from_bytes(d[80:84], 'little')
    if len(d) == 84 + 50 * n:
        a = np.frombuffer(d[84:], dtype=np.dtype([('n', '<f4', 3), ('v', '<f4', (3, 3)), ('a', '<u2')]))
        return a['v'].astype(float)
    tri = []; cur = []
    for line in d.decode(errors='ignore').splitlines():
        s = line.split()
        if s and s[0] == 'vertex':
            cur.append([float(x) for x in s[1:4]])
            if len(cur) == 3: tri.append(cur); cur = []
    return np.array(tri)
def mesh_report(tris):
    v = tris.reshape(-1, 3); q = np.round(v, 5)
    uniq, inv = np.unique(q, axis=0, return_inverse=True); f = inv.reshape(-1, 3)
    e = np.sort(np.concatenate([f[:, [0, 1]], f[:, [1, 2]], f[:, [2, 0]]]), axis=1)
    _, cnt = np.unique(e, axis=0, return_counts=True)
    vol = np.einsum('ij,ij->i', tris[:, 0], np.cross(tris[:, 1], tris[:, 2])).sum() / 6
    return dict(tris=len(tris), extents=np.round(v.max(0) - v.min(0), 3).tolist(), min=np.round(v.min(0), 3).tolist(),
                watertight=bool((cnt == 2).all()), volume=round(abs(vol), 2))
