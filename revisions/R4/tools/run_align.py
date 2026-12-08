"""Align upstream V1 printed-part STLs to R2 assembly coordinates (exact match to STEP vertices)."""
import sys, os; sys.path.insert(0, os.path.dirname(os.path.abspath(__file__))); from paths import *
import json, pickle, numpy as np
from align import align
idx = {e['id']: e for e in json.load(open(str(REPO) + '/revisions/R2/reference/reference_index.json'))}
ref = str(REPO) + '/revisions/R2/reference/'
jobs = {'trigger': ('trigger_x4.stl', 11), 'tray': ('tray_plain_x4.stl', 8), 'frame_right': ('frame_right_x4.stl', 13),
        'frame_left': ('frame_left_x4.stl', 14), 'motor_mount': ('motor_mount_x4.stl', 12), 'retainer': ('a_feed_trigger_retainer_x4.stl', 29),
        'gearbox_cover': ('gearbox_cover_x4.stl', 10)}
out = {}; rep = {}
for k, (s, i) in jobs.items():
    r = align(str(V1STL) + '/' + s, ref + f'ctxpart_{i}.step', idx[i]['box']); out[k] = r['tris']
    rep[k] = dict(median_vertex_error_mm=float(r['score']), exact_fraction=float(r['frac_exact']))
    print(k.ljust(14), 'median NN %.4f mm' % r['score'], 'exact %.2f' % r['frac_exact'])
pickle.dump(out, open('aligned.pkl', 'wb')); json.dump(rep, open('alignment_report.json', 'w'), indent=1)
