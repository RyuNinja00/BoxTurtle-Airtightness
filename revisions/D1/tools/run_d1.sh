#!/usr/bin/env bash
# Rebuild and re-check the D1 desiccant cartridges from scratch (about 3 min).
# Needs: git, unzip, python3 with cadquery (cadquery-ocp < 8), trimesh, rtree, scipy, opencv-python, matplotlib.
# D1_BUILD (default <repo>/build/d1) holds the enclosure download and the meshed STEP cache; nothing there is committed.
# Writes into revisions/D1 (STLs, cad/, figures/, d1_build.json, validation.json) and print/4_desiccant/.
set -euo pipefail
HERE="$(cd "$(dirname "$0")" && pwd)"; REPO="$(cd "$HERE/../../.." && pwd)"
BUILD="${D1_BUILD:-$REPO/build/d1}"; mkdir -p "$BUILD"
BTE="$BUILD/BoxTurtle-Enclosure"; PIN=b01329d3e5c6e80ee029c4fc92c5b8ccdb97d328
if [ ! -d "$BTE/.git" ]; then git clone -q --filter=blob:none --no-checkout https://github.com/ArmoredTurtle/BoxTurtle-Enclosure "$BTE"; fi
git -C "$BTE" fetch -q origin "$PIN" 2>/dev/null || true
git -C "$BTE" show "$PIN:CAD.zip" > "$BUILD/CAD.zip"
echo "752a3a597080ca40fe50b8f8d39b054863de4039741957f3c8d46f531aaed3e8  $BUILD/CAD.zip" | sha256sum -c -
[ -f "$BUILD/CAD/BTE V1.0.step" ] || unzip -q -o "$BUILD/CAD.zip" -d "$BUILD"
[ -f "$BUILD/bte_parts.pkl" ] || python3 -I "$HERE/bte_mesh.py" "$BUILD/CAD/BTE V1.0.step" "$BUILD/bte_parts.pkl" > "$BUILD/bte_parts.txt"
python3 -I "$HERE/build_d1.py"
python3 -I "$HERE/figs_d1.py" "$HERE/.."
python3 -I "$HERE/check_d1.py" "$BUILD/bte_parts.pkl" "$HERE/.."
python3 -I "$HERE/make_kit_d1.py" > /dev/null
rm -rf "$HERE/__pycache__"
echo "D1 rebuilt and checked: revisions/D1/validation.json"
