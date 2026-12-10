"""Build the R5 Fusion 360 kit: every R5 part placed in the V1 / BTE assembly frame for all four lanes,
seal and putty markers, and a Fusion 360 script that assembles them with the two upstream STEP files.

Output: $R5_BUILD/R5_Fusion_Kit/ (parts/*.stl, BuildR5Assembly/BuildR5Assembly.py + .manifest, README.txt).
The STEP files are not generated here: copy BoxTurtle.step (upstream/BoxTurtle_V1_Cad.zip) and
'BTE V1.0.step' (ArmoredTurtle/BoxTurtle-Enclosure CAD.zip) into BuildR5Assembly/cad/.
"""
import sys, os; sys.path.insert(0, os.path.dirname(os.path.abspath(__file__))); import r5paths  # noqa: E401,F401
import json, struct, shutil, numpy as np
import hood5 as h

LANE_PITCH = 90.0
KIT = 'R5_Fusion_Kit'


def rd(p):
    d = open(p, 'rb').read(); n = struct.unpack('<I', d[80:84])[0]
    return np.frombuffer(d[84:], dtype=np.dtype([('n', '<3f4'), ('v', '<9f4'), ('a', '<u2')]), count=n)['v'].reshape(-1, 3, 3).astype(float)


def box(x0, x1, y0, y1, z0, z1):
    v = np.array([[x, y, z] for z in (z0, z1) for y in (y0, y1) for x in (x0, x1)], float)
    q = [(0, 2, 3, 1), (4, 5, 7, 6), (0, 1, 5, 4), (2, 6, 7, 3), (0, 4, 6, 2), (1, 3, 7, 5)]
    return np.array([[v[a], v[b], v[c]] for a, b, c, d in q for (a, b, c) in ((a, b, c), (a, c, d))])


def rim_strip():
    """Compressed 3x3 EPDM on the rim tops (wall top to wall top + GAP), for visualisation."""
    d = np.load('hood_hf_0.5.npz'); xs, ys, t = d['xs'], d['ys'], d['t']
    wall = ~np.isnan(t) & (t > h.Z_FLOOR + 0.5) & (t < 69)
    # drop the post and jack bosses (not rim)
    X, Y = np.meshgrid(xs, ys)
    wall &= np.hypot(X - h.POST['c'][0], Y - h.POST['c'][1]) > h.POST['r'] + 0.3
    for cx, cy in h.JACKS: wall &= ~((np.hypot(X - cx, Y - cy) <= h.JACK['r'] + 0.3) & (t < 45))
    b = np.where(wall, t, np.nan); tt = np.where(wall, t + h.GAP, np.nan)
    return h.mesh(xs, ys, b, tt)


def main():
    out = os.path.join(os.getcwd(), KIT); pdir = os.path.join(out, 'parts'); sdir = os.path.join(out, 'BuildR5Assembly')
    shutil.rmtree(out, ignore_errors=True); os.makedirs(pdir); os.makedirs(os.path.join(sdir, 'cad'))
    hood = rd('BT-H20_lane_trigger_hood_ABS_assembly.stl'); hood_nj = rd('BT-H20_lane_trigger_hood_ABS_nojacks_assembly.stl')
    lead_p = rd('BT-H21_lead_grommet_half_w1.4_TPU_assembly_plusY.stl')
    lead_m = lead_p.copy(); lead_m[..., 1] = 2 * h.WIRE_PORT['c'][1] - lead_m[..., 1]; lead_m = lead_m[:, ::-1]
    gA = rd('BT-H22_ptfe_grommet_A_TPU_assembly.stl'); gB = rd('BT-H22_ptfe_grommet_B_TPU_assembly.stl')
    w = rd('BT-H24_post_washer_TPU_print.stl') + [h.POST['c'][0], h.POST['c'][1], h.POST['z_cb'] - 1.2]
    gauge = rd('BT-H20G_rim_gauge_PLA_assembly.stl')
    strip = rim_strip()
    markers = {'MARK_putty_rib_notch': box(*h.PUTTY['rib_notch_rear_right']),
               'MARK_putty_seam_end_L': box(*h.PUTTY['seam_end_left']),
               'MARK_putty_seam_end_R': box(*h.PUTTY['seam_end_right']),
               'MARK_foil_tape_front_seam': box(h.SEAM_TAPE[0], h.SEAM_TAPE[1], h.SEAM_TAPE[2], h.SEAM_TAPE[3], 56.5, 57.0)}
    comps = []
    for k in range(4):
        dx = np.array([k * LANE_PITCH, 0, 0]); L = f'L{k + 1}'
        files = []
        def put(name, T, label):
            fn = f'{L}_{name}.stl'; h.write_stl(os.path.join(pdir, fn), T + dx, f'{name} lane {k + 1}'); files.append([label, fn])
        put('BT-H20_hood' + ('_nojacks' if k == 3 else ''), hood_nj if k == 3 else hood, 'BT-H20 hood (ABS)' + (' - no jacks' if k == 3 else ''))
        put('BT-H21_lead_grommet_plusY', lead_p, 'BT-H21 lead grommet half +Y (TPU)')
        put('BT-H21_lead_grommet_minusY', lead_m, 'BT-H21 lead grommet half -Y (TPU)')
        put('BT-H22_ptfe_grommet_A', gA, 'BT-H22 PTFE grommet A (TPU)')
        put('BT-H22_ptfe_grommet_B', gB, 'BT-H22 PTFE grommet B (TPU)')
        put('BT-H24_post_washer', w, 'BT-H24 post washer (TPU)')
        put('EPDM_3x3_rim_compressed', strip, 'EPDM 3x3 rim strip, compressed (marker)')
        for n, T in markers.items(): put(n, T, n.replace('MARK_', 'marker: ').replace('_', ' '))
        comps.append([f'R5 Lane {k + 1} (X {k * 90 - 30:.0f}..{k * 90 + 60:.0f})', files])
    h.write_stl(os.path.join(pdir, 'L1_BT-H20G_rim_gauge.stl'), gauge, 'BT-H20G rim gauge lane 1')
    comps.append(['R5 Rim gauge BT-H20G (lane 1, hidden)', [['BT-H20G rim gauge (PLA)', 'L1_BT-H20G_rim_gauge.stl']]])
    json.dump(comps, open(os.path.join(sdir, 'parts.json'), 'w'), indent=1)
    shutil.copy(os.path.join(os.path.dirname(os.path.abspath(__file__)), 'fusion', 'BuildR5Assembly.py'), sdir)
    shutil.copy(os.path.join(os.path.dirname(os.path.abspath(__file__)), 'fusion', 'BuildR5Assembly.manifest'), sdir)
    shutil.copy(os.path.join(os.path.dirname(os.path.abspath(__file__)), 'fusion', 'README.txt'), out)
    os.rename(pdir, os.path.join(sdir, 'parts'))
    print('kit at', out, sum(len(c[1]) for c in comps), 'meshes')


if __name__ == '__main__':
    main()
