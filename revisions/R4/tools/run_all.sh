#!/usr/bin/env bash
# Full R4 pipeline. Run fetch_inputs.sh first. Outputs go to $R4_BUILD (default <repo>/build/r4).
set -euo pipefail
cd "$(dirname "$0")"
python3 -I run_align.py           # meshes -> aligned.pkl
python3 -I motion.py              # trigger travel vs STL parts only
python3 -I extra.py               # lightbox, LED, depressor ... from V1 STEP -> extra_faces.pkl
python3 -I connect2.py            # voxel stack (static_stack.npy) + connectivity
python3 -I travel.py              # trigger travel vs all parts -> travel.json
python3 -I cutloc.py              # min-cut location, baseline
python3 -I ideal.py               # swept arm (swept.pkl) + ideal-filler bound
python3 -I candidates.py          # wedge / wire-slot putty candidates (cand.pkl)
python3 -I profile.py             # side-plane profiles (yz.pkl)
python3 -I blade_build.py         # BT-S10 voxel model + clearance check
python3 -I export_blade.py        # STL export + mesh check
python3 -I evalblade.py           # min-cut with blade / putty
./build_variants.sh               # BT-S10 saddle variants 0.4/0.6/0.8 mm
./build_refined.sh                # refined lofted + chamfered BT-S10 (0.4 / 0.6 mm), checks, scores
