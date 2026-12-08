import sys, os; sys.path.insert(0, os.path.dirname(os.path.abspath(__file__))); from paths import *
import pickle, numpy as np
from scipy import ndimage
from vox2stl import voxels_to_tris, write_stl
from steppts import mesh_report
D = pickle.load(open('blade_vol.pkl', 'rb')); XSB, XW, yy, zz = D['XSB'], D['XW'], D['yy'], D['zz']
V = np.stack([D['vol'][x].T for x in XSB], 0)
lab, n = ndimage.label(V); V = lab == (1 + int(np.argmax(ndimage.sum(V, lab, range(1, n + 1)))))
print('connected components', n)
meta = dict(V=V, x0=XSB[0] - XW / 2, y0=yy[0] - 0.1, z0=zz[0] - 0.1, dx=XW, dy=0.2, dz=0.2)
pickle.dump(meta, open('blade_V.pkl', 'wb'))
T = voxels_to_tris(V, meta['x0'], meta['y0'], meta['z0'], XW, 0.2, 0.2)
write_stl('BT-S10_arm_front_blade_ABS_assembly.stl', T, 'BT-S10 arm front blade (R2 assembly coords)')
Pp = T[..., [1, 2, 0]].copy(); Pp -= Pp.reshape(-1, 3).min(0)
write_stl('BT-S10_arm_front_blade_ABS_print.stl', Pp, 'BT-S10 arm front blade, print orientation')
print('assembly', mesh_report(T)); print('print', mesh_report(Pp))
