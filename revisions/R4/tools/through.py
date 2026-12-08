import sys, os; sys.path.insert(0, os.path.dirname(os.path.abspath(__file__))); from paths import *
import sys;  from connect import *
def through_cells(S, kz):
    air = ~S
    below = air[:kz + 1]; lb, _ = ndimage.label(below)
    bay = set(np.unique(lb[0][below[0]])) - {0}
    above = air[kz:]; la, _ = ndimage.label(above)
    k67 = np.searchsorted(zs2, 67.0) - kz
    top = set(np.unique(la[-1][above[-1]])) | set(np.unique(la[k67][:, xs2 < -4.6]))
    top -= {0}
    return np.isin(lb[-1], list(bay)) & np.isin(la[0], list(top))
if __name__ == '__main__':
    import pickle
    res = {}
    for ang in [0, 6, 12]:
        S = solid_stack(ang); best = None
        for kz in range(np.searchsorted(zs2, 58), np.searchsorted(zs2, 70)):
            m = through_cells(S, kz); a = m.sum() * R2 * R2
            if best is None or a < best[0]: best = (a, zs2[kz], m)
        res[ang] = best
        print(f'{ang:+3d} deg: true through-area minimum {best[0]:.0f} mm2 at Z {best[1]}')
    pickle.dump({k: (v[0], v[1], v[2]) for k, v in res.items()}, open('through.pkl', 'wb'))
