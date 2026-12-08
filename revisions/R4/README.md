# R4 — Trigger-arm channel seal (BT-S10) and wire-slot seal

**Status (2026-12-07): CAD and analysis only. Not printed, fitted or tested.** Supersedes the R2 hood direction for the prep-trigger opening (see `docs/REVIEW-2026-12-06.md` §2.1 for why R2 is on hold).

## What the V1 CAD shows

The prep trigger is a 15 mm-wide plate hanging from a pivot pin (axis along X through Y 212.861, Z 101.392). It passes through the respooler pocket in the tray floor and presses the D2F switch below the floor.

- **Travel:** it swings freely from **0° to about 7°**. At 0° it rests on the motor mount and presses the switch lever; at about 7° its top touches the depressor. Parts were designed for 0–8°.
- **Narrowest bay-to-chamber opening per lane** (voxel max-flow/min-cut, all respooler parts, lightbox, LED parts and rails included): **139 mm² at rest, up to 170 mm² mid-swing**. It opens up when the arm swings, as observed on the machine.
- **Where that opening is** (at rest):
  - **~94 mm²** around the trigger arm. The gap in front of the arm runs from the tray pocket up between the arm and the lightbox/LED retainer and out at the top (Z ≈ 113). When the arm swings, the gap behind it (at the motor-mount stop) also opens.
  - **~38 mm²** wire/zip-tie pocket between the left frame foot and the motor mount (X 22.9–28.8, Y 205.8–214.5). The CAD has two zip ties here, so the respooler/LED wiring runs through it.
  - **~6 mm²** filament path at the tray collet.
- **Front band:** the wide band under the front rail (Y 230–237, Z 57–70) links all four pockets and the bay. It reaches the chamber only through the pockets, so sealing each pocket's arm channel and wire slot is what matters.

Figures: `figures/trigger_area_sections.png`, `figures/open_paths_by_height.png`, `figures/wire_slot_pocket.png`.

## Why this design

Any stationary seal around a swinging arm has to leave the arm's swept zone open. Lower down, that zone is 5–6 mm wide (at the floor), so seals there achieve little. Near the pivot it shrinks to under 1 mm.

The best a stationary, non-contact filler can theoretically do is **74–80 mm²**. A lower wedge pushed up from below only helps at full swing (and needs the front skirt off). So R4 puts a rigid blade in the narrow gap in front of the arm near the pivot, and seals the wire pocket with putty.

## Parts (per lane)

| Item | What | Install | Disassembly |
|---|---|---|---|
| **BT-S10** saddle blade | ABS, about 15.2 × 12.8 × 15.4 mm, ~0.82 cm³ (0.6 mm version). A wedge fills the gap between the trigger's front face and the lightbox/LED retainer from Z 99 to 113, and a saddle caps the retainer's top ridge so the part can't slide or drop in. It's a smooth lofted solid: 0.4 mm chamfers on every outside corner of the profile, 0.5 mm × 45° chamfers on both side faces (a lead-in between the frames, and no elephant foot on the bed face), and no slivers under 0.4 mm. Two variants built to **true** edge-to-edge clearance: **0.4 mm and 0.6 mm** to the arm over its full 0–8° swing, 0.25 mm to fixed parts. | Remove the spool. Drop it in from above, in front of the trigger, saddle toward the front, until it seats on the ridge. Lift it straight out to remove. | None |
| Wire-slot seal | Non-hardening putty (e.g. butyl or electrical duct-seal putty), about 0.4 cm³ per lane, pressed around the wires in the pocket. | From below the tray, or from above beside the left frame. Keep it off the zip-tie head and moving parts. | None |

Files (print the **0.6 mm** one first; if the arm swings freely with margin, try **0.4 mm**):
- `BT-S10_arm_front_blade_c0.6mm_ABS_print.stl` (also `c0.4mm`): print orientation, chamfered side face on the bed, no supports. Use 0.2 mm layers, a 0.4 mm nozzle and 3+ walls; the centre section is about 1 mm thick, so let the slicer print thin walls.
- `..._assembly.stl`: the same parts in R2 assembly coordinates. Each is about 4.3–4.7k facets, small enough for Fusion's *Mesh → Convert Mesh* (faceted) if you want to edit it as a solid.
- Figures: `figures/blade_3d_print_orientation.png`, `figures/blade_fit_side_sections.png`.

## Modelled effect (min-cut open area per lane, mm², at 0 / 2 / 4 / 6 / 8°)

| Configuration | 0 | 2 | 4 | 6 | 8 |
|---|---|---|---|---|---|
| Baseline | 139 | 146 | 160 | 170 | 162 |
| Putty only | 102 | 108 | 122 | 132 | 124 |
| BT-S10 0.6 mm only (0 / 4 / 8°) | 98 | – | 114 | – | 127 |
| **BT-S10 0.6 mm + putty** | **60** | **64** | **77** | **86** | **90** |
| BT-S10 0.4 mm + putty | 55 | 59 | 71 | 80 | 84 |

That's about a 47–62% smaller opening than the baseline, which by Fickian scaling means roughly 2× lower leak conductance through these paths. Figure: `figures/mincut_results.png`.

> **Correction (2026-12-08).** PR #8's voxel blades quoted clearances measured between pixel *centres*. Their true edge gaps were about 0.2 / 0.37 / 0.52 mm to the arm and about 0.1 mm to the lightbox, and their sealing figures (48–86 mm²) were correspondingly optimistic. The refined parts are built and checked to true clearances. The 0.8 mm variant is withdrawn: the refined 0.6 mm part is already looser than the old "0.8", and a true 0.8 mm version would leave a centre wedge too thin to print.

## Before relying on it (physical checks)

1. Print one BT-S10 (0.6 mm), power off, remove the spool, and drop it in. With it fitted, cycle the trigger by hand through its whole travel: it must never touch the blade, and it must return freely.
2. Check that no LED or motor wires pass through the gap in front of the trigger. If any do, notch the blade or route the wires away. Wires are not in the CAD.
3. Check the depressor doesn't move into the blade's lip (0.5 mm nominal clearance).
4. With the blade seated, slide a strip of paper between it and the trigger's front face. It should pass at rest and with the trigger held fully forward.
5. Run the flashlight test (light in the bay, room dark) before and after fitting, then the humidity A/B test (`research/TESTS.md`).

## What's left, and the next idea

With the blade and putty fitted, the remaining opening is:
- **Arm-to-frame side gaps** near the pivot. The real clearance is about 0.2 mm; at 0.5 mm voxels these read about 2.5× larger, so the real residual at rest is probably about 25–30 mm².
- **6 mm² at the filament path.**
- **The gap the arm opens behind itself** when it lifts off the motor-mount stop (4–8°, the likely state on a loaded lane).

A stationary part can't close that last gap. The next design step is a small **arm-mounted shutter** that rides with the trigger, or a very low-force flexible flap. Either needs the arm's return force measured first. At this point other paths (door, extrusion ends, dryer ports, panels) probably dominate, so measure before going further (see HANDOFF steps 2–5).

## Limitations

- 0.5 mm voxels, so min-cut is a ranking metric, not a leak rate.
- The lightbox, LED and depressor are sectioned from the STEP B-rep with chord-approximated curves.
- No STEP export: there is no CAD kernel here. The release STLs are lofted solids, stitched through 38 profile stations every 0.4 mm across the width.
- Print tolerances, wires and the LDO moulded tray are not modelled. BT-S10 doesn't touch the tray.

## Reproduce

`tools/fetch_inputs.sh` (upstream V1 STLs at `3ea3410` plus the archived V1 STEP), then `tools/run_all.sh`. That also runs `build_variants.sh` (voxel saddle blades) and `build_refined.sh` (lofted, chamfered release parts, checked every 0.1 mm across the width). Outputs go to `build/r4/` (git-ignored). A full run takes about 6 minutes and reproduced every number above on 2026-12-07. See `validation.json`, `alignment_report.json` and `travel.json`.
