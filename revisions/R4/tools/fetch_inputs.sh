#!/usr/bin/env bash
# Fetch the V1 reference inputs into $R4_BUILD (default <repo>/build/r4). Needs git and network access.
set -euo pipefail
HERE="$(cd "$(dirname "$0")" && pwd)"; REPO="$(cd "$HERE/../../.." && pwd)"
BUILD="${R4_BUILD:-$REPO/build/r4}"; mkdir -p "$BUILD/v1stl" "$BUILD/v1step"
UP="$BUILD/upstream-boxturtle"
if [ ! -d "$UP/.git" ]; then GIT_LFS_SKIP_SMUDGE=1 git clone -q --filter=blob:none --no-checkout https://github.com/ArmoredTurtle/BoxTurtle "$UP"; fi
git -C "$UP" fetch -q --filter=blob:none origin 3ea3410 2>/dev/null || true
for f in "STLs/Base_Build/Spooler/trigger_x4.stl" "STLs/Base_Build/Spooler/frame_left_x4.stl" "STLs/Base_Build/Spooler/frame_right_x4.stl" \
         "STLs/Base_Build/Spooler/motor_mount_x4.stl" "STLs/Base_Build/[a]_feed_trigger_retainer_x4.stl" "STLs/Base_Build/tray_plain_x4.stl" \
         "STLs/Base_Build/Spooler/gearbox_cover_x4.stl"; do
  n=$(basename "$f" | tr -d '[]'); git -C "$UP" show "3ea3410:$f" > "$BUILD/v1stl/$n"
done
[ -f "$BUILD/v1step/Cad/BoxTurtle.step" ] || unzip -q -o "$REPO/upstream/BoxTurtle_V1_Cad.zip" -d "$BUILD/v1step"
python3 -I "$HERE/bigstep.py" "$BUILD/v1step/Cad/BoxTurtle.step"
python3 -I "$HERE/name_index.py"
