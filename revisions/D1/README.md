# D1: meshed desiccant cartridges (2026-12-14)

Four identical meshed cartridges for molecular-sieve beads, hung inside the official enclosure from the **rear top 2020 extrusion**, one behind each lane. They sit in the one corner the spools never reach, can be unhooked and lifted out over the spools through the door, and refill through a snap-in cap.

> **Status: CAD only.** Nothing is printed. Every clearance below comes from the enclosure STEP (`BTE V1.0.step`) and a 200 mm × 80 mm spool envelope, not from a fit on the owner's enclosure. Bead size is not measured yet; print the slot test cup first.

![Overview](figures/d1_overview.png)

## Where it goes and why there

The enclosure STEP was meshed part by part and searched for free volume (`tools/bte_mesh.py`, `tools/check_d1.py`). Findings:

- **The largest spool fills the bay front to back.** A 200 mm spool resting on the front tyre and rear roller sits at Y 138.7, Z 168.2 (`d1params.spool_centre`). Its rear rim reaches Y 238.7, against the rear panel (Y 238.5), and its top is at Z 268.2. So 200 mm is the largest spool the enclosure takes, and nothing can go behind a spool at mid height.
- **Spools come out forward and upward.** To clear the front tyre, the trigger and the PTFE feeder (Z 160 at Y 27–35, in the middle of each lane), a spool has to be lifted while it moves toward the door. That uses the whole front half of each lane up to the ceiling. Anything in the front or over the spool tops would have to come out before every spool change, and front placement would also block the view through the door.
- **The side walls are too tight and can't be reached.** There are 13.5 mm between an 80 mm spool and the side panel, and the corner posts block a side-wall part from sliding out through the door.
- **The rear top corner is free.** Above the spool's rear shoulder and below the ceiling, from Y 178 to the rear panel and Z 274 to 324, nothing moves: the spool rests below it, and when it's lifted out it goes forward, away from it. The rear top extrusion's front face (Y 230) has a free T-slot to hang from: the top panel sits on the extrusion's top face, and the rear panel is in its bottom slot.

## Parts

| Part | What it is | Print |
|---|---|---|
| **BT-D01 cartridge** | 84 mm long prism. Its floor follows the spool, its top is flat at Z 324, its back stops 2.5 mm from the rear panel. Walls 1.6 mm with 1.4 × 8 mm slots on the top, front and floor (343 slots); back and closed end solid. A hanger arm at each end reaches over the rail lip. A finger lip runs along the front top edge, and a rib on the back rests 0.5 mm off the panel. | Closed end down, no supports; the top-end arm has a 45° underside. 64 × 68 × 84 mm, 29 cm³ |
| **BT-D02 rail** | 84 mm U-channel screwed flat to the extrusion's front face with two M3x8 button heads into roll-in T-nuts (holes 25 mm either side of the centre, counterbored 2 mm). Plate Y 226–230, Z 331–349; floor at Z 334; lip Y 215.5–218.5 up to Z 337.5. | Floor down, as installed. 84 × 14.5 × 18 mm, 9.4 cm³ |
| **BT-D03 refill cap** | Plugs the cartridge's open end (0.2 mm clearance, 8 mm plug, 2 mm flange). A ramped bump on its top face clicks into a window in the cartridge's top wall. Press the bump through the window to release it. | Flange down. 58 × 50 × 10 mm |
| **BT-D01T slot test cup** | 24 mm cup with the cartridge's slot pattern on four walls, printed the same way | Print first and shake a spoonful of your beads in it |

The cartridge centre is the lane centre minus 1 mm (`X_OFF`), so the closed end and the cap flange both stay 2 mm off the corner posts on L1 and L4. All four lanes take the same parts. Rails are 6 mm apart; neighbouring cartridges 4 mm (cap flange to closed end).

**Capacity:** 170.6 cm³ inside each cartridge, so about 110–125 g of 3A beads when full (bulk density 0.65–0.75 g/cm³), or 450–500 g for all four. The project's 249 g fills them about half way, which keeps the bed thin on the meshed floor (the [review](../../docs/REVIEW-2026-12-06.md) says to spread it thin).

**Hardware:** per cartridge, 2 × M3x8 BHCS and 2 × M3 roll-in T-nuts for 2020. Both are already on the enclosure BOM.

## How it hangs and comes out

![Hook detail](figures/d1_hook_detail.png)

- **Hanging:** the tab at the end of each arm (Y 220–225) drops into the rail channel and rests on its floor at Z 334, with 1 mm clearance front and back. The cartridge's weight tips it back until the rib on its back touches the rear panel.
- **To take it out:**
  1. Open the door and reach over the spools.
  2. Lift the cartridge 4.5 mm by its front lip. That puts the tab 1 mm over the lip. It's still 3.5 mm under the ceiling, and its body is 1.5 mm under the extrusion.
  3. Slide it toward you over the spool tops, then down through the door.
- **To put it back:** hold it up against the ceiling and push it back until the tabs stop on the rail plate, then lower it.
- **To refill:** take the cartridge out, press the cap's bump through the top window, and pull the cap. Pour in the beads, then click the cap back in. Regenerate the beads out of the cartridge: ABS won't take the 220 °C air-fryer cycle.

## CAD checks (all four lanes, `validation.json`)

| Check | Result |
|---|---|
| Static interference with every enclosure and BoxTurtle part | None. Nearest: the cartridge back rib to the rear panel, 0.5 mm (by design). The cap on L4 to the right rear corner post, 2.0 mm. The rail sits flat on the extrusion face (contact). |
| Spool, 200 mm resting | 26.2 mm radial clearance from the cartridge |
| Spool lifted straight up off its rollers | 31.5 mm of lift before it touches a cartridge |
| Neighbouring lanes' spools | No overlap in X |
| Lift-off (4.5 mm) and the first 15 mm forward | Free |
| Removal path out of the door with the lane's 200 mm spool in place | Exists. It still exists with every obstacle grown 6 mm all round (it fails at 8 mm), measured once the cartridge has moved 30 mm forward of its hook. This is a 2D check in Y–Z, with everything within the cartridge's X span projected, so it's conservative. |
| Rear dryer port rings | Each is 78 % covered in plan, 26 mm below the port. See the caution below. |
| Meshes and STEPs | All STLs watertight. STEPs re-import as valid solids. |

![Section through L1](figures/d1_section_L1.png)

## Assumptions and things to measure

1. **Bead size.** The slots are 1.4 mm wide, so they hold beads of 1.6 mm and up, which covers both common 3A sizes (1.6–2.5 mm and 3–5 mm). Check with calipers, or just use the test cup. If your beads are smaller, set `SLOT_W` in `tools/d1params.py` and rebuild.
2. **PolyDryer port.** The cartridges sit 26 mm under the rear port rings. Capped ports don't matter. If your PolyDryer is connected to a rear port, the cartridge under it partly deflects the dryer's air (the factory intake and exhaust on the dryer itself are untouched). Its warm air also lowers what the sieve can hold. Either leave that cartridge out, or log RH with and without it in the dryer A/B test. Tell me which ports your dryer uses and I can make a shortened cartridge for that lane.
3. **Spool size.** Checked against the largest spool the enclosure takes, 200 × 80 mm. The real enclosure and the owner's spools haven't been measured.
4. **Panel and rail fit.** The rear panel inner face (Y 238.5) and a free front T-slot on the rear top extrusion are taken from the STEP. Check that slot on your enclosure before printing four rails.
5. **Material.** ABS or ASA, like the hoods. PETG works too. Avoid PLA, because the enclosure gets warm while the dryer runs.

## Regenerate

`tools/run_d1.sh` (about 3 min) fetches the enclosure CAD at the pinned commit (see [SOURCES](../../research/SOURCES.md)) and meshes it into `build/d1/`, which isn't committed. It then rebuilds the parts, the figures, `validation.json` and `print/4_desiccant/`. All dimensions are in `tools/d1params.py`. Coordinates are the enclosure STEP's own frame (door at −Y, L1 at the left), not the R2/V1 frame the hood tools use.

| File | Content |
|---|---|
| `tools/d1params.py` | Every dimension, plus the spool-centre solver and the floor curve |
| `tools/build_d1.py` | CadQuery build: print and assembly STL/STEP, `d1_build.json` |
| `tools/bte_mesh.py` | Meshes every part of the enclosure STEP, keeping its assembly path |
| `tools/check_d1.py` | Static, spool, lift-off, removal and port checks; section figures |
| `tools/figs_d1.py`, `tools/make_kit_d1.py` | Overview pictures; `print/4_desiccant/` |
| `cad/D1_assembly_BTE_L1.step` | L1 cartridge, rail and cap in the enclosure frame (L2–L4: +90 mm in X each) |
| `cad/BT-D0x_*_print.step` | Each part in print orientation |
