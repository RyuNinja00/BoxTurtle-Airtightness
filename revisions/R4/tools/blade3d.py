import sys, os; sys.path.insert(0, os.path.dirname(os.path.abspath(__file__))); from paths import *
import sys, pickle; 
import numpy as np
from scipy import ndimage
from profile import static_yz, arm_yz, yy, zz, RS
XS = np.arange(7.55, 22.5, 0.5)
def blade_slices(c_px=3, zlo=95.0, zhi=113.3):
    out = {}
    for x0 in XS:
        s = static_yz(x0); w = np.zeros_like(s); a0 = arm_yz(x0, 0.0)
        for a in np.arange(0, 8.01, 0.5): w |= arm_yz(x0, a)
        keep = ndimage.binary_dilation(w, iterations=c_px)
        block = s | ndimage.binary_dilation(a0, iterations=1)
        vis = (np.cumsum(block[::-1], 0) == 0)[::-1]          # visible from above
        F = ~s & ~keep & vis & (zz[:, None] > zlo) & (zz[:, None] < zhi) & (yy[None, :] > 212.9) & (yy[None, :] < 236)
        Pm = np.zeros_like(F)
        for k in range(F.shape[0]):
            if not keep[k].any(): continue
            j = np.nonzero(keep[k])[0].max() + 1
            while j < F.shape[1] and F[k, j]: Pm[k, j] = True; j += 1
        lab, n = ndimage.label(Pm)
        if n: Pm = lab == (1 + int(np.argmax(ndimage.sum(Pm, lab, range(1, n + 1)))))
        out[x0] = (Pm, s)
    return out
if __name__ == '__main__':
    B = blade_slices(); pickle.dump(B, open('blade_slices.pkl', 'wb'))
    for x0, (Pm, s) in list(B.items())[::4]:
        ks = np.nonzero(Pm.any(1))[0]; js = np.nonzero(Pm.any(0))[0]
        print(f'X {x0:5.2f}: area {Pm.sum()*RS*RS:5.1f} mm2  Z {zz[ks.min()]:.1f}-{zz[ks.max()]:.1f}  Y {yy[js.min()]:.1f}-{yy[js.max()]:.1f}' if len(ks) else f'X {x0}: empty')
