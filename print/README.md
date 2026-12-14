# Print kit: R5 lane trigger hoods (LDO moulded tray)

This folder has everything you need to print and fit the R5 hoods (BT-H20) on a BoxTurtle V1 with LDO moulded trays in the official enclosure. Each hood is an open-top box under a lane's trigger area, below the tray. It seals the trigger arm, switch block and slot off from the outside air.

> **Status (2026-12-12): ready to print, on the assumption that the current gauge fits.** The owner's earlier gauges confirmed the insert positions and the flat walls the rim sits on. The current gauge, with the rear wall on the cross-rib and the tongue 3 mm lower, is assumed to fit. The hoods themselves are **physically untested**. The leak and fit results are CAD only.
>
> **L1:** move the AFC-Lite board out from under L1 before fitting its hood (in the V1 CAD the board sits inside the hood's footprint). With the board moved, L1 checks the same as L4.

Design details, measurements and the leak analysis are in [revisions/R5/README.md](../revisions/R5/README.md#current-design-ldo-moulded-tray-2026-12-12).

## What's in this folder

| Folder | Files | Material |
|---|---|---|
| [`1_test_first/`](1_test_first/) | `BT-H20G_rim_gauge_PLA.stl`: the hood's wall band and screw bosses only, for a test fit | PLA |
| [`2_hoods_ABS/`](2_hoods_ABS/) | `BT-H20_L1_hood_ABS.stl` … `BT-H20_L4_hood_ABS.stl`: one per lane | ABS or ASA |
| [`3_TPU_seals/`](3_TPU_seals/) | Lead grommet halves BT-H21 (3 wire sizes), PTFE grommet halves BT-H22 A and B | TPU 95A or softer |
| [`4_desiccant/`](4_desiccant/README.md) | D1 meshed desiccant cartridges (BT-D01), rails (BT-D02), refill caps (BT-D03) and a bead slot test cup: a separate job with its own guide | ABS or ASA |
| [`images/`](images/) | The pictures in this guide | |

All STLs are in millimetres and already in print orientation: load them and slice, no rotating or supports needed.

![Printed parts on the bed](images/parts_on_bed.png)

## Lane names

Lanes are named **L1 to L4, left to right, standing at the enclosure door.** L1 is the left end, on the AFC side; L4 is the right end.

- **L1 and L4** are the same hood.
- **L2 and L3** lower half of the front tongue by 2 mm, under the enclosure's centre skirt mount (L2 on its left half, L3 on its right).

Print one per lane and keep each with its lane.

![The four hoods](images/hoods_L1_to_L4.png)

## Shopping and cut list (for all four lanes)

| Item | Per lane | Total |
|---|---|---|
| Hood BT-H20 (ABS/ASA), one of each L1–L4 | 1 | 4 |
| Rim gauge BT-H20G (PLA), test piece | – | 1 |
| Lead grommet half BT-H21 (TPU), one wire size for all lanes | 2 | 8 |
| PTFE grommet BT-H22 A (TPU) | 1 | 4 |
| PTFE grommet BT-H22 B (TPU) | 1 | 4 |
| M3x20 socket head (ISO 4762), into the tray's own heat-set inserts | 2 | 8 |
| EPDM sponge strip, 3 mm wide × 3 mm thick (rim, plus a second layer on the tongue) | about 0.36 m | about 1.5 m |
| EPDM sponge strip, 3 mm wide × 1 mm thick (tongue step faces; L2/L3 corner pieces) | about 30 mm | about 0.15 m |

The hoods need no heat-set inserts of their own: the screws go into the two inserts already in each LDO tray. Print a few spare TPU parts; they're small and fast.

## Print settings

| Part | Material | Layer | Walls / infill | Notes |
|---|---|---|---|---|
| Rim gauge | PLA | 0.2 mm | 2 walls | 9 cm³. It's only a test piece. |
| Hoods | ABS or ASA | 0.2 mm | 4 walls | Floor down, no supports, 20 cm³ each. Don't use PLA or PETG: the hood sits near the bay electronics, which get warm. |
| TPU parts | TPU 95A or softer | 0.1–0.12 mm | 100 % infill | Flat split face down, no supports, slow, so the channels and bores come out round. |

### Choosing the lead grommet size (BT-H21)

The lead grommet grips the five leads of a lane: 2 for the switch, 3 for the LED. Measure the insulation of one lead with calipers and print the size that matches: `w1.2`, `w1.4` or `w1.6` mm. The channels are 0.1 mm undersize, so they grip. Print one pair first and check that the leads are held without being crushed. Its top lip clears the nearest wall or screw boss by 2.3 mm, and its bottom flange clears everything under the floor.

## Step 1: test-fit the rim gauge

1. Power off, unload the lane, and spool out.
2. Screw the gauge up under lane **L4** with two M3x20s into the tray's inserts.
3. Check:
   - the walls sit on flat plastic all round: both side walls on the outer pocket walls, the end-wall pieces beside the slot, and the rear wall on the cross-rib behind the slot, jogging back around the three holes;
   - there's an even gap of about 1.8 mm under the walls (the 3×3 EPDM fills it);
   - the tongue at the front clears the front skirt bracket, and nothing touches the light-blue switch bracket.

## Step 2: print the hoods and TPU parts

Print the four hoods (one per lane) and the TPU parts in the quantities above.

## Step 3: fit the EPDM

- **On the hood (black in the picture):**
  - 3×1 strip on the two vertical step faces, where the tongue rises in front of the tray;
  - 3×3 strip along every wall top, right over the two screw bosses;
  - a **second 3×3 layer** on the tall tongue tops (they sit 4.8 mm under the rail, so one layer isn't enough).
- **L2 and L3 only (red in the picture):** two 3×1 pieces, about 3.5 mm long, pressed into the corners where the centre skirt mount meets the rail: one over the tongue's front wall, one over its side wall.

![EPDM placement](images/epdm_placement.png)

## Step 4: fit each hood

The numbers in the picture are the fitting order. L3 is shown here; the other lanes are in [L1](images/exploded_L1.png), [L2](images/exploded_L2.png) and [L4](images/exploded_L4.png).

![How the parts go together, L3](images/exploded_L3.png)

Power off, spool out, and unload the filament. Then for each lane:

1. **Disconnect.** Release the lane's PTFE tube at the extruder inlet collet (press the collar, pull). Unplug the switch and LED connectors.
2. **Re-route the wiring.** Remove the black wire anchors and move the lane harness below the hood floor. Let the switch and LED leads hang straight down to where the lead port will be. Leave the light-blue switch bracket and its bolt alone.
3. **Corner pieces (L2, L3).** Press in the two 3×1 corner pieces from step 3.
4. **Raise the hood.**
   1. Thread the PTFE end down through the PTFE port and the connectors through the lead port.
   2. Push the hood straight up under the tray.
   3. Fit the two M3x20s up through the bosses into the tray's inserts. Tighten them evenly until the 3×3 strip is squashed evenly all round, then stop. Nothing bottoms out, so don't overtighten.
5. **Fit the grommets.**
   1. Close the two BT-H22 halves round the PTFE tube and push them up into the PTFE port until the lip clicks over the floor.
   2. Lay the five leads in one BT-H21 half, add the other half, and push them up into the lead port the same way.
6. **Reconnect.** Reconnect the PTFE at the extruder inlet and plug the connectors back in.

### Checks

- Press the trigger by hand: the switch clicks at rest, the arm returns freely and the LED works.
- Load and unload filament on the lane.
- Do a flashlight test in a dark room, then the humidity comparison from [HANDOFF.md](../HANDOFF.md).

To remove a hood, reverse the steps. The grommets pop out downward, and the L2/L3 corner pieces peel off.

## Looks wrong but isn't: the open sides of the tongue

Only the slot needs closing in front of the tray, so the tall tongue spans just the slot. Either side of it, the hood closes along the tray's end wall instead. That front gap doesn't reach the chamber: the end wall is solid and the pockets are closed off. Where the tongue rises in front of the tray there's a step down to rim height. The tray's end wall fills that step, with the 3×1 strip on the step face closing the last 0.5 mm.

## Regenerating this folder

The STLs and pictures here are made from the R5 design by [`revisions/R5/tools/make_print_kit.py`](../revisions/R5/tools/make_print_kit.py). It runs after `run_r5.sh` and `fusion_kit.py`, and reads the Fusion kit parts from the build folder. This README is written by hand.
