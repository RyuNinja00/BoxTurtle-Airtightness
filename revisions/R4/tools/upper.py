import sys, os; sys.path.insert(0, os.path.dirname(os.path.abspath(__file__))); from paths import *
import sys, pickle;  from candidates import *
def side_split(R, which):
    out = np.zeros_like(R)
    for k in range(R.shape[0]):
        for i in np.nonzero(XC)[0]:
            col = R[k, :, i]
            if not col.any(): continue
            lab, n = ndimage.label(col)
            # components in front of the arm pivot line y>212.9 vs behind
            for L in range(1, n + 1):
                yc = ys2[lab == L].mean()
                if (which == 'front' and yc > 212.9) or (which == 'back' and yc <= 212.9): out[k, :, i] |= lab == L
    return out
def upper(z0=88.0, z1=113.2, which='front', cl=0.5):
    kp = dilate(U, cl)
    R = inX & (Z3 > z0) & (Z3 < z1) & ~kp & ~St & (Y3 > 196) & (Y3 < 236)
    return side_split(R, which)
if __name__ == '__main__':
    base = lambda a: St | trigger_stack(a)
    C = pickle.load(open('cand.pkl', 'rb')); Sp = C['S']; Wd = C['W']
    Uf = upper(which='front'); Ub = upper(which='back')
    pickle.dump(dict(Uf=Uf, Ub=Ub), open('upper.pkl', 'wb'))
    for name, F in [('upper front', Uf), ('upper back', Ub), ('upper front+back', Uf | Ub), ('upper f+b + slot plug', Uf | Ub | Sp), ('upper f+b + wedge + slot', Uf | Ub | Wd | Sp)]:
        vals = [cut(base(a) | F)[0] for a in (0, 4, 8)]
        print(f'{name:28s} min-cut 0/4/8: ' + ' / '.join(f'{v:4.0f}' for v in vals) + f' mm2  vol {F.sum()*R2**3:.0f} mm3')
