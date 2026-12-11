"""R5 printable TPU seals for BT-H20 (print in TPU 95A or softer).

BT-H21 lead grommet: two identical halves, split along the row of wire channels. Each half is a
snap-in plug for the 13 x 7.6 mm lead port: a bottom flange under the floor, a 0.1 mm
interference plug through the 2 mm floor, and a chamfered retaining lip on top. There are five
vertical channels (switch 2 + LED 3), bored 0.1 mm under the wire OD; variants for 1.2 / 1.4 / 1.6 mm.

BT-H22 PTFE grommet: two mirror halves split through the tube axis, with the 4 mm PTFE bore
(3.9 mm, 0.1 mm grip) inclined like the CAD tube where it crosses the floor.

BT-H24 TPU washer under the M3x20 head in the retainer post counterbore (6.0 / 3.2 x 1.2 mm). Unused since the LDO
re-cut (2026-12-11), which has no retainer post.

Every half is a single-interval heightfield normal to its split face (so it prints split-face-down
with no supports) and is meshed with hood5.mesh. Outputs go to the R5 build dir.
"""
import sys, os; sys.path.insert(0, os.path.dirname(os.path.abspath(__file__))); import r5paths  # noqa: E401,F401
import json, numpy as np
import geom5 as g, hood5 as h

PX = 0.15                      # heightfield pixel
FLANGE = dict(z0=h.Z_BOT - 1.2, grow=1.5)      # under the floor
PLUG_GROW = 0.1                # interference in the port
LIP = dict(z1=h.Z_FLOOR + 0.8, grow=0.7, top_grow=0.1)   # retaining lip above the floor, chamfered lead-in
WIRE_PITCH = 2.2
WIRE_SIZES = (1.2, 1.4, 1.6)
PTFE_BORE = 3.9


def outline_grow(z):
    """Ellipse growth (mm) of the grommet outline at height z."""
    if z < h.Z_BOT: return FLANGE['grow']
    if z <= h.Z_FLOOR: return PLUG_GROW
    f = (z - h.Z_FLOOR) / (LIP['z1'] - h.Z_FLOOR)            # lip: full size at the floor top, chamfered to the top
    return LIP['grow'] + (LIP['top_grow'] - LIP['grow']) * max(0.0, (f - 0.25) / 0.75)


def desaddle(b, t, q=0.02):
    """Quantise heights to q and remove 2x2 checkerboard (saddle) patterns, which would give
    non-manifold vertical edges; each fix moves a surface by at most one step."""
    b = np.round(b / q) * q; t = np.round(t / q) * q
    for a in (b, t):
        for _ in range(50):
            p00, p01, p10, p11 = a[:-1, :-1], a[:-1, 1:], a[1:, :-1], a[1:, 1:]
            sad = (p00 == p11) & (p01 == p10) & (p00 != p01) & ~np.isnan(p00) & ~np.isnan(p01)
            if not sad.any(): break
            j, i = np.nonzero(sad)
            m = np.maximum(p00[sad], p01[sad]) if a is b else np.minimum(p00[sad], p01[sad])
            for jj, ii, mm in zip(j, i, m): a[jj:jj + 2, ii:ii + 2] = mm
    return b, t


def remap(T, M, off):
    """T in (u, v, w) -> physical p = M @ (u, v, w) + off; keep outward winding."""
    P = T @ np.asarray(M, float).T + off
    return P[:, ::-1] if np.linalg.det(M) < 0 else P


def lead_half(wire_d):
    c = h.WIRE_PORT['c']; ax, ay = h.WIRE_PORT['ax'], h.WIRE_PORT['ay']
    us = np.arange(c[0] - ax - 2.0 + PX / 2, c[0] + ax + 2.0, PX)            # u = X
    vs = np.arange(FLANGE['z0'] + PX / 2, LIP['z1'], PX)                    # v = Z
    U, Vv = np.meshgrid(us, vs)
    grow = np.vectorize(outline_grow)(Vv)
    A = ax + grow; B = ay + grow
    inside = np.abs(U - c[0]) < A
    w_out = np.where(inside, B * np.sqrt(np.clip(1 - ((U - c[0]) / A) ** 2, 0, 1)), 0)   # half-width in Y at (x, z)
    rw = (wire_d - 0.1) / 2
    groove = np.zeros_like(U)
    for k in range(-2, 3):
        xc = c[0] + k * WIRE_PITCH
        groove = np.maximum(groove, np.sqrt(np.clip(rw ** 2 - (U - xc) ** 2, 0, None)))
    b = groove; t = w_out
    ok = inside & (t - b > 0.3)
    b, t = desaddle(np.where(ok, b, np.nan), np.where(ok, t, np.nan))
    T = h.mesh(us, vs, b, t)
    # +Y half in assembly: x = u, y = c_y + w, z = v
    asm = remap(T, [[1, 0, 0], [0, 0, 1], [0, 1, 0]], [0, c[1], 0])
    prt = T - [us[0], vs[0], 0]
    return asm, prt


def ptfe_halves():
    c = g.tube_centreline(); tp = np.array(h.tube_floor_point())
    # tube direction at the floor (in the YZ plane)
    i = np.argmin(np.abs(c[:, 2] - tp[2])); j = min(i + 1, len(c) - 1); i = max(j - 2, 0)
    dvec = c[j] - c[i]; dyz = np.array([dvec[1], dvec[2]]); dyz /= np.linalg.norm(dyz)
    ax, ay = h.TUBE_PORT['ax'], h.TUBE_PORT['ay']
    us = np.arange(tp[1] - ay - 2.0 + PX / 2, tp[1] + ay + 2.0, PX)          # u = Y
    vs = np.arange(FLANGE['z0'] + PX / 2, LIP['z1'], PX)                    # v = Z
    U, Vv = np.meshgrid(us, vs)
    grow = np.vectorize(outline_grow)(Vv)
    A = ax + grow; B = ay + grow                                           # A along X (split), B along Y
    inside = np.abs(U - tp[1]) < B
    w_out = np.where(inside, A * np.sqrt(np.clip(1 - ((U - tp[1]) / B) ** 2, 0, 1)), 0)
    # distance in the YZ plane from the bore axis through (tp_y, tp_z) along dyz
    ry, rz = U - tp[1], Vv - tp[2]
    dist = np.abs(ry * dyz[1] - rz * dyz[0])
    groove = np.sqrt(np.clip((PTFE_BORE / 2) ** 2 - dist ** 2, 0, None))
    ok = inside & (w_out - groove > 0.3)
    b, t = desaddle(np.where(ok, groove, np.nan), np.where(ok, w_out, np.nan))
    T = h.mesh(us, vs, b, t)
    A_asm = remap(T, [[0, 0, 1], [1, 0, 0], [0, 1, 0]], [tp[0], 0, 0])     # +X half: x = tp_x + w, y = u, z = v
    B_asm = remap(T, [[0, 0, -1], [1, 0, 0], [0, 1, 0]], [tp[0], 0, 0])    # -X half
    A_prt = T - [us[0], vs[0], 0]
    B_prt = remap(T, [[-1, 0, 0], [0, 1, 0], [0, 0, 1]], [us[-1] + PX / 2, -vs[0], 0])   # mirror image for printing
    return A_asm, B_asm, A_prt, B_prt, dict(port_centre=tp.round(2).tolist(), bore_dir_yz=dyz.round(3).tolist(),
                                            bore_angle_from_horizontal_deg=round(float(np.degrees(np.arctan2(dyz[1], dyz[0]))), 1))


def washer():
    xs = np.arange(-3.05, 3.1, PX); X, Y = np.meshgrid(xs, xs); R = np.hypot(X, Y)
    ok = (R <= 3.0) & (R >= 1.6)
    b = np.where(ok, 0.0, np.nan); t = np.where(ok, 1.2, np.nan)
    return h.mesh(xs, xs, b, t)


if __name__ == '__main__':
    rep = {}
    def out(name, T):
        h.write_stl(name, T, name[:-4]); rep[name] = h.check_mesh(T)
    for wd in WIRE_SIZES:
        asm, prt = lead_half(wd)
        out(f'BT-H21_lead_grommet_half_w{wd:.1f}_TPU_print.stl', prt)
        if wd == 1.4:
            out('BT-H21_lead_grommet_half_w1.4_TPU_assembly_plusY.stl', asm)
    A_asm, B_asm, A_prt, B_prt, info = ptfe_halves()
    out('BT-H22_ptfe_grommet_A_TPU_print.stl', A_prt); out('BT-H22_ptfe_grommet_B_TPU_print.stl', B_prt)
    out('BT-H22_ptfe_grommet_A_TPU_assembly.stl', A_asm); out('BT-H22_ptfe_grommet_B_TPU_assembly.stl', B_asm)
    out('BT-H24_post_washer_TPU_print.stl', washer())
    rep['ptfe_grommet'] = info
    json.dump(rep, open('grommets_mesh.json', 'w'), indent=1); print(json.dumps(rep, indent=1))
