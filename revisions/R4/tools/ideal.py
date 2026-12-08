import sys, os; sys.path.insert(0, os.path.dirname(os.path.abspath(__file__))); from paths import *
import sys;  from cutloc import *
from scipy import ndimage
St = static_stack()
def swept(a0=0, a1=8, step=0.5):
    U = np.zeros(St.shape, bool)
    for a in np.arange(a0, a1 + 1e-9, step): U |= trigger_stack(a)
    return U
def dilate(M, mm):
    r = int(np.ceil(mm / R2)); st = ndimage.generate_binary_structure(3, 1)
    return ndimage.binary_dilation(M, st, iterations=r)
XC = (xs2 > 7.3) & (xs2 < 22.7)
def region(ymin, ymax, zmin, zmax):
    m = np.zeros(St.shape, bool)
    m[np.ix_((zs2 > zmin) & (zs2 < zmax), (ys2 > ymin) & (ys2 < ymax), XC)] = True
    return m
if __name__ == '__main__':
    import pickle
    U = swept(); pickle.dump(U, open('swept.pkl', 'wb'))
    base = lambda a: St | trigger_stack(a)
    for c in (0.5, 1.0):
        keep = dilate(U, c)
        chan = region(195, 231, 57, 113) & ~St & ~keep
        front = chan & (np.arange(len(ys2))[None, :, None] > 0)  # placeholder
        for name, F in [('none', np.zeros_like(chan)), ('ideal channel filler', chan)]:
            vals = [cut(base(a) | F)[0] for a in (0, 4, 8)]
            print(f'clearance {c} mm, {name}: min-cut at 0/4/8 deg = ' + ' / '.join(f'{v:.0f}' for v in vals) + ' mm2')
