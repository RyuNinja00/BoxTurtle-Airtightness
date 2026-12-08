import sys, os; sys.path.insert(0, os.path.dirname(os.path.abspath(__file__))); from paths import *
import sys, pickle;  from candidates import *
def blade_mask(tag=''):
    D = pickle.load(open(f'blade_V{tag}.pkl', 'rb')); V = D['V']
    ix = np.floor((xs2 - D['x0']) / D['dx']).astype(int); iy = np.floor((ys2 - D['y0']) / D['dy']).astype(int); iz = np.floor((zs2 - D['z0']) / D['dz']).astype(int)
    okx = (ix >= 0) & (ix < V.shape[0]); oky = (iy >= 0) & (iy < V.shape[1]); okz = (iz >= 0) & (iz < V.shape[2])
    M = np.zeros(St.shape, bool)
    sub = V[np.ix_(np.clip(ix, 0, V.shape[0] - 1), np.clip(iy, 0, V.shape[1] - 1), np.clip(iz, 0, V.shape[2] - 1))]  # [x,y,z]
    sub &= okx[:, None, None] & oky[None, :, None] & okz[None, None, :]
    M = np.transpose(sub, (2, 1, 0))
    return M & ~St
if __name__ == '__main__':
    base = lambda a: St | trigger_stack(a)
    Sp = pickle.load(open('cand.pkl', 'rb'))['S']; Bm = blade_mask()
    print('blade voxels', Bm.sum(), 'clash with arm', max((Bm & trigger_stack(a)).sum() for a in (0, 4, 8)))
    for name, F in [('baseline', np.zeros_like(Bm)), ('BT-S10 blade', Bm), ('wire-slot putty', Sp), ('blade + putty', Bm | Sp)]:
        vals = [cut(base(a) | F)[0] for a in (0, 2, 4, 6, 8)]
        print(f'{name:18s} 0/2/4/6/8 deg: ' + ' / '.join(f'{v:4.0f}' for v in vals) + ' mm2')
