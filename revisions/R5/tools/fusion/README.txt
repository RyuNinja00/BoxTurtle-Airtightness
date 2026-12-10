R5 Fusion 360 kit - BoxTurtle V1 + official enclosure + R5 lane trigger hoods
==============================================================================

WHAT IS IN HERE
  BuildR5Assembly/BuildR5Assembly.py   Fusion 360 script that builds the assembly
  BuildR5Assembly/cad/                 the two upstream STEP files (BoxTurtle.step, BTE V1.0.step)
  BuildR5Assembly/parts/               every R5 piece as STL, already placed in the assembly frame
  BuildR5Assembly/parts.json           component / body names the script uses

RUN IT (about 5-15 min, mostly the STEP imports)
  1. Unzip somewhere local.
  2. Fusion 360: Utilities > Add-Ins > Scripts and Add-Ins > Scripts tab > (+) "Script or add-in from device"
     > choose the BuildR5Assembly folder > select it > Run.
  3. A new design opens with named components. File > Save gives you the .f3d.

FRAME: the parts files and BoxTurtle.step use the V1 frame (lane fronts toward +Y). The enclosure STEP holds the
BoxTurtle turned 180 deg about Z (lane fronts toward -Y, the door side). The script turns the V1 unit and every R5
component by 180 deg about the vertical axis through X 150, Y 120 mm so all three line up (V1 triggers then sit
exactly on the enclosure file's own triggers). It also hides the enclosure file's simplified BoxTurtle copy and the
bottom panels, so you can see the hoods from below.

COMPONENTS AND BODIES (mm)
  BoxTurtle V1 (ArmoredTurtle)                     full V1 unit: chassis, lanes, electronics, front skirt
  BoxTurtle Enclosure BTE V1.0                     official enclosure (carries its own simplified BoxTurtle copy:
                                                   hide its "Lanes"/"Extrusions" if they double up)
  R5 Lane L1..L4                                   per lane, L1 = left end standing at the door (AFC side):
     BT-H20 hood L<n> (ABS)                        each lane has its own hood: L1 steps round the AFC drivers,
                                                   L2/L3 are notched under the enclosure skirt mount, L4 is standard
     BT-H21 lead grommet half +Y / -Y (TPU)        orange, in the lead port (1.4 mm channels shown)
     BT-H22 PTFE grommet A / B (TPU)               orange, in the PTFE port
     BT-H24 post washer (TPU)                      orange, under the M3x20 head in the post
     EPDM 3x3 rim strip, compressed (marker)       black, shows where the 3x3 strip sits (3x1 step strips not drawn)
     EPDM 3x1 strip under the front seam (L/R)    black: 3x1 EPDM under the tray front edge, either side of the window
     EPDM ... plug / patch                         black: 3x3 plug in the rib notch, 3x1 upright patches on the seam ends,
                                                   and on L1 two 3x3 plugs over the retainer flange edges
  R5 Rim gauge BT-H20G (fits lane L4; hidden)     turn on to compare with the hood

MANUAL ALTERNATIVE (if the script won't run)
  File > Open BoxTurtle.step. Insert > Insert into Current Design: BTE V1.0.step at the origin.
  Insert > Insert Mesh for each STL in parts/: units mm, do NOT centre it; then apply the 180 deg turn below.

NOTES
  * The STL bodies are meshes. To edit one as a solid: select it > Mesh > Modify > Convert Mesh
    (Prismatic works well; these parts are mostly flat faces).
  * Lane names L1..L4 are left to right standing at the enclosure door. In the V1 STEP's own numbering that is lane 4..1.
  * Manual alternative: also apply the 180 deg turn (Move/Copy, rotate about Z through X 150, Y 120) to BoxTurtle.step
    and to every inserted mesh.
  * Built by revisions/R5/tools/fusion_kit.py; the script was written without access to Fusion and is untested.
