"""Trigger travel vs ALL modelled parts (STL parts + lightbox/LED/depressor from STEP + rails/skirt/switch boxes)."""
import sys, os; sys.path.insert(0, os.path.dirname(os.path.abspath(__file__))); from paths import *
import json
from connect2 import *
St = static_stack(); res = {}
for ang in [-2, -1, 0, 1, 2, 3, 4, 5, 6, 7, 7.5, 8, 10, 12]:
    ov = St & trigger_stack(ang); v = float(ov.sum() * R2 ** 3)
    zs = sorted(set(float(zs2[k]) for k in np.unique(np.nonzero(ov)[0])))[:4]
    res[str(ang)] = dict(overlap_mm3=round(v, 2), at_Z=zs); print(f'{ang:+5.1f} deg  overlap {v:6.1f} mm3  {zs}')
json.dump(res, open('travel.json', 'w'), indent=1)
