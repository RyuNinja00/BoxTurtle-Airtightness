# BoxTurtle V1 component sealing retrofit — R0 fit-check prototype

**Not a release-ready upgrade. Do not operate the feeder with an unsecured prototype fitted.** This design uses the original BoxTurtle V1 STEP supplied by the user (BoxTurtle.step, export February 5 2025). The tray component is No_Hardware_Plain v1; it has NOT been confirmed to be the LDO injection-molded tray. Dimensions below are reference CAD, not measurements of the actual machine. The V1.1 STEP was not used.

## Files
- BT-S01_V1_reference_assembly.step: native solid STEP assembly with original single-lane reference components and proposed rigid and flexible bodies, in the reference assembly positions. Open in Fusion 360; isolate proposal components as needed.
- BT-S01_hood_ABS.stl: rigid fit-check hood, base at Z=0.
- BT-S01_gasket_lower_TPU.stl: lower perimeter gasket (two bodies separated at wire entry).
- BT-S01_gasket_front_TPU.stl: upper U gasket at front extrusion.
- BT-S03_grommet_lower_TPU.stl, BT-S03_grommet_upper_TPU.stl: split prototype wire-entry seal. Two 1.6 mm nominal wire bores; measure wires and adjust before installing.
- *_assembly.step: each proposed body in original assembly coordinates.
- aligned_stl/: common local coordinate system for importing all parts together (origin at reference X=-9, Y=172.5, Z=34 mm). Individual top-level STL files are translated separately to their own lower bounding-box origins, so don't use those for automatic alignment.
- generate_geometry.py: CadQuery source for regenerating parametric solids (pip install cadquery; python generate_geometry.py). Creates a regenerated folder.
- validation.json: solid and STL checks, stationary rigid-hood intersections, sampled trigger clearance and gasket contact diagnostics.
- CAD_preview.png and V1_reference_sections.png: generated from extracted geometry, not conceptual artwork.

## Reference geometry and design rationale
The tray section at Z=57.1 mm (assembly coordinates) has a U-shaped front opening approximately 33.8 mm wide and 38.6 mm deep, open toward the front extrusion. The tray bottom plane is Z=56.991 and front rail underside is nominally Z=70.0, so the hood uses a stepped rim to reach both surfaces. Reference trigger lowest point Z=41.224. The shared pivot cylinder is at Y=212.861, Z=101.392 (axis X). Reference front skirt starts at Y=237.508. The hood's extreme front is Y=237.2, leaving only ~0.31 mm nominal skirt clearance: check actual tolerances first. Hood overall 59 x 64.7 x 35 mm, 1.8 mm side walls, 2 mm base. The new hood does not touch the original trigger or change roller height.

## CAD validation and limitations
The rigid hood has zero computed intersection volume against 22 selected original components (including tray, trigger, retainer, switch, wiring, front rail and skirt) at the modeled position. Sampled trigger rotation at 2 degree increments from -10 to +10 degrees has a minimum rigid hood clearance of 1.51 mm; this range is a design assumption, NOT a verified mechanical travel limit or continuous swept-volume guarantee. All five STL files are watertight, with consistent winding. The original STEP reference does not confirm the molded tray, installation sequence, real wiring path, alternate AFC PCB or modifications. The rigid cover has no engineered mechanical fastener; the flange is for temporary external retention during a powered-off fit check only. Permanent retention remains to be engineered. The gasket contact check shows the ribbed tray and extrusion do not offer uninterrupted planar support. The proposed flat gasket pieces are fit templates; gaps in tray recesses, the extrusion T-slot, step transitions, and grommet joints require conformal nonconductive removable sealant or a revised gasket matched to actual geometry. This is not a verified airtight seal. Do not seal cooling vents, motors or electronics.

## Fit check
1. Power off and unplug BoxTurtle. Remove the front skirt only if needed. Inspect clearance behind the skirt, tray ribs and actual switch wires. Do not disconnect switches unless necessary. Check that the hood can be placed beneath the tray without touching any moving parts or PCB. No drilling, no permanent adhesive.
2. Print one ABS hood only, base down, 0.2 mm layer, four or more walls, solid base, inspect for pinholes and flange warping. Support the flange if required. Fit check before printing TPU. Secure only for powered-off inspection; do not leave loose hardware inside the electronics compartment.
3. Confirm the opening width/depth, vertical offset from underside of molded tray to underside of front rail, gap to front skirt, actual arm travel in both directions, wire bundle OD and actual available mounting points. If any dimension differs, adapt the source before proceeding.
4. Manually cycle the trigger completely and confirm it freely returns. Verify all clearances and safe electrical routing. Remove prototype before powering on until permanent retention and seal are validated.
5. After a mechanically retained revision, test switch states and feed/unload in one lane before replicating. Recheck moisture ingress in the empty enclosure with no desiccant, same temperatures/ambient conditions as baseline. Separate BT-S02 respooler-to-tray gasket is deferred until the real gap is confirmed; do not lift the respooler and change feed alignment.
