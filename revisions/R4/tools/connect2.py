import sys, os; sys.path.insert(0, os.path.dirname(os.path.abspath(__file__))); from paths import *
import sys, pickle, numpy as np

from slicer import raster, section, rotx
from scipy import ndimage
import json
P = pickle.load(open('aligned.pkl', 'rb'))
EX = pickle.load(open('extra_faces.pkl', 'rb'))
class FB:
    def __init__(self, faces): self.faces = faces
    section = __import__('brepsec').Brep.section
extras = [(n, FB(f)) for n, f in EX]
idx = {e['id']: e for e in json.load(open(str(REPO)+'/revisions/R2/reference/reference_index.json'))}
R2 = 0.5; Wc = (-6, 40, 170, 240)
xs2 = np.arange(Wc[0] + R2 / 2, Wc[1], R2); ys2 = np.arange(Wc[2] + R2 / 2, Wc[3], R2); zs2 = np.arange(40.25, 125, R2)
XX2, YY2 = np.meshgrid(xs2, ys2)
def bm(b, z):
    if not (b[2] <= z <= b[5]): return np.zeros(XX2.shape, bool)
    return (XX2 > b[0]) & (XX2 < b[3]) & (YY2 > b[1]) & (YY2 < b[4])
STAT = ['tray', 'frame_left', 'frame_right', 'motor_mount', 'gearbox_cover', 'retainer']
_static = None
def static_stack():
    global _static
    if _static is not None: return _static
    try: _static = np.load('static_stack.npy'); return _static
    except Exception: pass
    S = np.zeros((len(zs2), len(ys2), len(xs2)), bool)
    for k, z in enumerate(zs2):
        s = bm(idx[4]['box'], z) | bm(idx[30]['box'], z) | bm(idx[20]['box'], z) | bm(idx[21]['box'], z)
        for n in STAT: s |= raster(section(P[n], z), *Wc, R2)[0]
        for n, b in extras: s |= raster(b.section(z), *Wc, R2)[0]
        S[k] = s
    np.save('static_stack.npy', S); _static = S; return S
def trigger_stack(ang):
    Tt = rotx(P['trigger'], ang)
    return np.array([raster(section(Tt, z), *Wc, R2)[0] for z in zs2])
def through_cells(S, kz):
    air = ~S
    below = air[:kz + 1]; lb, _ = ndimage.label(below); bay = set(np.unique(lb[0][below[0]])) - {0}
    above = air[kz:]; la, _ = ndimage.label(above)
    k67 = max(0, np.searchsorted(zs2, 67.0) - kz)
    side = la[k67:][:, :, (xs2 < -4.6) | (xs2 > 35.5)]
    top = (set(np.unique(la[-1][above[-1]])) | set(np.unique(side[side > 0]))) - {0}
    return np.isin(lb[-1], list(bay)) & np.isin(la[0], list(top))
def min_through(S, z0=58, z1=100):
    best = None
    for kz in range(np.searchsorted(zs2, z0), np.searchsorted(zs2, z1)):
        m = through_cells(S, kz); a = m.sum() * R2 * R2
        if best is None or a < best[0]: best = (a, zs2[kz], m)
    return best
if __name__ == '__main__':
    St = static_stack()
    for ang in [0, 4, 8, 12]:
        S = St | trigger_stack(ang)
        a, z, m = min_through(S)
        print(f'{ang:+3d} deg: narrowest bay-to-chamber cross-section {a:.0f} mm2 at Z {z}')
