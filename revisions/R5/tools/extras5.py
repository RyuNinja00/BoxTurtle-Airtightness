"""Lane-specific parts that are not the same in every lane, in lane-local V1 coordinates (lane k
shifted by -90*(k-1) in X), for geom5/stack5/hood5 runs with R5_LANE=k.

  python3 -I extras5.py v1    (R4_BUILD = V1 STEP cache)   -> AFC-Lite board + TMC2209 drivers, lane 4
  python3 -I extras5.py bte   (R4_BUILD = BTE STEP cache)  -> enclosure skirt mounts, any lane they reach

The enclosure STEP (BTE V1.0) holds the BoxTurtle turned 180 deg about Z through X 150, Y 120; its parts are
turned back into the V1 frame here. Output: $R5_BUILD/lane_extras_<src>.pkl = {lane: [(name, faces)]}.
"""
import sys, os, pickle
import numpy as np
HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
src = sys.argv[1]
out_dir = os.environ.get('R5_BUILD')
import r5paths  # noqa: E402,F401  (chdirs to the R5 build dir)
import asm  # noqa: E402
from brepsec import Brep  # noqa: E402

names = {pd: asm.prod_name.get(asm.pd2prod.get(pd)) for pd in asm.pd2prod}
AFC = ('Board', 'TMC2209', '8 Pin Header', 'PCB', 'SOLID', 'COMPOUND', 'M3x8 SHCS v1')
res = {1: [], 2: [], 3: [], 4: []}
T = np.diag([-1., -1., 1.]); OFF = np.array([300., 240., 0.])
for pd, n in names.items():
    if not n: continue
    want = (src == 'v1' and n.startswith(AFC)) or (src == 'bte' and n.startswith('skirt_mount'))
    if not want or not asm.solids_of_pd(pd): continue
    for Rm, t, path in asm.instances(pd, 0):
        if src == 'bte':
            if 'BT_Simple v2' in '/'.join(map(str, path)): continue
            Rm, t = T @ Rm, T @ t + OFF
        b = Brep(pd, Rm, t)
        pts = np.vstack([P for loops in b.faces for L in loops for P in L])
        lo, hi = pts.min(0), pts.max(0)
        for k in range(1, 5):
            dx = 90.0 * (k - 1)
            # hood zone of lane k (with margin)
            if hi[0] > dx - 12 and lo[0] < dx + 62 and hi[1] > 166 and lo[1] < 241 and lo[2] < 72 and hi[2] > 20:
                sh = [[[np.asarray(P) - [dx, 0, 0] for P in L] for L in loops] for loops in b.faces]
                res[k].append((n, sh))
for k, v in res.items():
    print('lane', k, sorted({n for n, _ in v}))
pickle.dump(res, open(f'lane_extras_{src}.pkl', 'wb'))
