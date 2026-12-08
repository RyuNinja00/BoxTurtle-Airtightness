"""Min-cut open area with a refined BT-S10 mesh (+ wire-slot putty), mesh voxelized by exact sections."""
import sys, os, json; sys.path.insert(0, os.path.dirname(os.path.abspath(__file__))); from paths import *
from evalblade import *
from steppts import stl
from slicer import section, raster
from side import perm_tris
def mesh_mask(path):
    T = perm_tris(stl(path)); M = np.zeros(St.shape, bool)
    for i, x0 in enumerate(xs2):
        segs = section(T, x0)
        if len(segs): M[:, :, i] = raster(segs, Wc[2], Wc[3], zs2[0] - R2 / 2, zs2[-1] + R2 / 2 + 1e-9, R2)[0][:len(zs2), :len(ys2)]
    return M & ~St
Sp = pickle.load(open('cand.pkl', 'rb'))['S']; out = {}
for tag, mm in (('_c2', '0.4'), ('_c3', '0.6')):
    Bm = mesh_mask(f'BT-S10{tag}_refined_assembly.stl')
    clash = max(int((Bm & trigger_stack(a)).sum()) for a in (0, 4, 8))
    vals = [cut(St | trigger_stack(a) | Bm | Sp)[0] for a in (0, 2, 4, 6, 8)]
    alone = [cut(St | trigger_stack(a) | Bm)[0] for a in (0, 4, 8)]
    out[mm] = dict(blade_plus_putty_mm2=dict(zip(['0', '2', '4', '6', '8'], [round(v) for v in vals])), blade_only_0_4_8=[round(v) for v in alone], arm_clash_voxels=clash, voxels=int(Bm.sum()))
    print(mm, 'mm: clash', clash, 'voxels', int(Bm.sum()), '| +putty 0/2/4/6/8:', ' / '.join(f'{v:.0f}' for v in vals), '| blade only 0/4/8:', ' / '.join(f'{v:.0f}' for v in alone))
json.dump(out, open('refined_mincut.json', 'w'), indent=1)
