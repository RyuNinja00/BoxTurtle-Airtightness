import sys, os; sys.path.insert(0, os.path.dirname(os.path.abspath(__file__))); from paths import *
import sys;  from connect2 import *
import matplotlib; matplotlib.use('Agg'); import matplotlib.pyplot as plt
from matplotlib.collections import LineCollection
def perm_tris(t): return t[..., [1,2,0]]
def perm_faces(faces): return [[[P[:,[1,2,0]] for P in L] for L in face] for face in faces]
def side(xlist, fname, angs=((0,'red'),(7,'magenta')), extra_draw=None, win=(150,245,35,125)):
    fig,axs=plt.subplots(1,len(xlist),figsize=(10*len(xlist),11))
    axs=np.atleast_1d(axs)
    for ax,x0 in zip(axs,xlist):
        def draw(segs,c,lw=1.2,label=None):
            if len(segs): ax.add_collection(LineCollection(segs,colors=c,lw=lw,label=label))
        for n,c in [('tray','0.45'),('frame_left','tab:blue'),('frame_right','tab:blue'),('motor_mount','tab:cyan'),('retainer','olive'),('gearbox_cover','green')]:
            draw(section(perm_tris(P[n]),x0),c,label=n)
        for n,b in extras:
            fb=FB(perm_faces(b.faces)); draw(fb.section(x0),'tab:purple' if 'ight' in n else 'tab:orange')
        for ang,c in angs:
            draw(section(perm_tris(rotx(P['trigger'],ang)),x0),c,lw=2,label=f'trigger {ang} deg')
        for b,c in [(idx[4]['box'],'k'),(idx[30]['box'],'brown'),(idx[2]['box'],'k')]:
            ax.add_patch(plt.Rectangle((b[1],b[2]),b[4]-b[1],b[5]-b[2],fill=False,ec=c,lw=1.5))
        if extra_draw: extra_draw(ax,x0,draw)
        ax.plot(212.861,101.392,'k+',ms=14); ax.set_xlim(win[0],win[1]); ax.set_ylim(win[2],win[3]); ax.set_aspect('equal'); ax.grid(alpha=.3)
        ax.set_title(f'X={x0}: purple lightbox, orange other STEP parts, black rails, brown skirt'); ax.set_xlabel('Y (front ->)'); ax.set_ylabel('Z')
    axs[0].legend(loc='lower left',fontsize=8)
    plt.tight_layout(); plt.savefig(fname,dpi=62)
if __name__=='__main__': side([11.0,19.0],'side.png')
