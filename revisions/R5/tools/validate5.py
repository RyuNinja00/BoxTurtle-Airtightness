"""Assemble revisions/R5/validation.json from the R5 build outputs (check5*.json, mesh reports) and reimport
every print STL with trimesh (watertight, Euler genus, volume, sha256). Run after run_r5.sh.

    python3 -I validate5.py            (writes $R5_BUILD/validation.json)
"""
import sys, os; sys.path.insert(0, os.path.dirname(os.path.abspath(__file__))); import r5paths  # noqa: E401,F401
import glob, json, hashlib, datetime
import geom5 as g, hood5 as h


def reimport(fn):
    import trimesh
    m = trimesh.load(fn, force='mesh', process=True)
    return dict(triangles=int(len(m.faces)), bodies=len(m.split(only_watertight=False)), watertight=bool(m.is_watertight), winding_consistent=bool(m.is_winding_consistent),
                genus=int(round(1 - m.euler_number / 2)) if m.is_watertight else None, volume_mm3=round(float(m.volume), 1),
                extents_mm=[round(float(v), 2) for v in m.extents], sha256=hashlib.sha256(open(fn, 'rb').read()).hexdigest())


def main():
    lanes = {}
    for v1 in (1, 2, 3, 4):
        sfx = ('' if v1 == 1 else f'_L{v1}') + g.LDO_SFX
        c = json.load(open(f'check5{sfx}.json'))
        lanes[f'L{5 - v1} (V1 lane {v1})'] = c
    meshes = {os.path.basename(f): json.load(open(f)) for f in sorted(glob.glob('BT-H2*_mesh.json')) + ['grommets_mesh.json'] if os.path.exists(f)}
    stls = {}
    for f in sorted(glob.glob('BT-H20*_print.stl')) + sorted(glob.glob('BT-H2[12]*_print.stl')):
        stls[os.path.basename(f)] = reimport(f)
    L = g.LDO
    out = dict(
        revision='R5, LDO re-cut (2026-12-11)',
        date=str(datetime.date.today()),
        status='CAD only; nothing printed, fitted or physically tested',
        lane_naming='L1..L4 left to right standing at the enclosure door = V1 STEP lanes 4..1',
        tray_source=('LDO injection-moulded tray modelled from owner measurements (geom5.LDO): flat underside at Z 57, '
                     f"{L['slot_w']} mm slot for the blue block (joints, LED lead notch and block-to-rail gap treated as open), "
                     f"{L['pocket_w']} mm open-bottom pockets {L['pocket_len']} mm back from the 2.5 mm end wall and {L['pocket_depth']} mm deep "
                     '(closed to the chamber), no front lip or seam; through-holes, slot rear edge and leg top surface taken from the upstream '
                     'printed-tray STL. Pockets assumed centred in the legs (3.07 mm wall bottoms). Not a scan.'),
        hood=dict(outline=h.OUTLINE, wall=h.WALL, tongue_x=list(h.TONGUE_X), z_bot=h.Z_BOT, z_floor=h.Z_FLOOR, gap=h.GAP,
                  inserts=h.INSERTS, boss=h.BOSS, removed=['retainer post + BT-H24 washer', 'rail jack bosses', 'EPDM seam strips, seam-end patches, rib-notch plug',
                                                          'L1 step behind the AFC drivers and its retainer plugs']),
        seals={'rim': '3 mm wide x 3 mm EPDM on all wall tops, 1.8 mm under the flat underside (40 %); no towers',
               'steps': '3x1 EPDM on the tongue side-wall step faces against the tray end wall (required: the trace opens without them)',
               'front': '3x1 EPDM on the tongue front face to the panel (optional: the trace seals without it)',
               'mount_corner': '3x1 EPDM piece at the centre skirt mount-to-rail corner over the tongue wall (L2 left, L3 right)',
               'ports': 'TPU split grommets BT-H21 (leads) and BT-H22 (PTFE)',
               'screws': 'M3x20 SHCS from below into the two tray heat-set inserts; boss tops are the hard stop'},
        lanes=lanes, mesh_reports=meshes, stl_reimport=stls,
        enclosure_frame='BTE V1.0.step holds the BoxTurtle turned 180 deg about Z through X 150, Y 120 mm; extras5.py turns its parts into the V1 frame',
        reproducibility='run_r5.sh then validate5.py, from clean caches (about 20 min CPU)')
    json.dump(out, open('validation.json', 'w'), indent=1)
    for k, v in lanes.items():
        print(k, {n: r['sealed'] for n, r in v['leak'].items() if 'full kit (' in n}, v['fit']['static_parts_excl_insert_boss_seats_mm'])
    for k, v in stls.items(): print(k, v['bodies'], v['watertight'], v['volume_mm3'], v['extents_mm'])


if __name__ == '__main__':
    main()
