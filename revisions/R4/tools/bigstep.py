import sys, os; sys.path.insert(0, os.path.dirname(os.path.abspath(__file__))); from paths import *
import re, numpy as np, pickle, sys, os
def parse(path):
    ents = {}; buf = ''
    with open(path, errors='ignore') as f:
        started = False
        for line in f:
            if not started:
                if line.startswith('DATA;'): started = True
                continue
            buf += line.strip()
            if buf.endswith(';'):
                m = re.match(r'#(\d+)\s*=\s*(.*);$', buf, re.S)
                if m: ents[int(m.group(1))] = m.group(2)
                buf = ''
    return ents
R = lambda s: [int(x) for x in re.findall(r'#(\d+)', s)]
N = lambda s: [float(x) for x in re.findall(r'[-+]?\d*\.?\d+(?:[eE][-+]?\d+)?', s)]
def typ(s): return s.split('(', 1)[0].strip() if not s.startswith('(') else 'COMPLEX'
def cp(E, i): return np.array(N(E[i].split(',', 1)[1])[:3])
def dirv(E, i): v = np.array(N(E[i].split(',', 1)[1])[:3]); return v / np.linalg.norm(v)
def ax(E, i):
    r = R(E[i]); o = cp(E, r[0]); z = dirv(E, r[1]) if len(r) > 1 else np.array([0, 0, 1.]); x = dirv(E, r[2]) if len(r) > 2 else (np.array([1., 0, 0]) if abs(z[0]) < .9 else np.array([0, 1., 0]))
    x = x - z * (x @ z); x /= np.linalg.norm(x); y = np.cross(z, x)
    return o, np.c_[x, y, z]
if __name__ == '__main__':
    src = sys.argv[1]; E = parse(src); print('entities', len(E))
    V1STEP.mkdir(parents=True, exist_ok=True); pickle.dump(E, open(str(V1STEP/'ents.pkl'), 'wb'), protocol=4)
