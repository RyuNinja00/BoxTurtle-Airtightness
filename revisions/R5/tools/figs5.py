"""R5 figures: hood renders, plan of the hood on the tray underside with sealing aids, side section."""
import sys, os; sys.path.insert(0, os.path.dirname(os.path.abspath(__file__))); import r5paths  # noqa: E401,F401
import json, struct, numpy as np
import matplotlib; matplotlib.use('Agg'); import matplotlib.pyplot as plt
from matplotlib.patches import Rectangle, Ellipse, Circle
from mpl_toolkits.mplot3d.art3d import Poly3DCollection
from matplotlib.collections import LineCollection
import geom5 as g, hood5 as h
from slicer import section, rotx


def rd(p):
    d = open(p, 'rb').read(); n = struct.unpack('<I', d[80:84])[0]
    a = np.frombuffer(d[84:], dtype=np.dtype([('n', '<3f4'), ('v', '<9f4'), ('a', '<u2')]), count=n)
    return a['v'].reshape(-1, 3, 3).astype(float)


def render():
    T = rd(f'BT-H20_L{g.DOOR}_trigger_hood_ABS_print.stl')
    n = np.cross(T[:, 1] - T[:, 0], T[:, 2] - T[:, 0]); n /= np.linalg.norm(n, axis=1)[:, None] + 1e-12
    fig = plt.figure(figsize=(18, 8))
    for k, (el, az, title) in enumerate([(32, -55, 'from the rear-left, as printed (floor on the bed)'),
                                         (28, 125, 'from the front-right: tall front wall closes the trigger window')]):
        ax = fig.add_subplot(1, 2, k + 1, projection='3d')
        L = np.array([0.4, -0.6, 0.7]) if k == 0 else np.array([-0.4, 0.6, 0.7]); L /= np.linalg.norm(L)
        sh = 0.3 + 0.7 * np.clip(n @ L, 0, 1)
        ax.add_collection3d(Poly3DCollection(T, facecolors=plt.cm.Blues(0.35 + 0.6 * sh), edgecolor='none'))
        ax.set_xlim(-6, 49); ax.set_ylim(179, 238); ax.set_zlim(0, 34); ax.set_box_aspect((55, 59, 34)); ax.view_init(el, az)
        ax.set_xlabel('X'); ax.set_ylabel('Y (front ->)'); ax.set_zlabel('Z'); ax.set_title(title, fontsize=10)
    plt.tight_layout(); plt.savefig(f'hood_render_L{g.DOOR}.png', dpi=80); plt.close()


def plan():
    C = np.load(f'ceiling{g.SFX}.npz')['C']; info = json.load(open(f'check5{g.SFX}.json'))['info']
    d = np.load(f'hood_hf_0.5{g.SFX}.npz'); t = d['t']
    O = np.load(f'obst{g.SFX}.npz'); xs, ys = g.grid(g.RO)
    k0, k1 = np.searchsorted(g.ZO, 37), np.searchsorted(g.ZO, 56.9)
    fig, ax = plt.subplots(figsize=(13, 13))
    ax.imshow(np.clip(C, 56.9, 70.5), origin='lower', extent=g.W, cmap='Greys_r', alpha=.55)
    tm = np.ma.masked_invalid(t)
    im = ax.imshow(tm, origin='lower', extent=g.W, cmap='viridis', alpha=.75, vmin=37, vmax=69)
    plt.colorbar(im, shrink=.55, label='hood top Z (rim follows the tray underside minus 1.8 mm: 3x3 EPDM at 40 %)')
    for m, c, lab in [(O['fixed'][k0:k1].any(0), 'orange', 'parts under the tray (Z 37-57)'), (O['arm'][k0:k1].any(0), 'magenta', 'trigger swept 0-10 deg'),
                      (O['tube'][:k1].any(0), 'white', 'PTFE (CAD route)')]:
        ax.contour(xs, ys, m.astype(float), [.5], colors=c, linewidths=1.3)
        ax.plot([], [], color=c, label=lab)
    for k, tape in enumerate(h.SEAM_STRIPS): ax.add_patch(Rectangle((tape[0], tape[2]), tape[1] - tape[0], tape[3] - tape[2], fc='k', ec='k', alpha=.8, label='3x1 EPDM strip under the front-edge seam' if k == 0 else None))
    for k, b in h.PUTTY.items():
        ax.add_patch(Rectangle((b[0], b[2]), b[1] - b[0], b[3] - b[2], fc='dimgray', ec='k', alpha=.9))
        ax.annotate(k.replace('_', ' '), ((b[0] + b[1]) / 2, b[2]), xytext=(0, -14), textcoords='offset points', fontsize=8, color='k', ha='center')
    ax.plot([], [], 's', color='dimgray', label='EPDM plugs / patches')
    tp = info['tube_floor_point']
    ax.add_patch(Ellipse(tp[:2], 2 * h.TUBE_PORT['ax'], 2 * h.TUBE_PORT['ay'], fc='none', ec='cyan', lw=2, label='PTFE port: TPU grommet BT-H22'))
    ax.add_patch(Ellipse(h.WIRE_PORT['c'], 2 * h.WIRE_PORT['ax'], 2 * h.WIRE_PORT['ay'], fc='none', ec='yellow', lw=2, label='lead port: TPU grommet BT-H21'))
    ax.add_patch(Circle(h.POST['c'], h.POST['r'], fc='none', ec='k', lw=2, label='retainer post: M3x20 + TPU washer BT-H24'))
    for c in h.JACKS: ax.add_patch(Circle(c, h.JACK['r'], fc='none', ec='b', lw=2))
    ax.plot([], [], 'o', mfc='none', mec='b', label='jack bosses: M3 insert + M3x30 onto the lower rail')
    ax.axhspan(183.5, 188, xmin=0, xmax=1, color='k', alpha=.08)
    ax.text(-11, 185.2, 'photos: lane harness bundle runs here (re-dress below the hood floor)', fontsize=8)
    ax.set_xlim(-12, 62); ax.set_ylim(170, 241); ax.set_xticks(range(-12, 63, 4)); ax.set_yticks(range(170, 242, 4)); ax.grid(alpha=.3)
    ax.set_xlabel('X (lane 1, R2 frame)'); ax.set_ylabel('Y (front ->)')
    ax.set_title(f'BT-H20 lane L{g.DOOR} (door view; V1 lane {g.LANE}) on the tray underside, lane-local V1 coordinates (view from above through the tray)')
    ax.legend(loc='upper center', bbox_to_anchor=(0.5, -0.07), ncol=3, fontsize=8, framealpha=.9)
    plt.savefig(f'hood_plan_L{g.DOOR}.png', dpi=70); plt.close()


def side():
    d = np.load(f'hood_hf_0.5{g.SFX}.npz'); xs, ys, b, t = d['xs'], d['ys'], d['b'], d['t']
    fig, axs = plt.subplots(1, 2, figsize=(20, 8))
    for ax, x0 in zip(axs, (15.0, 38.0)):
        i = np.searchsorted(xs, x0)
        for j in range(len(ys)):
            if not np.isnan(t[j, i]): ax.add_patch(Rectangle((ys[j] - .25, b[j, i]), .5, t[j, i] - b[j, i], fc='tab:blue', ec='none', alpha=.8))
        for n, c in [('tray', '0.4'), ('retainer', 'teal'), ('motor_mount', 'tab:cyan'), ('frame_left', '0.6')]:
            ax.add_collection(LineCollection(section(g.P[n][..., [1, 2, 0]], x0), colors=c, lw=1))
        for a, c in [(0, 'red'), (7, 'magenta')]:
            ax.add_collection(LineCollection(section(rotx(g.P['trigger'], a)[..., [1, 2, 0]], x0), colors=c, lw=1.5))
        cl = g.tube_centreline(); ax.plot(cl[:, 1], cl[:, 2], 'c-', lw=4, alpha=.6, label='PTFE')
        for bx, c in [(g.IDX[4]['box'], '0.3'), (g.IDX[2]['box'], '0.3')]:
            ax.add_patch(Rectangle((bx[1], bx[2]), bx[4] - bx[1], bx[5] - bx[2], fc='0.85', ec=c))
        ax.add_patch(Rectangle((237.5, 5.2), 3.5, 69.6, fc='0.7', ec='k'))
        ax.set_xlim(170, 252); ax.set_ylim(0, 95); ax.set_aspect('equal'); ax.grid(alpha=.3)
        ax.set_title(f'side section X = {x0} (blue = hood; red/magenta = trigger 0/7 deg; grey = rails, panel)'); ax.set_xlabel('Y'); ax.set_ylabel('Z')
    plt.tight_layout(); plt.savefig(f'hood_side_L{g.DOOR}.png', dpi=70); plt.close()


def grommets():
    items = [('BT-H21_lead_grommet_half_w1.4_TPU_print.stl', 'BT-H21 lead grommet half (print 2), 1.4 mm channels'),
             ('BT-H22_ptfe_grommet_A_TPU_print.stl', 'BT-H22 PTFE grommet half A (B is its mirror)'),
             ('BT-H24_post_washer_TPU_print.stl', 'BT-H24 TPU washer under the M3x20 head')]
    fig = plt.figure(figsize=(18, 6))
    for k, (f, title) in enumerate(items):
        T = rd(f); n = np.cross(T[:, 1] - T[:, 0], T[:, 2] - T[:, 0]); n /= np.linalg.norm(n, axis=1)[:, None] + 1e-12
        L = np.array([0.3, -0.5, 0.8]); L /= np.linalg.norm(L); sh = 0.3 + 0.7 * np.clip(n @ L, 0, 1)
        ax = fig.add_subplot(1, 3, k + 1, projection='3d')
        ax.add_collection3d(Poly3DCollection(T, facecolors=plt.cm.Oranges(0.3 + 0.6 * sh), edgecolor='none'))
        lo, hi = T.reshape(-1, 3).min(0), T.reshape(-1, 3).max(0); span = (hi - lo).max()
        ax.set_xlim(lo[0], lo[0] + span); ax.set_ylim(lo[1], lo[1] + span); ax.set_zlim(lo[2], lo[2] + span)
        ax.set_box_aspect((1, 1, 1)); ax.view_init(35, -60); ax.set_title(title + '\n(split face on the bed)', fontsize=9)
    plt.tight_layout(rect=(0, 0, 1, 0.93)); plt.savefig('grommets_render.png', dpi=75); plt.close()


if __name__ == '__main__':
    render(); plan(); side()
    if g.LANE == 1: grommets()
