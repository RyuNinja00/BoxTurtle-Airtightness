#!/usr/bin/env bash
# Build BT-S10 saddle blades with 0.4 / 0.6 / 0.8 mm arm clearance, export, check and score them (after run_all.sh).
set -euo pipefail; cd "$(dirname "$0")"
for c in 2 3 4; do
  BLADE_CLEAR_PX=$c BLADE_SADDLE=1 BLADE_OUT=blade_vol_c$c.pkl python3 -I blade_build.py
  BLADE_OUT=blade_vol_c$c.pkl BLADE_TAG=_c$c python3 -I export_blade.py
  BLADE_TAG=_c$c python3 -I check_blade.py
done
python3 -I score_variants.py
