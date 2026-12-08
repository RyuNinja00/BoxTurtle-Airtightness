"""Clearance of an exported blade voxel model to the arm swept 0-8 deg, per X slice, at 0.2 mm YZ resolution."""
import sys, os; sys.path.insert(0, os.path.dirname(os.path.abspath(__file__))); from paths import *
import pickle, json, numpy as np
from scipy import ndimage
from profile import static_yz, arm_yz, yy, zz, RS
tag = os.environ.get('BLADE_TAG', '')
D = pickle.load(open(f'blade_V{tag}.pkl', 'rb')); V = D['V']
xc = D['x0'] + (np.arange(V.shape[0]) + 0.5) * D['dx']
worst_arm, worst_fix = 9e9, 9e9
for i, x0 in enumerate(xc):
    part = V[i].T  # [z, y] on the same 0.2 grid as profile (y0/z0 offsets identical)
    if not part.any(): continue
    w = np.zeros(part.shape, bool)
    for a in np.arange(0, 8.01, 0.25): w |= arm_yz(x0, a)
    s = static_yz(x0)
    da = ndimage.distance_transform_edt(~w) * RS; ds = ndimage.distance_transform_edt(~s) * RS
    worst_arm = min(worst_arm, da[part].min()); worst_fix = min(worst_fix, ds[part].min())
res = dict(tag=tag, min_clearance_to_arm_swept_0_8deg_mm=round(float(worst_arm), 2), min_gap_to_fixed_parts_mm=round(float(worst_fix), 2))
print(res); json.dump(res, open(f'blade_check{tag}.json', 'w'))
