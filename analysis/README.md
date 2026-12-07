# Analysis scripts

Run from the repository root with stock Python 3 (plus numpy and matplotlib where noted). CadQuery is not required.

| Script | Purpose |
|---|---|
| `humidity_model.py` | Recomputes the humidity log and the leak and desiccant ratio estimates used in `docs/REVIEW-2026-12-06.md` (stdlib only) |
| `filament_path_vs_r2_hood.py` | Draws the R2 hood against the lane filament path from CAD bounding boxes; writes `docs/review/R2_hood_vs_filament_path.png` |
| `steppts.py` | Helpers: STEP vertex extraction and a dependency-light STL watertightness, extent and volume check |

All outputs are planning estimates. See each script's docstring for assumptions.
