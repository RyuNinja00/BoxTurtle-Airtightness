import sys, os; sys.path.insert(0, os.path.dirname(os.path.abspath(__file__))); from paths import *
import pickle, numpy as np, sys, json
from slicer import *
P = pickle.load(open('aligned.pkl', 'rb'))
idx = {e['id']: e for e in json.load(open(str(REPO)+'/revisions/R2/reference/reference_index.json'))}
W = (-6, 40, 170, 240); RES = 0.25
stat = ['tray', 'frame_left', 'frame_right', 'motor_mount', 'retainer', 'gearbox_cover']
zs = np.arange(40.25, 116, 1.0)
cache = {}
def occ(name, z, tris=None):
    key = (name, z)
    if tris is None:
        if key not in cache: cache[key] = raster(section(P[name], z), *W, RES)[0]
        return cache[key]
    return raster(section(tris, z), *W, RES)[0]
xs = np.arange(W[0] + RES / 2, W[1], RES); ys = np.arange(W[2] + RES / 2, W[3], RES)
def boxmask(b, z):
    if not (b[2] <= z <= b[5]): return np.zeros((len(ys), len(xs)), bool)
    return np.outer((ys > b[1]) & (ys < b[4]), (xs > b[0]) & (xs < b[3]))
switch_body = [idx[i]['box'] for i in (20, 21)]   # D2F body (not the hinge lever)
def collisions(ang):
    T = rotx(P['trigger'], ang); res = {}
    for z in zs:
        t = occ('trigger', z, T)
        if not t.any(): continue
        for n in stat:
            a = (t & occ(n, z)).sum() * RES * RES
            if a > 0: res[n] = res.get(n, 0) + a
        sb = np.zeros_like(t)
        for b in switch_body: sb |= boxmask(b, z)
        a = (t & sb).sum() * RES * RES
        if a > 0: res['switch_body'] = res.get('switch_body', 0) + a
    return res
if __name__ == '__main__':
    for ang in list(range(-30, 31, 2)):
        r = collisions(ang)
        print(f'{ang:+4d} deg', {k: round(v, 1) for k, v in r.items()} or 'free')
