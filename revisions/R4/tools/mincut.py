import sys, os; sys.path.insert(0, os.path.dirname(os.path.abspath(__file__))); from paths import *
import sys;  from connect2 import *
from scipy.sparse import csr_matrix
from scipy.sparse.csgraph import maximum_flow
def downsample(S, f=2):
    k, j, i = (np.array(S.shape) // f) * f
    s = S[:k, :j, :i].reshape(k // f, f, j // f, f, i // f, f)
    return s.mean(axis=(1, 3, 5)) > 0.5   # solid if majority solid
def seeds(shape, zc, xc):
    nz, ny, nx = shape
    bay = np.zeros(shape, bool); bay[0] = True
    ch = np.zeros(shape, bool); ch[-1] = True
    k67 = np.searchsorted(zc, 67.0); side = (xc < -4.6) | (xc > 35.5)
    ch[k67:, :, side] = True
    yc = ys2[:ny] if len(ys2) >= ny else ys2
    ch[:, yc > 228.5, :] &= False
    ch[-1] = True
    return bay, ch
def maxflow(S, zc, xc, h):
    air = ~S; nz, ny, nx = S.shape
    ids = -np.ones(S.shape, np.int64); ids[air] = np.arange(air.sum()); n = air.sum()
    src, snk = n, n + 1; rows = []; cols = []; caps = []
    cap = int(round(h * h * 100))  # face area in 0.01 mm2 units
    for ax in range(3):
        a = np.moveaxis(ids, ax, 0); b1 = a[:-1]; b2 = a[1:]; m = (b1 >= 0) & (b2 >= 0)
        u, v = b1[m], b2[m]; rows += [u, v]; cols += [v, u]; caps += [np.full(len(u), cap)] * 2
    bay, ch = seeds(S.shape, zc, xc)
    bb = ids[bay & air]; cc = ids[ch & air]; BIG = 10 ** 9
    rows += [np.full(len(bb), src), cc]; cols += [bb, np.full(len(cc), snk)]; caps += [np.full(len(bb), BIG), np.full(len(cc), BIG)]
    r = np.concatenate(rows); c = np.concatenate(cols); w = np.concatenate(caps).astype(np.int32)
    G = csr_matrix((w, (r, c)), shape=(n + 2, n + 2)); G.sum_duplicates()
    res = maximum_flow(G, src, snk, method='dinic')
    return res.flow_value / 100.0, res, ids
def mincut_mask(res, ids, n):
    # residual graph reachability from source
    F = res.flow; from scipy.sparse.csgraph import breadth_first_order
    return None
def cut_faces(res, ids, S):
    """return source-side mask (voxels reachable in residual graph)"""
    from scipy.sparse.csgraph import breadth_first_order
    n = ids.max() + 1
    G = res.flow  # flow matrix
    return None
def analyse_full(S):
    v, res, ids = maxflow(S, zs2, xs2, R2)
    return v, res, ids
