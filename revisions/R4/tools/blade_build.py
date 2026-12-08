import sys, os; sys.path.insert(0, os.path.dirname(os.path.abspath(__file__))); from paths import *
import sys, pickle; 
import numpy as np
from scipy import ndimage
from profile import static_yz, arm_yz, yy, zz, RS
import blade3d
XW = 0.4; XSB = np.round(np.arange(7.6, 22.41, XW), 3)      # slice centres -> part spans X 7.4..22.6
C_ARM = int(os.environ.get('BLADE_CLEAR_PX', '3'))   # px of 0.2 mm (3 => 0.6 mm clearance to swept arm)
SADDLE = os.environ.get('BLADE_SADDLE', '1') == '1'
C_LB = 1         # 0.2 mm relief on the lightbox side so it drops in freely
Z_LIP0, Z_LIP1, Y_LIP0, Y_LIP1 = 113.5, 114.9, 218.3, 225.0
def build():
    vol = {}; info = {}
    for x0 in XSB:
        s = static_yz(x0); w = np.zeros_like(s); a0 = arm_yz(x0, 0.0)
        for a in np.arange(0, 8.01, 0.5): w |= arm_yz(x0, a)
        keep = ndimage.binary_dilation(w, iterations=C_ARM)
        sd = ndimage.binary_dilation(s, iterations=C_LB)
        vis = (np.cumsum((s | ndimage.binary_dilation(a0, iterations=1))[::-1], 0) == 0)[::-1]
        F = ~sd & ~keep & vis & (zz[:, None] > 95.0) & (zz[:, None] < 113.4) & (yy[None, :] > 212.9) & (yy[None, :] < 225.0)
        Pm = np.zeros_like(F)
        for k in range(F.shape[0]):
            if not keep[k].any(): continue
            j = np.nonzero(keep[k])[0].max() + 1
            while j < F.shape[1] and F[k, j]: Pm[k, j] = True; j += 1
        lab, n = ndimage.label(Pm)
        if n: Pm = lab == (1 + int(np.argmax(ndimage.sum(Pm, lab, range(1, n + 1)))))
        lip = (zz[:, None] > Z_LIP0) & (zz[:, None] < Z_LIP1) & (yy[None, :] > Y_LIP0) & (yy[None, :] < Y_LIP1) & ~sd & ~keep
        # bridge: make sure lip connects to wedge top
        bridge = (zz[:, None] >= 113.0) & (zz[:, None] <= Z_LIP0 + .2) & (yy[None, :] > Y_LIP0) & (yy[None, :] < Y_LIP1) & ~sd & ~keep
        part = Pm | lip | bridge
        if SADDLE:
            # hook over the lightbox top ridge: material resting on the ridge's outer slope, lowered from above
            vis_lb = (np.cumsum(sd[::-1], 0) == 0)[::-1]
            sad = (zz[:, None] > 110.6) & (zz[:, None] < Z_LIP1) & (yy[None, :] > Y_LIP0) & (yy[None, :] < 227.0) & ~sd & ~keep & vis_lb
            # keep only cells within 1.4 mm above the fixed surface (a thin saddle skin) or in the lip band
            dist_up = np.zeros_like(sd, float)
            below = np.cumsum(sd, 0) > 0
            sad &= below
            lab2, n2 = ndimage.label(part | sad)
            if n2: keepl = np.unique(lab2[part]); sad &= np.isin(lab2, keepl[keepl > 0])
            part = part | sad
        vol[x0] = part; info[x0] = dict(static=s, swept=w, a0=a0)
    return vol, info
if __name__ == '__main__':
    vol, info = build()
    pickle.dump(dict(vol=vol, XSB=XSB, XW=XW, yy=yy, zz=zz), open(os.environ.get('BLADE_OUT', 'blade_vol.pkl'), 'wb'))
    # checks: min clearance to swept arm and to static in each slice
    worst_arm = 1e9; worst_st = 1e9
    for x0, part in vol.items():
        d_arm = ndimage.distance_transform_edt(~info[x0]['swept']) * RS
        d_st = ndimage.distance_transform_edt(~info[x0]['static']) * RS
        if part.any():
            worst_arm = min(worst_arm, d_arm[part].min()); worst_st = min(worst_st, d_st[part].min())
    tot = sum(p.sum() for p in vol.values()) * RS * RS * XW
    print(f'blade volume {tot:.0f} mm3; min distance to swept arm (0-8 deg) {worst_arm:.2f} mm; to fixed parts {worst_st:.2f} mm')
    ks = [np.nonzero(p.any(1))[0] for p in vol.values() if p.any()]
    print('Z range %.1f-%.1f' % (min(zz[k.min()] for k in ks), max(zz[k.max()] for k in ks)))
