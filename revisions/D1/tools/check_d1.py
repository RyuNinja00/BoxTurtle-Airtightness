"""CAD checks for the D1 desiccant cartridges against the official enclosure STEP. CAD only - nothing printed yet.

Usage:  python3 -I check_d1.py BTE_PARTS_PKL D1_DIR
  BTE_PARTS_PKL  from bte_mesh.py
  D1_DIR         folder with BT-D0x_*_assembly_L1.stl (build_d1.py output)
Writes D1_DIR/validation.json and D1_DIR/figures/d1_section_L1.png, d1_removal_L1.png.

Checks, per lane L1..L4:
  1. static clearance of cartridge, rail and cap to every enclosure/BoxTurtle part (mesh distance, penetration test)
  2. clearance to the largest spool (200 mm, 80 wide, resting on tyre + roller) and how far it can be lifted
  3. lift-off: the cartridge rises LIFT_OFF straight up without touching anything but the rail it leaves
  4. removal: a collision-free 2D path (Y-Z translation) from the lifted pose out through the door opening,
     with the lane's spool in place; repeated with obstacles grown by 2, 4, 6 mm to show the margin
  5. dryer ports: how much of each rear port the cartridge covers, and the gap under it
"""
import sys, os, json, math, pickle
import numpy as np, trimesh, cv2
from scipy.signal import fftconvolve
from scipy import ndimage
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import d1params as P

PKL, D1 = sys.argv[1], sys.argv[2]
parts = pickle.load(open(PKL, 'rb'))
# drop the door: the STEP has it swung open in front of the enclosure
parts = [(n, V, F) for n, V, F in parts if V[:, 1].max() > -20]
names = {'cart': 'BT-D01_desiccant_cartridge', 'rail': 'BT-D02_cartridge_rail', 'cap': 'BT-D03_refill_cap'}
ours1 = {k: trimesh.load(os.path.join(D1, f'{v}_assembly_L1.stl')) for k, v in names.items()}
cy, cz = P.SPOOL_C
R = P.SPOOL_D / 2
res = {'frame': 'BTE V1.0 STEP frame, mm', 'spool_centre_YZ': [round(cy, 2), round(cz, 2)], 'lanes': {}}


def lane_mesh(k, m):
    m = m.copy(); m.apply_translation([P.LANE_X[k] - P.LANE_X[0], 0, 0]); return m


def static_check(k):
    out = {}
    ms = {kk: lane_mesh(k, m) for kk, m in ours1.items()}
    for kk, m in ms.items():
        lo, hi = m.bounds[0] - 3, m.bounds[1] + 3
        pts = m.sample(20000, return_index=False)
        worst = (1e9, None)
        pen = []
        for n, V, F in parts:
            if not ((V.max(0) > lo).all() and (V.min(0) < hi).all()):
                continue
            ob = trimesh.Trimesh(V, F, process=False)
            near = pts[(pts > ob.bounds[0] - 3).all(1) & (pts < ob.bounds[1] + 3).all(1)]
            if len(near):
                _, d, _ = trimesh.proximity.closest_point(ob, near)
                if d.min() < worst[0]:
                    worst = (float(d.min()), n.split('/')[-1])
            # obstacle surface points inside our solid = penetration
            obs = ob.sample(4000) if ob.area > 0 else V
            obs = np.vstack([obs, V])
            obs = obs[(obs > lo).all(1) & (obs < hi).all(1)]
            if len(obs) and m.contains(obs).any():
                pen.append(n.split('/')[-1])
        out[kk] = {'min_clearance_mm': round(worst[0], 2), 'nearest_part': worst[1], 'penetrates': pen}
    # cartridge vs its own rail: the tab rests on the rail floor (designed contact)
    _, d, _ = trimesh.proximity.closest_point(ms['rail'], ms['cart'].sample(20000))
    out['cart_to_rail_min_mm'] = round(float(d.min()), 2)
    out['cart_in_rail'] = bool(ms['rail'].contains(ms['cart'].vertices).any())
    return out, ms


def spool_check(k, ms):
    xc = P.LANE_X[k]
    o = {}
    for kk in ('cart', 'cap', 'rail'):
        p = ms[kk].sample(30000)
        p = np.vstack([p, ms[kk].vertices])
        sel = np.abs(p[:, 0] - xc) <= P.SPOOL_W / 2
        q = p[sel]
        dy, dz = q[:, 1] - cy, q[:, 2] - cz
        rad = np.hypot(dy, dz) - R
        inside = np.abs(dy) < R
        lift = np.where(inside, dz - np.sqrt(np.clip(R * R - dy * dy, 0, None)), np.inf)
        o[kk] = {'radial_clearance_mm': round(float(rad.min()), 1), 'spool_can_lift_mm': round(float(lift.min()), 1)}
    # neighbour lanes' spools
    lo, hi = ms['cart'].bounds[0][0], ms['cap'].bounds[1][0]
    o['neighbour_spool_overlap_x'] = bool(lo < xc - 90 + P.SPOOL_W / 2 or hi > xc + 90 - P.SPOOL_W / 2)
    return o


# ---------------- 2D (Y-Z) configuration space for lift-off and removal ----------------
G = 0.5
Y0, Y1, Z0, Z1 = -90.0, 262.0, 40.0, 380.0
NY, NZ = int((Y1 - Y0) / G), int((Z1 - Z0) / G)


def raster(tris_yz, img):
    for t in tris_yz:
        pts = np.round(np.c_[(t[:, 0] - Y0) / G, (t[:, 1] - Z0) / G] * 16).astype(np.int32)
        cv2.fillConvexPoly(img, pts, 1, lineType=cv2.LINE_8, shift=4)
    return img


def obstacle_grid(xlo, xhi, rail_mesh):
    img = np.zeros((NZ, NY), np.uint8)
    for n, V, F in parts:
        if V[:, 0].max() < xlo or V[:, 0].min() > xhi:
            continue
        T = V[F]
        # skip the closed-door pane (Y -24.5..-21.5): the door is open while the cartridges go in or out
        keep = (T[:, :, 0].max(1) > xlo) & (T[:, :, 0].min(1) < xhi) & (T[:, :, 1].max(1) > -12)
        raster(T[keep][:, :, 1:], img)
    raster(rail_mesh.vertices[rail_mesh.faces][:, :, 1:], img)
    # spool disc (lane spool, axis along X)
    cv2.circle(img, (int(round((cy - Y0) / G)), int(round((cz - Z0) / G))), int(round(R / G)), 1, -1)
    # the door plane is open: nothing at Y < -10 except what the STEP has (skirt, below Z 90)
    return img


def cart_mask(m):
    img = np.zeros((NZ, NY), np.uint8)
    return raster(m.vertices[m.faces][:, :, 1:], img)


def removal(k, ms):
    xc = P.LANE_X[k]
    obs = obstacle_grid(xc + P.X_OFF - P.L / 2 - 1, xc + P.X_OFF + P.L / 2 + P.CAP_FLANGE + 1, ms['rail'])
    cm = cart_mask(ms['cart'])
    zz, yy = np.nonzero(cm)
    ref = (zz.min(), yy.min())
    mask = cm[zz.min():zz.max() + 1, yy.min():yy.max() + 1].astype(np.float32)
    out = {}
    depth_y = mask.shape[1] * G
    lift_n = int(round(P.LIFT_OFF / G))
    s = (ref[0] + lift_n, ref[1])                                    # lifted pose
    slide_n = int(round(15 / G))
    s2 = (s[0], s[1] - slide_n)                                      # lifted and slid 15 mm forward, clear of the rail
    s3 = (ref[0], ref[1] - int(round(30 / G)))                       # slid 30 mm forward and lowered back to hanging height
    C0 = fftconvolve(obs.astype(np.float32), mask[::-1, ::-1], mode='valid')
    free0 = C0 < 0.5
    out['lift_off_free'] = bool(all(free0[ref[0] + i, ref[1]] for i in range(2, lift_n + 1)))
    out['slide_15mm_free'] = bool(all(free0[s[0], s[1] - i] for i in range(0, slide_n + 1)))
    ycols = Y0 + np.arange(free0.shape[1]) * G + depth_y            # cartridge back-face Y for each column
    exit_cols = ycols < 8                                            # whole cartridge in front of the front frame's inner face
    best = None
    for grow in (0, 2, 4, 6, 8, 10, 12):
        if grow == 0:
            free = free0
        else:
            o = ndimage.binary_dilation(obs, iterations=int(grow / G)).astype(np.float32)
            free = fftconvolve(o, mask[::-1, ::-1], mode='valid') < 0.5
        # margin is measured from s3 on: at the hook the parts are 1-3 mm apart by design
        ok = bool(free[s3])
        if ok:
            lab, _ = ndimage.label(free)
            ok = bool((lab[:, exit_cols] == lab[s3]).any())
            if grow == 0:
                ok = ok and bool(lab[s2] == lab[s3])
        out[f'path_with_{grow}mm_all_round'] = ok
        if ok:
            best = grow
        if grow == 0 and ok:
            lab, _ = ndimage.label(free0); comp = lab == lab[s2]
            from collections import deque
            prev = -np.ones(free0.shape + (2,), np.int32); q = deque([s2]); seen = np.zeros(free0.shape, bool); seen[s2] = True; goal = None
            while q:
                c = q.popleft()
                if exit_cols[c[1]]:
                    goal = c; break
                for d in ((1, 0), (-1, 0), (0, 1), (0, -1)):
                    n2 = (c[0] + d[0], c[1] + d[1])
                    if 0 <= n2[0] < free0.shape[0] and 0 <= n2[1] < free0.shape[1] and comp[n2] and not seen[n2]:
                        seen[n2] = True; prev[n2] = c; q.append(n2)
            path = [goal]
            while tuple(prev[path[-1]]) != (-1, -1):
                path.append(tuple(prev[path[-1]]))
            path = [s] + [(s[0], s[1] - i) for i in range(1, slide_n)] + path[::-1]
            out['_path'] = [((p[0] - ref[0]) * G, (p[1] - ref[1]) * G) for p in path]
    out['removal_possible'] = best is not None
    out['removal_margin_mm'] = best   # obstacles grown this much all round still leave a way out (after the first 30 mm)
    out['_grids'] = (obs, cm)
    return out


def port_check(ms):
    """Rear dryer port rings: plan-view overlap with the cartridges, and the gap below."""
    ports = [((1.5, 94.5), (169.7, 218.7)), ((103.5, 196.5), (169.7, 218.7)), ((205.5, 298.5), (169.7, 218.7))]
    o = []
    for (x0, x1), (y0, y1) in ports:
        cover = 0.0
        for k in range(4):
            xc = P.LANE_X[k]
            ox = max(0, min(x1, xc + P.X_OFF + P.L / 2) - max(x0, xc + P.X_OFF - P.L / 2))
            oy = max(0, min(y1, P.YB) - max(y0, P.YF))
            cover += ox * oy
        o.append({'port_X': [x0, x1], 'port_Y': [y0, y1], 'covered_fraction': round(cover / ((x1 - x0) * (y1 - y0)), 2),
                  'gap_below_port_mm': round(P.CEIL_Z - P.ZT, 1)})
    return o


figdata = None
for k in range(4):
    st, ms = static_check(k)
    sp = spool_check(k, ms)
    rm = removal(k, ms)
    if k == 0:
        figdata = (ms, rm.get('_path'), rm.get('_grids'))
    res['lanes'][f'L{k + 1}'] = {'static': st, 'spool': sp, 'removal': {kk: v for kk, v in rm.items() if not kk.startswith('_')}}
    print(f'L{k + 1}', json.dumps(res['lanes'][f'L{k + 1}']))
res['rear_dryer_ports'] = port_check(None)
res['cavity_cm3'] = json.load(open(os.path.join(D1, 'd1_build.json')))['cavity_cm3']
json.dump(res, open(os.path.join(D1, 'validation.json'), 'w'), indent=1)

# ---------------- figures ----------------
import matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt
ms, path, grids = figdata
os.makedirs(os.path.join(D1, 'figures'), exist_ok=True)
obs, cm = grids
fig, ax = plt.subplots(figsize=(9, 8.5))
ext = [Y0, Y0 + NY * G, Z0, Z0 + NZ * G]
ax.imshow(np.ma.masked_where(obs == 0, obs), origin='lower', extent=ext, cmap='Greys', vmin=0, vmax=1.6, alpha=0.8)
ax.imshow(np.ma.masked_where(cm == 0, cm), origin='lower', extent=ext, cmap='Blues', vmin=0, vmax=1.2, alpha=0.9)
th = np.linspace(0, 2 * np.pi, 300)
ax.plot(cy + R * np.cos(th), cz + R * np.sin(th), color='tab:orange', lw=1.5, label='200 mm spool, resting')
ax.plot(cy + (R + P.SPOOL_CLEAR) * np.cos(th), cz + P.SPOOL_LIFT + (R + P.SPOOL_CLEAR) * np.sin(th), color='tab:orange', lw=0.8, ls='--',
        label=f'same spool lifted {P.SPOOL_LIFT:.0f} mm, +{P.SPOOL_CLEAR:.0f} mm (floor follows this)')
for (y0, y1) in ((21.7, 70.7), (169.7, 218.7)):
    ax.plot([y0, y1], [P.CEIL_Z + 1, P.CEIL_Z + 1], color='tab:red', lw=4)
ax.text(194, 353, 'dryer port rings', color='tab:red', ha='center', fontsize=8)
if path:
    pz = np.array(path)
    # trace of the cartridge's back-top corner along the path
    ax.plot(P.YB + pz[:, 1], P.ZT + pz[:, 0], color='tab:green', lw=1.2, label='removal path (back-top corner)')
ax.set_xlim(-40, 260); ax.set_ylim(60, 370); ax.set_aspect('equal')
ax.set_xlabel('Y (mm), door at left'); ax.set_ylabel('Z (mm)')
ax.set_title('D1 cartridge, L1 section (all parts within the lane projected)', fontsize=10)
ax.legend(loc='lower left', fontsize=8)
plt.tight_layout(); plt.savefig(os.path.join(D1, 'figures', 'd1_section_L1.png'), dpi=110)

fig, ax = plt.subplots(figsize=(7, 4.6))
ax.imshow(np.ma.masked_where(obs == 0, obs), origin='lower', extent=ext, cmap='Greys', vmin=0, vmax=1.6, alpha=0.8)
ax.imshow(np.ma.masked_where(cm == 0, cm), origin='lower', extent=ext, cmap='Blues', vmin=0, vmax=1.2, alpha=0.9)
ax.plot(cy + R * np.cos(th), cz + R * np.sin(th), color='tab:orange', lw=1.2)
ax.set_xlim(160, 252); ax.set_ylim(255, 356); ax.set_aspect('equal')
ax.set_title('Rear top corner: cartridge hooked on its rail', fontsize=10)
ax.set_xlabel('Y (mm)'); ax.set_ylabel('Z (mm)')
plt.tight_layout(); plt.savefig(os.path.join(D1, 'figures', 'd1_hook_detail.png'), dpi=120)
print('done')
