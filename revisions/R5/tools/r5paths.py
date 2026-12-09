"""Shared paths for R5. R5 reuses the R4 geometry pipeline (STEP parser, aligned STLs).
Env: R4_BUILD (R4 caches, default <repo>/build/r4), R5_BUILD (default <repo>/build/r5)."""
import os, sys, pathlib
TOOLS = pathlib.Path(__file__).resolve().parent
REPO = TOOLS.parents[2]
R4TOOLS = REPO / 'revisions' / 'R4' / 'tools'
os.environ.setdefault('R4_BUILD', str(REPO / 'build' / 'r4'))
R4BUILD = pathlib.Path(os.environ['R4_BUILD']).resolve()
BUILD = pathlib.Path(os.environ.get('R5_BUILD', REPO / 'build' / 'r5')).resolve()
BUILD.mkdir(parents=True, exist_ok=True)
for p in (str(TOOLS), str(R4TOOLS)):
    if p not in sys.path: sys.path.insert(0, p)
import paths as _r4paths  # noqa: E402  (sets up R4 imports; chdirs to R4 build)
os.chdir(BUILD)
