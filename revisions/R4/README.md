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
| **BT-S10** saddle blade | ABS, about 15.2 × 13.4 × 16.6 mm, ~0.95 cm³. A wedge fills the gap between the trigger's front face and the lightbox/LED retainer from Z 98 to 113, and a saddle caps the retainer's top ridge so the part can't slide or drop in. Three arm-clearance variants: **0.4 / 0.6 / 0.8 mm** (checked at 0.25° steps over 0–8°); 0.28 mm relief to fixed parts. | Remove the spool. Drop it in from above, in front of the trigger, saddle toward the front, until it seats on the ridge. Lift it straight out to remove. | None |
| Wire-slot seal | Non-hardening putty (e.g. butyl or electrical duct-seal putty), about 0.4 cm³ per lane, pressed around the wires in the pocket. | From below the tray, or from above beside the left frame. Keep it off the zip-tie head and moving parts. | None |

Files (print the **0.6 mm** one first; if the arm swings freely with margin, try **0.4 mm**; use **0.8 mm** if it touches):
- `BT-S10_arm_front_blade_c0.6mm_ABS_print.stl` (also `c0.4mm`, `c0.8mm`): print orientation, side face on the bed, no supports, 0.2 mm layers, 3+ walls.
- `..._assembly.stl`: the same parts in R2 assembly coordinates, for fit checks in Fusion.

## Modelled effect (min-cut open area per lane, mm², at 0 / 2 / 4 / 6 / 8°)

| Configuration | 0 | 2 | 4 | 6 | 8 |
|---|---|---|---|---|---|
| Baseline | 139 | 146 | 160 | 170 | 162 |
| Putty only | 102 | 108 | 122 | 132 | 124 |
| BT-S10 only | 88 | 94 | 107 | 116 | 119 |
| BT-S10 (first version, no saddle) + putty | 50 | 57 | 69 | 78 | 81 |
| **Saddle BT-S10, 0.4 mm + putty** | **48** | **54** | **67** | **76** | **79** |
| Saddle BT-S10, 0.6 mm + putty | 50 | 57 | 69 | 78 | 81 |
| Saddle BT-S10, 0.8 mm + putty | 52 | 60 | 73 | 82 | 86 |

That's about a 50–64% smaller opening, which by Fickian scaling means roughly 2× lower leak conductance through these paths. Figure: `figures/mincut_results.png`. Fit: `figures/blade_fit_side_sections.png`.

## Before relying on it (physical checks)

1. Print one BT-S10 (0.6 mm), power off, remove the spool, and drop it in. With it fitted, cycle the trigger by hand through its whole travel: it must never touch the blade, and it must return freely.
2. Check that no LED or motor wires pass through the gap in front of the trigger. If any do, notch the blade or route the wires away. Wires are not in the CAD.
3. Check the depressor doesn't move into the blade's lip (0.5 mm nominal clearance).
4. Run the flashlight test (light in the bay, room dark) before and after fitting, then the humidity A/B test (`research/TESTS.md`).

## What's left, and the next idea

With the blade and putty fitted, the remaining opening is:
- **Arm-to-frame side gaps** near the pivot. The real clearance is about 0.2 mm; at 0.5 mm voxels these read about 2.5× larger, so the real residual at rest is probably about 25–30 mm².
- **6 mm² at the filament path.**
- **The gap the arm opens behind itself** when it lifts off the motor-mount stop (4–8°, the likely state on a loaded lane).

A stationary part can't close that last gap. The next design step is a small **arm-mounted shutter** that rides with the trigger, or a very low-force flexible flap. Either needs the arm's return force measured first. At this point other paths (door, extrusion ends, dryer ports, panels) probably dominate, so measure before going further (see HANDOFF steps 2–5).

## Limitations

- 0.5 mm voxels, so min-cut is a ranking metric, not a leak rate.
- The lightbox, LED and depressor are sectioned from the STEP B-rep with chord-approximated curves.
- No STEP export: there is no CAD kernel here. The STL is a 0.2 × 0.2 × 0.4 mm voxel surface, which is fine for FDM.
- Print tolerances, wires and the LDO moulded tray are not modelled. BT-S10 doesn't touch the tray.

## Reproduce

`tools/fetch_inputs.sh` (upstream V1 STLs at `3ea3410` plus the archived V1 STEP), then `tools/run_all.sh` (this also runs `build_variants.sh` for the saddle variants). Outputs go to `build/r4/` (git-ignored). A full run takes about 6 minutes and reproduced every number above on 2026-12-07. See `validation.json`, `alignment_report.json` and `travel.json`.
