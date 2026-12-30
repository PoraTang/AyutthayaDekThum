"""Part 1: ตัวละครที่ออกแบบไว้ เทียบกับตัวในเกม   python concepts/style/pair.py out.json
ในเกม = หุ่น R15 + แถวชิ้นส่วนใน src/shared/*Art.lua จัดแขนด้วยสูตรเดียวกับ Poses.lua"""
import sys, os, re, json, math, numpy as np
R0 = os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', '..'); os.chdir(R0); sys.path[:0] = ['tools', 'concepts/start_warp']
import introart as IA, sitaart as SA, monkeyart as MA, monkey, mini, body
from introart import cast
V = lambda *a: np.array(a, float); I3 = np.eye(3)
def E(x, y, z):      # CFrame.Angles
    x, y, z = np.radians((x, y, z)); c, s = np.cos, np.sin
    return V([1, 0, 0], [0, c(x), -s(x)], [0, s(x), c(x)]) @ V([c(y), 0, s(y)], [0, 1, 0], [-s(y), 0, c(y)]) @ V([c(z), -s(z), 0], [s(z), c(z), 0], [0, 0, 1])
aim = lambda b: E(0, b[0], 0) @ E(b[1], 0, 0) @ E(0, 0, b[2])
unit = lambda v: v/np.linalg.norm(v)
def orient(u, U, h):
    x = unit(V(1, 0, 0)-u*u[0]); h = unit(h-U*(U @ h)); f = lambda a, b: np.stack([a, b, np.cross(a, b)], 1); return f(h, U) @ f(x, u).T
SZ = dict(Head=(1.2, 1.2, 1.2), UpperTorso=(2, 1.6, 1), LowerTorso=(2, .4, 1), UpperArm=(1, 1.17, 1), LowerArm=(1, 1.05, 1), Hand=(1, .3, 1), UpperLeg=(1, 1.22, 1), LowerLeg=(1, 1.19, 1), Foot=(1, .3, 1))
SRC = os.environ.get('SRC', 'src/shared')      # ชี้ไปไฟล์รุ่นเก่าได้
ART = {f: open(SRC+'/%s.lua' % f, encoding='utf8').read() for f in ('SitaArt', 'MonkeyArt', 'IntroArt')}
WP = {k: v['Main'] for f in ('foe', 'sita', 'monkey') for k, v in json.load(open('tools/%s_weapons.json' % f)).items()}; WP['machete'] = SA.FA.weapon(body.machete)
def game(k, arm=None, face=0, old=0, s=1.):
    f = next(f for f in ART if '\nA.%s = ' % k in ART[f]); t = ART[f].split('\nA.%s = ' % k)[1].split('\nA.')[0]; g = lambda n: (lambda m: m and m[1])(re.search(r'\b%s = "(\w+)"' % n, t))
    w = float(re.search(r'\bw = ([\d.]+)', t)[1]); hd = float(re.search(r'\bhd = ([\d.]+)', t)[1]); skin, top, sc, pel, shoe = map(g, ('skin', 'top', 'sc', 'pel', 'shoe')); gown = 'gown = true' in t; sl = int(re.search(r'\bsl = (\d)', t)[1]); out = []; F = {}; D = (1+(w-1)*(1.4 if w > 1 else 1))/s if old else min(w, 1); W0 = w; ax, az, sh = (w/s, D, 0) if old else (min(w, .88), min(D, .9), .07); hd = hd/s if old else hd; w = w/s if old else w; wk = 1/s if old else 1; roll = 0 if old else 60
    F['UpperTorso'] = (V(0, 3.2, 0), I3); F['LowerTorso'] = (V(0, 2.2, 0), I3); F['Head'] = (V(0, 4+.6*hd, 0), I3)
    ps = {s: [[float(q) for q in m.split(',')] for m in re.findall(r'\{ ([-\d., ]+) \}', (re.search(s+r' = \{ at = (.*?\}) \}', t) or ['', ''])[1])] for s in 'RL'} if 'pose = ' in t else {}
    if arm:      # ท่ายืนปกติ (free) จาก Shared/Moves
        ps = dict(R=[[1.32, -1.12, -.42], [8, -28, roll]], L=[[-w-.5, -1.05, 0] if old else [-1.5, -.9, -.25]])
        if arm == 'foe_sling': ps = dict(R=[[1.2, -1, -.3], [6, -40, 0]], L=[[-1.2, -.9, -.35], [-10, 60, 0]])
        elif arm != 'machete': ps['R'] = [[1.3, -.75, -.5], [4, 62, 0]]
    HD = {}
    for s, q in (('Right', 1), ('Left', -1)):
        P = ps[s[0]]; S = V(q*w, 3.2+.563, 0); a, b = V(q*(.5*w if old else .5*W0-sh), -.728, 0), V(0, -.76, 0); at = V(0, 3.2, 0)+V(*P[0]); dr = aim(P[1]) if len(P) > 1 else None
        HR = dr if dr is not None else None; dn = unit(at-S); fw = V(0, 0, -1)-dn*-dn[2]; fw = unit(fw)
        if HR is None: HR = np.stack([np.cross(dn, fw), -dn, -fw], 1)
        W = at+HR @ V(0, .125, 0); la, lb = np.linalg.norm(a), np.linalg.norm(b); d = W-S; L = min(np.linalg.norm(d), (la+lb)*.999); d = unit(d); po = V(q*.75, -1, .35); po = unit(po-d*(d @ po)); x = (la*la-lb*lb+L*L)/2/L; el = S+d*x+po*np.sqrt(max(0, la*la-x*x)); W = S+d*L; h = np.cross(po, d)
        Ru = orient(unit(a), unit(el-S), h); Rl = orient(unit(b), unit(W-el), h); F[s+'UpperArm'] = (S-Ru @ V(-q*(.5*w if old else .5*W0-sh), .394, 0), Ru); F[s+'LowerArm'] = (el-Rl @ V(0, .259, 0), Rl); F[s+'Hand'] = (W-HR @ V(0, .125, 0), HR); HD[s[0]] = (F[s+'Hand'][0], dr if dr is not None else HR)
        fx, fz = ((.58, .12) if q > 0 else (.55, .05)) if arm else ((.52, .06) if q > 0 else (.5, .02)); fx, fz = (fx, fz) if old else ((.82, -.22) if q > 0 else (.8, .22)) if arm else (.52, 0) if gown else ((.74, -.16) if q > 0 else (.72, .18)); A = E(math.degrees(math.asin(-fz/1.9)), 0, 0) @ E(0, 0, math.degrees(math.asin(max(-.3, min(.3, (fx-.5*w)/1.9))))*q); hip = V(q*.5*w, 2.05, 0); F[s+'UpperLeg'] = (hip+A @ V(0, -.55, 0), A); F[s+'LowerLeg'] = (hip+A @ V(0, -1.25, 0), A); ft = hip+A @ V(0, -1.9, 0); F[s+'Foot'] = (V(ft[0], .15, ft[2]), I3)
    def add(kd, c, z, R, col, l):
        if l[:4] in ('Held', 'Carr'): o, B = HD[l[-1]]; B = B if l[0] == 'H' else I3
        elif l == 'Side': return
        else: o, B = F[l]
        c, z = V(*c), V(*z)
        S3 = V(w, 1, D) if 'Torso' in l or 'Leg' in l or 'Foot' in l else V(ax, 1, az) if 'Arm' in l or l in ('RightHand', 'LeftHand') else V(hd, hd, hd) if l == 'Head' else V(wk, wk, wk); c = c*S3; z = V(*[z[j]*np.linalg.norm(R[:, j]*S3) for j in range(3)])
        p = o+B @ c; R = B @ R
        if kd == 'C': R = R @ E(0, 0, -90); z = z[[1, 0, 2]]
        out.append([dict(B='b', C='c', E='e', W='w')[kd], *p.tolist(), *z.tolist(), *R.reshape(9).tolist(), int(col, 16), 0])
    for l in F:
        q = re.sub('Left|Right', '', l); z = V(*SZ[q]); col = skin
        if gown and 'Leg' in l: continue
        if top and (l == 'UpperTorso'): z = z*V(1.04, 1.01, 1.07); col = top
        if top and (q == 'UpperArm' and sl > 0 or q == 'LowerArm' and sl > 1): z = z*V(1.09, 1.0, 1.09); col = sc
        if l == 'LowerTorso': col = pel
        if q == 'Foot' and shoe: col = shoe
        add('B', (0, 0, 0), z, I3, col, l)
    for r in re.findall(r'\{"(\w+)","(\w)",([^"]+),"(\w+)"(,1)?\}', t):
        v = [float(q) for q in r[2].split(',')]; add(r[1], v[:3], v[3:6], E(*v[6:9]), skin if r[3] == 'SKIN' else r[3], r[0])
    if arm: [add(kd.upper(), c, z, V(*R).reshape(3, 3), col, 'HeldR') for kd, c, z, R, col, *_ in WP[arm]]
    if face: [add('B', (q*.25, .02, -.62), (.17, .27, .08), I3, '15100E', 'Head') for q in (-1, 1)]; add('B', (0, -.36, -.62), (.36, .07, .08), I3, '7A4232', 'Head')
    return out
def art(fn):
    m = fn(); o = []
    for k, c, s, R, col in m:
        if c[1]+s[1]/2 < .02: continue      # แท่นวาง
        q = [int(v) for v in col]; o.append([k, *map(float, c), *map(float, s), *map(float, np.asarray(R).reshape(9)), q[0] << 16 | q[1] << 8 | q[2], 0])
    return o
OLD = 'OLD' in os.environ
L = [('hero', cast.h1, dict(face=1)), ('lord', IA.lord, {}), ('black', cast.k1, {}), ('s1', cast.s1, {}), ('s2', cast.s2, {}), ('s3', cast.s3, {}), ('cap', cast.p3_, dict(face=1)),
     ('bua', SA.bua, {}), ('seng', SA.seng, {}), ('sb1', SA.g1, dict(arm='machete')), ('sb2', SA.g2, dict(arm='foe_axe' if OLD else 'foe_hatchet', s=1.06)), ('buffalo', SA.boss1, dict(arm='foe_pestle', s=1.45)),
     ('cham', MA.cham, {}), ('kong', monkey.k1, dict(arm='foe_mace', s=1.5)), ('mk1', lambda: monkey.minion(0), dict(arm='foe_sling')), ('mk2', lambda: monkey.minion(1), dict(arm='machete')), ('mk3', lambda: monkey.minion(2), dict(arm='foe_club'))]
D = {}
for k, fn, kw in L: D[k+'_a'] = art(fn); D[k+'_b'] = game(k, old=OLD, **kw); print(k, len(D[k+'_a']), len(D[k+'_b']))
json.dump(D, open(sys.argv[1], 'w'))
