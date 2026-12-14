"""Build the D1 desiccant cartridge (BT-D01), its rail (BT-D02) and refill cap (BT-D03) with CadQuery.

Usage:  python3 -I build_d1.py [OUT_DIR]      (default: ../ next to this tools folder)
Writes:
  cad/D1_assembly_BTE_L1.step         L1 cartridge, rail and cap in the enclosure STEP frame (L2..L4: +90 mm in X each)
  cad/BT-D0x_*_print.step             each part in print orientation
  BT-D0x_*_print.stl                  binary STL, print orientation, on the bed
  BT-D0x_*_assembly_L1.stl            L1 placement in the enclosure frame (others: +90 mm in X per lane)
  BT-D01T_slot_test_cup_print.stl     bead-retention test cup with the same slots
  d1_build.json                       volumes, sizes, slot counts
Parts are modelled in a local frame (u, v, w) = (enclosure Y, enclosure Z, length); enclosure X = lane + X_OFF - L/2 + w.
"""
import sys, os, json, math
import cadquery as cq
from cadquery import Vector, Location
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import d1params as P

HERE = os.path.dirname(os.path.abspath(__file__))
OUT = os.path.abspath(sys.argv[1]) if len(sys.argv) > 1 else os.path.dirname(HERE)


def poly_solid(pts, w0, w1):
    """Prism from a (u, v) polygon, extruded along w from w0 to w1."""
    return cq.Workplane('XY').workplane(offset=w0).polyline(pts).close().extrude(w1 - w0).val()


# ---------------- cartridge profile ----------------
def floor_path(n=40):
    """Outer floor from back (YB) to front (YF): flat at ZB_MIN, then the spool-clearance arc."""
    ys = [P.YB - (P.YB - P.YF) * i / n for i in range(n + 1)]
    pts = [(y, P.zb(y)) for y in ys]
    out = [pts[0]]                      # drop collinear points on the flat part
    for a, b, c in zip(pts, pts[1:], pts[2:]):
        if abs((b[1] - a[1]) * (c[0] - b[0]) - (c[1] - b[1]) * (b[0] - a[0])) > 1e-6:
            out.append(b)
    out.append(pts[-1])
    return out


def outer_profile():
    fl = floor_path()
    return [(P.YF, P.ZT), (P.YB, P.ZT)] + fl  # back top, then down the back, along the floor to the front


def offset_poly(pts, d):
    w = cq.Workplane('XY').polyline(pts).close().val()
    o = w.offset2D(-d, 'intersection')[0]
    return o


def cartridge():
    prof = outer_profile()
    body = poly_solid(prof, 0, P.L)
    inner_w = offset_poly(prof, P.WALL)
    inner = cq.Solid.extrudeLinear(inner_w, [], Vector(0, 0, P.L + 1 - P.WALL)).moved(Location(Vector(0, 0, P.WALL)))
    body = body.cut(inner)
    # front finger lip, back pad rib
    d, z0 = P.LIP
    body = body.fuse(poly_solid([(P.YF - d, z0), (P.YF + 0.5, z0), (P.YF + 0.5, P.ZT), (P.YF - d, P.ZT)], 0, P.L))
    pz0, pz1, ph = P.PAD
    body = body.fuse(poly_solid([(P.YB - 0.5, pz0), (P.YB + ph, pz0 + 1), (P.YB + ph, pz1 - 1), (P.YB - 0.5, pz1)], 0, P.L))
    # hanger arms
    r0, r1 = P.RISER_Y; b0, b1 = P.BRIDGE_Z; t0, t1 = P.TAB_Y
    arm = [(r0, P.ZT - 0.5), (r1, P.ZT - 0.5), (r1, b0), (t0, b0), (t0, P.TAB_Z0), (t1, P.TAB_Z0), (t1, b1), (r0, b1)]
    body = body.fuse(poly_solid(arm, 0, P.ARM_W))
    top_arm = poly_solid(arm, P.L - P.ARM_W - (b1 - P.ZT) - 1, P.L)
    # 45 deg underside so the top-end arm prints without support: keep v - ZT <= w - w45
    w45 = P.L - P.ARM_W - (b1 - P.ZT) - 1
    body = body.fuse(top_arm.cut(_gusset_cutter(w45, b1)))
    # snap window in the top wall near the open end
    sw0 = P.L - P.SNAP_W0 - P.SNAP_LEN_W
    ymid = (P.YF + P.RISER_Y[0]) / 2
    win = cq.Solid.makeBox(P.SNAP_SPAN, P.WALL + 2, P.SNAP_LEN_W, Vector(ymid - P.SNAP_SPAN / 2, P.ZT - P.WALL - 1, sw0))
    body = body.cut(win)
    body, nslots = cut_slots(body, prof)
    return body.clean(), nslots, ymid


def _gusset_cutter(w45, top):
    """Solid removing v > ZT + (w - w45) for w in [w45, L]: a prism along u over the (w, v) triangle region."""
    u0, u1 = P.RISER_Y[0] - 2, P.TAB_Y[1] + 2
    wl = P.L + 1
    pts_wv = [(w45, P.ZT - 0.5), (wl, P.ZT - 0.5 + (wl - w45)), (wl, 400), (w45 - 1, 400), (w45 - 1, P.ZT - 0.5)]
    faces = []
    # build as a polygon in the (w, v) plane at u0, extrude along +u
    vs = [Vector(u0, v, w) for (w, v) in pts_wv]
    wire = cq.Wire.makePolygon(vs, close=True)
    return cq.Solid.extrudeLinear(wire, [], Vector(u1 - u0, 0, 0))


def cut_slots(body, prof):
    """Through-slots in the top, front and floor walls: SLOT_W across, SLOT_LEN along the length."""
    walls = []
    # top wall: front to back, skipping the arm riser zone and the snap window band handled by row range
    walls.append([(P.YF, P.ZT), (P.YB, P.ZT)])
    walls.append([(P.YF, P.zb(P.YF)), (P.YF, P.ZT)])   # front wall, bottom to top
    fl = floor_path()
    walls.append(fl)                                  # floor, back to front
    tools = []
    rows = [P.SLOT_W0 + i * (P.SLOT_LEN + P.SLOT_BAR) for i in range(P.SLOT_ROWS)]
    pitch = P.SLOT_W + P.SLOT_RIB
    skip_u = (P.RISER_Y[0] - 2.5, P.RISER_Y[1] + 2.5)
    for path in walls:
        segl = [math.dist(a, b) for a, b in zip(path, path[1:])]
        tot = sum(segl)
        n = int((tot - 2 * P.SLOT_EDGE - P.SLOT_W) // pitch) + 1
        s0 = (tot - (n - 1) * pitch) / 2
        for i in range(n):
            s = s0 + i * pitch
            k, acc = 0, 0.0
            while k < len(segl) - 1 and acc + segl[k] < s:
                acc += segl[k]; k += 1
            a, b = path[k], path[k + 1]
            t = ((b[0] - a[0]) / segl[k], (b[1] - a[1]) / segl[k])
            f = (s - acc) / segl[k]
            p = (a[0] + f * (b[0] - a[0]), a[1] + f * (b[1] - a[1]))
            if path is walls[0] and skip_u[0] < p[0] < skip_u[1]:
                continue
            nrm = (-t[1], t[0])
            ang = math.degrees(math.atan2(t[1], t[0]))
            for w0 in rows:
                bx = cq.Solid.makeBox(P.SLOT_W, 3 * P.WALL + 2, P.SLOT_LEN, Vector(-P.SLOT_W / 2, -(3 * P.WALL + 2) / 2, 0))
                bx = bx.rotate(Vector(0, 0, 0), Vector(0, 0, 1), ang).moved(Location(Vector(p[0], p[1], w0)))
                tools.append(bx)
    comp = cq.Compound.makeCompound(tools)
    return body.cut(comp), len(tools)


# ---------------- rail ----------------
def rail():
    p0, p1 = P.RAIL_PLATE_Y; z0, z1 = P.RAIL_Z; l0, l1 = P.RAIL_LIP_Y
    pts = [(l0, z0), (p1, z0), (p1, z1), (p0, z1), (p0, P.RAIL_FLOOR_Z), (l1, P.RAIL_FLOOR_Z), (l1, P.RAIL_LIP_TOP), (l0, P.RAIL_LIP_TOP)]
    r = poly_solid(pts, 0, P.L)
    for dx in (-P.RAIL_HOLE_X, P.RAIL_HOLE_X):
        w = P.L / 2 + dx
        hole = cq.Solid.makeCylinder(P.RAIL_HOLE_D / 2, 20, Vector(p0 - 5, P.SLOT_Z, w), Vector(1, 0, 0))
        cb = cq.Solid.makeCylinder(P.RAIL_CB_D / 2, P.RAIL_CB_DEPTH + 5, Vector(p0 - 5, P.SLOT_Z, w), Vector(1, 0, 0))
        r = r.cut(hole).cut(cb)
    # small lead-in chamfer on the lip top (front edge) is left out; the tab finds the channel by the plate stop
    return r.clean()


# ---------------- cap ----------------
def cap(ymid):
    prof = outer_profile()
    plug_w = offset_poly(prof, P.WALL + P.CAP_CLEAR)
    plug = cq.Solid.extrudeLinear(plug_w, [], Vector(0, 0, P.CAP_PLUG)).moved(Location(Vector(0, 0, P.L - P.CAP_PLUG)))
    # hollow the plug (2 mm skin) so the cap stays light and flexes a little
    core_w = offset_poly(prof, P.WALL + P.CAP_CLEAR + 2.0)
    core = cq.Solid.extrudeLinear(core_w, [], Vector(0, 0, P.CAP_PLUG - 1.6)).moved(Location(Vector(0, 0, P.L - P.CAP_PLUG)))
    plug = plug.cut(core)
    flange = poly_solid(prof, P.L, P.L + P.CAP_FLANGE)
    c = plug.fuse(flange)
    # snap bump on the plug's top face, a ramp toward the closed end so it slides in and catches the window
    sw0 = P.L - P.SNAP_W0 - P.SNAP_LEN_W
    ztop = P.ZT - P.WALL - P.CAP_CLEAR
    span = P.SNAP_SPAN - 4
    vs = [Vector(ymid - span / 2, ztop, sw0 - 0.6), Vector(ymid - span / 2, ztop + P.SNAP_H, sw0 + P.SNAP_LEN_W - 0.6),
          Vector(ymid - span / 2, ztop, sw0 + P.SNAP_LEN_W - 0.3)]
    tri = cq.Solid.extrudeLinear(cq.Wire.makePolygon(vs, close=True), [], Vector(span, 0, 0))
    c = c.fuse(tri)
    # pry notch in the flange at the front lip
    notch = cq.Solid.makeBox(10, 3, P.CAP_FLANGE + 1, Vector((P.YF + P.YB) / 2 - 5, P.ZT - 1.5, P.L - 0.5))
    c = c.cut(notch)
    return c.clean()


# ---------------- slot test cup ----------------
def slot_cup():
    """24 x 24 x 22 cup whose four walls carry the cartridge's slot pattern, printed the same way (slots vertical).
    Pour in a spoonful of your beads and shake it: none should come out."""
    a, h = 24.0, 22.0
    cup = cq.Solid.makeBox(a, a, h).cut(cq.Solid.makeBox(a - 2 * P.WALL, a - 2 * P.WALL, h, Vector(P.WALL, P.WALL, P.WALL)))
    pitch = P.SLOT_W + P.SLOT_RIB
    n = int((a - 2 * P.SLOT_EDGE - P.SLOT_W) // pitch) + 1
    s0 = (a - (n - 1) * pitch) / 2
    tools = []
    for row in (3.0, 3.0 + P.SLOT_LEN + P.SLOT_BAR):
        for i in range(n):
            t = s0 + i * pitch
            tools.append(cq.Solid.makeBox(P.SLOT_W, a + 2, P.SLOT_LEN, Vector(t - P.SLOT_W / 2, -1, row)))
            tools.append(cq.Solid.makeBox(a + 2, P.SLOT_W, P.SLOT_LEN, Vector(-1, t - P.SLOT_W / 2, row)))
    return cup.cut(cq.Compound.makeCompound(tools)).clean()


# ---------------- placement ----------------
def to_enclosure(shape, lane_x):
    """local (u, v, w) -> enclosure (X, Y, Z) = (lane - L/2 + w, u, v). Cyclic permutation = proper rotation."""
    return cyc(shape).moved(Location(Vector(lane_x + P.X_OFF - P.L / 2, 0, 0)))


def cyc(shape):
    """Rotate 120 deg about (1,1,1): x->y, y->z, z->x, i.e. (u, v, w) -> (w, u, v)."""
    return shape.rotate(Vector(0, 0, 0), Vector(1, 1, 1), 120)


def to_print_cartridge(shape):
    bb = shape.BoundingBox()
    return shape.moved(Location(Vector(-bb.xmin, -bb.ymin, -bb.zmin)))     # closed end (w=0) on the bed


def to_print_rail(shape):
    s = cyc(shape)                                                          # (u, v, w) -> (w, u, v): floor face down
    bb = s.BoundingBox()
    return s.moved(Location(Vector(-bb.xmin, -bb.ymin, -bb.zmin)))


def to_print_cap(shape):
    s = shape.rotate(Vector(0, 0, 0), Vector(1, 0, 0), 180)               # flange down
    bb = s.BoundingBox()
    return s.moved(Location(Vector(-bb.xmin, -bb.ymin, -bb.zmin)))


def main():
    os.makedirs(os.path.join(OUT, 'cad'), exist_ok=True)
    cart, nslots, ymid = cartridge()
    rl = rail()
    cp = cap(ymid)
    parts = {'BT-D01_desiccant_cartridge': (cart, to_print_cartridge),
             'BT-D02_cartridge_rail': (rl, to_print_rail),
             'BT-D03_refill_cap': (cp, to_print_cap)}
    cup = slot_cup()
    cq.exporters.export(cq.Workplane().add(cup), os.path.join(OUT, 'BT-D01T_slot_test_cup_print.stl'), tolerance=0.02, angularTolerance=0.1)
    info = {'slots_per_cartridge': nslots, 'spool_centre_YZ': [round(c, 2) for c in P.SPOOL_C], 'parts': {}}
    asm = cq.Assembly(name='D1_desiccant_BTE')
    for name, (shp, fp) in parts.items():
        assert shp.isValid(), name
        pr = fp(shp)
        cq.exporters.export(cq.Workplane().add(pr), os.path.join(OUT, 'cad', f'{name}_print.step'))
        cq.exporters.export(cq.Workplane().add(pr), os.path.join(OUT, f'{name}_print.stl'), tolerance=0.02, angularTolerance=0.1)
        a1 = to_enclosure(shp, P.LANE_X[0])
        cq.exporters.export(cq.Workplane().add(a1), os.path.join(OUT, f'{name}_assembly_L1.stl'), tolerance=0.02, angularTolerance=0.1)
        bb = pr.BoundingBox()
        info['parts'][name] = {'volume_cm3': round(shp.Volume() / 1000, 2), 'print_bbox_mm': [round(bb.xlen, 1), round(bb.ylen, 1), round(bb.zlen, 1)],
                               'valid': shp.isValid()}
        asm.add(to_enclosure(shp, P.LANE_X[0]), name=f'{name}_L1')
    asm.save(os.path.join(OUT, 'cad', 'D1_assembly_BTE_L1.step'))   # L2..L4: the same parts moved +90 mm in X per lane
    # cavity volume for desiccant (inside walls, closed end to the cap plug)
    inner = cq.Face.makeFromWires(offset_poly(outer_profile(), P.WALL))
    info['cavity_cm3'] = round(inner.Area() * (P.L - P.WALL - P.CAP_PLUG) / 1000, 1)
    info['profile_area_mm2'] = round(cq.Face.makeFromWires(cq.Workplane('XY').polyline(outer_profile()).close().val()).Area(), 1)
    json.dump(info, open(os.path.join(OUT, 'd1_build.json'), 'w'), indent=1)
    print(json.dumps(info, indent=1))


if __name__ == '__main__':
    main()
