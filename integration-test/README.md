# Cloud CAD integration test

This 40 × 30 × 8 mm coupon with an 8 mm through-hole exercises CAD generation and GitHub transfer. It is independent of the BoxTurtle retrofit. Run `python generate.py` with the environment's CadQuery, Trimesh and Matplotlib installed.

The script checks the Boolean operation, zero residual interference, 2 mm probe clearance, STEP validity and dimensions, binary STL encoding, mesh watertightness and winding. The PNG shows the top view. The ZIP includes the source, documentation and exports. Verify the six deliverables with `sha256sum -c SHA256SUMS`.
