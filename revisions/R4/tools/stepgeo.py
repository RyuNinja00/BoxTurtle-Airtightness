import sys, os; sys.path.insert(0, os.path.dirname(os.path.abspath(__file__))); from paths import *
import re, numpy as np
ENT = re.compile(r"#(\d+)\s*=\s*([A-Z0-9_]+)\s*\((.*?)\)\s*;", re.S)
def load(path):
    txt = open(path, errors='ignore').read()
    return {int(i): (t, a) for i, t, a in ENT.findall(txt)}
def nums(s): return [float(x) for x in re.findall(r"[-+]?\d*\.?\d+(?:[eE][-+]?\d+)?", s)]
def refs(s): return [int(x) for x in re.findall(r"#(\d+)", s)]
def pt(E, i): return np.array(nums(E[i][1].split(',', 1)[1]))
def placement(E, i):
    r = refs(E[i][1]); o = pt(E, r[0]); z = pt(E, r[1]) if len(r) > 1 else np.array([0, 0, 1.])
    return o, z / np.linalg.norm(z)
def circles(E):
    out = []
    for i, (t, a) in E.items():
        if t == 'CIRCLE':
            r = refs(a); rad = nums(a.split(',')[-1])[0]
            o, z = placement(E, r[0]); out.append((o, z, rad))
    return out
def cylinders(E):
    out = []
    for i, (t, a) in E.items():
        if t == 'CYLINDRICAL_SURFACE':
            r = refs(a); rad = nums(a.split(',')[-1])[0]; o, z = placement(E, r[0]); out.append((o, z, rad))
    return out
