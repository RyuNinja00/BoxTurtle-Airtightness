"""Shared paths for the R4 analysis pipeline. Override BUILD with env R4_BUILD."""
import os, sys, pathlib
TOOLS = pathlib.Path(__file__).resolve().parent
REPO = TOOLS.parents[2]
BUILD = pathlib.Path(os.environ.get('R4_BUILD', REPO / 'build' / 'r4')).resolve()
V1STL = BUILD / 'v1stl'
V1STEP = BUILD / 'v1step'
BUILD.mkdir(parents=True, exist_ok=True)
for p in (str(TOOLS), str(REPO / 'analysis')):
    if p not in sys.path: sys.path.insert(0, p)
os.chdir(BUILD)
