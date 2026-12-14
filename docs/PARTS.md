# Current parts and tentative BOM
Current R5 and R4 parts first, then the historical R2+R3 list. **Only R5 rim gauges have been printed so far; no hood or seal has been fitted.** Per the [2026-12-06 review](REVIEW-2026-12-06.md), the R2 hood/gasket set is on hold: it has no PTFE pass-through, its gaskets were cut from the printed tray rather than the moulded one, and it has no compliant compression. Do not buy four-lane hardware. Quantities are planning values only.

| Part | Status | Per lane / system |
|---|---|---|
| **BT-D01 D1 desiccant cartridge, ABS/ASA** (meshed, 84 × 64 × 50 mm body, 170.6 cm³ inside, 1.4 mm slots; hangs from the rear top extrusion behind each lane) | **Modeled, CAD-checked against the enclosure STEP; not printed** ([D1](../revisions/D1/README.md), `print/4_desiccant/`) | 1 / 4 |
| **BT-D02 D1 cartridge rail, ABS/ASA** (U-channel on the rear top extrusion's front slot, 2 × M3x8 BHCS + M3 roll-in T-nuts) | Modeled; check the slot is free on the real enclosure | 1 / 4 |
| **BT-D03 D1 refill cap, ABS/ASA** (snap-in plug) | Modeled | 1 / 4 |
| **BT-D01T D1 slot test cup** (bead retention) | Print first | 1 |
| **BT-H20G R5 rim gauge, PLA** (LDO cut, final: wall band on the cross-rib with the jog around the three holes, insert bosses in the wall, lowered tongue, 9.1 cm³) | Test fit under L4 before the hoods (earlier versions printed and fitted; this one assumed to fit). Screw it into L4's inserts to check the rim on the real LDO tray ([R5](../revisions/R5/README.md#current-design-ldo-moulded-tray-2026-12-12)) | 1 (one lane) |
| **BT-H20 R5 lane trigger hoods L1–L4, ABS/ASA** (LDO cut; one per lane, door view left to right; 89.3 × 59 × 28.2 mm, 19.9 cm³; L1 needs the AFC-Lite board moved out from under it, which the owner is doing) | **Ready to print** (`print/2_hoods_ABS/`); CAD-checked per lane; the final gauge is assumed to fit | 1 of each |
| **BT-H21 R5 lead grommet half, TPU** (5 channels; 1.2 / 1.4 / 1.6 mm wire sizes) | Modeled; pick the size from the wire OD | 2 / 8 |
| **BT-H22 R5 PTFE grommet halves A + B, TPU** (3.9 mm bore) | Modeled | 1 pair / 4 pairs |
| ~~BT-H24 R5 post washer, TPU~~ | Dropped with the LDO re-cut (no retainer post) | 0 |
| M3x20 ISO 4762 | R5 LDO cut: up through the hood bosses into the tray's own heat-set inserts (2 per lane) | 2 / 8 |
| EPDM sponge strip, 3 mm wide × 3 mm (owner has it) | R5 rim tops, about 0.31 m per lane, plus a second layer on the tongue tops (about 55 mm per lane) | ~1.5 m |
| EPDM sponge strip, 3 mm wide × 1 mm (owner has it) | R5 tongue step faces (required, about 20 mm per lane), two 3.5 mm mount-corner pieces on L2 and on L3 | ~0.15 m |
| Non-hardening putty (butyl/duct-seal) | R4 wire slot, about 0.4 cm³ per lane. R5 uses EPDM pieces instead (fallback only) | ~2 cm³ (R4) |
| **BT-S10 R4 saddle blade, ABS** (0.4 / 0.6 mm true arm clearance, chamfered) | **Modeled; fallback if the R5 hood can't be used** ([R4](../revisions/R4/README.md)); not needed with BT-H20 | 1 / 4 |
| BT-S01 R2 hood, ABS | Modeled; on hold (PTFE tube trapped, review §2.1) | 1 / 4 |
| BT-S01 R2 contour left/right and front TPU | Modeled to printed tray; likely wrong for moulded tray | 1 each / 4 each |
| BT-S03 split TPU wire seals | 1.2, 1.6, 2.0, 2.4 mm nominal bores | 1 matched pair / 4 pairs |
| BT-S08 R2 rail bracket ABS | Modeled | 2 / 8 |
| BT-S08 shims 0.5, 1, 1.5 mm | As needed | Measure |
| M4 rail screw + compatible roll-in T-nut | Tentative, length/slot fit unverified | 2 each / 8 each |
| M3 insert + screw | Tentative, boss pilot 4 mm x 5 mm; verify exact hardware | 2 each / 8 each |
| BT-S05 rail plugs | R3 loose, nominal, compression | Confirm actual communicating slots |
| BT-S09 caps | R3 7.8/8.0/8.2 mm tip ID or 3.8/4.0/4.2 mm PTFE ID; low value (~1% of estimated leak) | Up to 4 inactive lanes |
| BT-S02 seam gasket | Deferred unless leak persists outside hood | TBD |
| BT-S04 extruder gasket | Not needed for reference blind bores; verify molded tray | TBD |
| BT-S06 dryer duct gaskets | Not modeled | 2 per dryer |
| BT-S07 door corners | Not modeled | Measure |

Print one lane only for first fit. R2 hood 59 x 64.7 x 41 mm including bosses (35 mm R0 body); bracket 14 x 15 x 33.5 mm. See revision README for print orientations and material restrictions. No functional operation with unsecured or unvalidated hood. Caps must be removed before lane loading.

## Phase 0 measurement kit (proposed, not purchased)
| Item | Purpose |
|---|---|
| Two digital RH/T sensors with logging (SHT3x/SHT4x class; check Klipper/AFC support or use an ESP32) | Inside and room readings at the same time; resolves below 10% RH |
| 0.01 g scale | Weigh sieves: regeneration check and ingress in g/day |
| Aquarium air pump and incense or smoke source | Slight positive pressure for the leak-localisation smoke test (powered off) |
| Removable tape, putty, plastic film | Temporary one-path-at-a-time seal tests |
