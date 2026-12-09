"""Extract the lane-1 parts that hang below the tray (and the front panel) from the full V1 STEP.

Writes under_faces.pkl: [(name, brep_faces)] and tube_pts.pkl (lane-1 'Spooler Bowden Tubes' solid
points in R2 coordinates). The spooler tube is one product holding four solids (one per lane), so a
per-product bounding-box filter misses it; here each solid is taken separately.
"""
import sys, os; sys.path.insert(0, os.path.dirname(os.path.abspath(__file__))); import r5paths  # noqa: E401,F401
import pickle, numpy as np
from brepsec import Brep
from asm import E, T, R, instances, solids_of_pd
from bigstep import cp
from paths import V1STEP

NAMES = ['Wire_Section_One', 'Feed-Trigger_Retainer v2', 'D2F_Bottom^D2F-L_Straight', 'D2F_Top^D2F-L_Straight',
         'D2F_Hinge^D2F-L_Straight', 'D2F_Button^D2F-L_Straight', 'D2F_Pin^D2F-L_Straight', 'M3 Washer', 'M3x8 SHCS',
         'M2x10 STS v1', 'M3 Threaded Insert', 'Seal Retainer (1)', 'Grab Ring (1)', '6x3 Magnet', '6x3 Magnet (1)',
         'Hex_Front v2', 'extruder_housing_x4', 'motor_plate_x4', 'Tensioner', '[a]_guidler_x4']


def main():
    name2pd = pickle.load(open(str(V1STEP / 'name2pd.pkl'), 'rb'))
    found = []
    for nm in NAMES:
        for pd in name2pd.get(nm, []):
            if not solids_of_pd(pd): continue
            for Rm, t, path in instances(pd, 0):
                b = Brep(pd, Rm, t)
                pts = np.vstack([P for loops in b.faces for L in loops for P in L])
                lo, hi = pts.min(0), pts.max(0)
                if hi[0] > -12 and lo[0] < 62 and hi[1] > 150 and lo[1] < 245 and lo[2] < 66 and hi[2] > 0:
                    print(nm.ljust(28), np.round(lo, 1), np.round(hi, 1)); found.append((nm, b.faces))
    pickle.dump(found, open('under_faces.pkl', 'wb'))
    # lane-1 PTFE tube (tray collet -> extruder inlet collet): every point of the solid's entities
    pd = name2pd['Spooler Bowden Tubes'][0]
    (Rm, t, _), = instances(pd, 0)
    best = None
    for s in solids_of_pd(pd):
        seen, st, pts = set(), [s], []
        while st:
            i = st.pop()
            if i in seen or i not in E: continue
            seen.add(i)
            if T.get(i) == 'CARTESIAN_POINT': pts.append(cp(E, i)); continue
            if T.get(i) in ('DIRECTION', 'VECTOR'): continue
            st += R(E[i])
        G = np.array(pts) @ Rm.T + t
        if -10 < G[:, 0].mean() < 40: best = G
    pickle.dump(best, open('tube_pts.pkl', 'wb'))
    print('tube points', len(best), np.round(best.min(0), 1), np.round(best.max(0), 1))


if __name__ == '__main__':
    main()
