import sys, os; sys.path.insert(0, os.path.dirname(os.path.abspath(__file__))); from paths import *
import sys;  from motion import *
L = {e['id']: e for e in json.load(open(str(REPO)+'/revisions/R3/reference/lane_index.json'))}
Tl = np.array([-26.3676, 0, 20])
def lbox(i): b = np.array(L[i]['box']); return np.r_[b[:3] + Tl, b[3:] + Tl]
collet = lbox(72)
XX, YY = np.meshgrid(xs, ys)
def collet_mask(z):
    if not (collet[2] <= z <= collet[5]): return np.zeros_like(XX, bool)
    c = (collet[:2] + collet[3:5]) / 2; r = (collet[3] - collet[0]) / 2
    return (XX - c[0]) ** 2 + (YY - c[1]) ** 2 <= r * r
blockers = ['tray', 'frame_left', 'frame_right', 'motor_mount', 'gearbox_cover', 'retainer']
def open_map(z, ang):
    solid = collet_mask(z) | occ('trigger', z, rotx(P['trigger'], ang))
    for n in blockers: solid |= occ(n, z)
    return ~solid
# lane window: only the region of the front opening (X -3..33, Y 180..236)
LW = np.outer((ys > 175) & (ys < 235.5), (xs > -4.5) & (xs < 34.5))
if __name__ == '__main__':
    for ang in [0, 2, 4, 6, 8, 10, 12]:
        row = []
        for z in [57.5, 58.5, 59.5]:
            row.append((open_map(z, ang) & LW).sum() * RES * RES)
        print(f'{ang:+3d} deg  open area through floor (Z57.5/58.5/59.5): ' + ' / '.join(f'{a:.0f}' for a in row) + ' mm2')
