"""Clearance of a refined BT-S10 mesh, from mesh sections every XSTEP mm, vs arm swept 0-8 deg (0.25 deg) and fixed parts."""
import sys, os; sys.path.insert(0, os.path.dirname(os.path.abspath(__file__))); from paths import *
import json, numpy as np
from scipy.spatial import cKDTree
from steppts import stl
from slicer import section, raster
from profile import static_yz, arm_yz, yy, zz, RS
from side import perm_tris
tag = os.environ.get('BLADE_TAG', '_c3'); XSTEP = float(os.environ.get('XSTEP', '0.2'))
T = perm_tris(stl(f'BT-S10{tag}_refined_assembly.stl'))
YW = (yy[0] - RS / 2, yy[-1] + RS / 2, zz[0] - RS / 2, zz[-1] + RS / 2)
worst_arm = worst_fix = 9e9; overlap_arm = overlap_fix = 0; areas = []
for x0 in np.arange(7.45, 22.56, XSTEP):
    segs = section(T, x0)
    if not len(segs): continue
    P = segs.reshape(-1, 2); mid = segs.mean(1); P = np.r_[P, mid]
    part = raster(segs, YW[0], YW[1], YW[2], YW[3], RS)[0]; areas.append(part.sum() * RS * RS)
    w = np.zeros(part.shape, bool)
    for a in np.arange(0, 8.001, 0.25): w |= arm_yz(x0, a)
    s = static_yz(x0)
    YY, ZZ = np.meshgrid(yy, zz)
    for M, kind in ((w, 'arm'), (s, 'fix')):
        pts = np.c_[YY[M], ZZ[M]]
        if not len(pts): continue
        d = cKDTree(pts).query(P)[0].min() - RS / 2
        ov = int((part & M).sum())
        if kind == 'arm': worst_arm = min(worst_arm, d); overlap_arm += ov
        else: worst_fix = min(worst_fix, d); overlap_fix += ov
res = dict(tag=tag, sections=len(areas), min_clearance_to_arm_swept_0_8deg_mm=round(float(worst_arm), 2), arm_overlap_px=overlap_arm,
           min_gap_to_fixed_parts_mm=round(float(worst_fix), 2), fixed_overlap_px=overlap_fix, section_area_mm2=[round(min(areas), 1), round(max(areas), 1)])
print(res); json.dump(res, open(f'refined_check{tag}.json', 'w'))
