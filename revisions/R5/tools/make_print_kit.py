"""Build the top-level print/ folder: printable STLs sorted by step and material, plus the guide pictures.

Usage (from revisions/R5/tools):
    R5_BUILD=/path/to/r5build python3 -I make_print_kit.py

Reads the committed print STLs from revisions/R5 and the lane-placed parts of the Fusion kit
($R5_BUILD/R5_Fusion_Kit/BuildR5Assembly/parts, made by fusion_kit.py) for the assembly pictures.
Writes print/1_test_first, print/2_hoods_ABS, print/3_TPU_seals and print/images (and removes STLs the design
no longer has). print/README.md is written by hand and is not touched.
"""
import os, sys, shutil, struct, glob
import numpy as np
import matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt
from mpl_toolkits.mplot3d.art3d import Poly3DCollection

HERE = os.path.dirname(os.path.abspath(__file__))
R5 = os.path.dirname(HERE)
REPO = os.path.dirname(os.path.dirname(R5))
OUT = os.path.join(REPO, 'print')
KIT = os.path.join(os.environ.get('R5_BUILD', os.path.join(REPO, 'build', 'r5')), 'R5_Fusion_Kit', 'BuildR5Assembly', 'parts')
IMG = os.path.join(OUT, 'images')

DOOR = {1: 'left end, AFC side', 2: 'second from left', 3: 'third from left', 4: 'right end'}
FILES = {
    '1_test_first': [('BT-H20G_rim_gauge_PLA_print.stl', 'BT-H20G_rim_gauge_PLA.stl')],
    '2_hoods_ABS': [(f'BT-H20_L{d}_trigger_hood_ABS_print.stl', f'BT-H20_L{d}_hood_ABS.stl') for d in (1, 2, 3, 4)],
    '3_TPU_seals': [('BT-H21_lead_grommet_half_w1.2_TPU_print.stl', 'BT-H21_lead_grommet_half_w1.2_TPU.stl'),
                    ('BT-H21_lead_grommet_half_w1.4_TPU_print.stl', 'BT-H21_lead_grommet_half_w1.4_TPU.stl'),
                    ('BT-H21_lead_grommet_half_w1.6_TPU_print.stl', 'BT-H21_lead_grommet_half_w1.6_TPU.stl'),
                    ('BT-H22_ptfe_grommet_A_TPU_print.stl', 'BT-H22_ptfe_grommet_A_TPU.stl'),
                    ('BT-H22_ptfe_grommet_B_TPU_print.stl', 'BT-H22_ptfe_grommet_B_TPU.stl')],
}
C = {'hood': (0.16, 0.43, 0.86), 'tpu': (0.94, 0.51, 0.08), 'epdm': (0.15, 0.15, 0.15), 'gauge': (0.47, 0.78, 0.35),
     'screw': (0.6, 0.6, 0.62)}


def load_stl(p):
    b = open(p, 'rb').read()
    if b[:5].lower() == b'solid' and b'facet' in b[:400]:
        v = [list(map(float, l.split()[1:4])) for l in b.decode().splitlines() if l.strip().startswith('vertex')]
        return np.array(v).reshape(-1, 3, 3)
    n = struct.unpack('<I', b[80:84])[0]
    a = np.frombuffer(b[84:84 + n * 50], dtype=np.dtype([('n', '<3f4'), ('v', '<9f4'), ('a', '<u2')]))
    return a['v'].reshape(-1, 3, 3).astype(float)


def shade(tris, rgb, light=(-0.4, -0.5, 0.75)):
    n = np.cross(tris[:, 1] - tris[:, 0], tris[:, 2] - tris[:, 0])
    n /= np.linalg.norm(n, axis=1, keepdims=True) + 1e-12
    L = np.array(light) / np.linalg.norm(light)
    k = 0.35 + 0.65 * np.abs(n @ L)
    return np.clip(np.array(rgb)[None, :] * k[:, None], 0, 1)


def draw(ax, tris, rgb, alpha=1.0, light=(-0.4, -0.5, 0.75)):
    pc = Poly3DCollection(tris, facecolors=shade(tris, rgb, light), edgecolors='none', alpha=alpha)
    ax.add_collection3d(pc)


def frame(ax, pts, pad=2.0):
    lo, hi = pts.min(0) - pad, pts.max(0) + pad
    c, r = (lo + hi) / 2, (hi - lo).max() / 2
    ax.set_xlim(c[0] - r, c[0] + r); ax.set_ylim(c[1] - r, c[1] + r); ax.set_zlim(c[2] - r, c[2] + r)
    ax.set_box_aspect((1, 1, 1)); ax.set_axis_off()


def label3d(ax, p, text, off=(0, 0, 0), color='black'):
    q = np.array(p) + np.array(off)
    ax.plot([p[0], q[0]], [p[1], q[1]], [p[2], q[2]], color='0.35', lw=0.8)
    ax.text(q[0], q[1], q[2], text, fontsize=8.5, color=color, ha='center', va='center',
            bbox=dict(boxstyle='round,pad=0.25', fc='white', ec='0.6', lw=0.6))


def copy_files():
    for sub, items in FILES.items():
        d = os.path.join(OUT, sub); os.makedirs(d, exist_ok=True)
        keep = {dst for _, dst in items}
        for f in os.listdir(d):                       # drop parts the design no longer has (e.g. BT-H24)
            if f.endswith('.stl') and f not in keep: os.remove(os.path.join(d, f))
        for src, dst in items:
            shutil.copyfile(os.path.join(R5, src), os.path.join(d, dst))
    os.makedirs(IMG, exist_ok=True)


def fig_parts():
    """Every part in its print orientation, as it sits on the bed."""
    tiles = [('2_hoods_ABS/BT-H20_L4_hood_ABS.stl', 'Hood BT-H20 (ABS/ASA)\n1 per lane (L2/L3 differ slightly)', 'hood'),
             ('1_test_first/BT-H20G_rim_gauge_PLA.stl', 'Rim gauge BT-H20G (PLA)\nprint first, 1 total', 'gauge'),
             ('3_TPU_seals/BT-H21_lead_grommet_half_w1.4_TPU.stl', 'Lead grommet half BT-H21 (TPU)\n2 per lane, one size', 'tpu'),
             ('3_TPU_seals/BT-H22_ptfe_grommet_A_TPU.stl', 'PTFE grommet BT-H22 A (TPU)\n1 per lane', 'tpu'),
             ('3_TPU_seals/BT-H22_ptfe_grommet_B_TPU.stl', 'PTFE grommet BT-H22 B (TPU)\n1 per lane', 'tpu')]
    fig = plt.figure(figsize=(12, 7.6), dpi=130)
    for i, (f, t, c) in enumerate(tiles):
        ax = fig.add_subplot(2, 3, i + 1, projection='3d')
        tr = load_stl(os.path.join(OUT, f)); draw(ax, tr, C[c]); frame(ax, tr.reshape(-1, 3), pad=1)
        ax.view_init(elev=28, azim=-60)
        e = np.ptp(tr.reshape(-1, 3), axis=0)
        ax.set_title(f'{t}\n{e[0]:.1f} x {e[1]:.1f} x {e[2]:.1f} mm', fontsize=10)
    fig.suptitle('Printed parts, shown as they sit on the bed (no supports needed)', fontsize=13)
    fig.tight_layout(); fig.savefig(os.path.join(IMG, 'parts_on_bed.png')); plt.close(fig)


def lane(door):
    def g(name):
        p = os.path.join(KIT, f'L{door}_{name}.stl')
        return load_stl(p) if os.path.exists(p) else None
    return g


def annotate_2d(fig, ax, items):
    """items: (xyz anchor, text, (fx, fy) label position in figure fraction). Leader lines from the projected point."""
    from mpl_toolkits.mplot3d import proj3d
    fig.canvas.draw()
    for xyz, text, pos in items:
        x2, y2, _ = proj3d.proj_transform(*xyz, ax.get_proj())
        ax.annotate(text, xy=(x2, y2), xycoords='data', xytext=pos, textcoords='figure fraction', fontsize=10,
                    ha='center', va='center', bbox=dict(boxstyle='round,pad=0.35', fc='white', ec='0.55', lw=0.7),
                    arrowprops=dict(arrowstyle='-', color='0.3', lw=0.9, shrinkA=0, shrinkB=2))


def fig_exploded(door):
    """Lane parts in place under the tray (V1 frame, Z up), pulled apart along Z. Viewed from below and in front."""
    sys.path.insert(0, HERE)
    import hood5 as h
    g = lane(door)
    TRAY, RIM, GROM, SCREW = 44, 20, -20, -34
    mounts = sorted(os.path.basename(p)[3:-4] for p in glob.glob(os.path.join(KIT, f'L{door}_EPDM_mount_*.stl')))
    fig = plt.figure(figsize=(12, 10), dpi=130)
    ax = fig.add_axes([0.22, 0.03, 0.56, 0.88], projection='3d')
    L = (-0.3, 0.6, -0.75)
    got = {}
    def put(nm, c, dz):
        tr = g(nm)
        if tr is None: return None
        tr = tr + np.array([0, 0, dz]); draw(ax, tr, C[c], light=L); got[nm] = tr; return tr
    for nm in mounts: put(nm, 'epdm', TRAY)
    put('EPDM_3x3_rim_compressed', 'epdm', RIM)
    put('BT-H20_hood', 'hood', 0)
    for nm in ('BT-H22_ptfe_grommet_A', 'BT-H22_ptfe_grommet_B', 'BT-H21_lead_grommet_plusY', 'BT-H21_lead_grommet_minusY'):
        put(nm, 'tpu', GROM)
    dx = (4 - door) * 90.0                                    # V1 lane offset of this door lane
    scr = [np.array([cx + dx, cy]) for cx, cy in h.INSERTS]
    top = h.Z_BOT + SCREW + 14; bot = top - 20
    for p in scr: ax.plot([p[0]] * 2, [p[1]] * 2, [bot, top], color='0.45', lw=4, solid_capstyle='round')
    frame(ax, np.vstack([t.reshape(-1, 3) for t in got.values()] + [np.array([[p[0], p[1], bot] for p in scr])]), pad=4)
    ax.set_box_aspect((1, 1, 1), zoom=1.45)
    ax.view_init(elev=-24, azim=-118)
    def mean(*names):
        pts = [got[n].reshape(-1, 3) for n in names if n in got]
        return np.vstack(pts).mean(0)
    items = []
    if mounts:
        items.append((mean(*mounts), f'1. {len(mounts)} small 3x1 EPDM pieces pressed into\nthe skirt-mount / rail corners first\n(L2 and L3 only)', (0.15, 0.82)))
    rim = got['EPDM_3x3_rim_compressed'].reshape(-1, 3)
    items += [
        (rim[np.argmax(rim[:, 1])], '2. EPDM on the hood rim: 3x1 on the\ntongue step faces first, 3x3 along every\nwall top, a 2nd 3x3 layer on the tongue', (0.85, 0.80)),
        (mean('BT-H20_hood') + np.array([-8, 0, -10]), f'3. Hood BT-H20_L{door}\npushed straight up', (0.13, 0.45)),
        (mean('BT-H22_ptfe_grommet_A', 'BT-H22_ptfe_grommet_B'), '4. PTFE grommet BT-H22 A + B,\nclosed round the tube,\npushed up into its port', (0.15, 0.16)),
        (mean('BT-H21_lead_grommet_plusY', 'BT-H21_lead_grommet_minusY'), '5. Lead grommet BT-H21 x2\n(5 leads), pushed up\ninto the lead port', (0.86, 0.40)),
        (np.array([scr[1][0], scr[1][1], (top + bot) / 2]), '6. 2 x M3x20 up through the\nbosses into the tray\'s inserts;\nsnug, until the strip is even', (0.84, 0.13)),
    ]
    annotate_2d(fig, ax, items)
    fig.suptitle(f'L{door} ({DOOR[door]}): how the parts go together under the tray\n'
                 'seen from below and in front; parts pulled apart vertically, numbers are the fitting order', fontsize=13)
    fig.savefig(os.path.join(IMG, f'exploded_L{door}.png')); plt.close(fig)


def fig_hoods_compare():
    """Top view of the four hoods side by side, as seen from above (looking down into the open top)."""
    fig = plt.figure(figsize=(14, 4.6), dpi=130)
    for i, d in enumerate((1, 2, 3, 4)):
        ax = fig.add_subplot(1, 4, i + 1, projection='3d')
        tr = load_stl(os.path.join(OUT, '2_hoods_ABS', f'BT-H20_L{d}_hood_ABS.stl'))
        draw(ax, tr, C['hood']); frame(ax, tr.reshape(-1, 3), pad=1)
        ax.view_init(elev=55, azim=-75)
        ax.set_title(f'L{d}: {DOOR[d]}', fontsize=11)
    fig.suptitle('Print one hood per lane and keep each with its lane (the lane number is in the file name). '
                 'L1 and L4 are the same; L2 and L3 lower half the tongue under the skirt mount', fontsize=11)
    fig.tight_layout(); fig.savefig(os.path.join(IMG, 'hoods_L1_to_L4.png')); plt.close(fig)


def fig_epdm():
    """Where the EPDM goes on the hood rim (L3, which also has the two mount-corner pieces; hood seen from above)."""
    door = 3
    g = lane(door)
    fig = plt.figure(figsize=(12, 9), dpi=130)
    ax = fig.add_axes([0.2, 0.02, 0.6, 0.86], projection='3d')
    hood = g('BT-H20_hood'); draw(ax, hood, C['hood'], alpha=0.45)
    rim = g('EPDM_3x3_rim_compressed'); draw(ax, rim, C['epdm'])
    red = (0.85, 0.1, 0.1); got = {}
    for p in sorted(glob.glob(os.path.join(KIT, f'L{door}_EPDM_mount_*.stl'))):
        t = load_stl(p); draw(ax, t, red); got[os.path.basename(p)] = t
    frame(ax, np.vstack([hood.reshape(-1, 3)] + [t.reshape(-1, 3) for t in got.values()]), pad=3)
    ax.set_box_aspect((1, 1, 1), zoom=1.3)
    ax.view_init(elev=38, azim=-62)
    p = rim.reshape(-1, 3)
    tongue = p[np.argmax(p[:, 2])]
    items = [(p[np.argmin(p[:, 0])], '3x3 EPDM along every wall top,\nover the two screw bosses too\n(about 0.3 m per lane)', (0.12, 0.55)),
             (tongue, 'Tongue tops: two 3x3 layers stacked;\n3x1 on the two step faces where the\ntongue rises in front of the tray', (0.86, 0.85))]
    if got:
        q = np.vstack([t.reshape(-1, 3) for t in got.values()]).mean(0)
        items.append((q, '3x1 pieces, about 3.5 mm, pressed into\nthe skirt-mount / rail corners\nbefore the hood goes up (L2, L3)', (0.86, 0.25)))
    annotate_2d(fig, ax, items)
    fig.suptitle('EPDM: black goes on the hood rim, red is pressed into the skirt-mount corners first\n'
                 '(L3 shown; L2 is its mirror; L1 and L4 have no red pieces)', fontsize=13)
    fig.savefig(os.path.join(IMG, 'epdm_placement.png')); plt.close(fig)


if __name__ == '__main__':
    copy_files()
    fig_parts(); fig_hoods_compare(); fig_epdm()
    for d in (1, 2, 3, 4): fig_exploded(d)
    print('print kit written to', OUT)
