import sys, os; sys.path.insert(0, os.path.dirname(os.path.abspath(__file__))); from paths import *
import sys;  from side import *
from scipy import ndimage
RS = 0.2; YW = (195, 240); ZW = (50, 120)
yy = np.arange(YW[0] + RS / 2, YW[1], RS); zz = np.arange(ZW[0] + RS / 2, ZW[1], RS)
YY, ZZ = np.meshgrid(yy, zz)
def rast(segs): return raster(segs, YW[0], YW[1], ZW[0], ZW[1], RS)[0]
def boxyz(b, x0):
    if not (b[0] <= x0 <= b[3]): return np.zeros(YY.shape, bool)
    return (YY > b[1]) & (YY < b[4]) & (ZZ > b[2]) & (ZZ < b[5])
def static_yz(x0):
    m = np.zeros(YY.shape, bool)
    for n in ['tray', 'frame_left', 'frame_right', 'motor_mount', 'retainer', 'gearbox_cover']:
        m |= rast(section(perm_tris(P[n]), x0))
    for n, b in extras: m |= rast(FB(perm_faces(b.faces)).section(x0))
    for i in (2, 4, 30, 20, 21): m |= boxyz(idx[i]['box'], x0)
    return m
def arm_yz(x0, ang): return rast(section(perm_tris(rotx(P['trigger'], ang)), x0))
XS = np.arange(7.6, 22.5, 0.75)
if __name__ == '__main__':
    import pickle
    stat = np.zeros(YY.shape, bool); swept = np.zeros(YY.shape, bool); per = {}
    for x0 in XS:
        s = static_yz(x0); w = np.zeros(YY.shape, bool)
        for a in np.arange(0, 8.01, 0.5): w |= arm_yz(x0, a)
        per[x0] = (s, w); stat |= s; swept |= w
    pickle.dump(dict(yy=yy, zz=zz, stat=stat, swept=swept, per=per), open('yz.pkl', 'wb'))
    print('done', stat.mean(), swept.mean())
