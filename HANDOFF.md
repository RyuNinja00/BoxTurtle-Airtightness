# Engineering handoff — 2026-12-11 (R5, LDO re-cut)

Read [docs/REVIEW-2026-12-06.md](docs/REVIEW-2026-12-06.md) first, including §6, its comparison with the original ChatGPT conversation. Earlier handoffs are kept in [docs/history/](docs/history/): the [R3 repo handoff](docs/history/HANDOFF_R3_2026-12-06.md) and the [consolidated R3 handoff](docs/history/Engineering_Handoff_R3_consolidated_2026-12-06.md). Their requirements, test data and safety constraints still apply. Their ordering of next steps is replaced below.

## Read this first: R5 hoods ready to print (2026-12-12)
**The owner asked to assume the current gauge fits** (rear wall on the cross-rib, jogged around the three holes; tongue 3 mm lower). The hoods, gauge and TPU seals are final for printing, and [`print/`](print/) is rebuilt for them.
- **Lead port:** moved to (29.0, 189.0) so the BT-H21 lip clears the right screw boss by 2.26 mm.
- **Checks (CAD):** all four lanes sealed at 0° and 7°.
- **Physically tested:** only the gauges, for insert positions and flat walls. The hoods themselves are untested.
- **L1:** the owner is moving the AFC-Lite board out from under L1 (2026-12-12). With it gone (`AFC_MOVED=1`, the default) L1 checks clean like L4: nearest part 0.62 mm, bracket 1.12 mm, sealed at 0° and 7°. No hood change was needed; L1 and L4 were already the same shape.

## R5 re-cut for the LDO tray (2026-12-11)
**CAD only. The hoods are re-cut to the LDO moulded tray, modelled from the owner's measurements (not a scan).** See [revisions/R5 › LDO re-cut](revisions/R5/README.md#ldo-re-cut-2026-12-11-current).
- **Tray model** (`geom5.LDO`):
  - Flat underside at Z 57, no lip or seam, 2.5 mm end wall up to the rail tab.
  - 33.73 mm slot for the blue block. Its joints, the LED lead notch and the block-to-rail gap are treated as open.
  - 22 mm open-bottom leg pockets (29.5 mm back, 30 mm deep, closed to the chamber), assumed centred in the legs.
  - Inserts at X −11 / 41, Y 183 (47 mm from the front face, 52 c-c). The switch bracket and its bolt are as in the V1 CAD.
- **Hood:** spans both pockets with the side walls on the outer pocket-wall bottoms, rear wall at Y 174. The rim is flat at 1.8 mm under the underside, with no towers.
  - A front tongue spans only the slot and rises to the rail.
  - Two M3x20 go up into the tray inserts (the boss tops are the hard stop). The retainer post, BT-H24, the rail jacks, the seam strips, the patches and the rib-notch plug are gone.
  - The bracket and its bolt are inside and untouched, 1.1 mm clear.
- **Leak trace (CAD):** sealed at 0° and 7° on all four lanes with the full kit: 3×3 rim, 3×1 step faces (required), grommets and screws. L2/L3 also need a 3×1 piece at the centre skirt mount-to-rail corner.
- **L1 blocker (resolved 2026-12-12):** the V1 CAD put the AFC-Lite board under L1's right half, inside the hood. The owner is moving the board.
- **Not checked:** the LDO lattice-boss positions. The printed tray's boss holes, used as stand-ins, sit under the rear and side rims; the gauge will show it.
- **Fusion (2026-12-11):** the LDO-cut parts replace the old R5 meshes in the owner's "Box Turtle AirTight" design, in the R5 Lane L1–L4 components and the rim gauge (hidden). They're placed with the same 180° turn. Imported but **not saved**; the owner saves when ready.
- **Gauge test and adjustment (2026-12-12, physically tested: gauge only):** the webbed gauge screws into the inserts and the holes line up, so the inserts are confirmed. The side walls and end-wall segments sit on flat walls. At the owner's request, the outer outline moved 1.5 mm −X (bosses and tongue unchanged; the tray model's pockets moved with it), and the tongue front wall moved back 1 mm to Y 236 (1.5 mm off the panel, clear of the blue skirt bracket). The front-face strip is dropped. L2/L3 gain a second 3×1 piece where the front wall crosses the centre mount's end. All four lanes trace sealed at 0° and 7°, and the arm first touches at 10.25°. The owner's printed-tray-cut gauge fitted with its towers in the cross-hatch, so the rear wall (which crosses cells over about 80 % of its length in that lattice) now has towers cut to it, with 3×1 EPDM on their faces. All four lanes are re-checked: sealed at 0° and 7°. Still open: the bracket-side rear corner, flat per the owner's photo although the lattice suggests cells; the next gauge print checks it.
- **Tongue lowered 3 mm (2026-12-12, owner: it hit the front skirt bracket):** the tall tongue walls' top is now Z 65.2 (63.2 under the centre mount). Two 3×3 strips stacked on those tops bridge the gap to the rail. All four lanes re-checked: sealed at 0° and 7°, clearances unchanged. Fusion holds the previous parts until re-synced.
- **Rear wall on the cross-rib (2026-12-12, owner):** the rear wall moved from the lattice (Y 174, towers) onto the flat cross-rib (Y 180.9–183.2). It jogs back to Y 177.15 over the solid bar to enclose the three tray holes. The bosses are now in the wall at rim height, with the strip over them (no hard stop, tighten snug). No towers. All four lanes re-checked: sealed at 0° and 7°, clearances unchanged. Fusion not yet re-synced.
- **Gauge fix (2026-12-12):** the owner's first gauge print had no screw bosses. The bosses stood 2.1 mm off the rear wall, held only by the hood floor, which the gauge drops. Each boss now has a 6 mm web to the rear wall in both the hood and the gauge. Fit and leak checks were rerun: unchanged on all lanes. `validate5.py` now also reports a body count per STL.
- The printed-tray cut is in `revisions/R5/archive_printed_tray_cut/`. `print/` still holds that old kit; rebuilding it (STLs and pictures) is a separate job.

## Current state
- **Prototypes:** nothing has been printed, fitted or physically tested.
- **R4 (2026-12-07):** the trigger-arm channel is now mapped from the full V1 CAD.
  - **Trigger:** travel is 0–7°.
  - **Open area per lane:** 139–170 mm² narrowest bay-to-chamber opening. About 94 mm² is around the arm, 38 mm² is the frame wire/zip-tie pocket and 6 mm² is the filament path.
  - **Proposed fix:** BT-S10 drop-in saddle blade (refined lofted solid with chamfers, 0.4 / 0.6 mm true clearance) + putty in the wire slot, modelled at 55–90 mm². See [revisions/R4](revisions/R4/README.md).
- **R5 (2026-12-09):** BT-H20 lane trigger hood: a printed box under each lane's trigger area. See [revisions/R5](revisions/R5/README.md).
  - **Rim:** follows the CAD tray underside into the lattice pockets, 1.8 mm below it. The owner's EPDM is used throughout: 3×3 on the rim tops, 3×1 on the tower step faces (required) and optionally on the front face.
  - **TPU:** split grommets for the PTFE (BT-H22) and the leads (BT-H21, 1.2/1.4/1.6 mm), and a washer under the post screw (BT-H24). They replace the port putty.
  - **Ports:** sealed ports for the PTFE and the switch/LED leads.
  - **Mounting:** a post through which an M3x20 replaces the retainer's M3x8, plus two jack screws onto the lower rail.
  - **CAD leak trace:** sealed at 0° and 7° on all four lanes with the full kit: EPDM rim, step and seam strips, EPDM plugs and patches, and the grommets. Since 2026-12-10 there is no putty or tape under the tray. Without the seam aids it is open: the CAD tray has a 0.3 mm seam at the front edge and a notch in the rear rib.
  - **Correction:** `Wire_Section_One` in the V1 STEP is the switch lead itself, not a retainer channel. The rear-wall notch built around it was removed.
  - **Caveat:** cut to the upstream tray STL, so print the BT-H20G rim gauge first. **Superseded by the 2026-12-11 LDO re-cut (above); the rim, mounting and sealing-aid notes in this R5 entry and the per-lane list below describe the archived printed-tray cut.**
  - It supersedes the R2 hood and makes BT-S10 unnecessary. BT-S10 stays as the no-disassembly fallback.
- **Corrections (owner):** the arm returns by magnets (arm pocket Y 211.7–212.2, motor-mount pocket Y ≈ 205.4, both Z ≈ 90.2). The lightbox snaps in, and the Ø6 frame pockets don't hold magnets.
- **Photos received (2026-12-08):** they confirm the CAD layout and the PTFE route, and show a lane harness bundle crossing each hood footprint at Y ≈ 185, LED leads leaving the collet block toward the front, existing tape on the inter-lane seams and foil on the mid-tray openings, and the AFC board on the lower rail under lane 4.
- **Fusion 360 kit (2026-12-10):** `revisions/R5/tools/fusion_kit.py` + `tools/fusion/BuildR5Assembly.py`. It was built and checked in the owner's Fusion. The enclosure STEP holds the BoxTurtle turned 180° about Z, and the script turns the V1 unit and the R5 parts to match. There is no fan conflict; an earlier note said otherwise and was wrong.
- **Per-lane hoods (2026-12-10):** lanes are named L1–L4 left to right from the enclosure door (= V1 STEP lanes 4–1).
  - **L1:** steps round the AFC-Lite drivers of the V1 CAD and needs two extra 3×3 EPDM plugs at the retainer.
  - **L2/L3:** front walls lowered under the enclosure's `skirt_mount_center`.
  - **L4:** standard.
  - All four lanes trace sealed at 0° and 7°. The jackless variant is dropped.
  - **Open:** confirm where the owner's AFC board really sits (the photo differs from the CAD).
- **R2 hood:** superseded by R5. As modelled it encloses the lane's tray ECAS collet with no pass-through for the PTFE tube to the extruder (review §2.1). Wire routes for the LED and respooler motor are also unverified.
- **R2 gaskets:** the contour gaskets were cut from the printed tray, not the LDO moulded tray. Compression comes from a rigid printed stack with ±0.3–0.5 mm likely error against a 0.25 mm design interference.
- **R3:** rail coupons are still useful as fit gauges. Unused-lane caps are low value (about 1% of the estimated leak).
- **Humidity data:** arithmetic verified. Test C (13% @ 18.4 °C, then 20% @ 12.6 °C, 2.04 → 2.21 g/m³) is within sensor noise. The target needs roughly a 1.2–3× better desiccant-to-leak ratio (review §3).
- **Repository:** complete. All CAD archive files are on `main` with a full `MANIFEST.sha256`.

## Constraints (unchanged)
- **Machine:** V1 (not V1.1), four lanes, LDO injection-moulded trays, official gasketed enclosure, existing respoolers, extruders and switches.
- **No changes to:** drilling, roller or filament alignment, or trigger friction.
- **Electronics:** keep cooling unobstructed. No conductive foil near energized circuitry.
- **PolyDryer:** keep the factory intake and exhaust clear. Do not tape the dryer housing for powered operation.
- **Filament:** dry it before storage.
- **Prototypes:** powered-off checks only until a design is physically validated.

## Next work, ordered
1. **Instrument (Phase 0).** Two logged digital RH/T sensors, one inside and one in the room, plus a 0.01 g scale for the sieves. Record the enclosure's panel material, thickness and inside dimensions.
2. **Baselines.** No-desiccant exchange rate k with the enclosure closed, powered off, then repeated with the BoxTurtle powered and bay fans running (Tests A–C mixed both; log fan state). Record the PolyDryer configuration every time. Then a steady state with desiccant, logged for at least 24 h. Weigh the sieves before and after (g/day).
   - **Sieve jar test** (in parallel): about 100 g of sieves sealed in a 500 mL jar with one sensor for 12–24 h, to check the sieves themselves.
   - **Dryer A/B:** PolyDryer running, connected but off, and removed with ports sealed.
3. **Desiccant side (Phase 1).** Regenerate the sieves and confirm by mass loss. Spread them in thin, open containers; consider the upstream LDO-tray desiccant cases (commit `de5b079`). Re-measure the steady state. Stop here if the target is met.
4. **Leak localisation (Phase 2).** First a flashlight test (powered off, dark room, light in the bay, look into each tray and around the door). Then slight positive pressure through one dryer port (powered off) plus a smoke or incense test at all seams, door corners, extrusion ends and tray notches from the bay side. Then seal one suspect at a time with removable tape or putty and measure Δk or Δg/day.
5. **R5 gauge and fit (can run in parallel with 1–4).**
   - **Gauge:** print the LDO-cut BT-H20G (PLA, 11.2 cm³; the 2026-12-12 file, whose insert bosses are webbed to the rear wall — the first file printed them as loose tubes) and screw it into the two inserts under L4 (2 × M3x20). It must pull up flat with about 1.8 mm under the tray all round, its strip on flat underside with no boss holes under it, side walls on the pocket-wall bottoms, tongue walls beside the slot, and no contact with the switch bracket.
   - **TPU:** print one BT-H21 pair (in the size matching the measured lead OD) and one BT-H22 pair, and check they snap into a test port and grip.
   - **Tray checks:** measure the pocket position across the leg (outer wall bottoms assumed 3.07 mm), confirm the 47 mm insert datum (front face assumed), and note any bosses in the strip Y 172–178 and along the side walls. Report mismatches with a photo or a putty impression so the rim can be re-cut.
   - **Hood:** then print one BT-H20 and fit it powered off: unplug the PTFE at the extruder inlet and the lead connectors, remove the black wire anchors and re-route the harness below the floor, then fit the hood with 2 × M3x20 into the tray inserts. Leave the switch bracket and its bolt alone.
   - **After fitting:** cycle the trigger by hand, check the switch and the LED, load and unload filament, then flashlight test and humidity A/B against the step 2 baseline.
   - If the hood can't be used, fall back to the R4 BT-S10 blade + wire-slot putty.
6. **Physical facts still missing.** The space under the hood floor for the re-routed harness. **L1:** the AFC board is being moved by the owner (in the V1 CAD it is inside the L1 hood). The LDO lattice-boss positions near the rim.
7. **Design only for proven paths (Phase 3).**
   - **Hood:** R5 BT-H20 meets the earlier requirements (pass-throughs, compliant gasket, a mount that loads the seal toward the tray, front and rear clearances). Re-cut the rim if the gauge shows the LDO tray differs.
   - **Slots and ends:** commercial 2020 slot covers and end caps where those paths leak.
   - **BT-S06 and BT-S07:** dryer ducts and door corners, as ranked by step 4.
8. **One-lane qualification.** After the powered-off fit gate passes, one supervised lane (switch, feed, unload, respool, cooling) before four-lane use.

## Starting files
- **R5 pipeline:** `revisions/R5/tools/run_r5.sh` (needs the R4 caches and a BTE STEP cache; about 20 min), then `validate5.py`. `TRAY_MODEL=ldo` (default) uses the LDO model in `geom5.py`.
  - `hood5.py` holds all hood parameters.
  - `check5.py` runs the fit and leak checks.
  - `figs5.py` makes the figures.
- **R4 analysis pipeline:** `revisions/R4/tools/` (`fetch_inputs.sh` then `run_all.sh`, about 6 min). It aligns the upstream V1 STLs exactly to assembly coordinates, sections the V1 STEP B-rep without a CAD kernel, and scores seals by voxel min-cut.
- **Review and analysis:** `docs/REVIEW-2026-12-06.md` and `analysis/` (scripts run with stock Python + numpy + matplotlib).
- **Historical CAD:** `revisions/R2/BT_R2_reference_assembly.step` (open in Fusion; STEP keeps assembly coordinates, while STLs are shifted to their own origins).
- **Coordinates:** single-lane parts in `revisions/R3/reference/lane_*.step` use lane coordinates. Lane → R2 is X −26.3676, Z +20, verified against the trigger.
- **Regenerating CAD:** generators need CadQuery/OCP and trimesh. They were not installable in the review session, so re-run them in a copy of the revision folder where packages are available.

## Open questions for the owner
Answered: tests ran powered with fans intermittent; sensors, scale and pump/incense are available (review §6). PTFE and wire routes under the trays: answered by the 2026-12-08 photos (R5 README). Still open: panel material and inside dimensions (volume), the AFC board position under L1, the pocket position across the leg and the insert datum, and whether the LDO underside is flat and boss-free under the rim (the BT-H20G gauge answers this).
