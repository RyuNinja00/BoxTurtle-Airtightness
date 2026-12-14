# Print kit: D1 desiccant cartridges

Four meshed cartridges for molecular-sieve beads. They hang from the enclosure's rear top extrusion, one behind each lane, above the spools' rear shoulders. Design and checks: [revisions/D1](../../revisions/D1/README.md).

> **Status (2026-12-14): CAD only, physically untested.** The fit and clearances come from the official enclosure STEP. Print the test cup and one cartridge set first.

![Overview](images/d1_overview.png)

## What to print

| File | Qty | Material | Notes |
|---|---|---|---|
| `BT-D01T_slot_test_cup_ABS.stl` | 1 | ABS/ASA | **Print first.** Pour in a spoonful of your beads and shake it. If any come through, tell me the bead size and I'll narrow the slots. |
| `BT-D02_cartridge_rail_ABS.stl` | 4 | ABS/ASA | Floor down, as it's installed |
| `BT-D01_desiccant_cartridge_ABS.stl` | 4 | ABS/ASA | Closed end down, no supports. The top-end hanger arm has a 45° underside. |
| `BT-D03_refill_cap_ABS.stl` | 4 | ABS/ASA | Flange down |

- **Settings:** 0.2 mm layers, 4 walls (the 1.6 mm cartridge walls are then solid perimeters), no supports, no brim. ASA, ABS or PETG; not PLA, because the enclosure gets warm with the dryer running.
- **Bed:** 64 × 68 mm minimum footprint per part; any bed fits. The cartridge stands 84 mm tall.
- **Plastic:** about 210 g of ABS for all 4 sets plus the test cup (`parts.json` has size, bed contact area and mass per part).
- **Hardware:** 8 × M3x8 button head (BHCS) and 8 × M3 roll-in T-nuts for 2020.

![Parts on the bed](images/d1_parts.png)

## Fit (do one lane first, powered off)

1. **Rail.**
   1. Roll two T-nuts into the front-facing slot of the **rear top extrusion**, the one along the top of the back wall, facing the door.
   2. Screw the rail flat against the extrusion with 2 × M3x8, with the channel opening upward and its lip toward you. Space the rails on a 90 mm pitch, 6 mm apart. L1's rail starts 2 mm from the left rear corner post; L4's ends 4 mm from the right one. That puts each cartridge 1 mm left of its lane's centre, so the cap on L4 clears the post by 2 mm.
2. **Fill.** Pull the cap off the cartridge: press its bump down through the window in the top wall and pull. Pour in the beads; about half full (≈ 60 g) keeps the bed thin. Click the cap back in.
3. **Hang.** Hold the cartridge up against the ceiling, finger lip toward you. Push it back until both hanger tabs stop against the rail plate, then let it down. The tabs drop into the channel. The rib on its back rests against the rear panel.
4. **Check (CAD numbers to compare against):**
   - A 200 mm spool clears the cartridge by about 26 mm.
   - The spool can still be lifted about 30 mm straight up before it would touch.
   - Spools still roll and respool freely.
   - The cartridge lifts off with about 4.5 mm of lift and comes out over the spool tops.

**Refill:** lift the cartridge 4.5 mm, slide it toward you over the spools, and take it out through the door. Regenerate the beads **outside** the cartridge (ABS won't take 220 °C), then refill.

**Dryer:** the cartridges sit 26 mm under the rear dryer port rings. A capped port doesn't matter. If your PolyDryer feeds a rear port, leave the cartridge under it out, or compare RH with and without it.

![Section](images/d1_section_L1.png)
