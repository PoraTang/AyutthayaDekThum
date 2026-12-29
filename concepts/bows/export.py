"""แปลงธนู 8 แบบ ลูกธนู และกระบอกลูกธนู เป็น tools/bows.json (ใช้โดย tools/weapons.py)   python concepts/bows/export.py
คันธนูในเกม: ยาวตามแกน Z (ปลายบน = -Z) ยิงไปทาง -Y สายอยู่ทาง +Y    หน้าไม้: ยิงไปทาง -Z เหมือนปืน"""
import json
import bows
from bows import *
class X(M):
    def p(s, k, c, size, col, r=(0, 0, 0), f=1): super().p(k, c, size, col, r, 1 if f > 1 else f); s.g = getattr(s, 'g', [])+[f > 1]
IDS = ['bamboo_bow', 'hunter_bow', 'horn_bow', 'crossbow', 'royal_bow', 'fire_bow', 'naga_bow', 'thunder_bow']
B = np.array([[1, 0, 0], [0, 0, 1], [0, -1, 0]], float); I3 = np.eye(3)
def pack(m, T, off=(0, 0, 0), skip=lambda q: False):
    out = []
    for q, g in zip(list(m), m.g):
        k, p, s, R, c = q
        if skip(q) or max(s) < .02: continue
        p, R = T@(p+V(*off)), T@R
        if k == 'c': R = np.stack([R[:, 1], -R[:, 0], R[:, 2]], 1); s = (s[1], s[0], s[2])
        assert k in 'bc' and abs(np.linalg.det(R)-1) < 1e-6, k
        out.append([k, [round(float(v), 4) for v in p], [round(float(v), 4) for v in s], [round(float(v), 5) for v in R.flatten()], '%02X%02X%02X' % tuple(int(v) for v in c), bool(g)])
    return out
J = {}; rec = []
bows.string = lambda m, y, z, pull=0., c=STR, f=1: rec.append((y, z, c, f > 1))
real = bows.arrow
for i, id in enumerate(IDS):
    m = X(); rec.clear(); a = X(); q = X()
    if i == 3:
        bows.arrow = lambda *a, **k: None; w4(m); bows.arrow = real; OFF = (0, .1, -.72)
        J[id] = dict(Main=pack(m, I3, OFF, lambda q: abs(q[2][0]-.05) < 1e-6 and abs(q[2][1]-.05) < 1e-6), string=dict(kind='cross', x=1.68, y=.2, z=-.36-.72, ny=.3, nz=.74-.72, c='%06X' % STR, glow=False)); real(a, 0, 1.7)
    else:
        W[i](m); y, z, c, g = rec[0]; J[id] = dict(Main=pack(m, B), string=dict(kind='bow', y=z, z=y, c='%06X' % c, glow=g)); real(a, 0, 2.7, **AR[i])
        quiver(q); fe = AR[i].get('fe'); L = pack(q, I3, (0, -3, 0)); 
        if fe is not None:
            for r in L:
                if r[4] == '%06X' % 0xB3262E: r[4] = '%06X' % fe
        J[id]['Quiver'] = L
    J[id]['Arrow'] = pack(a, I3)
    print(id, {k: len(v) for k, v in J[id].items()}, J[id]['string'])
json.dump(J, open(os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', '..', 'tools', 'bows.json'), 'w'), separators=(',', ':'))
