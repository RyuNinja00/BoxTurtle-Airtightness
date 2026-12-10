# R5 Fusion 360 design

`Box_Turtle_AirTight.f3d` is the owner's saved Fusion 360 design (version 2, 2026-12-09). To open it in Fusion: File > Open > Open from my computer.

It contains:

- The BoxTurtle V1 and the BoxTurtle Enclosure (BTE V1.0), both from ArmoredTurtle under GPL-3.0 (see [research/SOURCES.md](../../../research/SOURCES.md)).
  - The BoxTurtle is turned 180° to match the enclosure.
  - Its own feet are hidden, because the enclosure's corner covers carry the feet.
  - A duplicate panel body was removed by hand.
- The R5 parts for lanes L1–L4 (door view): hood BT-H20, TPU grommets and washer, and the EPDM seal pieces. The rim gauge BT-H20G is hidden.

The file is about 83 MB. To rebuild the design from the STEP files instead, use `tools/fusion/BuildR5Assembly.py`.
