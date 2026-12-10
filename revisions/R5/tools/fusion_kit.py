"""Build the R5 Fusion 360 kit: every R5 part placed in the V1 / BTE assembly frame for all four lanes,
EPDM seal pieces, and a Fusion 360 script that assembles them with the two upstream STEP files.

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


def rim_strip(sfx):
    """Compressed 3x3 EPDM on the rim tops (wall top to wall top + GAP), for visualisation."""
    d = np.load(f'hood_hf_0.5{sfx}.npz'); xs, ys, t = d['xs'], d['ys'], d['t']
    wall = ~np.isnan(t) & (t > h.Z_FLOOR + 0.5) & (t < 69)
    X, Y = np.meshgrid(xs, ys)
    wall &= np.hypot(X - h.POST['c'][0], Y - h.POST['c'][1]) > h.POST['r'] + 0.3
    for cx, cy in h.JACKS: wall &= ~((np.hypot(X - cx, Y - cy) <= h.JACK['r'] + 0.3) & (t < 45))
    b = np.where(wall, t, np.nan); tt = np.where(wall, t + h.GAP, np.nan)
    return h.mesh(xs, ys, b, tt)


DOOR_DESC = {1: 'left end from the door, AFC side', 2: 'second from left', 3: 'third from left', 4: 'right end from the door'}
VARIANT = {1: 'AFC-end: steps forward behind the AFC drivers', 2: 'notched under the enclosure skirt mount',
           3: 'notched under the enclosure skirt mount', 4: 'standard'}


def main():
    out = os.path.join(os.getcwd(), KIT); pdir = os.path.join(out, 'parts'); sdir = os.path.join(out, 'BuildR5Assembly')
    shutil.rmtree(out, ignore_errors=True); os.makedirs(pdir); os.makedirs(os.path.join(sdir, 'cad'))
    lead_p = rd('BT-H21_lead_grommet_half_w1.4_TPU_assembly_plusY.stl')
    lead_m = lead_p.copy(); lead_m[..., 1] = 2 * h.WIRE_PORT['c'][1] - lead_m[..., 1]; lead_m = lead_m[:, ::-1]
    gA = rd('BT-H22_ptfe_grommet_A_TPU_assembly.stl'); gB = rd('BT-H22_ptfe_grommet_B_TPU_assembly.stl')
    w = rd('BT-H24_post_washer_TPU_print.stl') + [h.POST['c'][0], h.POST['c'][1], h.POST['z_cb'] - 1.2]
    gauge = rd('BT-H20G_rim_gauge_PLA_assembly.stl')
    comps = []
    for v1 in range(1, 5):
        door = 5 - v1; sfx = '' if v1 == 1 else f'_L{v1}'
        dx = np.array([90.0 * (v1 - 1), 0, 0]); L = f'L{door}'
        lead_off = np.zeros(3)
        if v1 == 4: lead_off = np.array([h.LEAD_PORT_LANE4[0] - h.WIRE_PORT['c'][0], h.LEAD_PORT_LANE4[1] - h.WIRE_PORT['c'][1], 0])
        putty = dict(h.PUTTY); putty.update(h.PUTTY_LANE4 if v1 == 4 else {})
        files = []
        def put(name, T, label):
            fn = f'{L}_{name}.stl'; h.write_stl(os.path.join(pdir, fn), T + dx, f'{name} lane {L}'); files.append([label, fn])
        put('BT-H20_hood', rd(f'BT-H20_L{door}_trigger_hood_ABS_assembly.stl'), f'BT-H20 hood L{door} (ABS) - {VARIANT[door]}')
        put('BT-H21_lead_grommet_plusY', lead_p + lead_off, 'BT-H21 lead grommet half +Y (TPU)')
        put('BT-H21_lead_grommet_minusY', lead_m + lead_off, 'BT-H21 lead grommet half -Y (TPU)')
        put('BT-H22_ptfe_grommet_A', gA, 'BT-H22 PTFE grommet A (TPU)')
        put('BT-H22_ptfe_grommet_B', gB, 'BT-H22 PTFE grommet B (TPU)')
        put('BT-H24_post_washer', w, 'BT-H24 post washer (TPU)')
        put('EPDM_3x3_rim_compressed', rim_strip(sfx), 'EPDM 3x3 rim strip, compressed (marker)')
        for si, bb in enumerate(h.SEAM_STRIPS):
            put(f'EPDM_3x1_seam_strip_{"LR"[si]}', box(*bb), f'EPDM 3x1 strip under the front seam ({"left" if si == 0 else "right"} of the window)')
        for n, bb in putty.items():
            put('EPDM_' + n, box(*bb), 'EPDM ' + h.EPDM_KIND[n] + ': ' + n.replace('_', ' '))
        comps.append([f'R5 Lane L{door} ({DOOR_DESC[door]}) - V1 lane {v1}', files])
    h.write_stl(os.path.join(pdir, 'L4_BT-H20G_rim_gauge.stl'), gauge, 'BT-H20G rim gauge (lane L4 position)')
    comps.append(['R5 Rim gauge BT-H20G (fits lane L4; hidden)', [['BT-H20G rim gauge (PLA)', 'L4_BT-H20G_rim_gauge.stl']]])
    json.dump(comps, open(os.path.join(sdir, 'parts.json'), 'w'), indent=1)
    shutil.copy(os.path.join(os.path.dirname(os.path.abspath(__file__)), 'fusion', 'BuildR5Assembly.py'), sdir)
    shutil.copy(os.path.join(os.path.dirname(os.path.abspath(__file__)), 'fusion', 'BuildR5Assembly.manifest'), sdir)
    shutil.copy(os.path.join(os.path.dirname(os.path.abspath(__file__)), 'fusion', 'README.txt'), out)
    os.rename(pdir, os.path.join(sdir, 'parts'))
    print('kit at', out, sum(len(c[1]) for c in comps), 'meshes')


if __name__ == '__main__':
    main()
