"""Mesh every part of the official enclosure STEP with its assembly path, for check_d1.py.

Usage:  python3 -I bte_mesh.py "BTE V1.0.step" bte_parts.pkl
Get the STEP from https://github.com/ArmoredTurtle/BoxTurtle-Enclosure (CAD.zip -> CAD/BTE V1.0.step).
Needs cadquery-ocp < 8 (TDF_LabelSequence). About 1 min.
"""
import sys, pickle
from OCP.STEPCAFControl import STEPCAFControl_Reader
from OCP.TDocStd import TDocStd_Document
from OCP.TCollection import TCollection_ExtendedString
from OCP.XCAFDoc import XCAFDoc_DocumentTool
from OCP.TDF import TDF_LabelSequence
from OCP.TDataStd import TDataStd_Name
from OCP.BRepMesh import BRepMesh_IncrementalMesh
from OCP.Bnd import Bnd_Box
from OCP.BRepBndLib import BRepBndLib
from OCP.TopExp import TopExp_Explorer
from OCP.TopAbs import TopAbs_FACE
from OCP.BRep import BRep_Tool
from OCP.TopLoc import TopLoc_Location
from OCP.TopoDS import TopoDS
import numpy as np
doc = TDocStd_Document(TCollection_ExtendedString("d"))
r = STEPCAFControl_Reader(); r.SetNameMode(True)
r.ReadFile(sys.argv[1]); r.Transfer(doc)
st = XCAFDoc_DocumentTool.ShapeTool_s(doc.Main())
def name(l):
    a = TDataStd_Name()
    return a.Get().ToExtString() if l.FindAttribute(TDataStd_Name.GetID_s(), a) else '?'
out = []
def mesh(shape):
    BRepMesh_IncrementalMesh(shape, 0.5, False, 0.5, True)
    V=[];F=[];off=0
    ex = TopExp_Explorer(shape, TopAbs_FACE)
    while ex.More():
        f = TopoDS.Face_s(ex.Current()); loc = TopLoc_Location()
        t = BRep_Tool.Triangulation_s(f, loc)
        if t is not None:
            tr = loc.Transformation()
            for i in range(1, t.NbNodes()+1):
                p = t.Node(i).Transformed(tr); V.append((p.X(),p.Y(),p.Z()))
            for i in range(1, t.NbTriangles()+1):
                a,b,c = t.Triangle(i).Get(); F.append((a-1+off,b-1+off,c-1+off))
            off += t.NbNodes()
        ex.Next()
    return np.array(V,float), np.array(F,int)
def walk_loc(label, path, loc):
    from OCP.TDF import TDF_Label
    comps = TDF_LabelSequence(); st.GetComponents_s(label, comps)
    for i in range(1, comps.Length()+1):
        c = comps.Value(i); n = name(c); refd = TDF_Label()
        st.GetReferredShape_s(c, refd)
        l2 = loc.Multiplied(st.GetLocation_s(c))
        sub = TDF_LabelSequence(); st.GetComponents_s(refd, sub)
        if sub.Length()==0:
            out.append(('/'.join(path+[n]), st.GetShape_s(refd).Moved(l2)))
        else:
            walk_loc(refd, path+[n], l2)
roots = TDF_LabelSequence(); st.GetFreeShapes(roots)
for i in range(1, roots.Length()+1):
    walk_loc(roots.Value(i), [name(roots.Value(i))], TopLoc_Location())
parts=[]
for p, s in out:
    V,F = mesh(s)
    if len(V)==0: continue
    parts.append((p, V.astype(np.float32), F.astype(np.int32)))
    print(f"{p[:90]:90s} {V.min(0).round(1)} {V.max(0).round(1)}")
pickle.dump(parts, open(sys.argv[2],'wb'))
