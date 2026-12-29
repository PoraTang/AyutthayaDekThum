"""วงเวียนกลางตลาด: จุดเกิดอยู่กลางสระบัว มีถนนอิฐวนรอบ ตรงสี่แยกถนนตลาด   รันหลัง world.build เพื่อไม่ให้ของที่อื่นในแผนที่ขยับ
หน่วยเป็นสตัด วัดจากจุดกลาง C   ทิศ: +X ตะวันออก  +Z ใต้"""
import math, random, re
import numpy as np
from rbx import *
import kit as K, decor as D
C, POND, ROAD, WALK = (-78, 44), (10.4, 15.6), (19, 33), 40          # กลาง, สระบัว (ใน, นอก), ถนนวน (ใน, นอก), ขอบทางเดิน
TOP = .9                                                             # ความสูงของลานเกิด
SHOPS = ((-62, 53), (-41, 53), (64, 54), (116, 53), (157, 54))              # ร้านใหม่รอบวง (มุม, ระยะ)
Q = dict(solid=False, shadow=False); GOLD, RED, SAND, BRICK, CREAM, WOOD = 0xE0A93A, 0x8E2A22, 0xD6C29A, 0xA8674A, 0xEBDDBD, 0x5A3A22
cos, sin = lambda a: math.cos(math.radians(a)), lambda a: math.sin(math.radians(a))
def glow(b, p, rng=0, br=0):
    """โคมสว่างตอนกลางคืนตามระบบไฟของเกม   rng=0 = เรืองที่ตัวโคมอย่างเดียว ไม่ส่องพื้น"""
    b.light(p, rng=rng, br=br)
def spot(i):
    m = re.search(r'name="CFrame"><X>([-\d.e]+)</X><Y>([-\d.e]+)</Y><Z>([-\d.e]+)', i.props[0] if i.props and isinstance(i.props[0], str) else ''); return tuple(float(v) for v in m.groups()) if m else None
def count(i): return (i.cls in ('Part', 'WedgePart', 'CornerWedgePart')) + sum(count(k) for k in i.kids)
def clear(root):
    """เก็บของเดิมที่อยู่ในวงเวียน ป้ายชื่อเมือง และทางเดินที่ซ้อนกับถนน"""
    gone = []
    def first(i):
        p = spot(i)
        if p: return p
        for k in i.kids:
            p = first(k)
            if p: return p
    def out(p, name, one):
        x, z = p[0]-C[0], p[2]-C[1]; d = math.hypot(x, z)
        if name == 'Sign' or p[1] > 60: return False
        if d < WALK+1.5: return True
        if name in ('Tung', 'Lantern') and any(math.hypot(x-cos(a)*q, z-sin(a)*q) < 7.5 for a, q in SHOPS): return True      # เสาที่จะทะลุหลังคาร้านใหม่
        if abs(p[0]+64) < 11 and abs(p[2]-100) < 1.5: return True                                   # ป้ายเกาะเมือง
        return one and p[1] < .3 and (-74 < p[0] < -54 and -60 < p[2] < 104 or p[0] < -88 and 39 < p[2] < 57)   # ทางเดินเก่าที่ทับถนน
    for f in root.kids:
        if f.name not in ('Props', 'City', 'Nature', 'Labels'): continue
        for g in [f]+[k for k in f.kids if k.name == 'PlazaGarden']:
            for k in list(g.kids):
                if k.name in ('PlazaGarden', 'WarGate') or 'Road' in k.name: continue
                p = first(k)
                if p and (out(p, k.name, not k.kids)): g.kids.remove(k); STATS['parts'] -= count(k); gone.append((k.name, round(p[0]), round(p[2])))
            for k in list(g.kids):                                                                   # ป้ายผ้าของป้ายเดิม
                if k.name == 'Sign' and spot(k) and abs(spot(k)[0]+64) < 2 and abs(spot(k)[2]-100) < 2: g.kids.remove(k); STATS['parts'] -= 1; gone.append(('Sign', -64, 100))
    return gone
def lotus_floor(b, r):
    """ลานเกิด: ลายประจำยามกับกลีบบัว"""
    b.cyl(0, -.6, 0, 23.4, 1.0, 0x9C6248, 'Brick', shadow=False); b.cyl(0, -.5, 0, 20.8, TOP+.5, CREAM, 'Sandstone')
    for i in range(24): a = i*15; b.at(cos(a)*9.6, 0, sin(a)*9.6, -a).box(0, TOP-.3, 0, 1.5, .42, 2.44, BRICK if i % 2 else 0xC07A56, 'Brick', shadow=False)
    def ring(n, rad, s, c, y, m='Sandstone', o=0):
        for i in range(n): a = o+i*360/n; b.at(cos(a)*rad, 0, sin(a)*rad, 45-a).box(0, y, 0, s, .1, s, shade(c, r.uniform(.96, 1.03)), m, **Q)
    ring(12, 7.2, 2.35, 0xA8432F, TOP-.02, 'Slate'); ring(12, 7.2, 1.35, GOLD, TOP+.01, 'SmoothPlastic'); ring(12, 5.6, 1.7, 0x2F6B5E, TOP-.01, 'Slate', 15)
    ring(8, 3.6, 2.6, 0xD9A24C, TOP+.015); ring(8, 3.6, 1.5, RED, TOP+.035, 'Slate')
    b.cyl(0, TOP, 0, 5, .1, GOLD, 'SmoothPlastic', **Q)
    for q in (0, 45): b.at(0, 0, 0, q).box(0, TOP+.03, 0, 3.1, .1, 3.1, CREAM, 'Sandstone', **Q)
    b.cyl(0, TOP+.05, 0, 2.3, .1, RED, 'Slate', **Q); b.cyl(0, TOP+.07, 0, 1.1, .1, GOLD, 'SmoothPlastic', **Q)
def post(b, h, r):
    """เสาหงส์: เสาแดงคาดทอง ยอดบัว แขวนโคมกับธงผ้า"""
    b = b.model('SwanPost'); b.cyl(0, -.6, 0, 4, 1.9, SAND, 'Sandstone'); b.cyl(0, 1.3, 0, 3, .5, GOLD, 'Metal', shadow=False); b.cyl(0, 1.8, 0, 1.5, h-1.8, RED, 'Wood')
    for y in (3.2, h*.5, h-2.4): b.cyl(0, y, 0, 1.8, .45, GOLD, 'Metal', **Q)
    b.cyl(0, h, 0, 2.6, .5, GOLD, 'Metal', shadow=False); b.ball(0, h+1.3, 0, 2, GOLD, 'Metal', shadow=False); b.pyramid(0, h+2, 0, 1, 1, 2.6, GOLD, 'Metal', **Q)
    for q in (-1, 1):
        b.part(q*1.7, h-1.3, 0, 3, .4, .4, GOLD, 'Metal', r=(0, 0, q*14), **Q); b.box(q*2.9, h-2.3, 0, .1, 1.3, .1, 0x3A2A20, **Q)
        for y, w in ((h-2.6, 1.6), (h-4.6, 1.3)): b.box(q*2.9, y, 0, w, .3, w, RED, 'Wood', **Q)
        p = b.box(q*2.9, h-4.3, 0, 1.2, 1.7, 1.2, 0xFFA544, 'Neon', **Q)
        glow(b, p, 20 if q > 0 else 0, .7 if q > 0 else 0)
        b.box(q*2.9, h-7.6, 0, .9, 2.8, .1, GOLD if q > 0 else 0xC8362C, 'Fabric', **Q)
def string(b, a0, a1, rad, h, n=8):
    """ธงราวโค้งตามวง ไม่มีไฟจริง จึงไม่กินเครื่อง"""
    P = [(cos(a0+(a1-a0)*i/n)*rad, h-7*(i/n)*(1-i/n), sin(a0+(a1-a0)*i/n)*rad) for i in range(n+1)]
    for i, (p, q) in enumerate(zip(P, P[1:])):
        dx, dy, dz = (q[k]-p[k] for k in range(3)); L = math.hypot(dx, dz); m = b.at((p[0]+q[0])/2, (p[1]+q[1])/2, (p[2]+q[2])/2, math.degrees(math.atan2(-dz, dx)))
        m.part(0, 0, 0, math.hypot(L, dy), .1, .1, 0x3A2A20, 'Fabric', r=(0, 0, math.degrees(math.atan2(dy, L))), **Q)
        if i % 3 == 1: glow(m, m.ball(0, -1, 0, 1.2, 0xFF9A48, 'Neon', **Q))
        else: m.box(0, -1.55, 0, 1.3, 1.4, .1, (0xC8362C, 0xE0A92E, 0x2F7D6B, 0xF1E6CF, 0x7B3F61)[i % 5], 'Fabric', **Q)
def flowers(b, r, w, n, c):
    for _ in range(n): x, z = r.uniform(-w, w), r.uniform(-.55, .55); b.ball(x, 1.25, z, r.uniform(1, 1.4), r.choice((0x4E8A3A, 0x5F9A46, 0x457A34)), 'Grass', **Q); b.ball(x+r.uniform(-.3, .3), 1.95, z, .6, r.choice(c), **Q)
def circle(F):
    r = random.Random(71); b = B(F['City'], C[0], 0, C[1]).model('MarketCircle'); lotus_floor(b, r)
    # สระบัวรูปวงแหวน (น้ำเป็นแผ่นเดียว ลานเกิดวางทับตรงกลาง)
    b.cyl(0, -.5, 0, POND[1]*2+.6, 1.02, 0x2F8C8E, 'Glass', solid=False, shadow=False, tr=.12); b.cyl(0, -.55, 0, POND[1]*2+.4, .8, 0x2C5F5A, 'Slate', shadow=False)
    for i in range(40):                                                                              # ขอบสระ เว้นช่องสะพาน
        a = (i+.5)*9
        if min(abs((a-k+180) % 360-180) for k in (0, 90, 180, 270)) < 14: continue
        m = b.at(cos(a)*16.4, 0, sin(a)*16.4, -a); m.box(0, -.6, 0, 1.7, 2.0, 2.72, shade(BRICK, r.uniform(.93, 1.05)), 'Brick', shadow=False); m.box(0, 1.4, 0, 2.1, .3, 2.86, SAND, 'Sandstone', shadow=False)
    for i in range(12):
        a = i*30+15; q = r.uniform(12.2, 14); m = b.at(cos(a)*q, .54, sin(a)*q, r.uniform(0, 360))
        for k in range(3): w = k*2.1+r.random(); m.cyl(math.cos(w)*1.3, -.03, math.sin(w)*1.3, r.uniform(1.3, 2.1), .1, r.choice((0x4F8F45, 0x3F7D3C, 0x66A552)), 'LeafyGrass', **Q)
        c = r.choice((0xF08FB4, 0xF7C6D9, 0xFAF1F0)); m.pyramid(0, .1, 0, 1.3, 1.3, 1.3, c, 'SmoothPlastic', **Q); m.at(0, 0, 0, 45).pyramid(0, .08, 0, 1.6, 1.6, .8, shade(c, .93), 'SmoothPlastic', **Q)
    for k in range(4):                                                                               # สะพานสี่ทิศ บันได และทางข้ามถนน
        m = b.at(0, 0, 0, -k*90)
        m.box(13.7, -.4, 0, 8.2, TOP+.4, 6.6, 0x9A6A40, 'WoodPlanks', shadow=False); [m.box(10.6+i*1.02, TOP-.02, 0, .86, .1, 6.6, shade(0xB98552, r.uniform(.9, 1.08)), 'WoodPlanks', **Q) for i in range(7)]
        m.box(18.4, -.5, 0, 1.6, .95, 8.4, SAND, 'Sandstone', shadow=False)
        for s in (-1, 1):
            for x in (10.9, 16.9): m.cyl(x, 0, s*3.7, .9, 3, RED, 'Wood', shadow=False); m.ball(x, 3.3, s*3.7, 1.1, GOLD, 'Metal', **Q)
            m.box(13.9, 2.1, s*3.7, 6, .35, .35, RED, 'Wood', shadow=False); m.box(13.9, 1.3, s*3.7, 6, .25, .25, GOLD, 'Metal', **Q)
            D.jar(m.at(18.6, 0, s*5.8), 1, lotus=True)
        for i in range(7): m.box(20.4+i*1.95, .02, 0, 1.15, .14, 7.4, shade(CREAM, r.uniform(.94, 1.02)), 'Sandstone', **Q)
    for k in range(4): a = 45+k*90; post(b.at(cos(a)*13, 0, sin(a)*13, 90-a), 15, r)
    # แปลงดอกไม้ริมถนนวง และขอบถนน
    for k in range(4):
        cc = ((0xE8517A, 0xF7C6D9), (0xF2B632, 0xF4F0E6), (0xB65CC4, 0xF4F0E6), (0xE8413A, 0xF2B632))[k]
        for i in range(5):
            a = k*90+25+i*10; m = b.at(cos(a)*18.2, 0, sin(a)*18.2, 90-a); flowers(m.at(0, -.5, 0), r, 1.4, 4, cc)
    def tiles(rad, n, sx, c1, c2, mat, y=.05, h=.2, skip=0):
        for i in range(n):
            a = (i+.5)*360/n
            if skip and min(abs((a-k+180) % 360-180) for k in (0, 90, 180, 270)) < skip: continue
            b.at(cos(a)*rad, 0, sin(a)*rad, -a).box(0, y, 0, sx, h, 2*math.pi*rad/n*.97, shade(c1 if i % 2 else c2, r.uniform(.94, 1.05)), mat, **Q)
    tiles(19.6, 40, 1.2, SAND, 0xC4A87C, 'Sandstone', skip=12); tiles(33.4, 64, 1.3, SAND, 0xC4A87C, 'Sandstone', skip=17)
    tiles(35.7, 56, 3.1, 0xCDB58C, 0xD6C29A, 'Sandstone', skip=17); tiles(38.9, 60, 3.1, 0xC4A87C, 0xCDB58C, 'Sandstone', skip=16); tiles(41, 64, .9, 0xB98A62, BRICK, 'Brick', skip=15.5)
    # โคมรอบวงกับธงราว
    for k in range(4):
        A = [k*90+v for v in (24, 45, 66)]
        for a in A: K.lamp(b.at(cos(a)*34.6, 0, sin(a)*34.6, 180-a), 13, lit=False); glow(b, next(i for i in b.o.kids[-1].kids if '<token name="Material">%d<' % MAT['Neon'] in ''.join(map(str, i.props))), 22 if a % 90 == 45 else 0, .8 if a % 90 == 45 else 0)
        for p, q in zip(A, A[1:]): string(b, p, q, 34.6, 12.6)
        for a in (34, 56): D.bench(b.at(cos(k*90+a)*37.6, 0, sin(k*90+a)*37.6, 90-k*90-a), 6) if k != 2 else None
    return b
def around(F):
    """แผงขายของหันเข้าหาวงเวียน ต้นไม้ดอกข้างหลัง และทางเดินสองข้างถนนสี่สาย"""
    r = random.Random(72); b = B(F['City'], C[0], 0, C[1]).model('MarketSide')
    for i, (a, d) in enumerate(SHOPS): K.shop(B(F['City'], C[0]+cos(a)*d, 0, C[1]+sin(a)*d, 90-a), i+1, (2, 5, 4, 0, 6)[i])
    for a, d, k in ((60, 73, 'golden'), (45, 78, 'frangipani'), (116, 72, 'flame'), (154, 73, 'golden'), (-52, 72, 'flame')):
        q = B(F['Nature'], C[0]+cos(a)*d, 0, C[1]+sin(a)*d)
        for i in range(12): g = i*30; b.at(q.p[0]-C[0]+cos(g)*4.4, 0, q.p[2]-C[1]+sin(g)*4.4, -g).box(0, -.3, 0, 1.1, 1.4, 2.4, shade(BRICK, .93+.06*(i % 3)), 'Brick', shadow=False)
        b.cyl(q.p[0]-C[0], -.2, q.p[2]-C[1], 8.2, .9, 0x5A4028, 'Ground', **Q); K.tree(q, k, .75)
        for i in range(12): g, e = r.uniform(0, 360), r.uniform(1.8, 3.5); x, z = q.p[0]-C[0]+cos(g)*e, q.p[2]-C[1]+sin(g)*e; b.ball(x, 1, z, 1.1, 0x5F9A46, 'Grass', **Q); b.ball(x, 1.6, z, .6, r.choice((0xE8517A, 0xF2B632, 0xF4F0E6)), **Q)
    for k, far, wide in ((0, 232, 9), (1, 108, 10), (2, 150, 9), (3, 100, 10)):                       # E S W N
        m = b.at(0, 0, 0, -k*90)
        for s in (-1, 1):
            if k == 2 and s > 0: continue                                                           # ฝั่งนี้มีคอกม้า/ทางเข้าประตูศึก
            for i in range(int((far-42)/4)):
                for j in range(2): e = j == 0; m.box(44+i*4, .05, s*(wide+2.2+j*3.6), 3.85, .2, 3.5 if not e else 3.4, shade(0xB98A62 if e else r.choice((0xCDB58C, 0xC4A87C, 0xD6C29A)), r.uniform(.94, 1.05)), 'Brick' if e else 'Sandstone', **Q)
    for i in range(3): [B(b.o, -125+(j-1.5)*3.9, 0, 22+i*3.9).box(0, .05, 0, 3.8, .2, 3.8, shade(r.choice((0xCDB58C, 0xD6C29A)), r.uniform(.94, 1.05)), 'Sandstone', **Q) for j in range(4)]   # จากประตูศึกลงถนน
def ring(w, rad=26):
    """เส้นทางนำทางและคนเดินถนน: อ้อมวงเวียนแทนการตัดผ่านกลางสระ"""
    N, E = [tuple(p) for p in w.DATA['nodes']], [tuple(e) for e in w.DATA['edges']]; c = min(range(len(N)), key=lambda i: math.dist(N[i], C))
    ids = [c]+list(range(len(N), len(N)+7)); N += [None]*7; out = [e for e in E if c not in e]
    for i, k in enumerate(ids): N[k] = (C[0]+cos(i*45)*rad, C[1]+sin(i*45)*rad)
    for e in E:
        if c in e: o = e[0] if e[1] == c else e[1]; out.append((ids[round(math.degrees(math.atan2(N[o][1]-C[1], N[o][0]-C[0]))/45) % 8], o))
    w.DATA['nodes'], w.DATA['edges'] = N, out+[(ids[i], ids[(i+1) % 8]) for i in range(8)]
def build(root, w):
    F = {k.name: k for k in root.kids}; gone = clear(root)
    X, Z = np.meshgrid(np.arange(w.NX)*w.C+w.X0+w.C/2, np.arange(w.NZ)*w.C+w.Z0+w.C/2); d = np.hypot(X-C[0], Z-C[1]); dry = ~w.WATER
    w.S[(np.hypot(X+64, Z-120) < 26) & dry & ~w.ROADIN] = 17; w.S[(d < 46) & dry & ~w.ROADIN] = 14; w.S[(d < ROAD[1]+1) & dry] = 5      # พื้นดิน: ถนนอิฐเป็นวง
    circle(F); around(F); w.DATA['spawn'] = C; ring(w); print('  plaza cleared', len(gone), gone); return gone
