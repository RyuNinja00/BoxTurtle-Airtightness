#!/usr/bin/env bash
# Refined BT-S10 (lofted, chamfered) for 0.4 and 0.6 mm TRUE arm clearance. Needs blade_vol_c2.pkl (build_variants.sh).
set -euo pipefail; cd "$(dirname "$0")"
BLADE_TAG=_c2 ARM_CLEAR=0.4 python3 -I refine_blade.py
BLADE_TAG=_c3 ARM_CLEAR=0.6 python3 -I refine_blade.py
for t in _c2 _c3; do BLADE_TAG=$t XSTEP=0.1 python3 -I check_refined.py; done
python3 -I score_refined.py
