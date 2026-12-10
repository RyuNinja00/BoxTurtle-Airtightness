"""R5 fit and leak checks for BT-H20 at 0.25 mm against the full V1 CAD stack (stack5.npz).

The hood geometry checked is the exported one: the 0.5 mm heightfield behind the STL, upsampled
(each 0.5 pixel = 2x2 cells of the 0.25 grid).

Fit: hood vs static parts, trigger at 0/7 deg and swept 0-10 deg, PTFE (CAD route); clearance by
distance field; first trigger angle that touches the hood.

Leak: air inside the hood (below the tray) vs the bay, with the chamber above the tray floor made
solid (a lid at Z > 65.2 for Y < 229.5) so paths through other tray openings do not count. Cases:
hood only; + EPDM rim and step-face strips; + grommets and screws; + EPDM rib-notch plug; + 3x1
EPDM seam strips under the tray front edge (outside the trigger window); + EPDM seam-end patches
(full kit; L1 also gets two 3x3 retainer plugs). Each open case lists
where the path crosses the hood footprint.
"""
import sys, os; sys.path.insert(0, os.path.dirname(os.path.abspath(__file__))); import r5paths  # noqa: E401,F401
import json, numpy as np
from scipy import ndimage
import geom5 as g, hood5 as h, stack5
from slicer import section, raster, rotx
from leakpath import shortest_path

R = stack5.R


def hood_hf():
    d = np.load(f'hood_hf_0.5{g.SFX}.npz')
    up = lambda a: np.repeat(np.repeat(a, 2, axis=0), 2, axis=1)
    return up(d['b']), up(d['t'])


def hood_inner():
    d = np.load(f'hood_hf_0.5{g.SFX}.npz')
    return np.repeat(np.repeat(d['inner'], 2, axis=0), 2, axis=1)


def hood_voxels(b, t, zs):
    Z = zs[:, None, None]
    return (~np.isnan(t))[None] & (Z >= np.nan_to_num(b, nan=1e9)[None]) & (Z <= np.nan_to_num(t, nan=-1e9)[None])


def clearance(H, M):
    if not M.any(): return None
    if (H & M).any(): return 0.0
    dd = ndimage.distance_transform_edt(~H, sampling=R)
    return round(float(dd[M].min()) - R / 2, 2)


def spots(mask, xs, ys, zs):
    lab, n = ndimage.label(mask); out = []
    for q in range(1, n + 1):
        kk, jj, ii = np.nonzero(lab == q)
        out.append(dict(cells=int(len(kk)), X=[round(float(xs[ii].min()), 2), round(float(xs[ii].max()), 2)],
                        Y=[round(float(ys[jj].min()), 2), round(float(ys[jj].max()), 2)], Z=[round(float(zs[kk].min()), 2), round(float(zs[kk].max()), 2)]))
    return sorted(out, key=lambda s: -s['cells'])


def main():
    d = stack5.build(); S, xs, ys, zs = d['S'], d['xs'], d['ys'], d['zs']
    b, t = hood_hf(); H = hood_voxels(b, t, zs)
    X, Y = np.meshgrid(xs, ys); Z = zs[:, None, None]
    _, _, _, _, _, info = h.build(0.5)
    info = {k: v for k, v in info.items() if k != 'inner_mask'}
    out = dict(info=info, method='0.25 mm voxels; hood = exported 0.5 mm heightfield upsampled')
    # ---------------- fit
    O = np.load(f'obst{g.SFX}.npz'); Aw = O['arm']
    zi = np.clip(np.searchsorted(g.ZO, zs), 0, len(g.ZO) - 1)
    Aw = Aw[zi][:, np.repeat(np.arange(Aw.shape[1]), 2)][:, :, np.repeat(np.arange(Aw.shape[2]), 2)]
    c = g.tube_centreline()
    Tb = np.array([g.tube_dist(X, Y, np.full(X.shape, z), c) <= g.TUBE_OD / 2 for z in zs])
    # the retainer's original M3x8 + washer (Z 50.4-53.9, replaced by the post) and the post seat are excluded from 'static'
    post = (np.hypot(X - h.POST['c'][0], Y - h.POST['c'][1]) <= h.POST['r'] + 0.6)[None] & (Z > 50.0) & (Z < h.POST['z_top'] + 0.5)
    fixed = S & ~Tb
    fit = {'static_parts_excl_post_seat_mm': clearance(H, fixed & ~post),
           'retainer_flange_at_post_seat_mm (designed contact; old screw+washer removed)': clearance(H, fixed & post),
           'hex_front_panel_mm (designed 0.5 gap, 3x1 EPDM)': clearance(H, fixed & (Y > 237.3)[None]),
           'tray_and_rail_above_Z56.9_mm (rim: designed 1.8 gasket gap, towers 0.5 lateral)': clearance(H, fixed & ~post & (Y <= 237.3)[None] & (Z > 56.9)),
           'parts_below_Z56.9_excl_panel_mm': clearance(H, fixed & ~post & (Y <= 237.3)[None] & (Z <= 56.9)),
           'trigger_0deg_mm': clearance(H, d['A0']), 'trigger_7deg_mm': clearance(H, d['A7']),
           'trigger_swept_0_10deg_mm (0.5 mm grid)': clearance(H, Aw),
           'ptfe_cad_route_mm': clearance(H, Tb)}
    touch = None
    for a in np.arange(7, 12.01, 0.25):
        Ta = rotx(g.P['trigger'], a)
        if any(raster(section(Ta, z), *g.W, R)[0][H[k]].any() for k, z in enumerate(zs) if z < 70.5):
            touch = float(a); break
    fit['trigger_angle_first_touching_hood_deg'] = touch
    out['fit'] = fit
    print(json.dumps(fit, indent=1), flush=True)
    # ---------------- sealing model
    def box(b):
        return ((X > b[0]) & (X < b[1]) & (Y > b[2]) & (Y < b[3]))[None] & (Z > b[4]) & (Z < b[5])
    tt = np.nan_to_num(t, nan=99)
    wallfp = (~np.isnan(t)) & (t > h.Z_FLOOR + 0.5)
    Cvox = np.full(X.shape, 99.0)                                       # first solid above Z 56.9 per column
    for k in range(len(zs) - 1, -1, -1):
        if zs[k] > 56.9: Cvox[S[k]] = zs[k]
    top_foam = wallfp[None] & (Z > tt[None]) & (Z <= (tt + h.FOAM)[None]) & (Z < Cvox[None]) & ~S    # strip on the wall tops only
    # 3x1 EPDM on the vertical step faces: within 1 mm sideways of the hood or of the top strip, above the local wall top,
    # inside the wall footprint (the strip runs up the step face to the pocket ceiling)
    d2 = np.array([ndimage.distance_transform_edt(~(H[k] | top_foam[k]), sampling=R) for k in range(len(zs))])
    step_foam = wallfp[None] & (Z > tt[None]) & (d2 <= h.STEP_FOAM + R / 2) & (Z < Cvox[None]) & ~S
    foam = top_foam | step_foam
    fx = (X > h.XO[0]) & (X < h.XO[1])
    ffoam = (fx & (Y > h.YO[1]) & (Y < 237.5))[None] & (Z >= h.Z_BOT) & (Z <= h.RAIL_UNDERSIDE)
    holes = ndimage.binary_fill_holes(~np.isnan(t)) & np.isnan(t)
    fl = (Z >= h.Z_BOT - 0.25) & (Z <= h.Z_FLOOR + 0.25)
    scr = np.hypot(X - h.POST['c'][0], Y - h.POST['c'][1]) <= h.POST['r']
    for cx, cy in h.JACKS: scr |= np.hypot(X - cx, Y - cy) <= h.JACK['r']
    screws = (scr & (holes | ~np.isnan(t)))[None] & (Z >= h.Z_BOT - 0.25) & (Z <= 54.0) & ~H
    ports = holes[None] & fl & ~scr[None] & ~S
    notch = np.zeros_like(H)   # (the rear-wall notch was removed: the leads now leave through the BT-H21 grommet)
    tape = np.zeros_like(H)
    for bb in h.SEAM_STRIPS: tape |= box(bb)
    tape &= ~S
    putty = {k: box(v) & ~S for k, v in h.PUTTY.items()}
    vol = lambda m: round(float(m.sum()) * R ** 3 / 1000, 3)
    out['sealing_aids_cm3'] = dict(**{k: vol(v) for k, v in putty.items()})
    out['grommet_filled_port_volume_cm3'] = vol(ports)
    lid = (Y < 229.5)[None] & (Z > 65.2)
    inner = hood_inner()
    src = inner[None] & (Z > 45) & (Z < 50)
    dst = np.zeros(H.shape, bool); dst[0] = True
    allputty = np.zeros_like(H)
    for v in putty.values(): allputty |= v
    base = H | foam | ffoam | screws | ports | notch
    cases = [('full kit without the front-face 3x1', H | foam | screws | ports | allputty | tape),
             ('hood + EPDM (3x3 tops, 3x1 steps and front) + grommets + screws', base),
             ('+ rib-notch EPDM plug', base | putty['rib_notch_rear_right']),
             ('+ rib-notch plug + EPDM seam strips', base | putty['rib_notch_rear_right'] | tape),
             ('full kit (EPDM seam strips, plugs and patches)', base | allputty | tape),
             ('full kit without the 3x1 step-face strips', H | top_foam | ffoam | screws | ports | allputty | tape)]
    leak = {}
    for a in (0, 7):
        for name, add in cases:
            air = ~(S | d[f'A{a}'] | lid | add)
            p = shortest_path(air, src, dst)
            res = dict(sealed=p is None)
            if p is not None:
                P = np.c_[xs[p[:, 2]], ys[p[:, 1]], zs[p[:, 0]]]
                k = int(np.argmax(P[:, 2])); res['path_highest_point'] = [round(float(v), 2) for v in P[k]]
                res['path_length_mm'] = round(len(P) * R, 1)
            leak[f'{name} @ {a} deg'] = res
            print(a, name, res, flush=True)
    out['leak'] = leak
    out['leak_method'] = ('6-connected shortest air path from inside the hood (Z 45-50) to the bay (Z 30) through the 0.25 mm stack; '
                          'chamber above the tray floor lidded (Y<229.5, Z>65.2) so only paths past the hood count; trigger at 0 and 7 deg')
    json.dump(out, open(f'check5{g.SFX}.json', 'w'), indent=1)


if __name__ == '__main__':
    main()
