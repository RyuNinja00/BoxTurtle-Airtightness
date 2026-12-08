import sys, os; sys.path.insert(0, os.path.dirname(os.path.abspath(__file__))); from paths import *
import sys, pickle;  from candidates import *
d = pickle.load(open('yz.pkl', 'rb')); yyf, zzf = d['yy'], d['zz']
def prism(Pm, x0=7.45, x1=22.55):
    jy = np.clip(np.searchsorted(yyf, ys2), 0, len(yyf) - 1); kz = np.clip(np.searchsorted(zzf, zs2), 0, len(zzf) - 1)
    m2 = Pm[np.ix_(kz, jy)]
    m2 &= (zs2[:, None] > zzf[0]) & (zs2[:, None] < zzf[-1]) & (ys2[None, :] > yyf[0]) & (ys2[None, :] < yyf[-1])
    M = np.zeros(St.shape, bool); xi = (xs2 > x0) & (xs2 < x1); M[:, :, xi] = m2[:, :, None]
    return M & ~St
if __name__ == '__main__':
    base = lambda a: St | trigger_stack(a)
    Sp = pickle.load(open('cand.pkl', 'rb'))['S']
    Pb = prism(pickle.load(open('part_below.pkl', 'rb'))); Pa = prism(pickle.load(open('part_above.pkl', 'rb')))
    for name, F in [('baseline', np.zeros_like(Pb)), ('slot putty', Sp), ('front block from below', Pb), ('front blade from above', Pa),
                    ('block below + blade above', Pb | Pa), ('below + above + slot putty', Pb | Pa | Sp), ('above + slot putty', Pa | Sp), ('below + slot putty', Pb | Sp)]:
        clash = max(((F & trigger_stack(a)).sum() for a in (0, 4, 8)))
        vals = [cut(base(a) | F)[0] for a in (0, 4, 8)]
        print(f'{name:30s} 0/4/8 deg: ' + ' / '.join(f'{v:4.0f}' for v in vals) + f' mm2  clash {clash}')
