# Engineering handoff — 2026-12-07 (R4)

Read [docs/REVIEW-2026-12-06.md](docs/REVIEW-2026-12-06.md) first, including §6, its comparison with the original ChatGPT conversation. Earlier handoffs are kept in [docs/history/](docs/history/): the [R3 repo handoff](docs/history/HANDOFF_R3_2026-12-06.md) and the [consolidated R3 handoff](docs/history/Engineering_Handoff_R3_consolidated_2026-12-06.md). Their requirements, test data and safety constraints still apply. Their ordering of next steps is replaced below.

## Current state
- **Prototypes:** nothing has been printed, fitted or physically tested.
- **R4 (2026-12-07):** the trigger-arm channel is now mapped from the full V1 CAD.
  - **Trigger:** travel is 0–7°.
  - **Open area per lane:** 139–170 mm² narrowest bay-to-chamber opening. About 94 mm² is around the arm, 38 mm² is the frame wire/zip-tie pocket and 6 mm² is the filament path.
  - **Proposed fix:** BT-S10 drop-in saddle blade (refined lofted solid with chamfers, 0.4 / 0.6 mm true clearance) + putty in the wire slot, modelled at 55–90 mm². See [revisions/R4](revisions/R4/README.md).
- **R2 hood:** on hold. As modelled it encloses the lane's tray ECAS collet with no pass-through for the PTFE tube to the extruder (review §2.1). Wire routes for the LED and respooler motor are also unverified.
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
5. **R4 fit print (can run in parallel with 1–4).** Print one BT-S10 and fit it powered off. Cycle the trigger by hand to confirm it never touches the blade, check for wires in front of the arm, and putty the wire slot. Then flashlight test and humidity A/B against the step 2 baseline.
6. **Physical facts for any hood work.** Under one lane: photograph the PTFE route from the trigger collet to the extruder, every wire through the tray opening, and the moulded tray underside (calipers plus a clay or putty impression). Measure the real trigger stroke and the skirt clearance.
7. **Design only for proven paths (Phase 3).**
   - **Hood (any revision):** only if tests still show a large path below the tray after R4. It needs pass-throughs for the PTFE and every wire, a compliant gasket with ≥1 mm working range, a mount that loads the seal toward the tray, and relaxed front and rear clearances.
   - **Slots and ends:** commercial 2020 slot covers and end caps where those paths leak.
   - **BT-S06 and BT-S07:** dryer ducts and door corners, as ranked by step 4.
8. **One-lane qualification.** After the powered-off fit gate passes, one supervised lane (switch, feed, unload, respool, cooling) before four-lane use.

## Starting files
- **R4 analysis pipeline:** `revisions/R4/tools/` (`fetch_inputs.sh` then `run_all.sh`, about 6 min). It aligns the upstream V1 STLs exactly to assembly coordinates, sections the V1 STEP B-rep without a CAD kernel, and scores seals by voxel min-cut.
- **Review and analysis:** `docs/REVIEW-2026-12-06.md` and `analysis/` (scripts run with stock Python + numpy + matplotlib).
- **Historical CAD:** `revisions/R2/BT_R2_reference_assembly.step` (open in Fusion; STEP keeps assembly coordinates, while STLs are shifted to their own origins).
- **Coordinates:** single-lane parts in `revisions/R3/reference/lane_*.step` use lane coordinates. Lane → R2 is X −26.3676, Z +20, verified against the trigger.
- **Regenerating CAD:** generators need CadQuery/OCP and trimesh. They were not installable in the review session, so re-run them in a copy of the revision folder where packages are available.

## Open questions for the owner
Answered: tests ran powered with fans intermittent; sensors, scale and pump/incense are available (review §6). Still open: panel material and inside dimensions (volume), and the PTFE and wire routes under one tray.
