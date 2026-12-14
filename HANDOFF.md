# Engineering handoff — 2026-12-14 (R5 hoods ready to print; D1 desiccant cartridges modelled)

Read [docs/REVIEW-2026-12-06.md](docs/REVIEW-2026-12-06.md) first, including §6, its comparison with the original ChatGPT conversation. Earlier handoffs are kept in [docs/history/](docs/history/): the [R3 repo handoff](docs/history/HANDOFF_R3_2026-12-06.md) and the [consolidated R3 handoff](docs/history/Engineering_Handoff_R3_consolidated_2026-12-06.md). Their requirements, test data and safety constraints still apply. Their ordering of next steps is replaced below.

## Where things stand
**The R5 lane trigger hoods (BT-H20) are final for printing**, on the owner's instruction to assume the current rim gauge fits. Everything to print, plus the fitting guide, is in [`print/`](print/README.md). The design and its checks are in [revisions/R5](revisions/R5/README.md#current-design-ldo-moulded-tray-2026-12-12).

- **Target:** BoxTurtle V1, four lanes, LDO moulded trays, official enclosure. Lanes are named L1–L4 left to right from the enclosure door (= V1 STEP lanes 4–1).
- **Design in one paragraph:** an open-top ABS box under each lane's trigger area encloses the arm swing, the slot of the blue switch/PTFE block, and the light-blue switch bracket (untouched).
  - **Rim:** 3×3 EPDM at 40 % on flat tray underside: side walls on the outer pocket-wall bottoms, rear wall on the cross-rib, jogged back around the three tray holes.
  - **Front tongue:** spans the slot and rises in front of the tray toward the rail, with two stacked 3×3 strips on top and 3×1 on its step faces.
  - **Mounting:** two M3x20 go up into the tray's own heat-set inserts, tightened snug.
  - **Seals:** TPU split grommets seal the PTFE (BT-H22) and the 5 leads (BT-H21).
  - **L2/L3:** a slightly lower tongue under the centre skirt mount, plus two 3×1 corner pieces.
- **CAD checks:** all four lanes sealed at 0° and 7° with the full kit. Clearances: bracket 1.12 mm, arm 2.38 mm (first touch at 10.25°, travel is 0–7°), PTFE 1.02 mm, grommet lips 2.26 / 18.7 mm. The 3×1 step-face strips are required.
- **Physically tested:** only gauges.
  - The webbed gauge's holes line up with the inserts.
  - The side walls and end-wall segments sit on flat walls.
  - The printed-cut gauge's towers fit the cross-hatch, which confirms the upstream lattice.
  - **Assumed:** the final gauge (rear wall on the cross-rib, tongue 3 mm lower) fits.
  - **Untested:** the hoods, the grommets, and any leak or humidity result with hoods fitted.
- **L1:** the owner is moving the AFC-Lite board out from under L1. With it gone, L1 checks like L4; the board's old position in the V1 CAD is kept behind `AFC_MOVED=0`.
- **Fusion:** the owner's "Box Turtle AirTight" design holds R5 parts from an **earlier** revision (with towers, before the tongue lowering and the cross-rib rear wall). It is **unsaved**. Re-sync from the current kit before saving; never touch "PolyBox Frame assembly".
- **D1 desiccant cartridges (2026-12-14, CAD only):** four identical meshed cartridges (BT-D01) hang from rails (BT-D02) on the rear top extrusion's front T-slot, one behind each lane, in the rear top corner that spools never use. Details in [revisions/D1](revisions/D1/README.md); print kit in [`print/4_desiccant/`](print/4_desiccant/README.md).
  - **Checked against the enclosure STEP:** no interference; 26.2 mm from a 200 mm spool, which can still be lifted 31.5 mm; lift-off 4.5 mm; a way out over the spools through the door with 6 mm all round.
  - **Capacity:** 170.6 cm³ each (about 110–125 g of 3A beads); the existing 249 g half-fills all four.
  - **Refill:** snap-in cap BT-D03. Regenerate the beads outside the ABS cartridge.
  - **Unknowns:** bead size (1.4 mm slots; print the test cup BT-D01T first), and which dryer ports are live (cartridges sit 26 mm under the rear port rings).
- **Repository:** R5 is on `main`; D1 is on branch `d1-desiccant-cartridges` (PR), with `MANIFEST.sha256` regenerated. The printed-tray cut is archived in `revisions/R5/archive_printed_tray_cut/`.

## Next work, ordered
1. **Print and fit one lane (L4), powered off.** Follow [print/README.md](print/README.md):
   1. Print the hood and the TPU parts (lead grommet sized to the measured lead OD).
   2. Fit the EPDM, then fit the hood with 2 × M3x20.
   3. Check:
      - the strip compresses evenly all round;
      - the jog wall behind the middle hole sits on flat plastic (0.17 mm to spare in the model);
      - the rear end of the bracket-side wall sits flat;
      - the tongue clears the front skirt bracket.
   4. Then cycle the trigger by hand, check the switch and the LED, and load and unload filament.
2. **Flashlight and humidity checks with the hood on.** Run a dark-room flashlight test, then the humidity A/B against a baseline (step 5).
3. **Re-sync Fusion** from the current kit (`fusion_kit.py` → parts folder on the owner's PC), then save when the owner says so.
4. **Desiccant cartridges (D1), can run in parallel with step 1.** Print the slot test cup and check your beads stay in. Then print one rail, cartridge and cap, and fit it behind L4 following [print/4_desiccant/README.md](print/4_desiccant/README.md): rail into the rear top extrusion's front slot, hang it, roll and respool the spool, lift a spool and take the cartridge out over the spools. Then make the other three. Use them as the "desiccant" in the step 5 baselines.
5. **Instrument and baseline (Phase 0–1, can run in parallel).**
   - **Sensors and scale:** two logged digital RH/T sensors (inside and room) and a 0.01 g scale for the sieves. Record the panel material, thickness and inside dimensions.
   - **Exchange rate:** measure the no-desiccant exchange rate k (closed, powered off; then powered with bay fans running; log fan state and the PolyDryer configuration).
   - **Steady state:** at least 24 h with desiccant. Weigh the sieves before and after.
   - **Side tests:** a sieve jar test, and a dryer A/B (running / connected but off / removed with ports sealed).
   - **Desiccant:** regenerate the sieves (confirm by mass loss) and spread them thin. Stop if the target is met.
6. **Leak localisation (Phase 2).** Flashlight, then slight positive pressure through a dryer port with smoke or incense at the seams, door corners, extrusion ends and tray notches. Seal one suspect at a time and measure Δk or Δg/day.
7. **Roll out to all four lanes** once L4 passes, then one supervised powered lane (switch, feed, unload, respool, cooling) before four-lane use.
8. **Only if needed:** commercial 2020 slot covers and end caps, then BT-S06/BT-S07 (dryer ducts, door corners), as ranked by step 6. If the hood can't be used, fall back to the R4 BT-S10 blade plus wire-slot putty.

## Constraints (unchanged)
- **Machine:** V1 (not V1.1), four lanes, LDO injection-moulded trays, official gasketed enclosure, existing respoolers, extruders and switches.
- **No changes to:** drilling, roller or filament alignment, or trigger friction.
- **Electronics:** keep cooling unobstructed. No conductive foil near energized circuitry.
- **PolyDryer:** keep the factory intake and exhaust clear. Do not tape the dryer housing for powered operation.
- **Filament:** dry it before storage.
- **Prototypes:** powered-off checks only until a design is physically validated.
- **Seals:** EPDM only (3×1 and 3×3).

## History in brief
- **R2:** hood and contour gaskets, cut to the printed tray. Superseded: the hood had no PTFE pass-through (review §2.1).
- **R3:** rail coupons, which are still useful as fit gauges. Unused-lane caps are low value (about 1 % of the estimated leak).
- **R4 (2026-12-07):** trigger-arm channel mapped from the full V1 CAD.
  - Travel is 0–7°.
  - Open area per lane is 139–170 mm²: about 94 around the arm, 38 in the frame wire pocket, 6 in the filament path.
  - Fallback: the BT-S10 saddle blade plus putty (55–90 mm²).
- **R5 printed-tray cut (2026-12-09/10):** a hood cut to the upstream tray STL, with towers, a retainer post, rail jacks and seam aids, plus the Fusion kit and per-lane variants. Archived.
- **R5 LDO cut (2026-12-11/12):** re-cut to the owner's LDO measurements, then refined through gauge tests and owner requests into the current design. Step-by-step in [revisions/R5](revisions/R5/README.md#how-the-ldo-cut-got-here-2026-12-11--12) and PRs #21–#26.
- **Owner corrections:** the arm returns by magnets. The lightbox snaps in. The Ø6 frame pockets don't hold magnets.
- **Humidity data:** Test C (2.04 → 2.21 g/m³) is within sensor noise. The target needs roughly a 1.2–3× better desiccant-to-leak ratio (review §3).

## Starting files
- **D1 cartridges:** `revisions/D1/tools/run_d1.sh` (about 3 min: fetches the enclosure CAD at a pinned commit, rebuilds and re-checks); dimensions in `d1params.py`. Uses the enclosure STEP's own frame (door at −Y, L1 at the left).
- **Print kit:** `print/` (STLs, pictures, guide). Regenerate with `revisions/R5/tools/make_print_kit.py`.
- **R5 pipeline:** `revisions/R5/tools/run_r5.sh` (needs the R4 caches and a BTE STEP cache; about 20 min), then `validate5.py`.
  - `geom5.py`: the LDO tray model (`LDO`), `TRAY_MODEL`, `AFC_MOVED`.
  - `hood5.py`: all hood parameters.
  - `check5.py`: fit and leak checks.
  - `grommets5.py`: the TPU parts.
  - `figs5.py`: the figures.
  - `fusion_kit.py`: the Fusion parts folder.
- **R4 analysis pipeline:** `revisions/R4/tools/` (`fetch_inputs.sh` then `run_all.sh`, about 6 min). It aligns the upstream V1 STLs to assembly coordinates, sections the V1 STEP B-rep without a CAD kernel, and scores seals by voxel min-cut.
- **Review and analysis:** `docs/REVIEW-2026-12-06.md` and `analysis/`.
- **Coordinates:** R2 frame, lane-local for V1 lane 1. The enclosure STEP holds the BoxTurtle turned 180° about Z through (150, 120).

## Open questions for the owner
- Desiccant bead size (for the D1 slot width), and which PolyDryer ports are connected (front or rear row, which column).
- Panel material and inside dimensions (enclosure volume).
- After the first fit: does the screw-clamped strip compress evenly, and does the tongue clear the skirt bracket on L2/L3 as well as L4?
