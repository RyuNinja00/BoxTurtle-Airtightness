import pathlib, cadquery as cq, numpy as np, matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt
from mpl_toolkits.mplot3d.art3d import Poly3DCollection
P=pathlib.Path(__file__).resolve().parent
names=[('BT-S01_R2_hood_ABS',(0.22,.43,.66),(0,0,0)),('BT-S08_R2_rail_bracket_ABS',(.65,.68,.73),(0,0,0)),('BT-S08_R2_rail_bracket_ABS',(.65,.68,.73),(36,0,0)),('BT-S01_R2_contour_left_TPU',(.14,.65,.36),(0,0,0)),('BT-S01_R2_contour_right_TPU',(.14,.65,.36),(0,0,0)),('BT-S01_R2_front_TPU',(.14,.65,.36),(0,0,0)),('BT-S03_R2_wire_1.6mm_lower_TPU',(.75,.48,.12),(0,0,0)),('BT-S03_R2_wire_1.6mm_upper_TPU',(.75,.48,.12),(0,0,0))]
fig=plt.figure(figsize=(13,7),facecolor='#f7f8fa')
for j,explode in enumerate([False,True]):
 ax=fig.add_subplot(1,2,j+1,projection='3d');ax.set_facecolor('#f7f8fa');ax.set_axis_off()
 for k,(name,color,off) in enumerate(names):
  s=cq.importers.importStep(str(P/(name+'.step'))).val();v,f=s.tessellate(.08);v=np.array([a.toTuple() for a in v])+np.array(off)
  if explode:
   if k in [1,2]:v[:,2]-=8
   elif k in [3,4,5]:v[:,2]+=10
   elif k in [6,7]:v[:,1]-=8;v[:,2]+=(0 if k==6 else 5)
  tri=v[np.array(f)];norm=np.cross(tri[:,1]-tri[:,0],tri[:,2]-tri[:,0]);norm/=np.maximum(np.linalg.norm(norm,axis=1,keepdims=True),1e-9);shade=.60+.40*np.clip(norm@np.array([-.35,-.45,.82]),0,1);c=np.array(color)[None,:]*shade[:,None];col=Poly3DCollection(tri,facecolors=c,edgecolors='none',linewidths=0);ax.add_collection3d(col)
 ax.set_xlim(-13,53);ax.set_ylim(158,241);ax.set_zlim(-18,86);ax.set_box_aspect([66,83,104]);ax.view_init(elev=23,azim=-66);ax.set_title('Assembled geometry' if not explode else 'Exploded geometry',fontsize=15,fontweight='bold',pad=0)
fig.suptitle('BoxTurtle V1 | R2 switch-cavity retrofit',fontsize=20,fontweight='bold',y=.97)
fig.text(.5,.07,'Blue: ABS hood   •   Gray: two rail brackets   •   Green: contour TPU gaskets   •   Gold: split wire seal',ha='center',fontsize=11)
fig.text(.5,.035,'Actual generated CAD meshes; no reference tray or electronics shown. Fit-check prototype only.',ha='center',fontsize=10,color='#555555')
fig.subplots_adjust(left=.01,right=.99,top=.90,bottom=.10,wspace=.00);fig.savefig(P/'CAD_preview.png',dpi=170,bbox_inches='tight');plt.close(fig)
