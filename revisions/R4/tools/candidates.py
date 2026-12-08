import sys, os; sys.path.insert(0, os.path.dirname(os.path.abspath(__file__))); from paths import *
import sys, pickle;  from ideal import *
U = pickle.load(open('swept.pkl', 'rb'))
keep = dilate(U, 0.5)
Z3, Y3, X3 = np.meshgrid(zs2, ys2, xs2, indexing='ij')
inX = (X3 > 7.45) & (X3 < 22.55)
def wedge(ztop=90.0, zbot=63.0, foot=True):
    W = inX & (Z3 > zbot) & (Z3 < ztop) & (Y3 < 229.9) & ~keep & ~St
    # keep only the part in front of the swept arm (largest Y component per column)
    front = np.zeros_like(W)
    for k in range(W.shape[0]):
        for i in np.nonzero(XC)[0]:
            col = W[k, :, i]
            if not col.any(): continue
            lab, n = ndimage.label(col)
            if n: front[k, :, i] = lab == lab[np.nonzero(col)[0][-1]]
    W = front
    if foot: W |= inX & (Z3 > 60.0) & (Z3 < 69.9) & (Y3 > 228.0) & (Y3 < 237.3) & ~keep & ~St
    return W
def slot_plug():
    return (X3 > 22.8) & (X3 < 28.9) & (Y3 > 205.7) & (Y3 < 212.9) & (Z3 > 57.2) & (Z3 < 64.5) & ~St
if __name__ == '__main__':
    base = lambda a: St | trigger_stack(a)
    Wd = wedge(); Wn = wedge(foot=False); Sp = slot_plug()
    pickle.dump(dict(W=Wd, S=Sp), open('cand.pkl', 'wb'))
    for name, F in [('baseline', np.zeros_like(Wd)), ('wedge, no foot', Wn), ('wedge + foot', Wd), ('slot plug only', Sp), ('wedge + foot + slot plug', Wd | Sp)]:
        clash = max(((F & trigger_stack(a)).sum() for a in (0, 4, 8)))
        vals = [cut(base(a) | F)[0] for a in (0, 4, 8)]
        print(f'{name:28s} min-cut 0/4/8 deg: ' + ' / '.join(f'{v:4.0f}' for v in vals) + f' mm2   arm-clash voxels {clash}  vol {F.sum()*R2**3:.0f} mm3')
