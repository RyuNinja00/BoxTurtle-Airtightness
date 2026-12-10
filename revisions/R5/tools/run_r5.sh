#!/usr/bin/env bash
# R5 pipeline (BT-H20 lane trigger hood). Needs the R4 inputs/caches: run ../../R4/tools/fetch_inputs.sh, then
# R4's run_align.py and extra.py (or run_all.sh). Outputs go to $R5_BUILD (default <repo>/build/r5).
set -euo pipefail
cd "$(dirname "$0")"
python3 -I underparts.py                        # STEP parts below the tray + lane-1 PTFE solid
python3 -I geom5.py                             # tray-underside ceiling map, obstacle stacks, PTFE centreline
python3 -I stack5.py                            # 0.25 mm stack for the leak trace
python3 -I hood5.py                             # BT-H20 heightfield -> STL (assembly + print), mesh check; hood_hf_0.5.npz
HOOD_JACKS=none HOOD_TAG=_nojacks python3 -I hood5.py
HOOD_GAUGE=1 python3 -I hood5.py                # BT-H20G rim gauge (rim band only)
python3 -I grommets5.py                         # TPU grommets BT-H21/H22 and washer BT-H24
python3 -I check5.py                            # fit clearances + leak trace -> check5.json
python3 -I figs5.py                             # figures
python3 -I fusion_kit.py                        # Fusion 360 kit (parts in the assembly frame + build script)
