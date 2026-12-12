"""R5 fit and leak checks for BT-H20 at 0.25 mm against the full V1 CAD stack (stack5.npz).

The hood geometry checked is the exported one: the 0.5 mm heightfield behind the STL, upsampled
(each 0.5 pixel = 2x2 cells of the 0.25 grid).

Fit: hood vs static parts, trigger at 0/7 deg and swept 0-10 deg, PTFE (CAD route); clearance by
distance field; first trigger angle that touches the hood.

Leak: air inside the hood (below the tray) vs the bay, with the chamber above the tray floor made
solid (a lid at Z > 65.2 for Y < 229.5) so paths through other tray openings do not count. Cases:
hood only; + EPDM (3x3 rim tops, 3x1 step and front faces); + grommets and screws (full kit); full
kit without the step-face or front-face 3x1. Connectivity by voxel labelling; an open case also gets
its shortest path.

Rim landing (LDO cut): every rim-top pixel under the tray must land on solid flat underside; reports
the distance from the 3 mm rim strip to the nearest underside opening (slot, pockets, through-holes),
to the inserts and bracket bolt, and to the printed-tray boss holes (stand-ins: LDO boss positions
are not measured).
"""
import sys, os; sys.path.insert(0, os.path.dirname(os.path.abspath(__file__))); import r5paths  # noqa: E401,F401
import os, json, numpy as np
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
    # the insert-boss tops bear on the tray underside by design (hard stop); they are excluded from 'static'
    seat = np.zeros(X.shape, bool)
    for cx, cy in h.INSERTS: seat |= np.hypot(X - cx, Y - cy) <= h.BOSS['r'] + 0.6
    post = seat[None] & (Z > h.UNDER - 0.6)
    fixed = S & ~Tb
    brk = ((X > 29.0) & (X < 44.5) & (Y > 188.0) & (Y < 220.0))[None] & (Z > 43.0) & (Z < 56.9)   # switch bracket + bolt
    fit = {'static_parts_excl_insert_boss_seats_mm': clearance(H, fixed & ~post),
           'insert_boss_tops_to_tray_mm (rim height since 2026-12-12; 3x3 strip between)': clearance(H, fixed & post),
           'switch_bracket_and_bolt_mm (must not touch)': clearance(H, fixed & brk),
           'hex_front_panel_mm (designed 0.5 gap, 3x1 EPDM)': clearance(H, fixed & (Y > 237.3)[None]),
           'tray_and_rail_above_Z56.9_mm (rim: designed 1.8 gasket gap, steps 0.5 lateral)': clearance(H, fixed & ~post & (Y <= 237.3)[None] & (Z > 56.9)),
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
    # TPU grommet lips (0.7 mm proud of the port, Z 39-39.8) to the nearest wall or boss rising above them
    rg = 0.1; Xg, Yg = np.meshgrid(np.arange(g.W[0], g.W[1], rg) + rg / 2, np.arange(g.W[2], g.W[3], rg) + rg / 2)
    ii = np.clip(np.round((Xg[0] - xs[0]) / R).astype(int), 0, len(xs) - 1); jj = np.clip(np.round((Yg[:, 0] - ys[0]) / R).astype(int), 0, len(ys) - 1)
    up = np.nan_to_num(t[np.ix_(jj, ii)], nan=0) > h.Z_FLOOR + 0.9
    dg = ndimage.distance_transform_edt(~up, sampling=rg)
    def lip(cx, cy, ax, ay): return ((Xg - cx) / (ax + 0.7)) ** 2 + ((Yg - cy) / (ay + 0.7)) ** 2 <= 1
    tp = h.tube_floor_point()
    fit['BT-H21_lead_grommet_lip_to_wall_or_boss_mm'] = round(float(dg[lip(*h.WIRE_PORT['c'], h.WIRE_PORT['ax'], h.WIRE_PORT['ay'])].min()), 2)
    fit['BT-H22_ptfe_grommet_lip_to_wall_or_boss_mm'] = round(float(dg[lip(tp[0], tp[1], h.TUBE_PORT['ax'], h.TUBE_PORT['ay'])].min()), 2)
    out['fit'] = fit
    print(json.dumps(fit, indent=1), flush=True)
    # ---------------- rim landing on the LDO underside
    under_t = (~np.isnan(t)) & (t > h.Z_FLOOR + 0.5) & (Y < g.LDO['front'])
    under_t &= np.abs(t - (h.UNDER - h.GAP)) < 0.01                          # rim tops under the tray (not the bosses)
    under_t &= Y >= g.LDO['lattice_y'] + h.LATERAL                          # the rear wall's towers are checked by the leak trace
    tm = g.tray_mask(h.UNDER + 0.1, R); opening = ~tm & (Y < g.LDO['front'])
    dop = ndimage.distance_transform_edt(~opening, sampling=R)
    land = dict(rim_pixels=int(under_t.sum()), on_solid_underside=int((under_t & tm).sum()),
                min_rim_to_opening_mm=round(float(dop[under_t].min()) - R / 2, 2))
    def dist_to(cx, cy, rad): return round(float((np.hypot(X - cx, Y - cy)[under_t]).min()) - rad, 2)
    land['rim_to_insert_mm'] = [dist_to(cx, cy, 2.25) for cx, cy in h.INSERTS]
    land['rim_to_bracket_bolt_hole_mm'] = dist_to(*g.LDO['bracket_bolt'], 2.25)
    PB = [(-24.74, 155.85, 5.14), (8.72, 166.84, 4.82), (6.76, 174.47, 6.41), (-24.75, 178.19, 5.12), (54.72, 182.05, 7.14),
          (-24.74, 185.85, 5.14), (-24.75, 208.19, 5.12), (54.72, 212.05, 7.14), (-24.74, 215.85, 5.14), (36.14, 223.14, 4.72)]
    land['printed_tray_boss_holes_crossed (not confirmed on LDO)'] = [
        dict(c=[cx, cy], d=dd, rim_dist_mm=dist_to(cx, cy, dd / 2)) for cx, cy, dd in PB if dist_to(cx, cy, dd / 2) < 1.0]
    out['rim_landing'] = land
    print(json.dumps(land), flush=True)
    # ---------------- sealing model
    def box(b):
        return ((X > b[0]) & (X < b[1]) & (Y > b[2]) & (Y < b[3]))[None] & (Z > b[4]) & (Z < b[5])
    tt = np.nan_to_num(t, nan=99)
    wallfp = (~np.isnan(t)) & (t > h.Z_FLOOR + 0.5)
    Cvox = np.full(X.shape, 99.0)                                       # first solid above Z 56.9 per column
    for k in range(len(zs) - 1, -1, -1):
        if zs[k] > 56.9: Cvox[S[k]] = zs[k]
    fth = np.where(Y >= g.LDO['front'] + h.LATERAL, h.TONGUE_FOAM, h.FOAM)    # two stacked 3x3 strips on the tongue tops
    top_foam = wallfp[None] & (Z > tt[None]) & (Z <= (tt + fth)[None]) & (Z < Cvox[None]) & ~S    # strip on the wall tops only
    # 3x1 EPDM on the vertical step faces: within 1 mm sideways of the hood or of the top strip, above the local wall top,
    # inside the wall footprint (the strip runs up the step face to the pocket ceiling)
    d2 = np.array([ndimage.distance_transform_edt(~(H[k] | top_foam[k]), sampling=R) for k in range(len(zs))])
    step_foam = wallfp[None] & (Z > tt[None]) & (d2 <= h.STEP_FOAM + R / 2) & (Z < Cvox[None]) & ~S
    foam = top_foam | step_foam
    fx = (X > h.TONGUE_X[0]) & (X < h.TONGUE_X[1])
    ffoam = (fx & (Y > h.YO[1]) & (Y < h.YO[1] + h.FRONT_FOAM))[None] & (Z >= h.Z_BOT) & (Z <= h.RAIL_UNDERSIDE)
    holes = ndimage.binary_fill_holes(~np.isnan(t)) & np.isnan(t)
    fl = (Z >= h.Z_BOT - 0.25) & (Z <= h.Z_FLOOR + 0.25)
    scr = np.zeros(X.shape, bool)
    for cx, cy in h.INSERTS: scr |= np.hypot(X - cx, Y - cy) <= h.BOSS['r']
    screws = (scr & (holes | ~np.isnan(t)))[None] & (Z >= h.Z_BOT - 0.25) & (Z <= h.UNDER + 0.3) & ~H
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
    cases = [('hood only', H),
             ('hood + EPDM (3x3 rim tops, 3x1 steps and front)', H | foam | ffoam),
             ('full kit (EPDM + grommets + screws)', base | allputty),
             ('full kit without the 3x1 step-face strips', H | top_foam | ffoam | screws | ports | allputty),
             ('full kit without the front-face 3x1', H | foam | screws | ports | allputty)]
    leak = {}
    if os.environ.get('LEAK_CASE'): cases = [cases[int(os.environ['LEAK_CASE'])]]   # debugging: one case
    for a in (0, 7):
        for name, add in cases:
            air = ~(S | d[f'A{a}'] | lid | add)
            lab, _ = ndimage.label(air)
            ls = set(np.unique(lab[src & air])) - {0}; ld = set(np.unique(lab[dst & air])) - {0}
            p = shortest_path(air, src, dst) if ls & ld else None
            res = dict(sealed=not (ls & ld))
            if p is not None:
                P = np.c_[xs[p[:, 2]], ys[p[:, 1]], zs[p[:, 0]]]
                k = int(np.argmax(P[:, 2])); res['path_highest_point'] = [round(float(v), 2) for v in P[k]]
                res['path_length_mm'] = round(len(P) * R, 1)
            leak[f'{name} @ {a} deg'] = res
            if p is not None and os.environ.get('LEAK_DUMP'):   # debugging: LEAK_DUMP=<dir> saves each open path
                np.save(os.path.join(os.environ['LEAK_DUMP'], f'path_{g.LANE}_{a}_{len(leak)}.npy'), P)
            print(a, name, res, flush=True)
    out['leak'] = leak
    out['leak_method'] = ('6-connected shortest air path from inside the hood (Z 45-50) to the bay (Z 30) through the 0.25 mm stack; '
                          'chamber above the tray floor lidded (Y<229.5, Z>65.2) so only paths past the hood count; trigger at 0 and 7 deg')
    json.dump(out, open(f'check5{g.SFX}.json', 'w'), indent=1)


if __name__ == '__main__':
    main()
