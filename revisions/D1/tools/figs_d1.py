"""Pictures for the D1 README and print guide.

Usage:  python3 -I figs_d1.py D1_DIR      (reads the build_d1.py STLs; writes D1_DIR/figures/d1_overview.png, d1_parts.png)
"""
import sys, os, numpy as np, trimesh, matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt
from mpl_toolkits.mplot3d.art3d import Poly3DCollection
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import d1params as P

D1 = sys.argv[1]
FIG = os.path.join(D1, 'figures'); os.makedirs(FIG, exist_ok=True)
names = {'cart': 'BT-D01_desiccant_cartridge', 'rail': 'BT-D02_cartridge_rail', 'cap': 'BT-D03_refill_cap'}
COL = {'cart': (0.16, 0.43, 0.86), 'rail': (0.90, 0.55, 0.15), 'cap': (0.30, 0.70, 0.30), 'spool': (0.85, 0.85, 0.85),
       'ext': (0.55, 0.55, 0.58)}
LIGHT = np.array([0.35, -0.6, 0.72]); LIGHT /= np.linalg.norm(LIGHT)


def add(ax, m, col, alpha=1.0):
    tri = m.vertices[m.faces]
    sh = 0.35 + 0.65 * np.clip(m.face_normals @ LIGHT, 0, 1)
    c = np.c_[np.array(col)[None, :] * sh[:, None], np.full(len(sh), alpha)]
    ax.add_collection3d(Poly3DCollection(tri, facecolors=c, edgecolors='none'))


def box(lo, hi):
    return trimesh.creation.box(bounds=[lo, hi])


fig = plt.figure(figsize=(11, 7.5))
ax = fig.add_subplot(projection='3d')
cy, cz = P.SPOOL_C
for k, lx in enumerate(P.LANE_X):
    for key in ('rail', 'cart', 'cap'):
        m = trimesh.load(os.path.join(D1, f'{names[key]}_assembly_L1.stl'))
        m.apply_translation([lx - P.LANE_X[0], 0, 0])
        add(ax, m, COL[key])
    sp = trimesh.creation.cylinder(radius=P.SPOOL_D / 2, height=70, sections=72)
    sp.apply_transform(trimesh.transformations.rotation_matrix(np.pi / 2, [0, 1, 0]))
    sp.apply_translation([lx, cy, cz])
    add(ax, sp, COL['spool'], 0.25)
for lo, hi in (([-30, 230, 330], [330, 250, 350]), ([-30, -10, 330], [330, 10, 350]), ([-50, -10, -10], [-30, 10, 350]),
               ([330, -10, -10], [350, 10, 350]), ([-50, 230, -10], [-30, 250, 350]), ([330, 230, -10], [350, 250, 350])):
    add(ax, box(lo, hi), COL['ext'], 0.5)
ax.set_xlim(-60, 360); ax.set_ylim(-60, 360); ax.set_zlim(40, 460)
ax.set_box_aspect((1, 1, 1)); ax.view_init(24, -58)
ax.set_xlabel('X'); ax.set_ylabel('Y (door at front)'); ax.set_zlabel('Z')
ax.set_title('D1 desiccant cartridges hung under the rear top extrusion, with 200 mm spools (L1 left, door at front)', fontsize=10)
plt.tight_layout(); plt.savefig(os.path.join(FIG, 'd1_overview.png'), dpi=100); plt.close()

fig = plt.figure(figsize=(12, 4.2))
for i, key in enumerate(('cart', 'rail', 'cap')):
    ax = fig.add_subplot(1, 3, i + 1, projection='3d')
    m = trimesh.load(os.path.join(D1, f'{names[key]}_print.stl'))
    add(ax, m, COL[key])
    b = m.bounds; c = b.mean(0); r = (b[1] - b[0]).max() / 2 + 2
    ax.set_xlim(c[0] - r, c[0] + r); ax.set_ylim(c[1] - r, c[1] + r); ax.set_zlim(0, 2 * r)
    ax.set_box_aspect((1, 1, 1)); ax.view_init(28, -55)
    e = b[1] - b[0]
    ax.set_title(f'{names[key]}\n{e[0]:.0f} x {e[1]:.0f} x {e[2]:.0f} mm, as it goes on the bed', fontsize=9)
plt.tight_layout(); fig.subplots_adjust(top=0.86); plt.savefig(os.path.join(FIG, 'd1_parts.png'), dpi=100); plt.close()
print('figures written')
