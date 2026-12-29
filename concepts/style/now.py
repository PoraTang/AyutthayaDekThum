"""ของในเกมตอนนี้ วางฉากเดียวกับแนวใหม่   python concepts/style/now.py out.json   (ต้องมี ppl.py ใน $P)"""
import sys, os, json
sys.path[:0] = ['tools', os.environ['P']]
import world as w, sita, kit as K, grand as GR, trees, rbx, ppl, numpy as np
from rbx import *
from preview import flat
GR.install(); r = Inst('Folder', 'x'); b = B(r, -2.6, 0, -23, -90); sita.house(b, 14, 16, False, 0x8A5230, 0); T0 = [(-13.5, -13, 'mango', 1.), (15, -15, 'flame', 1.), (-24, -26, 'mango', 1.1), (25, -28, 'mango', 1.1), (-9.5, -22, 'palm', 1.), (9.5, -25, 'palm', 1.)]; sh = trees.shapes()
for x, z, k, s in T0: q = Inst('Model', 't', r); trees.put(sh[k, 0], q, (x, 0, z), rot(0, 40*x, 0), s, 1)
P = []; [flat(k, P) for k in r.kids]; out = []
for k, cf, s, col, mat in P:
    p, R = cf[:3], cf[3:]
    if k == 'c': X, Y, Z = R[0::3], R[1::3], R[2::3]; Xn = [-v for v in Y]; R = [v for i in range(3) for v in (Xn[i], X[i], Z[i])]; s = [s[1], s[0], s[2]]
    out.append([k, *p, *s, *R, col, 0])
rn = np.random.default_rng(3); I = [1, 0, 0, 0, 1, 0, 0, 0, 1]
for x in range(-60, 61, 4):
    for z in range(-60, 25, 4): c = 0xA5804F if abs(x) < 4 else 0x55803A; q = .95+.1*rn.random(); c = sum(int(min(255, ((c >> t) & 255)*q)) << t for t in (16, 8, 0)); out.append(['b', x, -.5, z, 4, 1, 4, *I, c, 0])
out += ppl.person('cham', -2.9, 0, 0, 180+16, f='MonkeyArt'); out += ppl.person('sb1', 2.9, 0, 0, 180-16, arm='foe_axe', lift=35)
json.dump(out, open(sys.argv[1], 'w')); print(len(out))
