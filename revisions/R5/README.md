# R5 — Lane trigger hood (BT-H20): closing the trigger area from below

**Status (2026-12-11): re-cut for the LDO moulded tray, see the next section. CAD and analysis only. Nothing printed, fitted or tested.** *(Original 2026-12-09 status:)* The rim is cut to the upstream V1 tray CAD, not to a scan of the LDO moulded tray. Print the rim gauge (BT-H20G) first and check it against the real tray before printing a hood.

**Update (2026-12-09, same day):** reworked for the owner's EPDM stock (3 mm wide strips, 1 mm and 3 mm thick) and printable TPU seals. The 3×3 strip goes on the rim tops (now 1.8 mm under the tray, 40 % compression), the 3×1 strip on the tower step faces, and optionally the front face. Split TPU grommets replace the port putty, and a TPU washer goes under the post screw. The rear-wall notch is gone. The rib notch and the two seam ends, which no printed part can reach, were putty at first; since 2026-12-10 they are EPDM pieces too.

R5 picks up the earlier idea of enclosing the bottom of the trigger area, corrected for the problems that put the R2 hood on hold (review §2.1): the PTFE tube and the switch/LED leads now pass through sealed ports, the gasket is compliant, a screw loads the hood toward the tray, and the front is closed against the panel.

## LDO re-cut (2026-12-11): current

**CAD only. Nothing printed, fitted or physically tested.** The hood is re-cut to a model of the LDO moulded tray built from the owner's measurements. The approach is unchanged: an open-top box under the tray that encloses the full arm swing (the R4 channel map), with ports for the PTFE and the leads and a tall front wall up to the rail. Only the parts that touch the tray changed. The printed-tray cut (2026-12-09/10) is in [`archive_printed_tray_cut/`](archive_printed_tray_cut/); don't print it.

### The LDO tray model (`geom5.LDO`, `TRAY_MODEL=ldo`)
Lane-local R2 coordinates (V1 lane 1, lane centre X 15, front face Y 230, underside Z 57). Every lane and its neighbours use the same model at the 90 mm pitch.

| Feature | Source | Model |
|---|---|---|
| Front | Owner: no lip, no seam | Nothing of the tray below the rail in front of Y 230. The end wall (Y 227.5–230, 2.5 mm) runs up to the rail tab |
| Slot for the blue switch/PTFE block | Owner: 33.73 mm | X −1.87…31.87, back to Y 189 (printed-tray rear edge). Left **open** through the tray: the block-to-slot joints, the LED lead notch and the block-to-rail gap all count as leaks the hood must enclose |
| Leg pockets | Owner: 22 mm wide, 29.5 mm back from the end wall, 30 mm deep, curved ceiling, closed to the chamber (light test) | Y 198–227.5, open from below. The ceiling follows the printed leg's top surface less a 2.6 mm skin, capped at Z 87. **Assumed centred in the 28.1 mm legs**, which leaves 3.07 mm wall bottoms each side |
| Underside | Owner: the rim seals on flat underside | Flat at Z 57. The printed tray's floor slab is extended down; its through-holes at Y 183 (X 2.7, 15, 27.3) are kept open |
| Heat-set inserts | Owner, measured: 47 mm from the end wall, 52 mm c-c; assumed symmetric | X −11 and 41, Y 183. The 47 mm is taken from the front face, the same datum as the bracket bolt's 33 mm |
| Switch bracket and bolt | Owner photo (~33 mm back); CAD retainer | The V1 CAD retainer and its M3x8 + washer, bolt at (38.0, 197.0), 33 mm from the front face. Untouched |

### Owner's gauge test and adjustment (2026-12-12)
**Physically tested (gauge only, under one lane):** the 2026-12-12 gauge screws into the two tray inserts and the holes line up. That confirms the insert positions, including the 47 mm measured from the front face. The side walls and both end-wall segments sit on flat tray walls (owner photo). The rear wall wasn't marked in the photo. The owner's earlier print of the printed-tray-cut gauge also fitted: its towers went into the cross-hatch, so the underside does have that lattice.

Changes from the owner's photo:
- **Outer outline moved 1.5 mm −X:** the rear wall, both side walls and the end-wall segments, so both side walls sit inside the tray's outer bounds. The bosses, webs and tongue haven't moved. The tray model moves the pockets with it (`LDO['pocket_shift']`), since the legs evidently aren't centred on the slot.
- **Tongue front wall back 1 mm** (outer face Y 236, 1.5 mm off the panel), clear of the blue skirt bracket on the extrusion. That leaves no room for a front-face strip, so it's dropped (the trace sealed without it before and still does). Where the tongue front wall crosses the end of the centre skirt mount (L2 at X ≈ 8.5, L3 at X ≈ 21.8), the mount's chamfered top edge leaves the same sliver channel along the rail. The front-face strip used to close it against the panel; now a second 3×1 piece closes it, pressed into the mount-end/rail corner over the front wall.
- **Arm margin:** the arm first touches at 10.25° (11.5° before); its travel is 0–7° (2.38 mm clear).
- **Tongue 3 mm lower (later on 2026-12-12):** the tall tongue walls in front of the tray hit the front skirt bracket, so they now stop 3 mm lower: top Z 65.2, or 63.2 under the centre mount on L2/L3. Their tops get **two 3×3 strips stacked** (6 mm), which bridge the 4.8 mm to the rail at about 20 % compression. A single strip would leave a 1.8 mm gap. The hoods are now 28.2 mm tall, the gauge 23.2 mm. All four lanes are re-checked: sealed at 0° and 7°, with clearances unchanged.
- **Rear wall onto the cross-rib, no towers (later on 2026-12-12, owner's photo):** the rear wall now sits on the cross-rib (Y 180.9–183.2), which is flat right across the lane, instead of crossing the lattice at Y 174. The towers are gone.
  - Behind the three tray holes on the rib, the solid bar runs back to Y 177.1, so the wall jogs back over it (outer edge Y 177.15 there, following the bar's tapered sides) and encloses all three holes.
  - Behind the middle hole the bar is only 2.6 mm deep: the 2.4 mm wall fits with about 0.17 mm to spare, and the 3 mm strip overhangs about 0.2 mm each side.
  - The screw inserts are on the rib, so the bosses are part of the wall. Their tops are at rim height and the 3×3 strip runs over them; the M3x20s clamp through it, with no hard stop, so tighten snug only.
  - The hood is now 89.3 × 59 × 28.2 mm, 19.9 cm³; the gauge is 9.1 cm³. All four lanes are re-checked: sealed at 0° and 7°, with clearances unchanged.
- **Ready to print (later on 2026-12-12, owner: assume the rib gauge fits):**
  - The lead port moved 1.5 mm −X and 0.8 mm +Y, to (29.0, 189.0), so the BT-H21 grommet's top lip clears the right screw boss by 2.26 mm (it was 0.64 mm). The PTFE grommet's lip clears by 18.7 mm.
  - The bottom flanges clear every part under the floor; only the PTFE tube passes through its own grommet.
  - `check5.py` now records both lip clearances. The TPU print files are unchanged; only their placement moved.
  - The checks were rerun on all four lanes: sealed at 0° and 7°, with clearances unchanged.
  - [`print/`](../../print/) is rebuilt for this design (STLs, pictures, guide); BT-H24 is removed from it.
- **Rear-wall towers (superseded the same day by the rib seat above):** the rear wall (Y 174–176.4) lands on ribs over only about 20 % of its length in the printed-tray cross-hatch, which the owner's old gauge showed matches the real tray. Behind Y 177.5 the tray model now uses that lattice (`LDO['lattice_y']`), and the rear wall's rim follows it.
  - Towers rise into each cell the wall crosses, 0.5 mm off the ribs, at most 6 mm above the flat rim (top Z 61.2).
  - They follow the tray alone, so the V1-CAD AFC board doesn't pull L1's wall down.
  - 3×1 EPDM goes on the tower faces. The trace opens without those strips.
  - The rest of the outline stays flat: the side walls and end-wall segments sit on flat walls, as the owner's photo shows. The bracket-side rear corner is left flat on the strength of that photo, although the lattice suggests cells there; check it with the gauge.

### What changed on the hood (BT-H20, all lanes)
- **Outline:** 89.3 × 59 × 28.2 mm, 19.9 cm³ (about 25 g ABS).
  - **Spans both pockets.** The bracket hangs under the right pocket, so no wall can cross that open pocket mouth. The pockets become part of the hood volume, which is fine because they're closed to the chamber.
  - **Side walls** (2.4 mm) are centred on the outer pocket-wall bottoms, X −31.17…−28.77 and 55.77…58.17 (after the 2026-12-12 shift). That leaves 0.65 mm to the next lane's hood.
  - **Rear wall** at Y 174.0–176.4, behind the inserts and the tray through-holes.
  - **Front:** along the 2.5 mm end-wall bottom either side of the slot.
- **Rim:** every wall top under the tray in front of Y 177.5 is flat at Z 55.2 (1.8 mm below the underside, so the 3×3 EPDM is at 40 %). No towers there (the rear wall has towers since 2026-12-12, see above). All 7880 rim pixels land on solid flat underside, and the nearest opening is 0.62 mm from the strip.
- **Front tongue:** the tall front wall now spans only the slot (X −4.27…34.27). Its side walls sit on the end-wall bottom beside the slot and rise to the rail in front of it. The front wall is 0.5 mm off the panel.
  - Outside the slot the front gap doesn't reach the chamber (solid end wall, closed pockets), so it doesn't need closing.
  - This also keeps the end lanes clear of the enclosure's side skirt mounts, which fill the front corners below the rail.
  - The arm reaches Y 230.9 at 7° (233.75 at 10°), so the tongue has to reach under the rail.
- **Mounting:** two Ø9 bosses, each tied to the rear wall by a 6 mm web (added 2026-12-12; top at rim height, no EPDM on it), with M3x20 SHCS from below into the tray's own inserts. The head sits in a counterbore (Z 37–42), the shank runs 15 mm through the boss, and 5 mm goes into the insert. The boss tops bear on the tray: a hard stop that sets the gasket gap.
  - The R5 retainer post, the BT-H24 washer and the front rail jacks are gone.
- **Removed sealing aids:** the seam strips, the seam-end patches and the rib-notch plug (the LDO tray has no seam, lip or rib notch), and L1's retainer plugs.
- **Unchanged:** the floor (Z 37–39), the PTFE port and BT-H22, the lead port at (30.5, 188.2) and BT-H21, and the 3×1 EPDM on the step faces and the front face.
- **Harness:** the owner removes the black wire anchors and re-routes the harness below the floor. No zip-tie slots.

### Per lane
| Lane | V1 lane | Hood | Extra |
|---|---|---|---|
| L1 | 4 | Same as L4 | **Clashes with the AFC-Lite board where the V1 CAD puts it** (board, PCB, TMC2209s and header at X 28.6–56.9, Y 174–197.6, Z 37–55). In that position the bracket can't be enclosed without touching it. Don't fit L1 until the board's real position is confirmed (the owner's photo shows it elsewhere) |
| L2 | 3 | Tongue top lowered 2 mm (66.2) under the centre skirt mount, left half | Two 3×1 EPDM pieces (about 3.5 mm): one at the mount end over the front wall (X ≈ 8.5), and one pressed into the mount-to-rail corner over the left tongue wall |
| L3 | 2 | Same, right half | Same two pieces: the mount end over the front wall (X ≈ 21.8) and the right tongue wall |
| L4 | 1 | Standard | None. The rim gauge BT-H20G is cut for this lane |

The mount piece closes a sliver channel (about 0.25 mm) that the mount's chamfered top-rear edge leaves along the rail underside. No hood wall can reach it. Without the piece, L2/L3 trace open there.

### Checks (CAD only, `check5.py`, 0.25 mm voxels)
| | L1 | L2 | L3 | L4 |
|---|---|---|---|---|
| Leak, full kit, 0° and 7° | sealed | sealed | sealed | sealed |
| Without the 3×1 step-face strips | open (tongue corner at the end wall) | open | open | open |
| Without the front-face 3×1 | sealed | sealed | sealed | sealed |
| Static parts (excl. boss seats) | **0.0: AFC board** | 0.49 | 0.49 | 0.38 (tray just outside the boss seats) |
| Switch bracket and bolt | (board in the box) | 1.12 | 1.12 | 1.12 |
| Trigger 0° / 7° / swept 0–10° | 2.38 / 2.38 / 0.12 | same | same | same |
| PTFE (CAD route) | 1.02 | 1.02 | 1.02 | 1.02 |
| First trigger angle touching the hood | 10.25° | 10.25° | 10.25° | 10.25° |

Clearances are in mm. "Hood only" and "+ EPDM" stay open through the screw holes, which the M3x20s close. Every STL reimports watertight (`validation.json`).

- **Rim vs bosses:** the rim strip stays 4.9 mm from both inserts and 17.4 mm from the bracket bolt hole.
- **Lattice bosses:** the LDO boss positions aren't measured. As a stand-in, the check lists the printed tray's 4.5–7 mm boss holes the strip would cross. They are (6.8, 174.5) under the rear rim, and (−24.7, 178.2) and (54.7, 182.1 / 212.1) at the side walls. On the flat LDO underside these may not exist. **Check them with the gauge.**

### Gauge and next physical checks
- **Gauge:** BT-H20G (PLA, 89 × 59 × 23.2 mm, 9.1 cm³: rear wall on the cross-rib with the jog around the three holes, lowered tongue): the wall band and both insert bosses above Z 42, with the bosses webbed to the rear wall. The current file includes the 2026-12-12 adjustment; reprint it to confirm the shifted walls and the rear wall. Screw it up into the two inserts under L4 (2 × M3x20). It should pull up flat with an even 1.8 mm gap all round and no contact with the bracket.
  - The strip must land on flat underside everywhere, with no boss holes under it.
  - The side walls must sit on the pocket wall bottoms.
  - The tongue walls must sit beside the slot on the end wall.
- **Measurements that would firm up the model:**
  - whether the rear wall (Y 174–176.4) sits on a continuous flat rib, or crosses lattice cells;
  - boss positions in the strip Y 172–178 and along the side walls;
  - the AFC board's position under L1.


---
*The sections below describe the printed-tray cut (2026-12-09/10). Where they mention the retainer post, front jacks, BT-H24, seam strips, patches, plugs, towers or the L1 step, the LDO re-cut above replaces them.*

## Why a bottom hood

Narrowest modelled bay-to-chamber opening per lane at the trigger area, in mm² (voxel min-cut with the R4 pipeline, wire slot puttied, arm at 0° / 8°). These were ad-hoc runs during the 2026-12-08 discussion and are not regenerated by a committed script.

| Option | 0° | 8° |
|---|---|---|
| Today (no seal, no putty) | 139 | 162 |
| R4 BT-S10 blade, 0.6 mm + putty | 60 | 90 |
| Ideal bellows near the pivot | 38 | 38 |
| Ideal cap over the frames, or a full top cover | 38 | 63 |
| **Ideal bottom enclosure** | **0** | **0** |

Top-side covers can't close the paths that go under the frames and through the tray seams below the tray, and anything near the arm has to leave its swept zone open. A hood under the tray encloses the whole moving mechanism, so the arm's motion no longer matters. The hood replaces BT-S10 and the R4 wire-slot putty, since both sit inside it.

## Corrections from the owner
- **Trigger return:** the arm is returned by **magnets**, not by the switch lever or gravity. Two 6 mm magnets sit about 11.2 mm below the pivot: one in the arm (pocket Y 211.7–212.2, Z 90.24) and one in the motor mount (Y ≈ 205.4, Z 90.2). At 7° they move apart by about 1.37 mm. The hood never touches the arm, so the return force doesn't change.
- **Lightbox:** it snaps in, with no magnets. The Ø6 pockets in the frames (Y 224.6, Z 91.4) don't hold magnets.

## What the full V1 CAD shows under one lane
Coordinates are R2 assembly mm in V1 lane 1's frame (tray underside Z 57, Y toward the front). The other lanes are the same shifted +90 mm in X, except for the lane-specific parts listed under *Lane naming and per-lane hoods*.

- **PTFE route.** The CAD tube is one of four solids in the product `Spooler Bowden Tubes`. A per-product bounding-box filter misses it, so `underparts.py` takes each solid separately.
  - From the tray collet (X 14.7, Y 209.2, Z 62.5) it drops nearly vertically, then bends rearward. It crosses Z 38 at X 14.0, Y 203.3.
  - It runs almost level at Z 26–27 back to the extruder inlet collet (Y 156, Z 26.3). In the photos, the white tube from the front collet block to the extruder matches this.
- **Parts below the tray in the hood area:**
  - Feed-Trigger_Retainer v2 (X 29.4–43.8, Y 188.5–219.4, Z 44–57). It is held by one M3x8 + washer through a slot, so it is adjustable along Y.
  - `Wire_Section_One` (X 25.9–34.8, Y 180.2–210.7, Z 44.9–56.3). **Correction:** it is the CAD model of the switch lead itself, not a channel in the retainer; its curved B-rep doesn't even section into the voxel stack. The first R5 hood had a rear-wall notch built around it; that notch is now removed, and the leads are dressed down to the lead grommet instead.
  - D2F switch (X 23.6–29.4, Y 212.9–222.7, down to Z 43.4).
  - Tray collet, and the arm hanging down to Z 41.2 at rest (42.7 at 7°).
  - The extruder housing ends at Y 171.4, behind the hood.
- **Through-openings in the tray in this area:** the trigger window (X −2…32, Y 220–235, open up to the front rail), the collet bore, and two rectangles (X 1–7.5 and 22.5–29, Y 199.5–216). All of them are inside the hood.
- **Front:**
  - **Panel:** the Hex_Front inner face is a flat wall at Y 237.5.
  - **Front gap:** the tray ends in a U-channel (Y 230.4–234.4). Between it and the panel is a 3.5 mm gap, open from the bay up to the rail underside (Z 70). The gap only reaches the chamber through the trigger windows.
  - **Seam:** the CAD also has a 0.3 mm seam (Y 230.1–230.4) between the tray's front wall and the U-channel, open at the bottom along the whole width. It may be a modelling artefact; check it on the real tray (see the physical checks).
- **Underside lattice:** the ribs are flanged. A 2.5 mm foot at Z 57–58 carries a thinner web, and the pockets reach up to Z 63.2. The transverse rib at Y 180.75–183.25 has a notch through it at X 40–44.5, above a 1.5 mm floor. A wall can't fill that from below, so it gets putty.

## Photo findings (owner photos, 2026-12-08; not stored in this public repo)
- The layout matches the CAD in every lane: front collet block, then the teal retainer with its slotted screw and washer, the D2F switch, then the PTFE to the extruder, then the copper-wrapped outlet tube to the rear hub.
- **Lane harness:** a bundle of stepper and switch leads runs across all four lanes just behind the retainers (Y ≈ 184–188). It is zip-tied to the tray there and crosses each hood's footprint, so it has to be re-dressed below the hood floors (there are about 27 mm between the floor at Z 37 and the lower rail at Z 10) or behind them.
- **LED leads:** the 3-wire LED lead leaves the collet block through a notch toward the front and loops to SM-style connectors near the front rail. With a hood fitted, the LED and switch leads go out through the hood's lead port, so the connector is unplugged once.
- **Existing seals:** the owner has already foil-taped the large mid-tray openings and taped the seams between lanes.
- **AFC board:** the photo shows it at one end of the unit. In the V1 CAD it stands on the side mount of the end lane (L1), not on the front rail, so all four hoods keep their front jacks. Check your board's position against L1 (see below).

## Lane naming and per-lane hoods (2026-12-10)
Lanes are named **L1–L4 from left to right standing at the enclosure door**. That is the V1 STEP order reversed: L1 = V1 lane 4 (X 240–330), L4 = V1 lane 1 (X −30…60). Each lane now has its own hood, checked with that lane's own parts:

| Lane | V1 lane | What is different | Hood |
|---|---|---|---|
| L1 (left end, AFC side) | 4 | In the V1 CAD the AFC-Lite board's TMC2209 drivers reach into this lane: lane-local X 28.5–56.6, Y 169–189.6, Z 34–56. The old hood hit them at its rear-right corner. | `BT-H20_L1`: the rear wall steps forward to Y 190.4 for X > 27.6 and passes under the retainer flange (its underside is the ceiling there; 3×3 EPDM on top). The lead port moves to X 17.6, Y 190.8. Two extra putty dabs where the wall meets the flange edges, packed while the retainer screw is out (0.05 + 0.10 cm³). |
| L2 | 3 | The enclosure's front skirt mount (`skirt_mount_center`, X 110–190 in the V1 frame) runs under the rail with its underside at about Z 68, inside the front gap. The old front wall top (68.2) hit it. | `BT-H20_L2`: the front wall top drops to 66.2 under the mount (3×3 EPDM against it). |
| L3 | 2 | Same mount, other end. | `BT-H20_L3`: same, mirrored. |
| L4 (right end) | 1 | Nothing extra. The enclosure's side skirt mount stops at X 330, clear. | `BT-H20_L4`: the original design; the rim gauge fits this lane. |

The jackless variant is dropped: in the CAD nothing sits on the front rail under any lane. All four lanes trace **sealed at 0° and 7°** with the full kit (`validation.json`).

## The part: BT-H20 (one per lane)
An open-top ABS box, 51.5 × 56.5 × 31.2 mm, 16.7 cm³ (about 20 g). It prints floor-down with no supports.

- **Walls (2.5 mm):**
  - **Rear wall:** on the transverse rib (Y 180.7–183.2), now continuous (no notch).
  - **Left wall:** on the rib at X −4.2…−1.7.
  - **Right wall:** at X 44.9–47.4, 1.1 mm outside the retainer.
  - **Front wall:** 0.5 mm off the panel (Y 234.5–237.0). In the trigger window it rises to just under the rail (Z 68.2), so it closes the front of the window and the gap in front of the U-channel.
- **Rim that follows the tray:** each wall's top is the CAD tray underside (rib feet, pocket ceilings, the rail) minus 1.8 mm, so the 3×3 EPDM strip compresses about 40 %. The walls rise as towers into the lattice pockets instead of bridging them. The towers stay 0.5 mm off the pocket walls, and no step or fin narrower than 1 mm is formed. The 3 mm foam gasket runs over the tops and down the step faces.
- **Floor:** at Z 37–39 (1.7 mm under the arm at rest). It has two ports:
  - **PTFE port:** a 6.4 × 10 mm ellipse at the CAD tube crossing, with slack for lane-to-lane variation.
  - **Lead port:** a 13 × 7.6 mm ellipse at the rear-right (centre X 30.5, Y 188.2; on L1 at X 17.6, Y 190.8), big enough to pass a JST-SM 3-pin housing.
  Both are sealed with split TPU grommets (below), which snap in from underneath after the PTFE and leads are threaded through.
- **Retainer post:** an Ø8 post rises to the retainer flange (Z 53.9). An M3x20 from below, through the post into the retainer's existing tray insert, replaces the retainer's M3x8 + washer. The post now clamps the retainer and also sets the hood's height, so gasket compression is fixed by geometry. The counterbore is now 3.6 mm deep, for the head plus the 1.2 mm TPU washer BT-H24, so the M3x20 still ends at Z 59.4 in the insert, like the stock M3x8.
- **Two jack bosses at the front:** each takes an M3 heat-set insert (Ø4.0 × 5.7 mm). An M3x30 from below bears with its head on the lower 2020 rail top (Z 10). Back it out until it touches, then a quarter turn more, to load the front of the gasket. 

| File | Use |
|---|---|
| `BT-H20G_rim_gauge_PLA_print.stl` | **Print first.** Only the wall band (bottom at Z 42, no floor), 8.9 cm³, about 40 min. Offer it up under one lane with the trigger area clear. Every tower must enter its pocket, and the band must sit evenly about 1.8 mm below the tray all round (a 3×1 strip folded double should just slide in). |
| `BT-H20_L1…L4_trigger_hood_ABS_print.stl` / `_assembly.stl` | One per lane, named by the door-view lane (below). `_print` is floor-on-bed; `_assembly` is in lane-local V1 coordinates. |
| `BT-H21_lead_grommet_half_w1.2/1.4/1.6_TPU_print.stl` | Lead grommet: **print two of one size.** Each half has five vertical channels (switch 2 + LED 3) bored 0.1 mm under the wire OD; pick the size from a caliper reading of the insulation. It has a flange under the floor, a 0.1 mm interference plug and a chamfered retaining lip on top. |
| `BT-H22_ptfe_grommet_A_TPU_print.stl` + `_B_` | PTFE grommet: two mirror halves with a 3.9 mm bore for the 4 mm tube, inclined 56° like the CAD tube at the floor. |
| `BT-H24_post_washer_TPU_print.stl` | TPU washer, 6.0 / 3.2 × 1.2 mm, under the M3x20 head. |

Print the hood in ABS or ASA (the PETG/PLA limits from R2 still apply near the bay electronics), 0.2 mm layers, 4 walls, no supports. The gauge can be PLA. Print the TPU parts split-face down (no supports) in TPU 95A or softer, 0.1–0.12 mm layers, 100 % infill, so the channels and bore come out round.

### Seals: which strip goes where
| Seal | Material | Where | Compression |
|---|---|---|---|
| Rim top | 3 mm wide × 3 mm EPDM | Along every wall top: rib-level runs, tower tops, the tall front wall top against the rail. About 0.21 m per lane. | 1.8 mm gap → 40 % |
| Step faces | 3 mm wide × 1 mm EPDM | On each vertical step where the rim rises into a pocket or up the front wall (about 8 steps, about 80 mm in total per lane). Run each piece from the low top to 2 mm above the step, so it meets the 3×3 strip on the tower top. | ~0.6 mm side gap → 40 % |
| Front face (optional) | 3×1 EPDM | Two or three horizontal runs on the front wall face, against the panel. The leak trace seals without it; it stops rattle and covers panel tolerance. | 0.5 mm gap → 50 % |
| Ports | TPU BT-H21, BT-H22 | Floor ports | 0.1 mm interference |
| Post screw | TPU BT-H24 | Under the M3x20 head | Screw clamp |

The step-face strips are needed. With the 3×3 strip only on the flat tops, the trace finds a path up the rear-right corner tower.

### Kit per lane
- **Hardware:**
  - 1 × M3x20 ISO 4762 + TPU washer BT-H24.
  - 2 × M3 heat-set insert (M3 × 5.7) + 2 × M3x30.
- **EPDM:** about 0.21 m of 3×3 and 0.1–0.2 m of 3×1.
- **TPU:** 2 × BT-H21 halves (one size), BT-H22 A + B, BT-H24.
- **EPDM tray seals (2026-12-10):** these replace all putty and tape below the tray, so every seal under the tray is your EPDM:

| Seal | EPDM | Where |
|---|---|---|
| Seam strips | 3×1, two pieces of about 2 mm and 15 mm | Stuck under the tray front edge (Y 229–232) either side of the trigger window (X −4.2…−2 and 32…47.4), covering the CAD seam at Y 230.1–230.4. The side-wall rim strip lands on them. None goes across the window, where the arm swings (it would have touched the arm). |
| Seam-end patches | 3×1, about 13 mm long, ×2 | Stuck upright on the trigger window's left and right side faces (X ≈ −2 and 32, Y 229–232), over the ends of that seam. At least 7.3 mm from the swinging arm. |
| Rib-notch plug | 3×3, about 5 mm long | Pushed sideways from the inner pocket into the notch through the rear rib web (X 40–44.5, Y 180.5–183.5). |
| Retainer plugs (L1 only) | 3×3, about 3 mm and 4 mm long | Packed into the tray pocket over each edge of the retainer flange where the L1 rear wall passes under it (X 28.6–31 and 41.5–45.2, Y 190–193). Do this while the retainer screw is out. |

Non-hardening putty is now only a fallback if a seam or notch on your LDO tray turns out to be a different shape.

### Install (power off, spool out, filament unloaded)
1. Mark the retainer's position on the tray, because its slot sets the switch. Note how the lane harness and the LED lead run.
2. Release the lane's PTFE at the **extruder inlet** collet (press the collar, pull). Unplug the switch and LED connectors.
3. Re-dress the lane harness out of the hood footprint: below the future floor or behind the rear wall. Dress the switch and LED leads so they hang straight down to the lead port.
4. Fit the EPDM tray seals (table above): the two 3×1 seam strips under the tray front edge, the two upright 3×1 patches on the window side faces, and the 3×3 plug in the rib notch. All are reachable from below, through the open trigger window and the inner pocket. On L1, pack the two retainer plugs in step 6 while the retainer screw is out.
5. Fit the EPDM: the 3×1 pieces on the step faces first, then the 3×3 strip along the tops, butting each tower-top piece against the step pieces. Optionally add 3×1 on the front face. Press the inserts into the jack bosses.
6. Thread the PTFE end down through the PTFE port and the connectors through the lead port. Remove the retainer's M3x8 and washer, holding the retainer on its mark. Raise the hood straight up so the towers enter the pockets, then fit the M3x20 + TPU washer through the post and snug it.
7. Set the jacks. Close the BT-H22 halves round the PTFE and push them up into the port until the lip clicks over the floor. Lay the five leads in one BT-H21 half, add the other half and push them in the same way. Reconnect the PTFE at the extruder inlet and plug in the connectors.
8. **Checks:**
   - Cycle the trigger by hand: switch click at rest, free return, LED.
   - Load and unload filament.
   - Flashlight test, then the humidity A/B against the HANDOFF baseline.

**To remove:** reverse the steps. The grommets pop out downward. Nothing is stuck to the printer except the small EPDM seam strips and patches, which peel off.

## Fusion 360 kit (2026-12-10)
`tools/fusion_kit.py` writes `R5_Fusion_Kit/`: every R5 part for all four lanes placed in the assembly frame, plus the EPDM seal pieces and a Fusion 360 script (`tools/fusion/BuildR5Assembly.py`). The script imports both upstream STEP files and the parts as named, coloured components; File > Save then gives an .f3d. The kit README lists every component and a manual fallback. The STEP files are too large for this repo, so add them to `BuildR5Assembly/cad/`: `BoxTurtle.step` from `upstream/BoxTurtle_V1_Cad.zip`, and `BTE V1.0.step` from `CAD.zip` in ArmoredTurtle/BoxTurtle-Enclosure (GPL-3.0, commit b01329d). The script has not been run in Fusion.

- **Two STEP files:** the V1 STEP has the base unit (chassis, lanes, electronics, front skirt) but **no enclosure**. The official enclosure is its own STEP, `BTE V1.0.step`.
- **Frames:** the BTE file holds the BoxTurtle **turned 180° about Z** about X 150, Y 120: its lane fronts face −Y, the door side. The 2020 frame and tray outlines are symmetric, which hid this at first. With the V1 unit and the R5 parts turned the same way, the V1 triggers sit exactly on the BTE file's own triggers (checked in Fusion, 2026-12-10).
- **Fan (corrected):** the BTE 3010 fan at Y 232–242 is at the *rear* of the unit in that frame, where V1 also has it. It does **not** collide with the hoods; the earlier note claiming a conflict was wrong.
- **Script verified in Fusion 2707.1.23 on the owner's PC:** the STEP imports took about 50 s and 26 s, and the 45 mesh bodies came in placed and named.

## Checks (CAD)
`check5.py` checks the exported geometry (the 0.5 mm heightfield behind the STL, on a 0.25 mm voxel stack of the full V1 CAD: aligned STLs plus STEP parts, PTFE, rails and panel).

| Check | Result |
|---|---|
| Mesh (independent reimport) | Every STL is a closed 2-manifold with 0 bad edges and positive volume. Genus 5 for the hood (2 ports, the post bore, 2 insert holes), 3 without jacks, 1 for the gauge ring and the washer, 0 for the grommet halves. |
| Retained parts below the tray | ≥ 0.43 mm; the closest is the retainer flange next to the post seat. The retainer's old screw and washer are removed. |
| Tray and rail | ≥ 0.62 mm; the rim gap is 1.8 mm by design and the towers are about 0.6 mm off the pocket walls. |
| Hex_Front panel | 0.62 mm in voxels; the design gap is 0.5 mm (optional 3×1 EPDM). |
| Trigger | 2.38 mm at rest, 3.45 mm at 7°, ≥ 0.62 mm swept 0–10° (0.5 mm grid). It first touches the hood at **11°**; it is designed for 0–8° and stops on the rail at 12°. |
| PTFE (CAD route) | 1.02 mm |

**Leak trace.** Shortest 6-connected air path from inside the hood to the bay. The chamber above the tray floor is lidded so that only paths past the hood count. Results are the same with the arm at 0° and at 7°:

| Sealing set | Result |
|---|---|
| Hood + EPDM (3×3 tops, 3×1 steps and front) + grommets + screws | **open**: along the 0.3 mm front seam (Y 230.1) |
| + rib-notch EPDM plug | open, same path |
| + EPDM seam strips | open: through the seam end into the window |
| **+ EPDM seam-end patches (full kit)** | **sealed, all four lanes** |
| Full kit without the front-face 3×1 | sealed |
| Full kit without the step-face 3×1 | open: up the rear-right corner tower (Y 183.6) |

The 3×3 strip is modelled as filling the column above each wall top up to 3 mm, clipped by the tray. The 3×1 strips fill 1 mm sideways from each step face and from the top strip. The grommets (with the wires and tube in their channels) and the screws are modelled as filling their holes, and the EPDM plugs and patches as filling their boxes.

Figures: `figures/hood_plan_L1…L4.png` (rim height map on each lane's tray underside, ports, post, jacks, EPDM seam strips and plugs), `figures/hood_side_L1.png` / `_L2.png` (sections at X 15 and 38), `figures/hood_render_L1.png` / `_L4.png`, `figures/grommets_render.png`.

## Limitations
- **Tray model:** the rim is cut to the **upstream V1 tray STL**, which the R4 alignment matched to the V1 STEP; the LDO moulded tray has not been digitised. The rib pattern in the photos looks like the CAD's around the trigger, but the tower positions, the rib notch and the front seam must be confirmed with the gauge.
- **TPU fits:** the 0.1 mm interference and the 0.6 mm lip are design values. TPU prints vary, so print one pair first and check that it snaps in and grips the leads; adjust `PLUG_GROW`, `LIP` and `WIRE_SIZES` in `grommets5.py` if needed.
- **PTFE and wires:** the PTFE route is the CAD route, and the real tube bends differ slightly by lane (the BT-H22 bore is fixed at the CAD crossing; the PTFE flexes enough for a couple of mm). Wires other than the CAD's are not modelled; the harness is taken from the photos.
- **"Sealed" is a CAD statement:** it means no air path at 0.25 mm voxel resolution, given that the EPDM pieces perform as modelled. Real leakage depends on foam compression, putty work and print accuracy. Measure it (HANDOFF steps 2–5).
- **Per-lane checks:** each lane is checked with its own parts: the AFC board and drivers on L1, and the enclosure skirt mount on L2 and L3. The drivers and mounts are as modelled in the V1 and BTE STEPs; your AFC board may sit differently (photo).
- **No STEP export:** there is no CAD kernel in this environment. The STLs are exact for the heightfield model (0.5 mm pixels in XY, exact heights).

## Reproduce
```
revisions/R4/tools/fetch_inputs.sh            # upstream V1 STLs + full V1 STEP
R4_BUILD=... python3 -I revisions/R4/tools/run_align.py && python3 -I revisions/R4/tools/extra.py   # or R4 run_all.sh
R4_BUILD=... R5_BUILD=... revisions/R5/tools/run_r5.sh   # about 6 min
```
The tools use stock Python with numpy, scipy, matplotlib and contourpy, and reuse the R4 STEP parser and slicer. `validation.json` holds `check5.json`, the mesh reports and the STL reimport results.
