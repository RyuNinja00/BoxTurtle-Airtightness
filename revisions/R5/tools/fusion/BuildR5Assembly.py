"""Fusion 360 script: BoxTurtle V1 + official enclosure (BTE V1.0) + R5 lane trigger hoods.

Run from Utilities > Add-Ins > Scripts and Add-Ins > (+) next to "My Scripts" > pick this folder > Run.
Needs, next to this file:
  cad/BoxTurtle.step      (from upstream/BoxTurtle_V1_Cad.zip in the repo)
  cad/BTE V1.0.step       (from CAD.zip in github.com/ArmoredTurtle/BoxTurtle-Enclosure, GPL-3.0)
  parts/*.stl + parts.json (made by revisions/R5/tools/fusion_kit.py)
All files share one frame (mm): X across the lanes, Y toward the front skirt, Z up; tray underside Z 57.
The STEP imports are large and can take several minutes. Save the design when it finishes.
"""
import adsk.core, adsk.fusion, os, json, traceback

COLORS = {'BT-H20': (40, 110, 220), 'BT-H21': (240, 130, 20), 'BT-H22': (240, 130, 20), 'BT-H24': (240, 130, 20),
          'EPDM': (30, 30, 30), 'BT-H20G': (120, 200, 90)}


def color_for(fn):
    for k, c in COLORS.items():
        if k in fn: return c
    return (150, 150, 150)


def appearance(design, rgb):
    name = 'R5 %d-%d-%d' % rgb
    a = design.appearances.itemByName(name)
    if a: return a
    lib = adsk.core.Application.get().materialLibraries.itemByName('Fusion Appearance Library') or \
        adsk.core.Application.get().materialLibraries.itemByName('Fusion 360 Appearance Library')
    base = None
    for n in ('Plastic - Matte (Yellow)', 'Plastic - Glossy (Yellow)', 'Paint - Enamel Glossy (Yellow)'):
        base = lib.appearances.itemByName(n) if lib else None
        if base: break
    if not base: return None
    a = design.appearances.addByCopy(base, name)
    for i in range(a.appearanceProperties.count):
        p = a.appearanceProperties.item(i)
        if isinstance(p, adsk.core.ColorProperty) and p.value:
            p.value = adsk.core.Color.create(rgb[0], rgb[1], rgb[2], 255)
    return a


def run(context):
    ui = None
    try:
        app = adsk.core.Application.get(); ui = app.userInterface
        here = os.path.dirname(os.path.abspath(__file__))
        doc = app.documents.add(adsk.core.DocumentTypes.FusionDesignDocumentType)
        design = adsk.fusion.Design.cast(app.activeProduct)
        design.designType = adsk.fusion.DesignTypes.DirectDesignType   # mesh bodies without base features
        root = design.rootComponent
        root.name = 'BoxTurtle V1 + Enclosure + R5 hoods'
        im = app.importManager
        # The enclosure STEP holds the BoxTurtle turned 180 deg about Z (its lane fronts face -Y).
        # Turn the V1 unit and the R5 parts (V1 frame) the same way: about the vertical axis through X 150, Y 120 mm.
        turn = adsk.core.Matrix3D.create()
        turn.setToRotation(3.141592653589793, adsk.core.Vector3D.create(0, 0, 1), adsk.core.Point3D.create(15.0, 12.0, 0))
        missing = []
        r5occ_turtle = None
        for name, f in (('BoxTurtle V1 (ArmoredTurtle, GPL-3.0)', 'BoxTurtle.step'),
                        ('BoxTurtle Enclosure BTE V1.0 (ArmoredTurtle, GPL-3.0)', 'BTE V1.0.step')):
            p = os.path.join(here, 'cad', f)
            if not os.path.exists(p): missing.append(f); continue
            occ = root.occurrences.addNewComponent(adsk.core.Matrix3D.create()); occ.component.name = name
            im.importToTarget(im.createSTEPImportOptions(p), occ.component)
            if f == 'BoxTurtle.step': r5occ_turtle = occ
            adsk.doEvents()
        comps = json.load(open(os.path.join(here, 'parts.json')))
        r5occ = []
        for cname, files in comps:
            occ = root.occurrences.addNewComponent(adsk.core.Matrix3D.create()); c = occ.component; c.name = cname
            r5occ.append(occ)
            for label, fn in files:
                mbl = c.meshBodies.add(os.path.join(here, 'parts', fn), adsk.fusion.MeshUnits.MillimeterMeshUnit)
                for i in range(mbl.count):
                    mb = mbl.item(i); mb.name = label
                    try:
                        a = appearance(design, color_for(fn))
                        if a: mb.appearance = a
                    except Exception:
                        pass
            if 'gauge' in cname: occ.isLightBulbOn = False
            adsk.doEvents()
        # Set the turn only after every import: a transform set earlier does not stick. The BoxTurtle must turn
        # too, or its switches and trigger arms end up at the far end from the hoods.
        for occ in r5occ + ([r5occ_turtle] if r5occ_turtle else []):
            occ.transform2 = turn
        if design.snapshots.hasPendingSnapshot: design.snapshots.add()
        for o in root.allOccurrences:   # hide the enclosure file's own simplified BoxTurtle and the bottom panels
            if (o.name.startswith('BT_Simple v2') and o.fullPathName.startswith('BoxTurtle Enclosure')) or o.name.startswith('Bottom_Panel'):
                o.isLightBulbOn = False
            # The enclosure's corner covers carry the feet: hide the BoxTurtle's own feet and foot screws (else 8 feet),
            # and the LED corner covers that the upstream STEP stacks on top of the solid ones.
            p = o.fullPathName
            if p.startswith('BoxTurtle V1') and 'Corner_Printed' in p and o.name.split(':')[0].split(' (')[0] in ('Foot', 'Hardware', 'LED_Corner_Cover'):
                o.isLightBulbOn = False
        msg = 'R5 assembly built.\n\nComponents: BoxTurtle V1, Enclosure, R5 Lane L1-L4 (hood, grommets, washer, EPDM rim strip, EPDM seam strips, plugs and patches), rim gauge (hidden).'
        if missing: msg += '\n\nMissing STEP files in cad/: ' + ', '.join(missing)
        msg += '\n\nSave the design now (File > Save).'
        ui.messageBox(msg)
    except Exception:
        if ui: ui.messageBox('Failed:\n' + traceback.format_exc())
