import sys, os, json; sys.path.insert(0, os.path.dirname(os.path.abspath(__file__))); from paths import *
from evalblade import *
Sp = pickle.load(open('cand.pkl', 'rb'))['S']; out = {}
for tag in ('_c2', '_c3', '_c4'):
    Bm = blade_mask(tag); clash = max((Bm & trigger_stack(a)).sum() for a in (0, 4, 8))
    vals = [cut(St | trigger_stack(a) | Bm | Sp)[0] for a in (0, 2, 4, 6, 8)]
    out[tag] = dict(blade_plus_putty_mm2=dict(zip(['0', '2', '4', '6', '8'], [round(v) for v in vals])), arm_clash_voxels=int(clash))
    print(tag, 'clash', clash, ' 0/2/4/6/8:', ' / '.join(f'{v:.0f}' for v in vals))
json.dump(out, open('variants_mincut.json', 'w'), indent=1)
