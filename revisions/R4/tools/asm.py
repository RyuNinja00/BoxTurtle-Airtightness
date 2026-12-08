import sys, os; sys.path.insert(0, os.path.dirname(os.path.abspath(__file__))); from paths import *
import pickle, re, numpy as np, sys
from bigstep import R, N, typ, cp, ax
E = pickle.load(open(str(V1STEP/'ents.pkl'), 'rb'))
T = {i: typ(s) for i, s in E.items()}
prod_name = {i: re.findall(r"'([^']*)'", s)[1] if len(re.findall(r"'([^']*)'", s)) > 1 else '' for i, s in E.items() if T[i] == 'PRODUCT'}
form2prod = {i: R(s)[0] for i, s in E.items() if T[i].startswith('PRODUCT_DEFINITION_FORMATION')}
pd2prod = {i: form2prod.get(R(s)[0]) for i, s in E.items() if T[i] == 'PRODUCT_DEFINITION'}
nauo = {i: R(s)[:2] for i, s in E.items() if T[i] == 'NEXT_ASSEMBLY_USAGE_OCCURRENCE'}  # parent_pd, child_pd
pds = {i: R(s)[0] for i, s in E.items() if T[i] == 'PRODUCT_DEFINITION_SHAPE'}
pds_by_target = {}
for i, t in pds.items(): pds_by_target.setdefault(t, []).append(i)
cdsr = {R(s)[1]: R(s)[0] for i, s in E.items() if T[i] == 'CONTEXT_DEPENDENT_SHAPE_REPRESENTATION'}  # pds -> rel
def nauo_transform(n, conv):
    rel = cdsr[pds_by_target[n][0]]; s = E[rel]
    idt = re.search(r'REPRESENTATION_RELATIONSHIP_WITH_TRANSFORMATION\s*\(\s*#(\d+)', s).group(1)
    a1, a2 = R(E[int(idt)])[:2]
    o1, M1 = ax(E, a1); o2, M2 = ax(E, a2)
    if conv == 0:  # child->parent: p' = M2 M1^T (p - o1) + o2
        Rm = M2 @ M1.T; t = o2 - Rm @ o1
    else:
        Rm = M1 @ M2.T; t = o1 - Rm @ o2
    return Rm, t
children = {}
for n, (p, c) in nauo.items(): children.setdefault(p, []).append((n, c))
allchild = {c for p, c in nauo.values()}
roots = [p for p in children if p not in allchild]
def instances(target_pd, conv):
    out = []
    def walk(pd, Rm, t, path):
        if pd == target_pd: out.append((Rm, t, path)); return
        for n, c in children.get(pd, []):
            r, tt = nauo_transform(n, conv)
            walk(c, Rm @ r, Rm @ tt + t, path + [prod_name.get(pd2prod.get(c), '?')])
    for r0 in roots: walk(r0, np.eye(3), np.zeros(3), [])
    return out
def brep_vertices(pd):
    reps = set()
    for p in pds_by_target.get(pd, []):
        for i, s in E.items():
            pass
    return None
# shape rep lookup: SHAPE_DEFINITION_REPRESENTATION(#pds,#rep)
sdr = {}
for i, s in E.items():
    if T[i] == 'SHAPE_DEFINITION_REPRESENTATION': a, b = R(s)[:2]; sdr.setdefault(a, []).append(b)
srr = {}
for i, s in E.items():
    if T[i] == 'SHAPE_REPRESENTATION_RELATIONSHIP': a, b = R(s)[:2]; srr.setdefault(a, []).append(b); srr.setdefault(b, []).append(a)
def solids_of_pd(pd):
    reps = []
    for p in pds_by_target.get(pd, []): reps += sdr.get(p, [])
    seen = set(reps); stack = list(reps); sol = []
    while stack:
        r = stack.pop()
        if T.get(r) in ('ADVANCED_BREP_SHAPE_REPRESENTATION', 'MANIFOLD_SURFACE_SHAPE_REPRESENTATION', 'SHAPE_REPRESENTATION'):
            for it in R(E[r].split(',(', 1)[1].split(')', 1)[0]):
                if T.get(it) in ('MANIFOLD_SOLID_BREP', 'BREP_WITH_VOIDS'): sol.append(it)
        for q in srr.get(r, []):
            if q not in seen: seen.add(q); stack.append(q)
    return sol
KEEP = {'MANIFOLD_SOLID_BREP', 'BREP_WITH_VOIDS', 'ORIENTED_CLOSED_SHELL', 'CLOSED_SHELL', 'ADVANCED_FACE', 'FACE_BOUND', 'FACE_OUTER_BOUND', 'EDGE_LOOP', 'ORIENTED_EDGE', 'EDGE_CURVE', 'VERTEX_POINT', 'CARTESIAN_POINT'}
def vertices(solid):
    seen = set(); st = [solid]; pts = []
    while st:
        i = st.pop()
        if i in seen: continue
        seen.add(i)
        if T[i] == 'VERTEX_POINT': pts.append(cp(E, R(E[i])[0])); continue
        if T[i] in KEEP: st += R(E[i])
    return np.array(pts)
