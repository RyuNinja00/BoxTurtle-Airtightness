import pathlib,json,cadquery as cq,trimesh,numpy as np
P=pathlib.Path(__file__).resolve().parent
R=P/'reference'
def load(n):return cq.importers.importStep(str(R/n)).val()
def box(x0,x1,y0,y1,z0,z1):return cq.Solid.makeBox(x1-x0,y1-y0,z1-z0,cq.Vector(x0,y0,z0))
def cyl(x,y,z,r,h):return cq.Solid.makeCylinder(r,h,cq.Vector(x,y,z))
def overlap(a,b):return max(0,a.intersect(b).Volume())
def bb(s):
 b=s.BoundingBox();return [round(x,4) for x in [b.xmin,b.ymin,b.zmin,b.xmax,b.ymax,b.zmax]]
rail=load('V1_front_2020.step'); tray=load('V1_tray.step'); hood=load('R2_hood.step')
# Exact open upper slot negative, excluding central bore. Use 12mm axial length at sample location, NOT an assigned final installation site.
slot=box(0,12,233.8,246.2,83.3,90).cut(rail).clean()
print('slot solids',[(bb(s),s.Volume()) for s in slot.Solids()],flush=True)
slot=max(slot.Solids(),key=lambda s:s.Volume())
# Generate a transverse fit coupon from the exact profile via a scale around slot center.
# Scale about (Y=240,Z=90). The compliant nominal plug has a slightly oversize transverse section.
parts={};aligned={};report={'scope':'V1 sample rail profile, no verified enclosure extrusion profile; test coupons only','parts':{},'tray_bores':{},'rail_slot':{}}
for name,f in [('loose',.96),('nominal',1.0),('compression',1.025)]:
 m=cq.Matrix([[1,0,0,0],[0,f,0,240*(1-f)],[0,0,f,90*(1-f)],[0,0,0,1]])
 shape=slot.transformGeometry(m).clean() if f!=1 else slot
 if name=='loose':
  # Erode slot contact boundary by subtracting the actual rail at four shifted positions.
  shape=slot
  for dy,dz in [(0.15,0),(-0.15,0),(0,.15),(0,-.15)]:shape=shape.cut(rail.translate((0,dy,dz))).clean()
 elif name=='compression':shape=slot.fuse(shape).clean()
 # pull tab 4.4mm wide, within the nominal mouth, rises only 2mm; axial ends remain open for fit assessment.
 shape=shape.fuse(box(3,9,237.8,242.2,89.7,92)).clean()
 stem=f'BT-S05_{name}_12mm_TPU';parts[stem]=shape;aligned[stem]=shape
 report['rail_slot'][stem]={'overlap_with_reference_rail_mm3':round(overlap(shape,rail),5),'profile_method':{'loose':'nominal cavity eroded by four 0.15mm shifted rail cuts','nominal':'exact cavity','compression':'nominal cavity union 1.025 transverse scale'}[name],'nominal_slot_volume_mm3':round(slot.Volume(),4),'unfilled_slot_volume_mm3':round(slot.cut(shape).Volume(),4)}
# Blind cap slips OVER a stationary unused 4mm OD tube. 10mm insertion depth, 2mm closed end.
for d in [3.8,4.0,4.2]:
 s=cyl(0,0,0,3.8,12).cut(cyl(0,0,2,d/2,10.1)).clean()
 # closed bottom z=0..2; open at z=12. print standing on closed end
 parts[f'BT-S09_unused_PTFE_cap_ID{d:.1f}_TPU']=s
# V1 CAD feeder tip has maximum OD 8 mm; cup slips over tip, not into filament path.
feeder=load('V1_feeder_tip.step'); report['feeder_tip_bounds_mm']=bb(feeder); report['feeder_tip_cap_fit']={}
for d in [7.8,8.0,8.2]:
 s=cyl(0,0,0,5.6,8).cut(cyl(0,0,2,d/2,6.1)).clean()
 stem=f'BT-S09_feeder_tip_cap_ID{d:.1f}_TPU'; parts[stem]=s
 b=feeder.BoundingBox(); placed=s.rotate((0,0,0),(1,0,0),180).translate(((b.xmin+b.xmax)/2,(b.ymin+b.ymax)/2,b.zmax+2.05))
 report['feeder_tip_cap_fit'][stem]={'nominal_intersection_mm3':round(overlap(placed,feeder),6),'axial_top_clearance_mm':0.05,'insertion_depth_mm':5.95}
 if d==8.0:cap_reference=placed
# Check blind bore directly with CAD probe, use tiny diameter to avoid threads/boss walls.
for n,x,y in [('extruder_mount_front',8.732,166.847),('extruder_mount_rear',8.732,102.273),('respooler_center',15,182.95),('respooler_side_A',2.674,183.423),('respooler_side_B',27.326,183.423),('switch_retainer',37.968,196.982)]:
 probe=cyl(x,y,56.8,.15,9.3); common=probe.intersect(tray)
 # intersection thickness estimate (constant section probe)
 report['tray_bores'][n]={'center_xy_mm':[x,y],'material_intersection_mm3':round(common.Volume(),6),'approx_material_thickness_mm':round(common.Volume()/(np.pi*.15**2),4),'within_R2_plan_bounds':bool(-9<x<50 and 172.5<y<237.2)}
for nm,s in parts.items():
 cq.exporters.export(s,str(P/(nm+'.step')));b=s.BoundingBox();cq.exporters.export(s.translate((-b.xmin,-b.ymin,-b.zmin)),str(P/(nm+'.stl')),tolerance=.025,angularTolerance=.12)
 mesh=trimesh.load(P/(nm+'.stl'));report['parts'][nm]={'valid_solid':bool(s.isValid()),'solids':len(s.Solids()),'watertight':bool(mesh.is_watertight),'winding':bool(mesh.is_winding_consistent),'extents_mm':[round(float(v),3) for v in mesh.extents],'volume_mm3':round(s.Volume(),3)};print(nm,report['parts'][nm],flush=True)
(P/'validation.json').write_text(json.dumps(report,indent=2));print(json.dumps(report,indent=2),flush=True)
# section assembly cut short for legible reference
asm=cq.Assembly(name='BT-S05_fit_coupon_reference');asm.add(rail.intersect(box(-5,18,229,251,69,91)),name='V1_rail_section',color=cq.Color(.65,.65,.68));asm.add(aligned['BT-S05_nominal_12mm_TPU'],name='TPU_nominal',color=cq.Color(.12,.65,.35));asm.save(str(P/'BT-S05_reference_section.step'))

asm=cq.Assembly(name='BT-S09_feeder_tip_reference'); asm.add(feeder,name='V1_feeder_tip',color=cq.Color(.15,.55,.65)); asm.add(cap_reference,name='TPU_cap',color=cq.Color(.12,.65,.35,.5));asm.save(str(P/'BT-S09_reference_assembly.step'))
