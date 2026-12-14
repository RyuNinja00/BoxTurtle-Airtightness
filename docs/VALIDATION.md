# Validation and regeneration

Prior numerical checks are preserved verbatim in revision JSON files. R2: 16 valid one-solid/watertight/winding-consistent parts; 72 zero-volume stationary overlaps across hood and two brackets vs 24 selected reference components; sampled minimum trigger clearance 1.5098 mm at assumed ±10° in 2° steps. R3: 9 valid/watertight parts; intentional overlap in oversized TPU fits; six centerline probes. These checks do not verify real tray geometry, full machine interference, mechanical strength, continuous motion, thermal behavior or leakage.

Regenerate in a **copy** of the revision folder to avoid overwriting archived validation or geometry. Python dependencies: CadQuery (including OCP), NumPy, trimesh and matplotlib for preview. R0 generator writes `regenerated/`; R1 historical script expects optional `/tmp/ctxrows.json` and `/tmp/ctxpart_*.step` for reference checks. R2 contains matching named extracted reference solids and index; use these for porting R1 checks if desired. R2/R3 scripts reference local `reference/` files. R3 exported files were subsequently updated during previous work; do not presume byte-identical regeneration. Dependencies have not been pinned or generators rerun during this repository packaging task. Preserve baseline reports and record future differences. No native Fusion F3D timeline provided; STEP is editable solid geometry and scripts are parametric source.

Release gates: actual molded-tray fit, full mechanism motion and return, skirt/PCB/wire clearance, secure retention, hardware engagement, gasket continuity/force, electronics cooling, repeated leak test and one-lane functional validation. No physical checks completed. See HANDOFF for ordered next steps.

## 2026-12-06 independent review
- **Reproduced:** all 18 humidity-log rows (0 mismatches); all 25 R2/R3 STL meshes are watertight with the recorded extents, checked with a separate numpy edge-manifold check (`analysis/steppts.py`).
- **Not re-run:** B-rep Booleans and clearance checks (CadQuery/OCP not installable in that session).
- **New finding:** the R2 interference set (ids 2, 4, 8, 10–30) excludes the tray ECAS collet, the extruder and the PTFE tube between them. The hood encloses the collet with no pass-through (`analysis/filament_path_vs_r2_hood.py`, `docs/review/R2_hood_vs_filament_path.png`). Future checks must include every filament-path and wiring item crossing the tray, including unmodelled tubes and wires, as explicit keep-out volumes.

## R4 (2026-12-07)
- **Method:** upstream V1 STLs (@3ea3410) aligned to R2 assembly coordinates by axis rotation plus bounding box, scored against STEP vertices (median error ≤ 0.0006 mm). Lightbox, LED parts, depressor and gears are taken from the full V1 STEP via its assembly transform chain and sectioned from the B-rep; this was checked against the trigger mesh (identical on planar sections). Open area is a voxel (0.5 mm) max-flow/min-cut between the bay and the chamber.
- **Reproduced:** a full re-run from scratch reproduced every number in `revisions/R4/validation.json`.
- **Not done:** no physical fit, no STEP export (no CAD kernel), wires and PTFE tubes not modelled, LDO moulded tray not digitised (BT-S10 does not touch the tray).
- **Refined release parts (2026-12-08):** BT-S10 is now a lofted solid (38 stations, contour stitching) with chamfers, replacing the voxel STLs.
  - **Clearances:** built from exact distance fields to **true** edge-to-edge clearances: 0.4 / 0.6 mm to the arm swept 0–8° (checked at 0.25°) and 0.25 mm to fixed parts.
  - **Check method:** mesh sections every 0.1 mm across the width, with zero overlap found.
  - **Reproducibility:** `build_refined.sh` regenerates byte-identical STLs.
  - **Correction:** the earlier voxel-part clearances were pixel-centre distances, about 0.2 mm optimistic. See the R4 README.

## R5 LDO cut (2026-12-11/12, current)
- **Tray model:** the printed-tray STL is replaced by a model of the LDO moulded tray (`geom5.LDO`, `TRAY_MODEL=ldo`), built from owner measurements and gauge tests on top of the upstream geometry:
  - flat underside from the cross-rib forward, with the upstream cross-hatch behind it;
  - the 33.73 mm slot left open;
  - open-bottom leg pockets, closed to the chamber and shifted 1.5 mm −X;
  - no lip or seam;
  - inserts at X −11 / 41, Y 183;
  - the three tray holes on the rib treated as through-holes.
- **Window:** X −36…66, so the hood can span the full lane. The enclosure side skirt mounts enter the end lanes.
- **Leak:** connectivity by `ndimage.label` (the shortest path only for open cases), at 0° and 7°. Full kit sealed on L1–L4. The 3×1 step-face strips are required.
- **Fit:**
  - Bracket 1.12 mm; arm 2.38 mm at 0°/7°, 0.12 mm swept to 10°, first touch at 10.25°; PTFE 1.02 mm.
  - Nearest static part 0.62 mm (0.38 mm on L4, the tray just outside a boss).
  - Grommet lips: BT-H21 2.26 mm, BT-H22 18.7 mm. Both bottom flanges clear everything below the floor except the PTFE tube.
  - L1 is checked with the AFC-Lite board moved (`AFC_MOVED=1`, default); in the V1 CAD position it intersects the hood.
- **Rim landing:** every rim-top pixel in front of the rib is on solid underside (nearest opening 0.62 mm). The jog behind the middle hole has about 0.17 mm to spare by geometry.
- **Meshes:** every hood, gauge and TPU STL reimports as one watertight body (`validate5.py` → `revisions/R5/validation.json`, now with a body count).
- **Physical:**
  - Gauges only: the insert positions are confirmed, the side walls and end-wall segments sit on flat walls, and the printed-cut gauge's towers fit the cross-hatch.
  - The final gauge is assumed to fit.
  - No hood has been printed or leak-tested.
- **Archive:** the printed-tray results are in `revisions/R5/archive_printed_tray_cut/validation.json`.

## R5 (2026-12-09)
- **Geometry source:** the full V1 STEP (parts below the tray, the lane PTFE solid from `Spooler Bowden Tubes`, Hex_Front) plus the R4-aligned upstream STLs. The tray is the upstream `tray_plain` STL, **not** a scan of the LDO moulded tray.
- **Part model:** BT-H20 is a single-interval heightfield solid (0.5 mm pixels, exact heights). Its rim tops follow the tray underside minus the gasket. The mesher splits side faces at every neighbouring height, so the mesh has no T-junctions.
- **Mesh checks:** all exported STLs were reimported with an independent edge check. All are closed 2-manifolds with positive volume; the genus matches the intended holes.
- **Fit:** 0.25 mm voxel distance fields against the full stack, arm at 0°, 7° and swept 0–10°.
  - Retained parts ≥ 0.43 mm; tray and rail ≥ 0.62 mm.
  - The arm first touches the hood at 11°.
- **Leak trace:** a 6-connected shortest air path from inside the hood to the bay, with the chamber lidded.
  - Open without the seam aids; sealed with the full kit at 0° and 7°.
  - The paths and the putty volumes are in `revisions/R5/validation.json`.
- **Not done:** no physical fit, no LDO tray digitisation, and no STEP export (no CAD kernel). The harness position comes from photos. Lanes 2–4 are assumed identical.
- **EPDM/TPU update (same day):**
  - **Rim gap:** now 1.8 mm, for the owner's 3×3 EPDM.
  - **Foam model:** the step faces are modelled with 3×1 EPDM. The trace needs them; the front-face strip is optional.
  - **TPU parts:** BT-H21, BT-H22 and BT-H24 are separate heightfields normal to their split faces. Saddle points are removed before meshing, and every STL reimports watertight.
  - **Ports:** in the leak trace the grommets fill the ports. Their interference fits are design values only.
  - **Reproducibility:** a clean `run_r5.sh` rerun reproduced every result.

## D1 desiccant cartridges (2026-12-14)
- **Reference:** official enclosure STEP `BTE V1.0.step` (ArmoredTurtle/BoxTurtle-Enclosure @b01329d, CAD.zip SHA-256 752a3a59…), meshed part by part with OCP (`revisions/D1/tools/bte_mesh.py`, 620 leaf parts, door excluded because it is modelled swung open).
- **Spool envelope:** 200 mm spool solved tangent to the front tyre and rear roller: centre Y 138.7, Z 168.2; its rear rim meets the rear panel, so 200 mm is the enclosure's limit. Width 80 mm (roller shaft).
- **Checks, all four lanes (`revisions/D1/validation.json`):** no interference with any enclosure or BoxTurtle part (nearest: back rib 0.5 mm from the rear panel by design; L4 cap 2.0 mm from the corner post); spool radial clearance 26.2 mm; the spool can be lifted 31.5 mm before touching; lift-off and the first 15 mm forward are free; a 2D (Y–Z, lane-projected) removal path to the door exists with obstacles grown 6 mm all round (not 8 mm).
- **Exports:** all STLs watertight; print STEPs and the L1 assembly STEP re-import as valid solids with matching volumes.
- **Not done:** no print, no fit, no humidity data. Bead size unmeasured (1.4 mm slots assumed adequate; test cup provided). Dryer port airflow with a cartridge 26 mm below a live rear port not assessed.
