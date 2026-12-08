import sys, os; sys.path.insert(0, os.path.dirname(os.path.abspath(__file__))); from paths import *
import sys;  from mincut import *
from scipy.sparse.csgraph import breadth_first_order
def build(S):
    air = ~S; ids = -np.ones(S.shape, np.int64); ids[air] = np.arange(air.sum()); n = int(air.sum())
    src, snk = n, n + 1; rows = []; cols = []; caps = []; cap = 25
    for ax in range(3):
        a = np.moveaxis(ids, ax, 0); b1 = a[:-1]; b2 = a[1:]; m = (b1 >= 0) & (b2 >= 0)
        u, v = b1[m], b2[m]; rows += [u, v]; cols += [v, u]; caps += [np.full(len(u), cap)] * 2
    bay, ch = seeds(S.shape, zs2, xs2); bb = ids[bay & air]; cc = ids[ch & air]; BIG = 10 ** 9
    rows += [np.full(len(bb), src), cc]; cols += [bb, np.full(len(cc), snk)]; caps += [np.full(len(bb), BIG), np.full(len(cc), BIG)]
    r = np.concatenate(rows); c = np.concatenate(cols); w = np.concatenate(caps).astype(np.int32)
    C = csr_matrix((w, (r, c)), shape=(n + 2, n + 2)); C.sum_duplicates()
    return C, ids, n
def cut(S):
    C, ids, n = build(S); res = maximum_flow(C, n, n + 1, method='dinic')
    Rr = (C - res.flow); Rr.data[Rr.data < 0] = 0; Rr.eliminate_zeros()
    reach = np.zeros(n + 2, bool); reach[breadth_first_order(Rr, n, directed=True, return_predecessors=False)] = True
    src_side = np.zeros(S.shape, bool); src_side[ids >= 0] = reach[ids[ids >= 0]]
    faces = []  # cut faces: air voxel on source side adjacent to air voxel not on source side
    for ax in range(3):
        a = np.moveaxis(src_side, ax, 0); air = np.moveaxis(~S, ax, 0)
        for d in (1, -1):
            A = a[:-1] if d == 1 else a[1:]; B = a[1:] if d == 1 else a[:-1]
            Aa = air[:-1] if d == 1 else air[1:]; Ba = air[1:] if d == 1 else air[:-1]
            m = A & Aa & Ba & ~B
            k = np.argwhere(m)
            if d == -1: k[:, 0] += 1
            k = np.moveaxis(k.T, 0, 0).T
            idx3 = np.insert(np.delete(k, 0, 1), ax, k[:, 0], 1) if False else None
            kk = k.copy(); order = [ax] + [i for i in range(3) if i != ax]
            full = np.zeros_like(kk); 
            for p, o in enumerate(order): full[:, o] = kk[:, p]
            faces.append(full)
    F = np.vstack(faces)
    pts = np.c_[xs2[F[:, 2]], ys2[F[:, 1]], zs2[F[:, 0]]]
    return res.flow_value / 100, pts, src_side
if __name__ == '__main__':
    import pickle
    St = static_stack()
    for ang in (0, 7):
        v, pts, ss = cut(St | trigger_stack(ang))
        pickle.dump(pts, open(f'cutpts_{ang}.pkl', 'wb'))
        print(f'{ang} deg: cut {v:.0f} mm2, {len(pts)} faces')
        # cluster by region
        from scipy.cluster.hierarchy import fcluster, linkage
        Z = linkage(pts[::1], 'single'); lab = fcluster(Z, 1.6, 'distance')
        for L in np.unique(lab):
            p = pts[lab == L]
            if len(p) < 4: continue
            print(f'   {len(p)*0.25:6.0f} mm2  X {p[:,0].min():.1f}..{p[:,0].max():.1f}  Y {p[:,1].min():.1f}..{p[:,1].max():.1f}  Z {p[:,2].min():.1f}..{p[:,2].max():.1f}')
