# BT-S01 R1 — V1 switch cavity hood, single-anchor mounting study

**Powered-off fit check only. Not a release-ready or airtightness-validated part.**

## Reference verification
- Historical official V1 repository revision: https://github.com/ArmoredTurtle/BoxTurtle/tree/3ea3410
- CAD archive: https://github.com/ArmoredTurtle/BoxTurtle/blob/3ea3410/CAD/Cad.zip ; Git blob SHA 77758a3700c625d2b1de8652b37f2b2bc28cae6c, matches uploaded Cad(1).zip (19,081,953 bytes).
- Hardware tray STL: https://github.com/ArmoredTurtle/BoxTurtle/blob/3ea3410/STLs/Option_Parts/trays/w_hw/hw_tray_plain.stl ; blob fd7429791b9ff9883f59a05a6ccc38f93a952d97, 33,562 triangles. Fetched through GitHub and analyzed as binary STL. Coordinates align with the selected V1 No-Hardware tray after translating X by -270 mm. Both have 90 mm lane width and Z=56.991 underside. Hardware tray Y=10..230 mm; No-Hardware tray Y=5..235 mm. Sampled horizontal cross-sections at Z=57.1 and 58 mm agree closely in the switch region. Front opening spans X=-1.917..31.917 at Y=228 and Z=57.1 in both (33.834 mm). This verifies the printed hardware tray proxy locally, not actual molded tray underside geometry. No molded tray solid was obtained.

## New geometry
- `BT-S01_R1_single_anchor_ABS.step` / `.stl`: R0 hood with integral 2 mm mounting tab and 3.6 mm screw clearance hole; 8 mm tool access hole in base. 59 x 64.7 x 35 mm overall. Tab references the existing switch retainer M3x8 SHCS and washer (center X=37.968, Y=196.982, washer underside Z=53.391, assembly coordinates). Nominal M3x10 replacement keeps original thread engagement with 2 mm added stack height; retain washer. Verify actual screw, threads, engagement and blind hole depth before fitting. Do not force screw.
- `BT-S01_R1_access_plug_TPU.step` / `.stl`: nominal removable 8 mm access-hole plug; 8.3 mm stem, 8.9 mm retention lip, 11 mm flange. Print/test fit separately; compression and retention not validated.
- `BT-S01_R1_mount_tab_reference.*`: tab alone for CAD inspection, NOT an additional print required for the hood.
- `BT-S01_R1_reference_assembly.step`: selected V1 reference geometry and new parts in assembly coordinates. STEP component files use assembly coordinates; individual STLs separately translated to their own bounding-box origin for printing.
- `BT-S01_R0_reference.step`: prior hood geometry. `mount_study.py`: source for R1 generation; optional local reference checks require extracted reference solids in /tmp (not bundled as separate files; combined reference assembly is included).
- `mount_validation.json`: actual CAD check results. New tab checked against 22 stationary reference components excluding original screw which is intentionally replaced. Zero computed intersection volumes. Nominal replacement screw/hood overlap ~0.0023 mm³ (minor residual numerical/geometric overlap, verify physical screw dimensions). Sampled rigid hood/trigger clearance at 2-degree increments, assumed -10..+10 degrees, minimum 1.5098 mm. No guarantee of actual full stroke. New solids valid and exported meshes watertight.

## Fit check and limitations
1. Power off/unplug; confirm molded tray and actual switch retainer mounting location, actual screw/washer stack, available skirt clearance, wire routing and arm travel. R0 reference skirt gap is only ~0.31 mm. No drilling.
2. Print one rigid hood for fit only, 0.2 mm layer, 4+ walls; internal tab may require removable supports. Clean completely. Optional print one TPU plug. Existing R0 gaskets/wire seals are unchanged; see original package. No claim of continuous seal over ribs/slots.
3. A single offset anchor is not adequate proof of anti-rotation, mechanical retention or even gasket pressure. Additional non-contact locating/retaining feature needed, and conformal gasket refinement. Do not run feeder with prototype fitted. Do not compromise switch mounting, electrical safety or cooling. Remove prototype before restoring power.
4. Next revision: independent second retention feature, molded-tray contact confirmation, continuous gasket and plug sealing, physical motion and leak tests.
