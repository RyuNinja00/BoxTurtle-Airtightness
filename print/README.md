# Print kit: R5 lane trigger hoods

> **Stop: don't print these (2026-12-11).** They are the old printed-tray cut. The LDO re-cut is in [revisions/R5](../revisions/R5/README.md#ldo-re-cut-2026-12-11-current) (start with its gauge, `revisions/R5/BT-H20G_rim_gauge_PLA_print.stl`). This print kit and its pictures haven't been rebuilt for it yet.

Everything you need to print and fit the R5 hoods (BT-H20) on a BoxTurtle V1 in the official enclosure. Each hood is a small open-top box that fits under a lane's trigger arm and switch, below the tray. It seals that area off from the outside air.

> **Status: CAD only.** Nothing here has been printed or fitted yet. The hoods are cut to the upstream V1 tray CAD, not to a scan of the LDO moulded tray. **Print the rim gauge first** and check it on your tray before printing four hoods.

Design details, measurements and the leak analysis are in [revisions/R5/README.md](../revisions/R5/README.md). The full assembly is in [revisions/R5/cad/Box_Turtle_AirTight.f3d](../revisions/R5/cad/).

## What's in this folder

| Folder | Files | Material |
|---|---|---|
| [`1_test_first/`](1_test_first/) | `BT-H20G_rim_gauge_PLA.stl`: the hood's wall band only, for a test fit | PLA |
| [`2_hoods_ABS/`](2_hoods_ABS/) | `BT-H20_L1_hood_ABS.stl` … `BT-H20_L4_hood_ABS.stl`: **one per lane, and they are all different** | ABS or ASA |
| [`3_TPU_seals/`](3_TPU_seals/) | Lead grommet halves BT-H21 (3 sizes), PTFE grommet halves BT-H22 A and B, post washer BT-H24 | TPU 95A or softer |
| [`images/`](images/) | The pictures in this guide | |

All STLs are in millimetres and already in print orientation: load them and slice, no rotating or supports needed.

![Printed parts on the bed](images/parts_on_bed.png)

## Lane names

Lanes are named **L1 to L4, left to right, standing at the enclosure door.**

- **L1** is the left end, on the AFC side.
- **L4** is the right end.

The hoods differ because each lane has different parts nearby:

- **L1** steps round the AFC-Lite board drivers.
- **L2 and L3** have a lower front wall under the enclosure's front skirt mount.
- **L4** is the plain design.

Print one of each, and keep each hood with its lane.

![The four hoods](images/hoods_L1_to_L4.png)

## Shopping and cut list (for all four lanes)

| Item | Per lane | Total |
|---|---|---|
| Hood BT-H20 (ABS/ASA), one of each L1–L4 | 1 | 4 |
| Rim gauge BT-H20G (PLA), test piece | – | 1 |
| Lead grommet half BT-H21 (TPU), one size for all lanes | 2 | 8 |
| PTFE grommet BT-H22 A (TPU) | 1 | 4 |
| PTFE grommet BT-H22 B (TPU) | 1 | 4 |
| Post washer BT-H24 (TPU) | 1 | 4 |
| M3x20 socket head (ISO 4762), replaces the retainer's M3x8 | 1 | 4 |
| M3 heat-set insert, Ø4.0 × 5.7 mm | 2 | 8 |
| M3x30 socket head (front jacks) | 2 | 8 |
| EPDM sponge strip, 3 mm wide × 3 mm thick | about 0.22 m | about 0.9 m |
| EPDM sponge strip, 3 mm wide × 1 mm thick | about 0.2 m | about 0.8 m |

Print a few spare TPU parts; they're small and fast.

## Print settings

| Part | Material | Layer | Walls / infill | Notes |
|---|---|---|---|---|
| Rim gauge | PLA | 0.2 mm | 2 walls | About 40 min. It's only a test piece. |
| Hoods | ABS or ASA | 0.2 mm | 4 walls | Floor down, no supports. Don't use PLA or PETG: the hood sits near the bay electronics, which get warm. |
| TPU parts | TPU 95A or softer | 0.1–0.12 mm | 100 % infill | Flat split face down, no supports, slow, so the channels and bores come out round. |

### Choosing the lead grommet size (BT-H21)

The lead grommet grips the five leads of a lane: 2 for the switch, 3 for the LED. Measure the insulation of one lead with calipers and print the size that matches: `w1.2`, `w1.4` or `w1.6` mm. The channels are 0.1 mm undersize, so they grip. Print one pair first and check that the leads are held without being crushed.

## Step 1: test-fit the rim gauge

1. Power off, unload the lane, and spool out.
2. Hold the gauge up under lane **L4** (the right end), with the trigger area clear. It fits L4 only.
3. Check:
   - every raised tower enters its pocket in the tray underside;
   - the band sits evenly, about 1.8 mm below the tray all round (the 3×3 EPDM fills this gap);
   - nothing hits the trigger arm when you press it by hand.

If the gauge doesn't fit your LDO tray, stop. Note or photograph where it hits, and the hood can be adjusted before you print ABS.

## Step 2: print the hoods and TPU parts

Print the four hoods (one of each) and the TPU parts in the quantities above. Melt two heat-set inserts into the two front jack bosses of each hood.

## Step 3: fit the EPDM

The EPDM goes in two places:

- **Black in the picture, on the hood:**
  - 3×1 strip on each vertical step face first;
  - then 3×3 strip along every wall top, butted against the step pieces;
  - optionally, 3×1 runs on the outside of the front wall.
- **Red in the picture, stuck to the tray before the hood goes up:**
  - two 3×1 seam strips under the tray front edge, one each side of the trigger window (never across it, or the arm hits it);
  - two 3×1 patches, about 13 mm long, stuck upright on the window's side faces;
  - a 3×3 plug, about 5 mm, pushed into the notch in the rear-right rib;
  - **L1 only:** two more 3×3 plugs, about 3 and 4 mm, over the edges of the retainer flange. Fit these while the retainer screw is out (step 4).

![EPDM placement](images/epdm_placement.png)

## Step 4: fit each hood

The numbers in the picture are the fitting order. L4 is shown here; the other lanes are in [L1](images/exploded_L1.png), [L2](images/exploded_L2.png) and [L3](images/exploded_L3.png).

![How the parts go together, L4](images/exploded_L4.png)

Power off, spool out, and unload the filament. Then for each lane:

1. **Mark the retainer.** Mark the trigger retainer's position on the tray, because its slot sets the switch. Note how the lane harness and the LED lead run.
2. **Disconnect.** Release the lane's PTFE tube at the extruder inlet collet (press the collar, pull). Unplug the switch and LED connectors.
3. **Re-route the wiring.** Move the lane harness out of the hood's footprint, either below the hood floor or behind its rear wall. Let the switch and LED leads hang straight down to where the lead port will be.
4. **Tray EPDM.** Stick on the red EPDM pieces from step 3.
5. **Raise the hood.**
   1. Thread the PTFE end down through the PTFE port and the connectors through the lead port.
   2. Remove the retainer's M3x8 and washer, holding the retainer on its mark.
   3. Push the hood straight up so its towers enter the tray pockets.
   4. Fit the M3x20 with the TPU washer up through the hood's post into the retainer's insert, and snug it.
6. **Set the front jacks.** Screw an M3x30 into each front insert from below, with its head on the top of the lower 2020 rail. Back each screw out until the head touches the rail, then turn it a quarter turn more to press the front of the gasket up.
7. **Fit the grommets.**
   1. Close the two BT-H22 halves round the PTFE tube and push them up into the PTFE port until the lip clicks over the floor.
   2. Lay the five leads in one BT-H21 half, add the other half, and push them up into the lead port the same way.
8. **Reconnect.** Reconnect the PTFE at the extruder inlet and plug the connectors back in.

### Checks

- Press the trigger by hand: the switch clicks at rest, the arm returns freely and the LED works.
- Load and unload filament on the lane.
- Do a flashlight test in a dark room, then the humidity comparison from [HANDOFF.md](../HANDOFF.md).

To remove a hood, reverse the steps. The grommets pop out downward. Only the small EPDM pieces are stuck to the printer, and they peel off.

## Looks wrong but isn't: the front corners

Seen on its own, each hood seems to have a piece missing at the two front corners, where the side wall is lower than the tall front wall. That step is on purpose: the tray's front lip sits in it. The side wall's EPDM seals against the underside of that lip, and the front wall rises past it to the rail. The 0.3 mm seam in the tray there is closed by the 3×1 seam strips and patches.

![Front corner section](images/front_corner_section.png)

## Regenerating this folder

The STLs and pictures here are made from the R5 design by [`revisions/R5/tools/make_print_kit.py`](../revisions/R5/tools/make_print_kit.py). It runs after `run_r5.sh` and reads the Fusion kit parts from its build folder. This README is written by hand. The front-corner section picture is not made by the script.
