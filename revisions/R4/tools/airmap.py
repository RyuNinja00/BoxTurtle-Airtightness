import sys, os; sys.path.insert(0, os.path.dirname(os.path.abspath(__file__))); from paths import *
import sys;  from connect2 import *
import matplotlib; matplotlib.use('Agg'); import matplotlib.pyplot as plt
from matplotlib.colors import ListedColormap
St = static_stack()
def classify(ang):
    S = St | trigger_stack(ang); air = ~S
    lab, n = ndimage.label(air)
    bay = set(np.unique(lab[0][air[0]])) - {0}
    k67 = np.searchsorted(zs2, 67.0)
    side = lab[k67:][:, :, (xs2 < -4.6) | (xs2 > 35.5)]
    top = (set(np.unique(lab[-1][air[-1]])) | set(np.unique(side[side > 0]))) - {0}
    C = np.zeros(S.shape, np.uint8); C[S] = 1
    both = np.isin(lab, list(bay & top)); onlyb = np.isin(lab, list(bay - top)); onlyt = np.isin(lab, list(top - bay))
    C[both] = 2; C[onlyb] = 3; C[onlyt] = 4
    return C
if __name__ == '__main__':
    fig, axs = plt.subplots(2, 3, figsize=(24, 17))
    for row, ang in enumerate([0, 7]):
        C = classify(ang); np.save(f'class_{ang}.npy', C)
        for ax, x0 in zip(axs[row], [9.0, 15.0, 21.0]):
            i = np.searchsorted(xs2, x0)
            ax.imshow(C[:, :, i], origin='lower', extent=(Wc[2], Wc[3], zs2[0] - .25, zs2[-1] + .25),
                      cmap=ListedColormap(['#ffffff', '#8a8a8a', '#e0245e', '#5aa0e6', '#ffe9a8']), vmin=0, vmax=4, interpolation='nearest')
            ax.plot(212.861, 101.392, 'k+', ms=14); ax.set_xlim(175, 240); ax.set_ylim(40, 125); ax.grid(alpha=.3)
            ax.set_title(f'trigger {ang} deg, plane X={x0}'); ax.set_xlabel('Y'); ax.set_ylabel('Z')
    fig.suptitle('Air classified: RED = connects bay to chamber, BLUE = bay only, YELLOW = chamber only, grey = solid', fontsize=15)
    plt.tight_layout(); plt.savefig('airmap.png', dpi=55)
