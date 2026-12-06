import cadquery as cq, json, pathlib, trimesh
from OCP.BRepExtrema import BRepExtrema_DistShapeShape
P=pathlib.Path(__file__).resolve().parent
refs={i:cq.importers.importStep(str(P/'reference'/f'ctxpart_{i}.step')).val() for i in [2,4,8,*range(10,31)]}
tray=refs[8];rail=refs[4];hood=cq.importers.importStep(str(P/'reference'/'R0_hood.step')).val()
def box(x0,x1,y0,y1,z0,z1):return cq.Solid.makeBox(x1-x0,y1-y0,z1-z0,cq.Vector(x0,y0,z0))
def cyl(x,y,z,r,h,axis=(0,0,1)):return cq.Solid.makeCylinder(r,h,cq.Vector(x,y,z),cq.Vector(*axis))
def union(*s):
 r=s[0]
 for v in s[1:]:r=r.fuse(v)
 return r.clean()
def inter(s,t):
 a,b=s.BoundingBox(),t.BoundingBox()
 if not all(getattr(a,k+'min')<=getattr(b,k+'max')+1e-6 and getattr(b,k+'min')<=getattr(a,k+'max')+1e-6 for k in 'xyz'):return 0.
 return s.intersect(t).Volume()
for x in [3.,39.]:
 boss=cyl(x,221,28,4.5,6.3).cut(cyl(x,221,27.9,2.0,5.1));hood=hood.fuse(boss).clean()
def bracket(x):
 b=union(box(x-7,x+7,225.5,230,-7,26.5),box(x-7,x+7,215,230,23.5,26.5))
 slot=union(cyl(x,225.3,-2,2.25,5,(0,1,0)),cyl(x,225.3,2,2.25,5,(0,1,0)),box(x-2.25,x+2.25,225.3,230.3,-2,2))
 return b.cut(slot).cut(cyl(x,221,23.4,1.75,3.2)).clean()
bl,br=bracket(3),bracket(39)
lowblank=union(box(-9,-5.2,172.5,230,55.8,63.241),box(46.2,50,172.5,230,55.8,63.241),box(-9,50,172.5,176.3,55.8,63.241)).cut(box(24,37,172.4,176.4,55.7,63.4))
low=lowblank.cut(tray.translate((0,0,.25))).clean()
lowparts=sorted([s for s in low.Solids() if s.BoundingBox().zmin<55.81 and s.Volume()>.01],key=lambda s:s.Center().x)
front=union(box(-7,-5.2,230,237.2,69,70.25),box(46.2,48,230,237.2,69,70.25),box(-7,48,235.4,237.2,69,70.25)).cut(rail.translate((0,0,.25))).clean()
parts={'BT-S01_R2_hood_ABS':hood,'BT-S08_R2_rail_bracket_ABS':bl,'BT-S01_R2_contour_left_TPU':lowparts[0],'BT-S01_R2_contour_right_TPU':lowparts[1],'BT-S01_R2_front_TPU':front}
for dia in [1.2,1.6,2.0,2.4]:
 plug=union(box(24.35,36.65,172.5,176.3,42.85,63.241),box(22.9,38.1,171.5,172.5,42,63.241),box(22.9,38.1,176.3,177.3,42,63.241)).cut(tray.translate((0,0,.25)))
 for lp in lowparts:plug=plug.cut(lp)
 for x in [28.5,32.5]:plug=plug.cut(cyl(x,171.3,49.5,dia/2,6.3,(0,1,0)))
 parts[f'BT-S03_R2_wire_{dia:.1f}mm_lower_TPU']=plug.intersect(box(20,40,170,179,41,49.5)).clean()
 parts[f'BT-S03_R2_wire_{dia:.1f}mm_upper_TPU']=plug.intersect(box(20,40,170,179,49.5,65)).clean()
for h in [.5,1.,1.5]:parts[f'BT-S08_shim_{h:.1f}mm']=cyl(3,221,26.5,4.5,h).cut(cyl(3,221,26.4,1.75,h+.2))
report={'scope':'V1 partial reference assembly; molded tray, full electronics and physical checks pending','parts':{},'rigid_interference_mm3':{},'motion':{},'gasket':{}}
for name,s in parts.items():
 cq.exporters.export(s,str(P/(name+'.step')));b=s.BoundingBox();cq.exporters.export(s.translate((-b.xmin,-b.ymin,-b.zmin)),str(P/(name+'.stl')),tolerance=.035,angularTolerance=.12)
 m=trimesh.load(P/(name+'.stl'));report['parts'][name]={'valid':s.isValid(),'solids':len(s.Solids()),'watertight':bool(m.is_watertight),'winding':bool(m.is_winding_consistent),'size_mm':[round(float(a),3) for a in m.extents]};print(name,report['parts'][name],flush=True)
for nm,s in [('hood',hood),('left_bracket',bl),('right_bracket',br)]:
 report['rigid_interference_mm3'][nm]={str(i):round(inter(s,r),6) for i,r in refs.items()};print(nm,report['rigid_interference_mm3'][nm],flush=True)
for a in range(-10,11,2):
 tr=refs[11].rotate((0,212.861,101.392),(1,212.861,101.392),a);d=BRepExtrema_DistShapeShape(hood.wrapped,tr.wrapped);d.Perform();report['motion'][str(a)]=round(d.Value(),4)
selected=[(k,v) for k,v in parts.items() if 'contour' in k or 'front_TPU' in k or 'step_bridge' in k or '1.6mm_' in k]
for nm,s in selected:
 report['gasket'][nm]={'tray_nominal_overlap_mm3':round(inter(s,tray),4),'rail_nominal_overlap_mm3':round(inter(s,rail),4),'hood_overlap_mm3':round(inter(s,hood),4),'other_stationary_overlap_mm3':{str(i):round(inter(s,r),4) for i,r in refs.items() if i not in [4,8,11] and inter(s,r)>1e-5}}
asm=cq.Assembly(name='BT_V1_R2_reference')
for i in [2,4,8,11,18,28,29,30]:asm.add(refs[i],name=f'V1_ref_{i}',color=cq.Color(.6,.6,.6,.35))
for nm,s in [('hood',hood),('bracket_L',bl),('bracket_R',br),*selected]:asm.add(s,name=nm,color=cq.Color(.1,.65,.3) if 'TPU' in nm else cq.Color(.18,.42,.75))
asm.save(str(P/'BT_R2_reference_assembly.step'))
(P/'validation.json').write_text(json.dumps(report,indent=2));print('DONE',flush=True)
