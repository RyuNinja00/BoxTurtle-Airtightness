import sys, os; sys.path.insert(0, os.path.dirname(os.path.abspath(__file__))); from paths import *
import sys, pickle; 
import numpy as np
from scipy import ndimage
from slicer import rotx, section, raster
d = pickle.load(open('yz.pkl', 'rb')); yy, zz, stat, swept, per = d['yy'], d['zz'], d['stat'], d['swept'], d['per']
RS = 0.2
def arm_rest_union():
    from profile import arm_yz, XS
    A = np.zeros(stat.shape, bool)
    for x0 in XS: A |= arm_yz(x0, 0.0)
    return A
def visible(block, from_below=True):
    B = block if from_below else block[::-1]
    v = np.cumsum(B, axis=0) == 0
    return v if from_below else v[::-1]
def part_profile(c_px=3, from_below=True, zlo=60, zhi=113.3, extra_clear_px=1):
    A0 = arm_rest_union(); pickle.dump(A0, open('arm_rest_yz.pkl', 'wb'))
    keep = ndimage.binary_dilation(swept, iterations=c_px)
    F = ~stat & ~keep
    vis = visible(stat | ndimage.binary_dilation(A0, iterations=extra_clear_px), from_below)
    Pm = F & vis & (zz[:, None] > zlo) & (zz[:, None] < zhi) & (yy[None, :] > 212.9) & (yy[None, :] < 237.3)
    # front-of-arm component only: per row take run adjacent to keep zone
    out = np.zeros_like(Pm)
    for k in range(Pm.shape[0]):
        if not Pm[k].any() or not keep[k].any(): continue
        j0 = np.nonzero(keep[k])[0].max() + 1
        j = j0
        while j < Pm.shape[1] and Pm[k, j]: out[k, j] = True; j += 1
    lab, n = ndimage.label(out)
    if n: sizes = ndimage.sum(out, lab, range(1, n + 1)); out = lab == (1 + int(np.argmax(sizes)))
    return out
if __name__ == '__main__':
    for fb in (True, False):
        Pm = part_profile(from_below=fb); pickle.dump(Pm, open(f'part_{"below" if fb else "above"}.pkl', 'wb'))
        ks = np.nonzero(Pm.any(1))[0]
        print('from', 'below' if fb else 'above', 'area %.0f mm2' % (Pm.sum() * RS * RS), 'Z %.1f-%.1f' % (zz[ks.min()], zz[ks.max()]))
