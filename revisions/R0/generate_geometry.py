import cadquery as cq, json, math, pathlib, time
from OCP.BRepExtrema import BRepExtrema_DistShapeShape
out=pathlib.Path(__file__).resolve().parent / 'regenerated'
out.mkdir(exist_ok=True)
# Assembly coordinates of extracted outer lane, mm. Prototype, no claim molded tray fit.
X0,X1=-7.0,48.0; Y0,Y1=174.5,237.2; Z0=34.0; WALL=1.8; TOP=55.8; FRONT_TOP=69.0; STEP_Y=230.0
# Shell made from union of walls and floor. Open to existing tray, front bridge to 2020 underside.
def box(x0,x1,y0,y1,z0,z1):
 return cq.Solid.makeBox(x1-x0,y1-y0,z1-z0,cq.Vector(x0,y0,z0))
def union(*parts):
 s=parts[0]
 for p in parts[1:]:s=s.fuse(p)
 return s.clean()
def cut(s,*parts):
 for p in parts:s=s.cut(p)
 return s.clean()
base=box(X0,X1,Y0,Y1,Z0,Z0+2)
left=box(X0,X0+WALL,Y0,Y1,Z0,TOP)
right=box(X1-WALL,X1,Y0,Y1,Z0,TOP)
rear=box(X0,X1,Y0,Y0+WALL,Z0,TOP)
front=box(X0,X1,Y1-WALL,Y1,Z0,FRONT_TOP)
steps=[box(X0,X0+WALL,STEP_Y,Y1,TOP,FRONT_TOP),box(X1-WALL,X1,STEP_Y,Y1,TOP,FRONT_TOP)]
# Wider bonding land along lower perimeter; not in swept volume.
lands=[box(X0-2,X0+WALL,Y0-2,STEP_Y,TOP-2,TOP),box(X1-WALL,X1+2,Y0-2,STEP_Y,TOP-2,TOP),box(X0-2,X1+2,Y0-2,Y0+WALL,TOP-2,TOP)]
# Build high rim land inboard only where not reducing needed arm clearance (front y>=235.4).
hood=union(base,left,right,rear,front,*steps,*lands)
# open topped slot for removable grommet, pass wires towards rear of machine.
# This slot is intentionally at assumed cable continuation and must be field checked.
GX0,GX1=24.5,36.5; GZ=43.0
hood=cut(hood,box(GX0,GX1,Y0-2.1,Y0+WALL+.1,GZ,TOP+.1))
# TPU split block with 2 adjustable 1.6 mm bores, axis Y. Nominal, measure actual wires.
# plug fits opening, 0.15 compression per side; two flange shoulders at front/back.
plug=union(box(GX0-.15,GX1+.15,Y0-2,Y0+WALL,GZ-.15,TOP),box(GX0-1.6,GX1+1.6,Y0-3.0,Y0-2,GZ-1,TOP+.5),box(GX0-1.6,GX1+1.6,Y0+WALL,Y0+WALL+1,GZ-1,TOP+.5))
for x in [28.5,32.5]:
 plug=plug.cut(cq.Solid.makeCylinder(.8,7,cq.Vector(x,Y0-3.2,49.5),cq.Vector(0,1,0)))
lo=plug.intersect(box(GX0-3,GX1+3,Y0-4,Y0+WALL+2,GZ-2,49.5)); hi=plug.intersect(box(GX0-3,GX1+3,Y0-4,Y0+WALL+2,49.5,TOP+2))
# Flat gaskets to print separately. Actual surface has ribs and recesses: not guaranteed sealed.
low=union(box(X0-2,X0+WALL,Y0-2,STEP_Y,TOP,57.3),box(X1-WALL,X1+2,Y0-2,STEP_Y,TOP,57.3),box(X0-2,X1+2,Y0-2,Y0+WALL,TOP,57.3))
# clear grommet region, use separate butyl joint filler at plug
low=cut(low,box(GX0-.5,GX1+.5,Y0-3,Y0+WALL+.2,TOP-.1,57.4))
high=union(box(X0,X0+WALL,STEP_Y,Y1,FRONT_TOP,70.35),box(X1-WALL,X1,STEP_Y,Y1,FRONT_TOP,70.35),box(X0,X1,Y1-WALL,Y1,FRONT_TOP,70.35))
# Set of 3 flattened gasket sections because wire opening splits U shape only at rear.
parts={'BT-S01_hood_ABS':hood,'BT-S01_gasket_lower_TPU':low,'BT-S01_gasket_front_TPU':high,'BT-S03_grommet_lower_TPU':lo,'BT-S03_grommet_upper_TPU':hi}
for name,s in parts.items():
 print(name,s.isValid(),s.Volume(),len(s.Solids()),flush=True)
 cq.exporters.export(s,str(out/(name+'_assembly.step')))
 bb=s.BoundingBox(); ss=s.translate((-bb.xmin,-bb.ymin,-bb.zmin));cq.exporters.export(ss,str(out/(name+'.stl')),tolerance=.04,angularTolerance=.12)
