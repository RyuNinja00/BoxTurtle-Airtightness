#!/usr/bin/env bash
# R5 pipeline (BT-H20 lane trigger hoods). Needs:
#   R4_BUILD  - R4 caches for the V1 STEP (run ../../R4/tools/fetch_inputs.sh, then R4 run_align.py and extra.py)
#   BTE_BUILD - a bigstep.py cache of 'BTE V1.0.step' (ArmoredTurtle/BoxTurtle-Enclosure CAD.zip), for the skirt mounts
# TRAY_MODEL=ldo (default) cuts to the LDO moulded tray model in geom5.LDO; TRAY_MODEL=printed gives the original
# printed-tray geometry (the hood parameters are the LDO cut's either way; the archived printed-tray cut is in git history).
# Outputs go to $R5_BUILD (default <repo>/build/r5). Lanes use the V1 index R5_LANE=1..4; files are named by the
# door-view lane L1..L4 (left to right standing at the enclosure door; L = 5 - R5_LANE).
set -euo pipefail
cd "$(dirname "$0")"
python3 -I underparts.py                                   # STEP parts below the tray + lane-1 PTFE solid
python3 -I extras5.py v1                                   # lane-specific V1 parts (AFC-Lite board + drivers)
R4_BUILD="$BTE_BUILD" python3 -I extras5.py bte            # enclosure skirt mounts (turned into the V1 frame)
for L in 1 2 3 4; do
  export R5_LANE=$L
  python3 -I geom5.py                                      # ceiling map, obstacle stacks, PTFE centreline
  python3 -I stack5.py                                     # 0.25 mm stack for the leak trace
  python3 -I hood5.py                                      # BT-H20_L<door> heightfield -> STL, mesh check
done
export R5_LANE=1
HOOD_GAUGE=1 python3 -I hood5.py                           # BT-H20G rim gauge (fits lane L4 = V1 lane 1)
python3 -I grommets5.py                                    # TPU grommets BT-H21/H22 (and BT-H24, unused since the LDO cut)
for L in 1 2 3 4; do R5_LANE=$L python3 -I check5.py; R5_LANE=$L python3 -I figs5.py; done
python3 -I fusion_kit.py                                   # Fusion 360 kit (parts in place + build script)
python3 -I validate5.py                                    # validation.json (checks, mesh reports, STL reimport)
