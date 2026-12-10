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

COMPONENTS AND BODIES (all in mm, one shared frame; X across lanes, Y toward the front skirt, Z up)
  BoxTurtle V1 (ArmoredTurtle)                     full V1 unit: chassis, lanes, electronics, front skirt
  BoxTurtle Enclosure BTE V1.0                     official enclosure (carries its own simplified BoxTurtle copy:
                                                   hide its "Lanes"/"Extrusions" if they double up)
  R5 Lane 1..4                                     per lane:
     BT-H20 hood (ABS)                             blue; lane 4 is the no-jack version
     BT-H21 lead grommet half +Y / -Y (TPU)        orange, in the lead port (1.4 mm channels shown)
     BT-H22 PTFE grommet A / B (TPU)               orange, in the PTFE port
     BT-H24 post washer (TPU)                      orange, under the M3x20 head in the post
     EPDM 3x3 rim strip, compressed (marker)       black, shows where the 3x3 strip sits (3x1 step strips not drawn)
     marker: putty rib notch / seam end L / R      red boxes = where the three putty dabs go
     marker: foil tape front seam                  grey = foil strip under the tray front edge
  R5 Rim gauge BT-H20G (lane 1, hidden)            turn on to compare with the hood

MANUAL ALTERNATIVE (if the script won't run)
  File > Open BoxTurtle.step. Insert > Insert into Current Design: BTE V1.0.step at the origin.
  Insert > Insert Mesh for each STL in parts/: units mm, do NOT centre or move it (the coordinates are already right).

NOTES
  * The STL bodies are meshes. To edit one as a solid: select it > Mesh > Modify > Convert Mesh
    (Prismatic works well; these parts are mostly flat faces).
  * Lane numbering: Lane 1 = X -30..60 ... Lane 4 = X 240..330, as in the V1 CAD.
  * The enclosure STEP's front skirt has a 3010 fan behind it at X -20..10 (lane 1 front-left); the V1 STEP puts
    that fan at the rear. If your build has a fan there, the lane-1 hood's front-left corner collides with it.
  * Built by revisions/R5/tools/fusion_kit.py; the script was written without access to Fusion and is untested.
