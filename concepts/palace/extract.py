"""ดึงชิ้นส่วนรอบพระราชวังจากไฟล์เกมที่ประกอบแล้ว   python extract.py <เกม.rbxlx> <ออก.json>"""
import re, sys, json, collections
from xml.etree import ElementTree as ET
SRC,OUT=sys.argv[1:3]; X0,Z0,X1,Z1=-330,-1000,245,-300
out=[]; cnt=collections.Counter(); path=[]
def txt(p,n):
    for e in p:
        if e.get('name')==n: return e
for ev,el in ET.iterparse(SRC,events=('start','end')):
    if ev=='start':
        if el.tag=='Item': path.append([el.get('class'),None])
        continue
    if el.tag=='Properties':
        if path[-1][0]=='SpecialMesh' and out and out[-1]['n']=='/'.join(str(a[1]) for a in path[1:-1]): out[-1]['ms']=1
        nm=txt(el,'Name'); path[-1][1]=nm.text if nm is not None else ''
        c=path[-1][0]; cf=txt(el,'CFrame'); sz=txt(el,'size')
        if sz is None: sz=txt(el,'Size')
        if cf is not None and sz is not None and cf.find('X') is not None and sz.find('X') is not None and 'Workspace' in [a[0] for a in path]:
            v=[float(cf.find(k).text) for k in ('X','Y','Z','R00','R01','R02','R10','R11','R12','R20','R21','R22')]
            if X0<v[0]<X1 and Z0<v[2]<Z1:
                g=lambda n,d=None: (lambda e: d if e is None else (e.text if not len(e) else ''.join(e.itertext())))(txt(el,n))
                cnt[(c,path[2][1] if len(path)>2 else '', path[3][1] if len(path)>3 else '')]+=1
                out.append(dict(c=c,n='/'.join(str(a[1]) for a in path[1:]),v=v,s=[float(sz.find(k).text) for k in 'XYZ'],col=g('Color3uint8') or g('Color'),sh=g('shape'),tr=g('Transparency','0'),mat=g('Material'),mesh=(g('MeshId') or g('MeshContent') or '')))
    if el.tag=='Item': path.pop(); el.clear()
json.dump(out,open(OUT,'w'))
print(len(out), "ชิ้น")
