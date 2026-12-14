"""Copy the D1 print STLs into print/4_desiccant/ with plain names, write parts.json and copy the guide pictures.

Usage (from revisions/D1/tools, after build_d1.py, figs_d1.py and check_d1.py):  python3 -I make_kit_d1.py
print/4_desiccant/README.md is written by hand and is not touched.
"""
import os, json, shutil, trimesh, numpy as np

HERE = os.path.dirname(os.path.abspath(__file__))
D1 = os.path.dirname(HERE)
REPO = os.path.dirname(os.path.dirname(D1))
OUT = os.path.join(REPO, 'print', '4_desiccant')
IMG = os.path.join(OUT, 'images')
ABS = 1.04  # g/cm3
FILES = [  # (source, kit name, qty for four lanes, note)
    ('BT-D01T_slot_test_cup_print.stl', 'BT-D01T_slot_test_cup_ABS.stl', 1, 'print first: shake your beads in it'),
    ('BT-D02_cartridge_rail_print.stl', 'BT-D02_cartridge_rail_ABS.stl', 4, 'one per cartridge, 2 x M3x8 BHCS + roll-in T-nuts'),
    ('BT-D01_desiccant_cartridge_print.stl', 'BT-D01_desiccant_cartridge_ABS.stl', 4, 'closed end down, no supports'),
    ('BT-D03_refill_cap_print.stl', 'BT-D03_refill_cap_ABS.stl', 4, 'flange down'),
]
os.makedirs(IMG, exist_ok=True)
parts = []
for src, dst, qty, note in FILES:
    shutil.copyfile(os.path.join(D1, src), os.path.join(OUT, dst))
    m = trimesh.load(os.path.join(OUT, dst))
    assert m.is_watertight and m.is_volume, dst
    on_bed = (m.triangles_center[:, 2] < 0.01) & (m.face_normals[:, 2] < -0.99)
    parts.append({'file': dst, 'qty': qty, 'material': 'ABS or ASA', 'size_mm': [round(x, 1) for x in m.extents],
                  'bed_contact_mm2': round(float(m.area_faces[on_bed].sum()), 0), 'volume_cm3': round(m.volume / 1000, 2),
                  'mass_g_solid': round(m.volume / 1000 * ABS, 1), 'note': note})
tot = sum(p['mass_g_solid'] * p['qty'] for p in parts)
json.dump({'kit': 'D1 desiccant cartridges', 'parts': parts, 'total_mass_g_ABS': round(tot, 0),
           'min_bed_mm': [max(p['size_mm'][0] for p in parts), max(p['size_mm'][1] for p in parts)]},
          open(os.path.join(OUT, 'parts.json'), 'w'), indent=1)
for f in ('d1_overview.png', 'd1_section_L1.png', 'd1_hook_detail.png', 'd1_parts.png'):
    shutil.copyfile(os.path.join(D1, 'figures', f), os.path.join(IMG, f))
print(json.dumps(parts, indent=1), '\ntotal g', round(tot))
