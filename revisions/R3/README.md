# BoxTurtle V1 airtightness retrofit — R3 supplemental package

R3 adds BT-S05 extrusion slot fit coupons and BT-S09 unused-lane caps. It does not replace the R2 hood, brackets or gasket package. V1 only; original supplied V1 CAD and extracted R2 reference shapes. The LDO molded tray is not independently digitized. All dimensions in mm.

## Print selection (one of each fit size first)

| Part | Material | Dimensions / use |
|---|---|---|
| BT-S05_loose_12mm_TPU | Soft TPU | 12 mm axial length, reference cavity eroded with four shifted rail cuts, fit gauge only |
| BT-S05_nominal_12mm_TPU | Soft TPU | Exact reference upper T-slot cavity, 11.5 mm maximum width, 6.4 mm insertion depth, pull tab |
| BT-S05_compression_12mm_TPU | Soft TPU | Nominal cavity union with 2.5% transverse scaling, intentionally oversized |
| BT-S09_unused_PTFE_cap_ID3.8 / 4.0 / 4.2_TPU | TPU | 7.6 mm OD, 12 mm height, 10 mm cavity depth, 2 mm closed end |
| BT-S09_feeder_tip_cap_ID7.8 / 8.0 / 8.2_TPU | TPU | 11.2 mm OD, 8 mm height, 6 mm cavity depth, 2 mm closed end |

Use 0.2 mm layer height, adequate walls (at least 3), solid closed cap ends, dry TPU. Caps print closed end down. Rail coupons print axial end down (rotate the supplied STL so its 12 mm axis is vertical); start with the loose fit, then nominal, then compression only if easily removable. Avoid forcing into rail or stressing the acrylic. Printed TPU dimensional accuracy, elasticity, insertion force and seal quality remain untested. Flexible plugs have undercut wings: insertion from the rail end may be necessary. Do not install where inaccessible, where the plug could become trapped, in a needed fastener slot, or where it blocks airflow for electronics. Do not disassemble the frame merely to install a test coupon. Only seal proven paths crossing the chamber boundary; an open T-slot alone is not proof of a leak. Central extrusion bore is not sealed by this part. Enclosure rail profile may differ from V1 base rail; compare actual profile before use. Pull tab protrudes 2 mm above the rail face; check space.

Caps slip over the outside of the tube or tip, never inside the filament path. The CAD tip maximum OD is 8 mm; confirm your actual turquoise tip. Start with 8.2 mm ID or 4.2 mm ID for fit; try nominal then smaller if loose. Do not bend the tube or actuate the prep switch when fitting a cap. Only use on unloaded, inactive lanes; remove every cap before loading/using that lane. Check clearance from spools and moving parts. No cap is intended as an in-motion filament seal. An unused lane cap may reduce vapor diffusion only if the tube/feeder cavity actually communicates with ambient air.

## BT-S02 and BT-S04 investigation

Six small cylindrical solid probes at listed XY coordinates run from Z=56.8 to 66.1 in the R2 lane coordinate system. The two extruder mounting bores and the retainer bore show 2.0 mm solid material over their centerlines in the original V1 printed tray. This is evidence of blind bores, not proof of air impermeability of a real printed or molded part. The three respooler mounting-area centerlines show zero tray material along the probe. They lie within the R2 hood's nominal plan bounds, not necessarily within a proven continuously sealed cavity. Existing hardware may partly close the holes. Confirm actual molded tray and seal contact. Do not enclose the extruder motor or add a gasket that changes its original alignment based on these results. BT-S02 separate stationary seam gasket deferred: first verify whether the hood encloses the communicating seam and whether there is residual leakage. Do not apply sealant to gears, switch, roller, or filament path.

## Validation

`validation.json` contains CAD Boolean and STL checks. Nine valid single solids, nine watertight, consistently wound meshes. Rail reference fit: loose/nominal 0 mm³ overlap with CAD rail; compression intentionally overlaps approximately 31.54 mm³; nominal and compression fill the sampled cavity in CAD. Actual elasticity and retention untested. Feeder-tip caps checked at nominal axial placement; 8.0 and 8.2 mm have zero calculated overlap; 7.8 mm intentionally overlaps about 3.594 mm³. No simulated deformation or physical leak test. No full-machine interference check. Reference assemblies are small sample sections, not the installed locations. R2 hardware, skirt clearance, gasket transitions, full motion, electronics clearance and molded-tray fit remain outstanding. R3 does not authorize powered operation with the R2 prototype installed.

## Next experiment

Keep the BoxTurtle off, empty, heater off, door closed for the measurement. Test the caps first (four inactive lanes), then only confirmed accessible extrusion paths. Change one category at a time. Compare RH and temperature with the earlier no-desiccant 4-hour baseline, at similar initial conditions and ambient vapor concentration. Desiccant masks leakage; for a diagnostic test remove it, then restore it for storage. Record RH and temperature inside and outside, and calculate absolute humidity. Avoid leaving caps on when returning to service. Before any R2 hood use, perform powered-off fit, full-motion, retention, and cooling verification per R2 instructions. No powered test with an obstructed feeder.

## Source and regeneration

`generate_r3.py` uses CadQuery, NumPy and trimesh. Run from this directory with those packages installed. Individual print STL models are translated to bounding-box origin; STEP files retain modeling coordinates (rail coupon coordinates reference the base rail; caps are local). The referenced feeder assembly demonstrates placement. Reference V1 tray/rail/feeder and respooler shapes were extracted from the user-supplied V1 STEP; the three `lane_*.step` files are extruder housing, motor plate and motor in a different single-lane-local coordinate system (translate X by -26.3676 and Z by +20 to align nominally with R2). Do not treat as directly aligned without checking. The `lane_index.json` documents full single-lane bounding boxes; only selected STEP files are included. `context_index.json` documents R2 reference geometry. No changes to the upstream project. R2 ZIP is included separately in the combined project archive.
