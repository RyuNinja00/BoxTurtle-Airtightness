"""Generate and validate a rectangular CAD coupon with a through-hole."""
from pathlib import Path
from struct import unpack_from

import cadquery as cq
import matplotlib
import trimesh
from OCP.BRepExtrema import BRepExtrema_DistShapeShape

matplotlib.use("Agg")
import matplotlib.pyplot as plt
from matplotlib.patches import Circle, Rectangle

output = Path(__file__).resolve().parent
blank = cq.Workplane("XY").box(40, 30, 8).val()
hole = cq.Solid.makeCylinder(4, 8, cq.Vector(0, 0, -4))
coupon = blank.cut(hole)
assert coupon.isValid() and len(coupon.Solids()) == 1
assert abs(blank.intersect(hole).Volume() - hole.Volume()) < 1e-6
assert coupon.intersect(hole).Volume() < 1e-6
probe = cq.Solid.makeBox(1, 1, 1, cq.Vector(22, 0, 0))
distance = BRepExtrema_DistShapeShape(coupon.wrapped, probe.wrapped)
assert distance.IsDone() and abs(distance.Value() - 2) < 1e-6
cq.exporters.export(coupon, str(output / "coupon.step"))
cq.exporters.export(coupon, str(output / "coupon.stl"), tolerance=0.02, angularTolerance=0.1)
restored = cq.importers.importStep(str(output / "coupon.step")).val()
bounds = restored.BoundingBox()
assert restored.isValid() and len(restored.Solids()) == 1
assert abs(restored.Volume() - coupon.Volume()) < 1e-6
assert all(abs(a - b) < 1e-6 for a, b in zip((bounds.xlen, bounds.ylen, bounds.zlen), (40, 30, 8)))
data = (output / "coupon.stl").read_bytes()
assert len(data) == 84 + 50 * unpack_from("<I", data, 80)[0]
mesh = trimesh.load_mesh(output / "coupon.stl")
assert mesh.is_watertight and mesh.is_winding_consistent
assert abs(mesh.volume - coupon.Volume()) < 1
fig, ax = plt.subplots(figsize=(6, 4), layout="constrained")
ax.add_patch(Rectangle((-20, -15), 40, 30, facecolor="#9bcbe5", edgecolor="#19364b"))
ax.add_patch(Circle((0, 0), 4, facecolor="white", edgecolor="#19364b"))
ax.set(xlim=(-24, 24), ylim=(-19, 19), aspect="equal", xlabel="X (mm)", ylabel="Y (mm)",
       title="40 × 30 × 8 mm coupon · Ø8 mm through-hole")
fig.savefig(output / "coupon.png", dpi=160)
print(f"STEP volume: {restored.Volume():.3f} mm³. STL facets: {len(mesh.faces)}. Probe clearance: {distance.Value():.3f} mm.")
