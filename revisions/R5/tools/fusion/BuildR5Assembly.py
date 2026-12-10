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
          'EPDM': (30, 30, 30), 'MARK_putty': (220, 30, 30), 'MARK_foil': (190, 190, 190), 'BT-H20G': (120, 200, 90)}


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
        missing = []
        for name, f in (('BoxTurtle V1 (ArmoredTurtle, GPL-3.0)', 'BoxTurtle.step'),
                        ('BoxTurtle Enclosure BTE V1.0 (ArmoredTurtle, GPL-3.0)', 'BTE V1.0.step')):
            p = os.path.join(here, 'cad', f)
            if not os.path.exists(p): missing.append(f); continue
            occ = root.occurrences.addNewComponent(adsk.core.Matrix3D.create()); occ.component.name = name
            im.importToTarget(im.createSTEPImportOptions(p), occ.component)
            adsk.doEvents()
        comps = json.load(open(os.path.join(here, 'parts.json')))
        for cname, files in comps:
            occ = root.occurrences.addNewComponent(adsk.core.Matrix3D.create()); c = occ.component; c.name = cname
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
        msg = 'R5 assembly built.\n\nComponents: BoxTurtle V1, Enclosure, R5 Lane 1-4 (hood, grommets, washer, EPDM rim, putty/tape markers), rim gauge (hidden).'
        if missing: msg += '\n\nMissing STEP files in cad/: ' + ', '.join(missing)
        msg += '\n\nSave the design now (File > Save).'
        ui.messageBox(msg)
    except Exception:
        if ui: ui.messageBox('Failed:\n' + traceback.format_exc())
