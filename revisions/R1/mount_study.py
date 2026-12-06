import cadquery as cq, pathlib, json, trimesh
from OCP.BRepExtrema import BRepExtrema_DistShapeShape
p=pathlib.Path(__file__).resolve().parent
src=p/'BT-S01_R0_reference.step'
hood=cq.importers.importStep(str(src)).val()
x,y,z=37.968,196.982,53.391
# 2 mm tab between original washer and replacement screw head. Original 8mm screw replaced with 10mm if actual thread stack matches.
def box(x0,x1,y0,y1,z0,z1):return cq.Solid.makeBox(x1-x0,y1-y0,z1-z0,cq.Vector(x0,y0,z0))
def cyl(r,h,z0):return cq.Solid.makeCylinder(r,h,cq.Vector(x,y,z0))
tab=box(34,47,192.5,201.5,z-2,z).cut(cyl(1.8,2.2,z-2.1))
# Tool access through base; a separate TPU plug is a provisional seal, not validated for retention.
hood1=hood.fuse(tab).cut(cyl(4,2.2,33.9)).clean()
plug=cyl(5.5,1.2,32.8).fuse(cyl(4.15,2,34)).fuse(cyl(4.45,.7,36)).clean()
parts={'BT-S01_R1_single_anchor_ABS':hood1,'BT-S01_R1_access_plug_TPU':plug,'BT-S01_R1_mount_tab_reference':tab}
for name,s in parts.items():
 cq.exporters.export(s,str(p/(name+'.step')));b=s.BoundingBox();cq.exporters.export(s.translate((-b.xmin,-b.ymin,-b.zmin)),str(p/(name+'.stl')),tolerance=.04,angularTolerance=.12)
report={'status':'powered-off fit check only; one anchor, no antirotation or gasket compression validation','anchor_center_assembly_mm':[x,y,z],'tab_thickness_mm':2,'hole_diameter_mm':3.6,'tool_access_diameter_mm':8,'nominal_replacement_screw':'M3x10 SHCS, retain original washer; verify original engagement and no bottoming','new_tab_intersection_mm3':{},'sample_clearance_mm':{},'parts':{}}
for name,s in parts.items():
 m=trimesh.load(p/(name+'.stl'));report['parts'][name]={'valid':s.isValid(),'solids':len(s.Solids()),'watertight':bool(m.is_watertight),'extents_mm':m.extents.tolist()}
# Use local reference solids if present; report not regenerated otherwise.
rows=pathlib.Path('/tmp/ctxrows.json')
if rows.exists():
 rr=json.loads(rows.read_text()); refs={i:cq.importers.importStep(f'/tmp/ctxpart_{i}.step').val() for i in [4,8,10,11,12,13,14,15,16,17,18,19,20,21,22,23,24,25,26,27,28,29,30]}
 for i,s in refs.items():
  if i==16:continue # original screw intentionally replaced
  b=s.BoundingBox();t=tab.BoundingBox();v=0 if b.xmax<t.xmin or b.xmin>t.xmax or b.ymax<t.ymin or b.ymin>t.ymax or b.zmax<t.zmin or b.zmin>t.zmax else tab.intersect(s).Volume()
  report['new_tab_intersection_mm3'][str(i)+' '+rr[i]['name']]=round(v,6)
 # Represent M3x10 replacement using original screw shifted down 2 mm and extended shank, retaining its original tip position.
 screw=refs[16].translate((0,0,-2)).fuse(cyl(1.5,2.1,57.291)).clean()
 report['replacement_screw_hood_overlap_mm3']=hood1.intersect(screw).Volume()
 for a in [-10,-8,-6,-4,-2,0,2,4,6,8,10]:
  tr=refs[11].rotate((0,212.861,101.392),(1,212.861,101.392),a);di=BRepExtrema_DistShapeShape(hood1.wrapped,tr.wrapped);di.Perform();report['sample_clearance_mm'][str(a)]=round(di.Value(),4)
 asm=cq.Assembly(name='BT_V1_R1_mount_study')
 for i in [4,8,11,18,28,29,30]:asm.add(refs[i],name=f'ref_{i}',color=cq.Color(.65,.65,.65,.4))
 asm.add(hood1,name='R1_hood',color=cq.Color(.2,.45,.8));asm.add(plug,name='TPU_access_plug',color=cq.Color(.1,.75,.35));asm.add(screw,name='replacement_screw_nominal',color=cq.Color(.8,.8,.8));asm.save(str(p/'BT-S01_R1_reference_assembly.step'))
(p/'mount_validation.json').write_text(json.dumps(report,indent=2));print(json.dumps(report,indent=2))
