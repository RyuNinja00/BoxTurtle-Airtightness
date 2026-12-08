import sys, os; sys.path.insert(0, os.path.dirname(os.path.abspath(__file__))); from paths import *
import sys;  from openarea import *
from scipy import ndimage
import openarea as oa
R2 = 0.5
Wc = (-6, 40, 170, 240)
xs2 = np.arange(Wc[0] + R2 / 2, Wc[1], R2); ys2 = np.arange(Wc[2] + R2 / 2, Wc[3], R2)
zs2 = np.arange(40.25, 100, R2)
XX2, YY2 = np.meshgrid(xs2, ys2)
rail = idx[4]['box']; skirt = idx[30]['box']
def bm(b, z): 
    if not (b[2] <= z <= b[5]): return np.zeros(XX2.shape, bool)
    return (XX2 > b[0]) & (XX2 < b[3]) & (YY2 > b[1]) & (YY2 < b[4])
c = (oa.collet[:2] + oa.collet[3:5]) / 2; cr = (oa.collet[3] - oa.collet[0]) / 2
def solid_stack(ang):
    T = rotx(P['trigger'], ang); S = np.zeros((len(zs2), len(ys2), len(xs2)), bool)
    parts = {n: P[n] for n in blockers}; parts['trigger'] = T
    for k, z in enumerate(zs2):
        s = bm(rail, z) | bm(skirt, z)
        if oa.collet[2] <= z <= oa.collet[5]: s |= (XX2 - c[0]) ** 2 + (YY2 - c[1]) ** 2 <= cr * cr
        for n, t in parts.items(): s |= raster(section(t, z), *Wc, R2)[0]
        S[k] = s
    return S
def analyse(ang):
    S = solid_stack(ang); air = ~S
    lab, n = ndimage.label(air)
    bay = set(np.unique(lab[0][air[0]])); top = set(np.unique(lab[-1][air[-1]]))
    # chamber = anything above tray top skin outside the respooler pocket also counts: seed at Z=67 outside pocket X<-4.5
    k67 = np.searchsorted(zs2, 67.0)
    side = lab[k67][:, xs2 < -4.6]; top |= set(np.unique(side[side > 0]))
    shared = (bay & top) - {0}
    comp = np.isin(lab, list(shared))
    return S, comp, shared
if __name__ == '__main__':
    for ang in [0, 4, 8, 12]:
        S, comp, shared = analyse(ang)
        prof = [(z, comp[k].sum() * R2 * R2) for k, z in enumerate(zs2) if 56 < z < 72]
        zmin, amin = min(prof, key=lambda p: p[1])
        print(f'{ang:+3d} deg: bay-chamber connected={bool(shared)}; narrowest connected cross-section {amin:.0f} mm2 at Z {zmin}')
        print('      area by Z:', ' '.join(f'{z:.1f}:{a:.0f}' for z, a in prof[::2]))
