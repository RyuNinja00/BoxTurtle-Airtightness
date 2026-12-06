# BoxTurtle V1 airtightness retrofit R2

**Engineering prototype — powered-off fit checks only. Not approved for feeder operation.**

## Reference and design changes
Derived from the user's original V1 STEP, historical V1 GitHub revision `3ea3410`, and previously compared Hardware tray STL (`STLs/Option_Parts/trays/w_hw/hw_tray_plain.stl`). See https://github.com/ArmoredTurtle/BoxTurtle/tree/3ea3410. Actual injection-molded tray underside geometry is not available; do not assume the contour matches every molded rib. Reference solids included are selected V1 parts, not the complete machine. R2 replaces the R1 switch-screw anchor with two independent lower front rail brackets; no switch screw needs to be disturbed. Retains original R0 hood envelope except two exterior blind bosses. All dimensions mm.

## Bill of materials (one lane)
| File stem | Qty | Material / note |
|---|---:|---|
| BT-S01_R2_hood_ABS | 1 | ABS, 59 x 64.7 x 41 incl. blind bosses |
| BT-S08_R2_rail_bracket_ABS | 2 | ABS, 14 x 15 x 33.5; same geometry both positions |
| BT-S01_R2_contour_left_TPU | 1 | soft TPU or prototype for cast silicone |
| BT-S01_R2_contour_right_TPU | 1 | soft TPU or prototype for cast silicone |
| BT-S01_R2_front_TPU | 1 | soft TPU |
| BT-S03_R2_wire_*_lower/upper_TPU | 1 pair | choose measured wire OD; 1.2 / 1.6 / 2.0 / 2.4 mm nominal bores |
| BT-S08_shim_*mm | as needed | 0.5, 1, 1.5 mm spacing options, or suitable solid washers |
| M4 screw and compatible roll-in T-nut | 2 each | rail attachment assumption; verify actual slot and screw length before purchase |
| M3 insert and screw | 2 each | boss pilot 4 mm diameter, 5 mm depth; select compatible insert and screw, do not bottom out or penetrate chamber |

Bracket center X=3 and 39, Y=221 upper screw, assembly coordinates. Lower rail inner face at Y=230, slot center Z=0; vertical slot 4.5 mm wide and 8.5 mm overall length, nominal +/-2 mm adjustment. Shelf top Z=26.5 and boss bottom Z=28, nominal 1.5 mm shim gap. Do not use the shim to force a misfit. 4mm boss pilot is an assumption, not a universal insert fit. Hardware not included in interference model. Grommet wire positions and routing need verification (CAD wire terminates short of seal). Individual STL files are shifted to their own bounding box origin; STEP parts retain assembly coordinates. Reference assembly contains nominal 1.6 mm wire pair, brackets in both positions, and no hardware/shims. Use STEP for alignment in Fusion. The source script and extracted reference STEP solids are included for regeneration (`python generate_r2.py`, requires cadquery, trimesh). 

## Validation
`validation.json` records 16 valid one-solid geometries; 16 watertight, consistently wound meshes; zero calculated volume intersections for each of hood and both brackets against 24 extracted reference components. This is 72 pair checks, not a full-machine clearance certification. Hood vs trigger minimum sampled distance 1.5098 mm over assumed -10 to +10 degrees in 2-degree increments. Gaskets intentionally overlap tray and rail nominal surfaces by local 0.25 mm, as modeled by subtracting vertically shifted solids. The 1.6 mm grommet has intentional hood overlap. No other stationary overlap in the checked set. Gasket elasticity, retention, compression, continuous contact and actual motion were NOT validated. The high/low rim transition and grommet seams may still leak; no continuous seal claim. The attempted separate step-bridge volume was occupied by the printed tray geometry; omitted rather than exporting a collision. Use a small removable nonconductive sealant fillet only on confirmed stationary accessible seams if required; not on moving parts. R0's 0.31 mm nominal skirt clearance remains tight. Brackets may conflict with actual AFC board, wiring or other unmodeled parts. No mechanical strength/load test, installation clearance check, or air leakage test completed.

## First fit test (power off and unplug)
1. Inspect the lower front rail for two usable T-nut positions and access. Verify no cable, PCB, fan or motor conflicts. Keep electronics compartment ventilated. Do not drill or remove original switch screws.
2. Print ONE hood and two brackets; test separately then together. Hood can be printed with its cavity opening upward; blind bosses protrude below floor so support under the floor may be needed, or choose another orientation. 0.2 mm layer, 4–5 walls, clean all supports. Brackets: orient to maximize strength across the L-joint, use adequate walls; no structural rating established.
3. With no filament and no power, dry-fit under a single lane. Verify full arm stroke manually, return, switch engagement, wiring strain relief, skirt clearance, and install/remove path. Never force against the tray, switch, or wires.
4. Measure wire OD and center spacing, select grommet; if routing/spacing differs adjust source instead of pinching wire. Test fit of the three soft gasket parts against your actual molded tray. Soft TPU is preferred; thick solid 95A TPU may be too stiff and require a lower-force silicone solution. Check contact using paper strips or removable transfer marks; avoid contamination. Confirm the transitions at the stepped rail rim and wire seal.
5. Do not operate feeder with this prototype installed. Remove it before powering on until retention, complete motion, fit, seal continuity, hardware, electronics and cooling have been physically checked and a validated revision produced.
6. Once physically validated, compare one-lane changes and then all four with the earlier no-desiccant baseline: 24% RH at 18.5 C starting, 42% RH at 13.5 C after 4h. Record internal and ambient RH and temperature; use absolute humidity rather than RH alone. Repeat with similar starting conditions. Desiccant can mask leak rate.

## Remaining work
BT-S02 external respooler-to-tray interface seal only if leakage outside the hood remains; avoid raising the respooler and changing alignment. BT-S04 extruder penetrations, BT-S05 extrusion channel inserts, BT-S06 dryer adapter gaskets, BT-S07 door corners remain separate workstreams. No claim they are complete. Integrated mechanically interlocked multi-material printing deferred until fit confirmation; separate gaskets are replaceable.
