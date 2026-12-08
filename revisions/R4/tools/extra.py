import sys, os; sys.path.insert(0, os.path.dirname(os.path.abspath(__file__))); from paths import *
import sys, pickle, numpy as np
from brepsec import *
name2pd = pickle.load(open(str(V1STEP/'name2pd.pkl'), 'rb'))
def lane1(nm):
    out = []
    for pd in name2pd.get(nm, []):
        if not solids_of_pd(pd): continue
        for Rm, t, path in instances(pd, 0):
            V = None
            b = Brep(pd, Rm, t)
            pts = np.vstack([P for loops in b.faces for L in loops for P in L])
            if pts[:, 0].min() > -35 and pts[:, 0].max() < 65 and pts[:, 1].min() > 150:
                out.append((nm, b, pts.min(0), pts.max(0)))
    return out
if __name__ == '__main__':
    names = ['Lightbox v5', 'LED_Retainer', '[c]_led_diffuser_x4', 'rgbw_led_pcb', 'Depressor', '[a]_feeder_x4', '4x3 Bowden 50mm',
             'helical_gear_30_teeth_x4', 'helical_gear_15_teeth_x4', 'gear_30_spacer_x4', 'MR148ZZ', '8x80mm shaft', 'Collet Body (1)', 'Plunger (1)', 'ZIP TIE v1']
    found = []
    for nm in names:
        r = lane1(nm)
        for x in r: print(nm.ljust(26), np.round(x[2], 1), np.round(x[3], 1))
        found += r
    pickle.dump([(n, b.faces) for n, b, _, _ in found], open('extra_faces.pkl', 'wb'))
