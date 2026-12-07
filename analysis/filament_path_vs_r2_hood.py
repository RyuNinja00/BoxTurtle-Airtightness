"""Plot the R2 hood against the lane filament path, using CAD bounding boxes.

Inputs: revisions/R3/reference/lane_index.json (single-lane V1 CAD, lane coordinates),
revisions/R2/reference/reference_index.json (R2 assembly coordinates) and the R0/R2 hood
dimensions from revisions/R0/generate_geometry.py and revisions/R2/generate_r2.py.
Lane -> R2 transform: X -26.3676, Z +20 (documented in revisions/R3/README.md; checked here
against the trigger, which appears in both indexes).
The PTFE tube between the tray collet and the extruder inlet is NOT in the upstream CAD; its
route is drawn as an approximate straight dashed line between the two collet ports.
Run: python3 -I analysis/filament_path_vs_r2_hood.py  (needs numpy, matplotlib)
"""
import json, pathlib
import matplotlib; matplotlib.use('Agg')
import matplotlib.pyplot as plt
from matplotlib.patches import Rectangle
ROOT = pathlib.Path(__file__).resolve().parents[1]
lane = {e['id']: e for e in json.load(open(ROOT / 'revisions/R3/reference/lane_index.json'))}
r2 = {e['id']: e for e in json.load(open(ROOT / 'revisions/R2/reference/reference_index.json'))}
T = (-26.3676, 0.0, 20.0)
def L(i):
    b = lane[i]['box']; return [b[0] + T[0], b[1], b[2] + T[2], b[3] + T[0], b[4], b[5] + T[2]]
# transform check: lane trigger vs R2 trigger
lt, rt = L(45), r2[11]['box']
assert max(abs(a - b) for a, b in zip(lt, rt)) < 0.05, (lt, rt)
# R0/R2 hood: floor Z34-36, X -7..48, Y 174.5..237.2, lower rim 55.8, front rim 69, lands to X -9..50, Y 172.5
hood_floor = [-7, 174.5, 34, 48, 237.2, 36]
items = [  # (label, box, colour)
    ('tray (printed V1 proxy)', r2[8]['box'], '0.75'),
    ('upper front rail', r2[4]['box'], '0.35'), ('lower front rail', r2[2]['box'], '0.35'),
    ('front skirt', r2[30]['box'], 'm'),
    ('trigger', r2[11]['box'], 'r'), ('D2F switch', r2[20]['box'], 'orange'),
    ('trigger retainer', r2[29]['box'], 'g'),
    ('tray ECAS collet', L(72), 'b'), ('extruder housing', L(7), 'c'),
    ('extruder inlet collet', L(25), 'b'), ('motor plate', L(9), 'teal'),
]
def draw(ax, i, j):
    for lab, b, c in items:
        ax.add_patch(Rectangle((b[i], b[j]), b[i + 3] - b[i], b[j + 3] - b[j], fc=c, ec='k', alpha=.35, lw=.6, label=lab))
    ax.add_patch(Rectangle((hood_floor[i], hood_floor[j]), hood_floor[i + 3] - hood_floor[i], 55.8 - 34 if j == 2 else hood_floor[j + 3] - hood_floor[j],
                           fill=False, ec='lime', lw=2.5, label='R2 hood envelope (floor Z34, rim Z55.8)'))
tc, ec = L(71), L(24)  # plungers: tray collet faces -Z, extruder inlet faces +Y
p0 = ((tc[0] + tc[3]) / 2, (tc[1] + tc[4]) / 2, tc[2]); p1 = ((ec[0] + ec[3]) / 2, ec[4], (ec[2] + ec[5]) / 2)
fig, ax = plt.subplots(1, 2, figsize=(17, 8))
draw(ax[0], 1, 2); draw(ax[1], 0, 1)
ax[0].plot([p0[1], p0[1], p1[1]], [p0[2], p0[2] - 12, p1[2]], 'k--', lw=2.5, label='PTFE tube (not in CAD, approximate)')
ax[1].plot([p0[0], p1[0]], [p0[1], p1[1]], 'k--', lw=2.5)
ax[0].set(xlim=(90, 255), ylim=(-15, 120), xlabel='Y (mm, front ->)', ylabel='Z (mm)', title='Side view, lane centre (R2 assembly coordinates)')
ax[1].set(xlim=(-35, 65), ylim=(90, 255), xlabel='X (mm)', ylabel='Y (mm)', title='Plan view')
for a in ax: a.set_aspect('equal'); a.grid(alpha=.3)
h, l = ax[0].get_legend_handles_labels(); ax[0].legend(h, l, fontsize=7, loc='upper left')
fig.suptitle('R2 hood vs lane filament path: tray collet (inside hood) -> PTFE -> extruder inlet (outside hood). No pass-through in R2.', fontsize=11)
plt.tight_layout(); out = ROOT / 'docs/review/R2_hood_vs_filament_path.png'; plt.savefig(out, dpi=90)
print('tray collet port (R2):', [round(v, 1) for v in p0]); print('extruder inlet port (R2):', [round(v, 1) for v in p1])
print('hood floor Z 34-36 spans X -7..48, Y 174.5..237.2; only opening is the wire slot X 24.5..36.5, Z 43..55.8 in the rear wall')
print('extruder housing rear face Y', round(L(7)[4], 1), 'vs hood rear land Y 172.5 -> gap', round(172.5 - L(7)[4], 1), 'mm')
print('saved', out)
