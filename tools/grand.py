"""เมืองแบบสวย: เปลี่ยนบ้าน วัด เรือ ปืน ของ kit.py เป็นแบบในภาพ concepts/world_models
ตัวสุ่มของเดิมเดินเท่าเดิมทุกครั้ง (รันของเดิมลงถังทิ้งก่อน) ตำแหน่งบ้าน เควส และสัตว์จึงไม่ขยับ"""
import sys, os, math, random
import numpy as np
sys.path.append(os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', 'concepts', 'world_models'))
import k3
from rbx import *
import kit as K, decor as D
GOLD, RED, TEAK, WOOD, DARK, WHITE, BRICK, IRON, BRONZE, ROPE, CLAY, THATCH, STONE, LEAF = k3.GOLD, k3.RED, k3.TEAK, k3.WOOD, k3.DARK, k3.WHITE, k3.BRICK, k3.IRON, k3.BRONZE, k3.ROPE, k3.CLAY, k3.THATCH, k3.STONE, k3.LEAF
TILE_G = 0x2F6B4A
gr = random.Random(8812)
class G(k3.M):
    """ชุดต่อบล็อกของภาพออกแบบ + จำวัสดุ; ไม่เอาพื้นตัวอย่าง คน และต้นไม้ของภาพ"""
    men = False; skirt = False
    def __init__(s): super().__init__(); s.mat = None; s.ms = []
    def p(s, k, c, size, col, r=(0, 0, 0), f=1): super().p(k, c, size, col, r, f); s.ms.append(s.mat)
    def use(s, mat): s.mat = mat; return s
    def slab(s, a, b, z, L, t, c, f=1):
        o = s.mat
        if o is None: s.mat = roofmat(c)
        super().slab(a, b, z, L, t, c, f); s.mat = o
    def roof(s, x, y, z, W, L, h, c, trim=None, gab=None, t=.5, yaw=0, rows=3, inset=.8, ov=.25):
        hay = roofmat(c) == 'Sand'; super().roof(x, y, z, W, L, h, c, trim, gab, t, yaw, rows if hay and not s.skirt else 0, inset, ov)
        if hay and s.skirt:          # เรือนไทยมีชายคาทับ เอาแถวจากเฉพาะช่วงบน
            with s.at(x, y, z, yaw):
              for q in (-1, 1):
                n = k3.V(q*h, W/2)/math.hypot(h, W/2)*(t/2+.05)
                for j in (.22, .46, .7): a = k3.V(q*W/2, -h)*j+k3.V(0, h); e = k3.V(q*W/2, -h)*(j-.03)+k3.V(0, h); s.slab(a+n, e+n, 0, L, .12, c, .84)
        elif hay and L > 6:       # ชายจากรุ่ย ๆ
            with s.at(x, y, z, yaw):
                n = int(L/1.5)
                for q in (-1, 1):
                    for i in range(n): s.b(q*(W/2+.1), -.75-.35*((i*7) % 3)/2, -L/2+(i+.5)*L/n, .3, .9, L/n*.8, c, (0, 0, q*20), .84+.06*((i*5) % 4))
    def thai(s, y, W, L, h, c, *a, **k):
        s.skirt = True; super().thai(y, W, L, h, c, *a, **k); s.skirt = False
        if roofmat(c) == 'Sand':
            n = int(L/1.6)
            for q in (-1, 1): [s.b(q*(W*.66+.05), y-h*.13-.8-.3*((i*7) % 3)/2, -L/2+(i+.5)*L/n, .3, .9, L/n*.8, c, (0, 0, q*18), .82+.06*((i*5) % 4)) for i in range(n)]
    def man(s, *a, **k): return super().man(*a, **k) if G.men else None
    def land(s, *a, **k): pass
    def sea(s, *a, **k): pass
    def tree(s, *a, **k): pass
    def palm(s, *a, **k): pass
def hsv(c): r, g, b = (v/255 for v in c); M_, m_ = max(r, g, b), min(r, g, b); d = M_-m_; h = 0 if d == 0 else (60*((g-b)/d % 6) if M_ == r else 60*((b-r)/d+2) if M_ == g else 60*((r-g)/d+4)); return h, 0 if M_ == 0 else d/M_, M_
def roofmat(c):
    if c is None: return None
    h, s, v = hsv(rgb(c))
    if 32 < h < 60 and v > .82: return 'SmoothPlastic'
    if 30 < h < 60: return 'Sand'
    if s < .12 and v > .75: return 'Plaster'
    return 'ClayRoofTiles'
def guess(col, size, earth):
    h, s, v = hsv(col); a = sorted(size)
    if s < .2 and v > .72: return 'Plaster' if a[1] > 1.5 else 'SmoothPlastic'
    if s < .24 and v > .4: return 'Slate' if a[1] > .8 else 'SmoothPlastic'
    if 34 <= h <= 52 and s > .5 and v > .68: return 'SmoothPlastic'
    if 8 <= h < 34 and v < .72 and s > .3: return earth if earth != 'Wood' else ('WoodPlanks' if a[1] > 1.3 and a[0] > .25 else 'Wood')
    if 70 < h < 165 and s > .3 and a[0] > .4: return 'Grass'
    return 'SmoothPlastic'
SPH = Tok(3)
def emit(b, m, earth='Wood', solid=True, shadow=True, anchored=True, tint=None):
    """รายการบล็อกของภาพออกแบบ -> ชิ้นส่วน Roblox ในกรอบ b"""
    for (k, c, s, R, col), mt in zip(m, m.ms):
        col = tuple(int(v) for v in col); a = sorted(s); sz = [float(v) for v in s]; q = B(b.o, *b.world(*map(float, c)), R=mm(b.R, tuple(float(v) for v in np.asarray(R).flatten())))
        kw = dict(solid=bool(solid and a[1] >= 1.1), shadow=bool(shadow and a[1] >= 1.3 and a[2] >= 2), anchored=anchored); mt = mt or guess(col, sz, earth)
        if tint: col = tint(col)
        if k == 'b': q.part(0, 0, 0, *sz, col, mt, **kw)
        elif k == 'w': q.part(0, 0, 0, *sz, col, mt, cls='WedgePart', **kw)
        elif k == 'c': q.part(0, 0, 0, sz[1], sz[0], sz[2], col, mt, r=(0, 0, 90), shape=2, **kw)
        elif max(sz)-min(sz) < .02: q.part(0, 0, 0, *sz, col, mt, shape=0, **kw)
        else: Inst('SpecialMesh', 'Mesh', q.part(0, 0, 0, *sz, col, mt, **kw), MeshType=SPH)
import boats, cannons, houses, temples
for mod in (boats, cannons, houses, temples): mod.M = G
from houses import stairs, rail, body, posts, window
def pick(L): return gr.choice(L)

# ================= บ้าน =================
WOODS = (0x8A5230, 0x7E4A2A, 0x9A5E36, 0x744425, 0xA06A3E); TILES = (0xB4532E, 0xA84A2A, 0xC25A30, 0x9C4327); HAY = (0xB99A5B, 0xA8894C, 0xC7A765)
KEEP = []           # จุดที่ห้ามวางของแต่งสวน (สัตว์ขี่ คน) เป็นสตัด
def clear(b, x, z, r=8): p = b.world(x, 0, z); return all((p[0]-a)**2+(p[2]-c)**2 > r*r for a, c in KEEP)
Q = dict(solid=False, shadow=False)
def lantern(b, x, y, z, c=0xFF9A46, lit=True, d=1.3):
    p = b.ball(x, y, z, d, c, 'Neon', **Q); [b.cyl(x, y+k, z, d*.55, .2, GOLD, **Q) for k in (-d*.52, d*.42)]; b.box(x, y-d*.95, z, .14, d*.45, .14, 0xB3261E, **Q)
    if lit: b.light(p, 0xFFA04A, 24, 1.4)
def vine(b, x, y, z, n=5, axis='z', c=(0x4E8A3A, 0x5F9A46, 0x3F7332), fl=None):
    for i in range(n):
        o = (i-(n-1)/2)*1.1; dx, dz = (0, o) if axis == 'z' else (o, 0); h = gr.uniform(.8, 2.6); b.box(x+dx, y-h, z+dz, .5 if axis == 'z' else 1.1, h+.5, 1.1 if axis == 'z' else .5, pick(c), 'Grass', **Q)
        if fl and gr.random() < .7: b.ball(x+dx*1.0+(.3 if axis == 'z' else 0), y-gr.uniform(0, h), z+dz+(0 if axis == 'z' else -.3), .55, fl, **Q)
def pots(b, x, z, y=0, n=2):
    for i in range(n): K_pot(b.at(x+gr.uniform(-.3, .3), y, z+i*1.9), gr.uniform(.8, 1.15))
def K_pot(b, s=1.):
    c = pick(K.BLOOM); b.cyl(0, 0, 0, 1.3*s, 1.1*s, pick((0x9A5636, 0x7E4630, 0x3D6A8F, 0xE3D6B8)), 'Slate', **Q); b.cyl(0, 1*s, 0, 1.5*s, .2*s, 0x8A4A2C, 'Slate', **Q); b.ball(0, 1.9*s, 0, 1.7*s, pick((0x4E8A3A, 0x3F7332)), 'Grass', **Q)
    for i in range(4): a = i*1.57+gr.random(); b.ball(math.cos(a)*.6*s, (2.1+.4*(i % 2))*s, math.sin(a)*.6*s, .6*s, c, **Q)
def hedge(b, x0, z0, x1, z1, fl=None):
    L = math.hypot(x1-x0, z1-z0); n = max(1, int(L/2.4)); yw = math.degrees(math.atan2(-(z1-z0), x1-x0))
    for i in range(n):
        t = (i+.5)/n; q = b.at(x0+(x1-x0)*t, 0, z0+(z1-z0)*t, yw+gr.uniform(-12, 12)); h = gr.uniform(1.5, 2.1); q.box(0, -.3, 0, L/n+.5, h, 1.7, pick((0x4D7F35, 0x568B3C, 0x43752F)), 'Grass', solid=False)
        if fl: [q.ball(gr.uniform(-1, 1), h-.2, gr.uniform(-.7, .7), .5, fl, **Q) for _ in range(2)]
def fence(b, x0, z0, x1, z1, c=0x8A6236):
    L = math.hypot(x1-x0, z1-z0); n = max(1, int(L/2)); yw = math.degrees(math.atan2(-(z1-z0), x1-x0)); q = b.at((x0+x1)/2, 0, (z0+z1)/2, yw)
    for y in (.9, 2): q.box(0, y, 0, L, .25, .22, c, 'Wood', **Q)
    for i in range(n+1): h = 2.7+.25*(i % 2); q.box(-L/2+L*i/n, -.4, 0, .42, h+.4, .42, shade(c, .92+.12*(i % 2)), 'Wood', **Q)
def veg(b, x, z, w=6, rows=3):
    for r in range(rows):
        q = b.at(x, 0, z+r*2.2); q.box(0, -.3, 0, w, .7, 1.5, 0x6A4A30, 'Ground', **Q); kind = gr.randrange(3)
        for i in range(int(w/1.3)):
            X = -w/2+.8+i*1.3; h = gr.uniform(.7, 1.3); q.ball(X, .4+h*.4, 0, 1*h, (0x6FA83C, 0x4E8A3A, 0x86B34A)[kind], 'Grass', **Q)
            if kind == 1: q.ball(X+.3, .8, -.3, .4, 0xD4452D, **Q)
def yard(b, w, L, lot, rich=1.):
    """สวนข้างบ้าน ด้าน -X และหัวท้าย อยู่ในแปลงเดิม"""
    e = lot-1.2; fl = pick(K.BLOOM)
    if clear(b, -e, 0, 14):
        k = gr.random()
        if k < .45: fence(b, -e, -e, -e, e); 
        elif k < .8: hedge(b, -e, -e*.9, -e, e*.9, fl if gr.random() < .6 else None)
        if gr.random() < .5*rich and e-w/2 > 5.5: veg(b, -(e+w/2)/2-.6, gr.uniform(-L*.3, 0), min(6, e-w/2-2.6))
        else: [K_pot(b.at(-w/2-gr.uniform(1.6, 3), 0, -L/2+2+i*gr.uniform(3, 5)), gr.uniform(.9, 1.4)) for i in range(3)]
    if clear(b, 0, e, 12):
        if gr.random() < .55: hedge(b, -e*.8, e, e*.3, e, pick(K.BLOOM) if gr.random() < .5 else None)
        elif gr.random() < .6: fence(b, -e, e, e*.6, e)
    for _ in range(int(3*rich)):
        x, z = gr.uniform(-e, e), gr.choice((-1, 1))*gr.uniform(L/2+2.5, max(e, L/2+3))
        if clear(b, x, z): K.bush(b.at(x, 0, z, gr.uniform(0, 360)), gr.uniform(.6, 1.1), pick(K.BLOOM) if gr.random() < .6 else None)
def thai_house(b, big=False, thatch=None, plain=False):
    r = K.rnd; thatch = r.random() < .45 if thatch is None else thatch
    w, L = (r.choice([16, 18]), r.choice([26, 30])) if big else (r.choice([13, 14, 15]), r.choice([18, 20, 22])); r.choice(K.TEAK); r.choice(K.THATCH if thatch else K.TILE)
    side = None if plain else STREET(b)
    if side is not None and gr.random() < .62: return shophouse(B(b.o, *b.p, yaw=side), big)
    if big and not plain and gr.random() < .4: return cluster(b, thatch)
    if thatch and not big and not plain and gr.random() < .45: return hut(b, w, L)
    b = b.model('ThaiHouse'); b.o.set('LevelOfDetail', Tok(1)); c = pick(WOODS); rc = pick(HAY if thatch else TILES); m = G(); fy, h, rh = 6.2, 8.4, w*.74; X = w/2; vw = 7
    posts(m, (-X+.7, X-.7), (-L/2+.9, 0, L/2-.9), fy, WOOD, 1.05, -1); posts(m, (X+vw-.8,), (-L/2+.9, 0, L/2-.9), fy-.5, WOOD, .95, -1); [m.bar((-X-.4, fy-.75, z), (X+vw+.2, fy-.75, z), .5, .6, WOOD) for z in (-L/2+.9, 0, L/2-.9)]
    m.b(0, fy-.55, 0, w+.8, .6, L+.8, c, f=.75); body(m, fy, w, L, h, c, 3 if L > 21 else 2)
    n = int(vw/1.15); [m.use('WoodPlanks').b(X+.6+(i+.5)*vw/n, fy-.65, 0, vw/n-.07, .5, L+.4, 0x9A6238, f=1-.09*(i % 3)) for i in range(n)]; m.use(None)
    sz = -L*.3; xe = X+vw+.3; rail(m, (xe, -L/2), (xe, sz-2.2), fy-.15, c); rail(m, (xe, sz+2.2), (xe, L/2), fy-.15, c); [rail(m, (X+.5, z), (xe, z), fy-.15, c) for z in (-L/2, L/2)]
    stairs(m, xe+.1, fy-.1, sz, 3.8, 6, c, -90); m.thai(fy+h, w*1.32, L+3.4, rh, rc, DARK, c)
    m.b(0, fy+h-.4, 0, w+.5, .5, L+.5, c, f=.7); k = gr.random()
    if k < .35:     # หลังคามุขเหนือบันได
        posts(m, (X+vw-.6,), (sz-3, sz+3), fy+6.6, WOOD, .5, fy-.2)
        with m.at(X+4.8, 0, sz): m.roof(0, fy+6.6, 0, 8.4, 9.6, 3.4, rc, DARK, c, .45, 90)
    elif k < .6 and not thatch: m.slab((X+3.2, fy+h-.9), (X+vw+1.6, fy+h-3.2), 0, L*.8, .35, rc, .9); posts(m, (X+vw+.2,), (-L*.36, L*.36), fy+h-2.6, WOOD, .45, fy-.2)
    for e in (-1, 1): m.b(0, fy+h+rh*.22, e*(L/2+.75), 2.2, .3, .3, DARK); m.bc(0, fy+h+rh*.42, e*(L/2+.82), 1.5, 1.5, .25, c, (0, 0, 45), .75); m.bc(0, fy+h+rh*.42, e*(L/2+.9), .8, .8, .25, GOLD if big else 0xA8683E, (0, 0, 45))
    emit(b, m)
    for x, z in ((X, L*.2), (-X, 0)):        # หน้าต่างมีไฟกลางคืน
        if gr.random() < .7: b.box(x+(.34 if x > 0 else -.34), fy+3, z, .12, 2.6, 1.9, 0x2F2015, 'Wood', name='Window', **Q).tag('NightWindow')
    if gr.random() < .4: lantern(b, X+3.4, fy+6.2, sz+gr.choice((-3.4, 3.4)))
    for i in range(gr.randint(1, 3)): K_pot(b.at(X+vw-.6, fy-.1, L/2-1.6-i*2.1), gr.uniform(.6, .85))
    j = gr.random()
    if j < .3: b.box(X+3.6, fy-.1, L*.22, 3.4, .5, 4.6, 0x8C2F2A, 'Fabric', **Q); b.box(X+3.6, fy+.4, L*.22, 1.6, .7, 1.6, 0x7A4A2A, 'WoodPlanks', **Q); D.jar(b.at(X+3.6, fy+1.1, L*.22), .32)
    elif j < .55: [D.basket(b.at(X+2+i*2.4, fy-.1, L*.3), 1.8, .9, pick((0xE98A3A, 0x8FBF4A, 0xE9D9A8, 0xC4452D)), 5, .6) for i in range(2)]
    elif j < .7: b.box(X+.7, fy+5.6, L*.1, .12, .12, 6, 0xD9C9A0, **Q); [b.box(X+.7, fy+2.4, L*.1-2.2+i*1.9, .12, 3.2, 1.6, pick(D.CLOTH), 'Fabric', **Q) for i in range(3)]
    if gr.random() < .35: vine(b, -X-.4, fy+gr.uniform(3, 6), gr.uniform(-L*.3, L*.3), 6, 'z', fl=pick(K.BLOOM))
    if gr.random() < .75: [D.jar(b.at(xe+1.2+i*2.3, 0, L*.3+(i % 2)), gr.uniform(.8, 1.2)) for i in range(gr.randint(1, 3))]
    D.under_house(b, w, L); yard(b, w, L, 19.2 if big else 15.2); PATHS.append((b.world(xe+7.4, 0, sz), b.world(xe+13, 0, sz)))
def hut(b, w, L):
    """กระท่อมไม้ไผ่ หลังคาจาก"""
    b = b.model('BambooHut'); b.o.set('LevelOfDetail', Tok(1)); m = houses.h1.__wrapped__() if hasattr(houses.h1, '__wrapped__') else houses.h1(); q = b.at(0, 0, 0, -90); emit(q, m); lantern(b, 7.4, 7.4, 1.5) if gr.random() < .4 else None
    yard(b, 14, 18, 15.2, .8); PATHS.append((b.world(12, 0, 3), b.world(17, 0, 3)))
def cluster(b, thatch):
    """เรือนหมู่สามหลังบนชานเดียว"""
    b = b.model('HouseCluster'); b.o.set('LevelOfDetail', Tok(1)); m = G(); c = pick(WOODS); fy = 6.2; T_ = [pick(HAY if thatch else TILES) for _ in range(3)]
    n = 18; [m.use('WoodPlanks').b(-17+(i+.5)*34/n, fy-.65, 0, 34/n-.07, .5, 30, 0x9A6238, f=1-.08*(i % 3)) for i in range(n)]; m.use(None); posts(m, (-16, -5.5, 5.5, 16), (-14, 0, 14), fy-.5, WOOD, 1, -1); [m.bar((-17, fy-.8, z), (17, fy-.8, z), .5, .6, WOOD) for z in (-14, 0, 14)]
    for i, (x, z, yw, W, Ln) in enumerate(((-11.6, .5, 0, 9.4, 17), (11.6, .5, 180, 9.4, 17), (0, 10, 90, 8.6, 12))):
        with m.at(x, 0, z, yw): m.b(0, fy-.2, 0, W+.7, .5, Ln+.7, c, f=.75); body(m, fy+.3, W, Ln, 7.6, c, 2); m.thai(fy+7.9, W*1.3, Ln+2.8, W*.78, T_[i], DARK, c)
    rail(m, (-17, -15), (-2.4, -15), fy-.15, c); rail(m, (2.4, -15), (17, -15), fy-.15, c); [rail(m, (x, -15), (x, 15), fy-.15, c) for x in (-17, 17)]; stairs(m, 0, fy-.1, -15.1, 4.4, 4, c); emit(b, m)
    q = b.at(0, fy-.15, -5); q.box(0, 0, 0, 4.6, 1.3, 4.6, 0x7A4A2A, 'WoodPlanks'); q.box(0, 1.2, 0, 4, .25, 4, 0x5A3E28, 'Ground', **Q); K.tree(q.at(0, 1.2, 0), 'frangipani', .5)
    for x, z in ((-4.5, -13), (4.5, -13), (-4, 3), (4, 3)): K_pot(b.at(x, fy-.1, z), 1)
    [lantern(b, x, fy+5.8, -7.4, lit=x > 0) for x in (-6.2, 6.2)]; [D.jar(b.at(-12+i*2.6, 0, -17), 1.1) for i in range(3)]; b.box(0, fy-.1, 1.6, 5, .15, 3.4, 0xB23428, 'Fabric', **Q); [D.under_house(b.at(x, 0, 0), 12, 18) for x in (-9, 9)]; PATHS.append((b.world(0, 0, -20), b.world(0, 0, -26)))
def shopunit(m, b, i, W=15.):
    c = (0x9A5E36, 0x7E4A2A, 0xA87246, 0x8A5230)[i % 4]; cl = ((0xB3261E, WHITE), (0x24407A, 0xE8DCC0), (0x2F6B4A, WHITE), (0xD9A233, 0x8C2F2A), (0x7B3F61, 0xF1E6CE))[i % 5]; w = W-.4
    m.b(0, -.6, 0, W, 1.5, 15, 0x8A5A34); m.b(0, .9, 6.9, w, 8, .6, c); [m.b(q*(w/2-.2), .9, 1.9, .5, 8, 10.4, c) for q in (-1, 1)]; m.b(0, .9, 1.6, w-1, 7.8, .3, 0x5A3A22); m.b(0, 8.8, 1.6, W, .7, 12, c, f=.7); m.b(0, 9.5, 2, w, 7, 10, c, f=1.08)
    for k in range(7): m.b(-w/2+w*k/6, 9.5, -3.05, .26, 7, .3, c, f=.75)
    for x in (-W*.29, 0, W*.29): m.b(x, 10.7, -3.1, 2.8, 4.1, .3, DARK); [m.b(x+e*1.75, 10.7, -3.45, .9, 4.1, .2, c, (0, e*35, 0), 1.3) for e in (-1, 1)]; m.b(x, 10.2, -3.3, 4, .4, .7, c, f=.7)
    rail(m, (-w/2, -5.6), (w/2, -5.6), 9.4, c, 2); m.b(0, 9, -4.5, w, .4, 2.8, c, f=.8); [m.rod((x, -.4, -7), (x, 9, -7), .55, WOOD) for x in (-W*.45, W*.45)]
    for j in range(6): m.b(-W*.41+j*W*.164, 7.5, -7.6, W*.164, .3, 6, cl[j % 2], (-14, 0, 0)); m.b(-W*.41+j*W*.164, 6, -10.45, W*.155, .9, .15, cl[j % 2])
    m.b(0, .9, 7.35, 3, 6, .25, DARK); m.b(0, 6.9, 7.4, 4, .45, .5, c, f=.65); [m.b(q*1.8, .9, 7.4, .5, 6.2, .4, c, f=.65) for q in (-1, 1)]; 
    for x in (-W*.32, W*.32): m.b(x, 3.2, 7.3, 2.6, 3, .25, DARK); m.b(x, 2.7, 7.5, 3.6, .45, .7, c, f=.65); m.b(x, 6.2, 7.4, 3.4, .35, .5, c, f=.65); [m.b(x+e*1.7, 3.2, 7.45, .8, 3, .25, c, f=1.25) for e in (-1, 1)]
    for x in (-W*.32, 0, W*.32): m.b(x, 10.9, 7.1, 2.6, 3.4, .3, DARK); m.b(x, 10.4, 7.3, 3.6, .4, .7, c, f=.65); [m.b(x+e*1.75, 10.9, 7.4, .85, 3.4, .25, c, (0, -e*25, 0), 1.25) for e in (-1, 1)]
    for x in (-w/2+.3, -W*.16, W*.16, w/2-.3): m.b(x, 0, 7.25, .5, 16.4, .35, c, f=.68)
    m.b(0, 8.7, 7.3, w, .5, .5, c, f=.68); m.p('b', (0, 8.1, 9), (W*.6, .3, 4), 0xB99A5B, (22, 0, 0)); [m.b(x, -.4, 10.4, .35, 8, .35, WOOD) for x in (-W*.27, W*.27)]
    for q in (-1, 1): [m.b(q*(w/2+.05), 0, z, .3, 16.4, .45, c, f=.68) for z in (-2.8, 2, 6.8)]; m.b(q*(w/2+.1), 3.4, 4.4, .2, 3, 2, DARK); m.b(q*(w/2+.1), 11, 2, .2, 3.4, 2.4, DARK); m.b(q*(w/2+.2), 10.6, 2, .4, .4, 3.4, c, f=.65)
    r = (0xB4532E, 0x8A4A2E, 0xA84A2A, 0xB99A5B)[i % 4]; m.roof(0, 16.4, 1.6, 15.5, W+.2, 6, r, DARK, c, .5, 90) if i % 2 else m.roof(0, 16.4, 1.6, W+.4, 15.2, 6, r, DARK, c, .5, 0)
    b.box(0, .9, -3.6, W*.75, 2.6, 2.6, 0x8A5A34, 'WoodPlanks'); b.box(0, 1, -5.0, W*.73, 2, .16, cl[0], 'Fabric', **Q)
    b.box(0, 9.7, -5.95, W*.5, 1.5, .25, 0x7E1F1A, 'Wood', **Q); [b.box(x, 9.7, -6.1, .25, 1.5, .1, GOLD, **Q) for x in (-W*.25, W*.25)]; [b.box(-W*.16+j*W*.11, 10.2, -6.1, W*.06, .5, .08, GOLD, **Q) for j in range(4)]
def shophouse(b, big=False):
    """ห้องแถวสองชั้นสองคูหา หน้าร้านหันหาถนน"""
    b = b.model('Shophouse'); b.o.set('LevelOfDetail', Tok(1)); m = G(); n = 2; W = 18. if big else 14.6; i0 = gr.randrange(20)
    for u in range(n):
        q = b.at((u-.5)*W, 0, 3.4 if big else 2.4); i = i0+u*3
        with m.at((u-.5)*W, 0, 3.4 if big else 2.4): shopunit(m, q, i, W)
        g = B(q.o, *q.world(0, .5, -.8), R=q.R); D.goods(g, i % 8); lantern(q, -W*.45, 6.2, -8, 0xFF7A3C, lit=u == 0)
        if gr.random() < .6: K_pot(q.at(W*.4, 0, -9.2), 1.1)
        if gr.random() < .5: D.basket(q.at(-W*.3, 0, -9), 2.4, 1.4, pick((0xE98A3A, 0x8FBF4A, 0xE9D9A8, 0xC4452D)), 6, .85)
        for x in (-W*.3, W*.1, W*.32): K_pot(q.at(x, 9.4, -5), .55)
    emit(b, m); e = 19 if big else 15
    if clear(b, 0, e, 12): hedge(b, -e*.8, e-1, e*.8, e-1); D.firewood(b.at(-6, 0, e-4)); D.jar(b.at(5, 0, e-4), 1)

# ================= หลังคาวัดวัง =================
def gable_art(m, x, y, z, W, h, e, c=GOLD, bg=RED):
    """ลายหน้าบัน: พุ่มข้าวบิณฑ์กลางกับกระหนกสองข้าง"""
    m.bc(x, y+h*.36, z, W*.17, W*.17, .3, c, (0, 0, 45)); m.bc(x, y+h*.36, z+e*.1, W*.09, W*.09, .35, bg, (0, 0, 45)); m.bc(x, y+h*.36, z+e*.16, W*.045, W*.045, .4, 0x2FA08A, (0, 0, 45)); m.b(x, y+h*.52, z, W*.05, h*.22, .3, c)
    for q in (-1, 1):
        for i, (a, v, s) in enumerate(((.16, .13, .11), (.26, .09, .085), (.35, .05, .06))): m.bc(x+q*W*a, y+h*v+.3, z, W*s, W*s*.45, .3, c, (0, 0, q*(35-i*10))); m.bc(x+q*W*(a-.02), y+h*(v+.1)+.2, z, W*s*.7, W*s*.3, .3, c, (0, 0, q*(-40)), .9)
def grandroof(m, y, W, L, h, c, edge, n=3, trim=GOLD, step=.17, bells=True):
    m.wat(y, W, L, h, c, edge, n, RED, trim, step, min(1., W/26))
    for i in range(n):
        Li = L*(1-step*i); yi = y+h*.17*i
        for e in (-1, 1):
            gable_art(m, 0, yi, e*(Li/2-.42), W*.6, h, e, trim) if W > 9 else None; k = max(3, int(h/2.2))      # ใบระกา
            for q in (-1, 1):
                for j in range(k): t = (j+.6)/k; m.bc(q*W*.31*t, yi+h*(1-t)+1.05, e*Li/2, .28, 1.1*min(1, W/22), .5, trim, (0, 0, -q*(24+20*t)))
        m.b(0, yi+h+.35, 0, .5, .5, Li-1, trim)
    if bells:
        k = int(L/3)
        for q in (-1, 1):
            m.bar((q*W*.545, y-h*.27, -L*.47), (q*W*.545, y-h*.27, L*.47), .5, .45, trim)
            for j in range(k): m.b(q*W*.545, y-h*.27-.95, (j-(k-1)/2)*L*.93/k, .28, .5, .28, trim, f=.9)
def roof_thai(b, y, w, L, rh, color, trim, mat='ClayRoofTiles', tiers=3, edge=GOLD, chofa=True):
    if w < 14: b.box(0, y-1, 0, w*.8, 3, L*.7, 0x7E1F1A, 'Wood'); y += 2.2      # หลังคาซุ้มประตู ยกขึ้นไม่ให้ชายคาบังป้าย
    m = G(); grandroof(m, y, w*1.09, L, rh*1.18, color, trim, tiers, edge, bells=w > 14); emit(b, m)
def spire(m, y, w, n=7, a=0xB3401E, bb=TILE_G):
    """ยอดมณฑปซ้อนชั้น คืนความสูงปลายยอด"""
    s = w/(n+1.2)
    for i in range(n):
        W = w-i*s; h = s*.72; m.b(0, y, 0, W, h*.36, W, GOLD); m.use('ClayRoofTiles').b(0, y+h*.36, 0, W*.93, h*.64, W*.93, bb if i % 2 == 0 else a); m.use(None)
        for q in range(4):
            with m.at(0, 0, 0, 90*q): m.p('w', (0, y+h*.8, -W/2+.1), (W*.26, h*1.1, .5), GOLD, (0, 180, 0)); m.bar((W/2-.1, y+h*.3, -W/2+.1), (W/2+.35*s, y+h*1.15, -W/2-.35*s), .16*s, .16*s, GOLD)
        y += h
    for i, (k, hh) in enumerate(((1.15, .5), (.85, .5), (.62, .55), (.42, .7), (.26, .9), (.12, 2.4))): m.b(0, y, 0, s*k, s*hh, s*k, GOLD, f=1-.08*(i % 2)); y += s*hh
    return y
def naga(m, x, y0, z0, y1, z1, c=TILE_G, k=1.):
    m.path([(x, y0+1.4*k, z0), (x, y1+1.4*k, z1), (x, y1+2.3*k, z1-1.6*k), (x, y1+4.6*k, z1-2.2*k), (x, y1+5.6*k, z1-3.4*k)], (1.2*k, 1.2*k, 1.1*k, 1*k), c); n = max(2, int(abs(z1-z0)/1.6))
    for i in range(n): t = (i+.5)/n; m.bc(x, y0+(y1-y0)*t+2.1*k, z0+(z1-z0)*t, .3, .8*k, .8*k, GOLD, (45, 0, 0))
    m.b(x, y1+4.9*k, z1-3.6*k, .9*k, .5*k, 1.6*k, GOLD); m.b(x, y1+4.5*k, z1-3.7*k, .7*k, .4*k, 1.3*k, 0xB3261E); m.b(x, y1+5.9*k, z1-2.8*k, .4*k, 1.8*k, .8*k, GOLD); [m.b(x+q*.5*k, y1+5.5*k, z1-3.3*k, .15*k, .4*k, .4*k, 0x14100E) for q in (-1, 1)]
def hall(b, name, w, L, color, trim, wall=K.WHITE, base=3, h=16, spire=False, tiers=3, columns=True, wmat='Plaster'):
    """โบสถ์/พระที่นั่ง เดินเข้าได้ หน้าหัน -Z ขนาดฐานเท่าของเดิม"""
    b = b.model(name); b.o.set('LevelOfDetail', Tok(1)); m = G(); y = 0; pal = 'WAT' not in name.upper() and name not in ('Ubosot', 'WihanLuang')
    for i in range(base):
        g = (base-i)*3; W_, L_ = w+g*2, L+g*2; b.box(0, y-(1 if i == 0 else 0), 0, W_, 1.6+(1 if i == 0 else 0), L_, shade(K.WHITE, .9+.05*i), 'Plaster'); m.b(0, y+1.25, 0, W_+.6, .36, L_+.6, 0xF4ECD8); m.b(0, y+.05, 0, W_+.5, .4, L_+.5, 0xCDBFA0); y += 1.6
        if i == base-1:
            for q in (-1, 1): k = int(L_/2.4); [m.bc(q*(W_/2+.05), y-.85, -L_/2+(j+.5)*L_/k, .3, .85, .85, GOLD, (45, 0, 0)) for j in range(k)]; k = int(W_/2.4); [m.bc(-W_/2+(j+.5)*W_/k, y-.85, q*(L_/2+.05), .85, .85, .3, GOLD, (0, 0, 45)) for j in range(k)]
    st = int(y/.8)
    for sg in (-1, 1):
        for i in range(st): b.box(0, 0, sg*(L/2+base*3+(st-i)*1.1-.55), 10, .8*(i+1), 1.2, STONE, 'Slate')
        with m.at(0, 0, 0, 0 if sg < 0 else 180): [naga(m, x, y-.6, -(L/2+base*3-.5), .2, -(L/2+base*3+st*1.1), TILE_G, .9) for x in (-5.8, 5.8)]
    t = 1.6; n = max(3, int(L*.8/9)); FR = 0x7E1F1A
    for sg in (-1, 1):
        b.box(sg*(w/2-t/2), y, 0, t, h, L*.8, wall, wmat); [b.box(k*(w/4+2), y, sg*L*.4, w/2-4, h, t, wall, wmat) for k in (-1, 1)]; b.box(0, y+11, sg*L*.4, 9, h-11, t, wall, wmat)
        m.b(sg*(w/2+.06), y, 0, .3, 1.3, L*.8+.4, 0xCDBFA0); m.b(sg*(w/2+.06), y+h-1.2, 0, .3, 1, L*.8+.4, GOLD); m.b(sg*(w/2-t-.05), y+h-2.4, 0, .2, 2, L*.8-t*2, FR); m.b(sg*(w/2-t-.12), y+h-2.7, 0, .2, .35, L*.8-t*2, GOLD)
        for i in range(n):          # หน้าต่างซุ้มทอง
            z = -L*.4+L*.8*(i+.5)/n; x = sg*(w/2+.12); m.b(x, y+3.6, z, .5, 6.6, 2.8, FR); m.b(x+sg*.1, y+3.6, z, .5, 6.6, .22, GOLD); [m.b(x+sg*.1, y+3.4, z+a*1.65, .7, 7.2, .45, GOLD) for a in (-1, 1)]; m.b(x+sg*.15, y+2.9, z, .9, .6, 4.4, GOLD); m.b(x+sg*.1, y+10.4, z, .8, .5, 4.2, GOLD)
            m.p('w', (x+sg*.1, y+11.8, z-1), (.6, 1.9, 2), GOLD, (0, 0, 0)); m.p('w', (x+sg*.1, y+11.8, z+1), (.6, 1.9, 2), GOLD, (0, 180, 0)); m.b(x+sg*.1, y+12.5, z, .45, 1.6, .4, GOLD); m.b(sg*(w/2-t-.06), y+3.6, z, .2, 6.6, 2.8, FR)
            if i < n-1: z2 = z+L*.4/n; m.b(sg*(w/2+.35), y, z2, .8, h-1, 1.2, wall); m.b(sg*(w/2+.45), y+h-2.4, z2, 1.1, 1, 1.6, GOLD); m.b(sg*(w/2+.45), y, z2, 1.1, .9, 1.6, GOLD)
        for k in (-1, 1): m.b(k*4.9, y, sg*(L*.4+.95), .8, 11.4, .5, GOLD); m.b(k*3.3, y, sg*(L*.4+1.4), 2.6, 10.6, .25, FR, (0, k*sg*58, 0)); m.b(k*3.3, y+3, sg*(L*.4+1.4), 1.6, 4, .35, GOLD, (0, k*sg*58, 0))
        m.b(0, y+11, sg*(L*.4+1), 11.4, .8, .7, GOLD); m.roof(0, y+11.8, sg*(L*.4+1.05), 11, .8, 3.6, GOLD, None, FR, .5, 0, 0, 0)
        if columns:
            for x in (-w/2+1.6, -w/6, w/6, w/2-1.6):
                b.box(x, y, sg*(L/2-1.6), 1.7, h, 1.7, wall if wall != 0xE8C35A else GOLD, wmat); z = sg*(L/2-1.6)
                for yy, s_, hh, cc in ((0, 2.5, .8, GOLD), (.8, 2.1, .5, FR), (h-1, 2.7, 1, GOLD), (h-1.7, 2.2, .7, FR), (h-2.5, 1.95, .5, GOLD)): m.b(x, y+yy, z, s_, hh, s_, cc)
                for a in (-1, 1): m.bar((x+a*.7, y+h-2.6, z), (x+a*2, y+h, z), .3, .5, GOLD)
    b.box(0, y+h-.6, 0, w-1.2, .8, L-2.4, 0x7E1F1A, 'Wood'); W = (w+4)*1.09; H_ = w*.62*1.18; grandroof(m, y+h+1, W, L+6, H_, color, trim, tiers)
    if spire:
        with m.at(0, 0, 0, 90): grandroof(m, y+h+1, w*.8*1.09, w+18, w*.58*1.18, color, trim, 2, bells=False)
        yy = y+h+w*.6; c = w*.62; m.b(0, yy, 0, c, w*.24, c, 0x7E1F1A); [m.b(a*c/2, yy, q*c/2, .8, w*.24, .8, GOLD) for a in (-1, 1) for q in (-1, 1)]; globals()['spire'](m, yy+w*.24, c*1.16, 7, color, trim)
    # ข้างใน: พรมแดง แท่นพระ เชิงเทียน โคม
    b.box(0, y, -L*.05, 6, .12, L*.7, 0x9C1F1B, 'Fabric', **Q); [b.box(x, y, -L*.05, .4, .15, L*.7, GOLD, **Q) for x in (-3, 3)]; q = b.at(0, y, L*.27)
    q.box(0, 0, 0, w*.42, 1.6, 7, 0x7E1F1A, 'Wood'); q.box(0, 1.6, 0, w*.42+.6, .4, 7.4, GOLD); q.box(0, 2, .6, w*.3, 1, 5, 0xC98A24, **Q)
    if not pal: k = G(); temples.buddha(k, 0, 3, .6, min(.78, w/42)); emit(q, k)
    else: q.box(0, 3, .4, 4, 1, 3.4, RED, 'Fabric', **Q); q.box(0, 3, 2, 4.4, 5, .5, GOLD, **Q); q.box(0, 4, 1.7, 3.4, 3.4, .3, RED, 'Fabric', **Q); [q.box(a*2.3, 3, .6, .5, 2.2, 3, GOLD, **Q) for a in (-1, 1)]
    for x in (-w*.18, w*.18): p = q.cyl(x, 2, -2.6, .3, 1.4, 0xF1E6CE, **Q); f = q.ball(x, 3.7, -2.6, .5, 0xFFC25A, 'Neon', **Q); [q.cyl(x*1.12, 2, -1.6, 1, .8, 0x3D6A8F, 'SmoothPlastic', **Q), q.ball(x*1.12, 3.2, -1.6, 1, 0xF08FB4, **Q)]
    for z in (-L*.2, L*.12): lantern(b, 0, y+h-3, z, 0xFFB45A, True, 2); b.box(0, y+h-2, z, .12, 2, .12, GOLD, **Q)
    emit(b, m); return y

# ================= เจดีย์ ปรางค์ พระ =================
def chedi(b, s=1.0, color=0xD8CFBB, niches=True, gold=False, mat='Concrete'):
    b = b.model('Chedi'); b.o.set('LevelOfDetail', Tok(1)); c = GOLD if gold else color; k = 1.82*s; m = G().use('SmoothPlastic' if gold else {'Concrete': 'Plaster'}.get(mat, mat)); m.b(0, -1.5, 0, 22*k, 1.6, 22*k, c, f=.9); temples.chedi(m, 0, 0, k, c, GOLD, 0, niches)
    if niches:
        for a in range(4):
            with m.at(0, 0, 0, 90*a, k): [m.b(0, 0, -11.4-i*.75, 4.2, 6.6*(1-(i+1)/8), .8, c, f=.86+.05*(i % 2)) for i in range(7)]; [m.bar((q*2.5, 6.8, -10.6), (q*2.5, .7, -16.6), .7, 1, c, .95) for q in (-1, 1)]; m.use('SmoothPlastic').roof(0, 12.3, -9.6, 5, .5, 2.7, GOLD, None, None, .3, 0, 0); m.b(0, 7.2, -9.72, 1, 1.1, .3, GOLD); m.b(0, 8.3, -9.72, .6, .9, .3, GOLD); m.use('Plaster')
        for i in range(12): a = i*math.pi/6; m.use('SmoothPlastic').ball(5.55*k*math.cos(a), 11.6*k, 5.55*k*math.sin(a), .7*k, GOLD)
    if s > .3: m.use('SmoothPlastic'); [m.cy(0, y*k, 0, d*k, .35*k, GOLD) for y, d in ((10.6, 12.2), (20.1, 6.6), (24, 5.6))]
    emit(b, m, 'Brick')
def prang(b, s=1.0, color=0x9C5B3C, ruined=False):
    b = b.model('Prang'); b.o.set('LevelOfDetail', Tok(1)); k = 2.33*s; m = G().use('Brick'); m.b(0, -1.5, 0, 24*k, 1.6, 24*k, color, f=.85); temples.prang(m, 0, 0, k, color, GOLD, 0, True, 4 if ruined else 0); emit(b, m, 'Brick')
    for a in range(4):          # พระในซุ้ม
        q = b.at(0, 0, 0, a*90); g = 0x9A9282 if ruined else GOLD; q.box(0, 9.2*k, -8.55*k, 1.9*k, .5*k, .7*k, g, **Q); q.box(0, 9.7*k, -8.55*k, 1.1*k, 1.3*k, .55*k, g, **Q); q.ball(0, 11.4*k, -8.55*k, .8*k, g, **Q)
    if ruined:
        for _ in range(26): a = gr.randrange(4); y, r_ = pick(((3, 11), (6, 9.6), (8.7, 8), (17.5, 6), (22, 5.6))); b.at(0, 0, 0, a*90).box(gr.uniform(-.7, .7)*r_*k, (y-.2)*k, -(r_-gr.uniform(0, 1))*k, gr.uniform(1.6, 4)*k**.5, .7, gr.uniform(1.6, 3), pick((0x5E7F3E, 0x6F8F46, 0x4D7035)), 'Grass', **Q)
        for a in range(4): vine(b.at(0, 0, 0, a*90), gr.uniform(-4, 4)*k, 8.6*k, -8.9*k, 7, 'x')
def buddha(b, s=1.0):
    b = b.model('Buddha'); b.o.set('LevelOfDetail', Tok(1)); m = G(); y = temples.base(m, -.5, 22*s, 17*s, 5.5*s, 0xE3DAC6, 3, 1*s); k = int(18*s/1.5); [m.b(-9*s+(i+.5)*18*s/k, y-1.1, -7.6*s, 1, 1.2, .5, GOLD) for i in range(k)]; m.b(0, y, .5*s, 19*s, 1.2*s, 13*s, 0x7E1F1A); m.b(0, y+1.2*s, .5*s, 20*s, .5*s, 14*s, GOLD); m.use('SmoothPlastic'); temples.buddha(m, 0, y+1.7*s, 0, 1.75*s); emit(b, m)
    q = b.at(0, y, 0); H_ = 1.75*s*14.5
    for x in (-8.6, 8.6): q.box(x*s, 1.6*s, 5.4*s, 1.2*s, H_+2, 1.2*s, 0x7E1F1A, 'Wood'); q.box(x*s, H_+1, 5.4*s, 1.8*s, 1, 1.8*s, GOLD, **Q)
    for x in (-6, 6): K_pot(b.at(x*s, 0, -10.5*s), 1.2)

# ================= กำแพง ประตู ป้อม =================
def sema_wall(b, L, h, t, color, mat, gap=7, cap=True, tooth=True):
    OLD['sema_wall'](b, L, h, t, color, mat, gap, cap, tooth); city = h > 15
    b.box(0, -1, 0, L+.6, 2.6 if city else 1.8, t+(1.6 if city else .8), shade(color, .84), mat); b.box(0, 2.6 if not city else 2.5, 0, L+.6, .5, t+.5, shade(color, 1.07), mat, shadow=False)
    if city:
        b.box(0, h*.62, 0, L+.6, .7, t+.7, shade(color, .82), mat, shadow=False); b.box(0, h-2, 0, L+.6, .6, t+.8, shade(color, 1.1), mat, shadow=False)
        for sg in (-1, 1): b.box(gr.uniform(-L*.3, L*.3), -1, sg*(t/2+.9), 3.4, h*.9, 2, shade(color, .93), mat)
        for _ in range(3): sg = gr.choice((-1, 1)); b.box(gr.uniform(-L*.45, L*.45), gr.uniform(3.4, h-3), sg*(t/2+.04), gr.uniform(1.6, 3.4), gr.uniform(.5, 1.1), .16, shade(color, gr.choice((.74, 1.2, .82))), mat, **Q)
        if gr.random() < .55:         # เถาวัลย์ห้อยจากสันกำแพง ยาวสั้นไม่เท่ากัน
            sg = gr.choice((-1, 1)); x0 = gr.uniform(-L*.35, L*.35); n = gr.randint(7, 13); fl = pick(K.BLOOM) if gr.random() < .4 else None
            for i in range(n):
                H_ = gr.uniform(1.2, 3)+5.5*math.sin(math.pi*(i+.5)/n)*gr.random(); X = x0+(i-n/2)*.85; b.box(X, h+.7-H_, sg*(t/2+.55), gr.uniform(.35, .7), H_, .3, pick((0x4E8A3A, 0x5F9A46, 0x3F7332)), 'LeafyGrass', r=None, **Q); b.ball(X+gr.uniform(-.3, .3), h+.7-H_, sg*(t/2+.6), gr.uniform(.7, 1.2), pick((0x4E8A3A, 0x5F9A46)), 'LeafyGrass', **Q)
                if fl and i % 2: b.ball(X, h+.7-H_*gr.random(), sg*(t/2+.85), .5, fl, **Q)
        if gr.random() < .5: b.box(gr.uniform(-L*.4, L*.4), -.6, gr.choice((-1, 1))*(t/2+1.2), gr.uniform(4, 9), gr.uniform(1, 2.2), 1.5, pick((0x5E7F3E, 0x6F8F46)), 'Grass', **Q)
    elif not tooth or mat == 'Plaster':       # กำแพงวังวัด: หลังคากระเบื้องเล็กบนสัน
        if not tooth: b.slopes(0, h+.6, 0, -.1, t*.95, t*.62, 1, .3, 0xA84A2A, 'ClayRoofTiles') if False else [b.at(0, 0, 0, 90).slopes(0, h+.7, 0, -.1, t*.95, t*.7, L+.8, .35, 0xA84A2A, 'ClayRoofTiles', shadow=False)]
        n = max(1, int(L/12)); [b.box(-L/2+L*(i+.5)/n, 0, sg*(t/2+.2), 1.8, h, .7, shade(color, 1.05), mat, shadow=False) for i in range(n) for sg in (-1, 1)]; [b.box(-L/2+L*(i+.5)/n, h-1.4, sg*(t/2+.3), 2.3, .7, .9, GOLD if mat == 'Plaster' else shade(color, .8), 'SmoothPlastic' if mat == 'Plaster' else mat, **Q) for i in range(n) for sg in (-1, 1)]
def fort(b, r=17, h=28, color=K.BRICK, roof=True):
    OLD['fort'](b, r, h, color, False); b = b.model('FortTop'); b.o.set('LevelOfDetail', Tok(1)); m = G().use('Brick')
    for y, g in ((-1, 2), (h*.4, .8), (h*.78, .8)): m.b(0, y, 0, r*2+g, 1.2 if y > 0 else 3.4, r*2+g, color, f=.84); [m.b(0, y, 0, r*2.84+g, 1.2 if y > 0 else 3.4, r*1.2+g, color, (0, a, 0), .84) for a in (45, -45)]
    m.use(None); y = h+1
    for x in (-7, 7):
        for z in (-7, 7): m.b(x, y, z, 1.3, 9, 1.3, 0x7E1F1A); m.b(x, y, z, 2, .9, 2, GOLD); m.b(x, y+8.2, z, 2, .8, 2, GOLD)
    m.b(0, y+9, 0, 17, .8, 17, 0x7E1F1A); grandroof(m, y+9.8, 21, 21, 8.4, 0xB3401E, TILE_G, 2, bells=False)
    with m.at(0, 0, 0, 90): grandroof(m, y+9.8, 21, 21, 8.4, 0xB3401E, TILE_G, 2, bells=False)
    spire(m, y+17.5, 6.6, 4); emit(b, m)
    for x in (-r+2, r-2): K.flag(b.at(x, h+1, -r+2), 'siam', 16); lantern(b, x*.45, y+7, 0, lit=x > 0, d=1.7)
    for a in range(4): q = b.at(0, 0, 0, a*90); q.box(-5, h*.5, -r-.15, 2.6, 8, .2, 0xB3261E, 'Fabric', **Q) if a % 2 == 0 else None; q.box(-5, h*.5+3, -r-.28, 1.3, 1.3, .1, GOLD, r=(0, 0, 45), **Q) if a % 2 == 0 else None
def gate(b, w=26, h=26, depth=16, name='', color=K.BRICK, water=False):
    b0 = b; b = b.model('WaterGate' if water else 'CityGate'); b.o.set('LevelOfDetail', Tok(1)); d0 = 4 if not water else 14
    for k in (-1, 1):
        b.box(k*(w/2+5), -d0, 0, 10, h+d0, depth, color, 'Brick'); b.part(k*(w/2-2), h-9, 0, 5.6, 1.6, depth, color, 'Brick', r=(0, 0, k*-45)); b.box(k*(w/2+5), -1, 0, 12, 3.4, depth+2, shade(color, .84), 'Brick'); b.box(k*(w/2+5), h*.6, 0, 11, .9, depth+1, shade(color, 1.1), 'Brick', shadow=False)
        for sg in (-1, 1): b.box(k*(w/2+.9), 0 if not water else -6, sg*(depth/2+.2), 1.8, h-6+(0 if not water else 6), .9, 0xD8CDB2, 'Plaster', shadow=False); b.box(k*(w/2+5), 5, sg*(depth/2+.15), 3, 9, .3, 0xB3261E, 'Fabric', **Q); b.box(k*(w/2+5), 5.6, sg*(depth/2+.28), 1.6, 1.6, .2, GOLD, r=(0, 0, 45), **Q)
        for i in range(-2, 3): b.box(i*(w+16)/5, h+1.2, k*(depth/2), 5, 3.4, 1.4, shade(color, 1.08), 'Brick', shadow=False)
    b.box(0, h-7, 0, w, 7, depth, color, 'Brick'); b.box(0, h, 0, w+22, 1.2, depth+2, shade(color, .8), 'Brick'); m = G(); [m.b(0, h-7.4, sg*(depth/2+.3), w+3, .9, .8, GOLD) for sg in (-1, 1)]; y = h+1.2
    if not water:
        for k in (-1, 1):       # บานประตูแดงเปิดค้าง
            b.box(k*(w/2-.5), -.2, 0, .8, h-10, depth*.7, 0x7E1F1A, 'WoodPlanks', solid=False); [b.box(k*(w/2-1), 1.4+i*3, z, .3, .7, .7, GOLD, **Q) for i in range(4) for z in (-4, -1.4, 1.4, 4)]; lantern(b, k*(w/2+3), h-9, -depth/2-1.4, d=2); lantern(b, k*(w/2+3), h-9, depth/2+1.4, d=2)
            for x in (-1, 1): m.b(k*10, y, x*5, 1.2, 9, 1.2, 0x7E1F1A); m.b(k*10, y+8.4, x*5, 1.8, .8, 1.8, GOLD); m.b(k*3.6, y, x*5, 1.2, 9, 1.2, 0x7E1F1A)
        m.b(0, y+9, 0, 25, .8, 15, 0x7E1F1A)
        with m.at(0, 0, 0, 90): grandroof(m, y+9.8, 19, 33, 10, 0xB3401E, TILE_G, 3)
        spire(m, y+18, 6, 5)
    else:
        with m.at(0, 0, 0, 90): m.roof(0, y, 0, depth+3, w+14, 6, 0xA84A2A, DARK, BRICK, .6)
        for k in (-1, 1): lantern(b, k*(w/2-2.4), h-9.6, -depth/2-.8, d=1.6)
    emit(b, m)
    if name: [b.sign(0, h-3.4, k*(depth/2+.5), 18, 4, name, both=True) for k in (-1, 1)]; [b.box(0, h-5.8, k*(depth/2+.4), 19.4, 4.9, .5, GOLD, **Q) for k in (-1, 1)]
def bridge(b, L, w, deck, rise, color=0x7A4A26, brick=False, posts=True):
    OLD['bridge'](b, L, w, deck, rise, color, brick, posts); b = b.model('BridgeTrim'); red = color == 0xC23B22; c = K.BRICK if brick else color; mt = 'Brick' if brick else 'Wood'; n = max(2, int(L/11)+1); a = math.degrees(math.atan2(deck, rise))
    for s in (-1, 1):
        x = s*(w/2-.4); b.box(x, deck+3, 0, 1.2, .45, L+.4, shade(c, 1.18) if not brick else 0xD8CDB2, 'Plaster' if brick else 'Wood', shadow=False)
        for i in range(n):
            z = -L/2+L*i/(n-1); b.box(x, deck-1.4, z, 1.7, 5.6, 1.7, shade(c, 1.05), mt); b.box(x, deck+4.2, z, 2.1, .4, 2.1, 0xD8CDB2 if brick else GOLD, 'Plaster' if brick else 'SmoothPlastic', **Q)
            if i % 2 == 0: p = b.box(x, deck+4.6, z, 1.1, 1.5, 1.1, 0xFFA544, 'Neon', **Q); b.pyramid(x, deck+6.1, z, 2, 2, 1.1, 0x7E1F1A, 'Wood', **Q); b.light(p, rng=26, br=1.4) if s > 0 else None
            else: b.ball(x, deck+5.2, z, 1.3, GOLD, **Q)
        for k in (-1, 1): z = k*(L/2+rise); b.box(s*(w/2-.4), -1, z, 2.2, 5.4, 2.2, shade(c, .95), mt); b.ball(s*(w/2-.4), 5, z, 1.7, GOLD, **Q); K_pot(b.at(s*(w/2+2), 0, z), 1.1) if not red else None
        if not brick: m = int(L/2.2); [b.box(x, deck+.2, -L/2+(j+.5)*L/m, .9, 2.7, .3, shade(c, 1.15), 'Wood', **Q) for j in range(m)]
    if brick:                        # ตอม่ออิฐหัวแหลมใต้สะพาน
        for k in ((-.3, .3) if L > 60 else (0,)):
            b.box(0, -14, k*L, w*.82, deck+12.4, 3.4, shade(c, .8), mt); b.box(0, deck-3.2, k*L, w*.95, 1.4, 5, shade(c, 1.1), mt, shadow=False)
def pier(b, L=34, w=10):
    OLD['pier'](b, L, w); b = b.model('PierTrim'); c = 0x7A5230; n = int(L/2.4); [b.box(0, .3, -L+(i+.5)*L/n, w+.4, .12, L/n*.86, shade(0x9A6C40, .9+.09*(i % 3)), 'WoodPlanks', **Q) for i in range(n)]
    for k in (-1, 1):
        for i in range(4): z = -2-i*9; b.cyl(k*(w/2-.3), .3, z, .8, 3.2, shade(c, .8), 'Wood'); b.cyl(k*(w/2-.3), 3.3, z, 1.1, .3, GOLD, **Q)
        for i in range(3): b.part(k*(w/2-.3), 2.5, -6.5-i*9, .22, .22, 9, 0xB79D68, r=(0, 0, 0), **Q)
        z = -L+1.2; b.box(k*(w/2-.4), .3, z, .6, 8, .6, shade(c, .7), 'Wood'); lantern(b, k*(w/2-.4), 7, z-.9, lit=k > 0, d=1.6)
    D.basket(b.at(-3, .4, -L+9), 2.2, 1.2, 0xAEB8BE, 6, .7); D.basket(b.at(3.3, .4, -L+12), 2, 1.1, 0xE98A3A, 6, .7); b.cyl(3, .4, -8, 2.4, .5, ROPE, **Q); b.cyl(3, .9, -8, 1.6, .4, ROPE, **Q)
    m = G()
    with m.at(0, 0, -1.4): [m.b(q*(w/2+.6), -1, 0, 1.1, 12, 1.1, 0x7E1F1A) for q in (-1, 1)]; m.b(0, 10, 0, w+4, .8, 1.3, 0x7E1F1A); m.roof(0, 11, 0, 5, w+6, 2.4, 0xB3401E, GOLD, RED, .35, 90)
    emit(b, m)
def lamp(b, h=9, lit=True):
    b = b.model('Lantern'); W = 0x4A2E1A; b.box(0, -1, 0, 1.6, 1.8, 1.6, STONE, 'Slate'); b.box(0, .7, 0, .7, h, .7, W, 'Wood'); b.box(0, h*.55, 0, 1, .4, 1, GOLD, **Q); b.box(.9, h-.3, 0, 3, .45, .5, W, 'Wood', **Q); b.part(.8, h-1.2, 0, .3, 2, .3, W, 'Wood', r=(0, 0, -45), **Q); b.pyramid(0, h+.7, 0, 1, 1, 1.3, GOLD, 'SmoothPlastic', **Q)
    p = b.box(1.9, h-3, 0, 1.4, 2.1, 1.4, 0xFFA544, 'Neon', **Q); [b.box(1.9, y_, 0, 1.9, .28, 1.9, 0x7E1F1A, 'Wood', **Q) for y_ in (h-3.25, h-.95)]; b.pyramid(1.9, h-.7, 0, 1.9, 1.9, .7, GOLD, 'SmoothPlastic', **Q); [b.box(1.9+x, h-3, z, .16, 2.1, .16, W, **Q) for x in (-.7, .7) for z in (-.7, .7)]; b.box(1.9, h-4.4, 0, .3, 1.2, .3, 0xB3261E, 'Fabric', **Q)
    if lit: b.light(p)

# ================= ย่านต่างชาติ =================
def jp_house(b, big=False):
    b = b.model('JapaneseHouse'); b.o.set('LevelOfDetail', Tok(1)); import cities; m = G(); k = 1.85 if big else 1.62; m.b(0, -1, 0, 13*k*.85, 1.2, 15*k, 0x7D756A); cities.jhouse(m, 0, 0, 90, k, big); emit(b, m)
    for z in (-1, 1): lantern(b, -9.6*k*.62, 7.4, z*4, 0xFFC27A, z > 0, 1.6); K_pot(b.at(-7.6*k, 0, z*7), 1.1)
    for i in range(3): b.box(-7.2*k-i*2.6, -.3, 0, 1.8, .6, 2.6, 0x8D8D86, 'Slate', r=(0, gr.uniform(-15, 15), 0))
def jp_pagoda(b):
    b = b.model('Pavilion'); b.o.set('LevelOfDetail', Tok(1)); m = G(); RD = 0xC8352B; k = 1.2
    with m.at(0, 0, 0, 0, k):
        m.b(0, -1, 0, 20, 3, 20, STONE); m.b(0, 1.7, 0, 20.6, .4, 20.6, STONE, f=1.12); temples.step(m, -10, 2, 6, 3); y = 2
        for i in range(5):
            w = 11-i*1.35; m.b(0, y, 0, w, 4.2, w, 0xEFE8D8); [m.b(q*w/2, y, e*w/2, .6, 4.2, .6, RD) for q in (-1, 1) for e in (-1, 1)]; [m.b(0, y+.4, e*w/2, w*.3, 3, .2, RD) or m.b(e*w/2, y+.4, 0, .2, 3, w*.3, RD) for e in (-1, 1)]
            for a in range(4):
                with m.at(0, 0, 0, 90*a): m.b(0, y+.1, -w/2-1.1, w+2.2, .2, .2, RD); m.b(0, y+1.1, -w/2-1.1, w+2.2, .2, .2, RD); [m.b(-w/2-1+j*(w+2)/7, y, -w/2-1.1, .18, 1.2, .18, RD) for j in range(8)]
            m.use('CeramicTiles'); m.b(0, y+4.1, 0, w+6.4, .5, w+6.4, 0x3E4A55); m.b(0, y+4.6, 0, w+4.4, .6, w+4.4, 0x4A5560); m.b(0, y+5.2, 0, w+2, .6, w+2, 0x4A5560, f=.92); m.use(None); [m.bar((q*(w/2+2.6), y+4.6, e*(w/2+2.6)), (q*(w/2+3.7), y+5.4, e*(w/2+3.7)), .7, .5, 0x3E4A55) or m.b(q*(w/2+3), y+3.3, e*(w/2+3), .4, .7, .4, GOLD) for q in (-1, 1) for e in (-1, 1)]; y += 5.7
        m.cy(0, y, 0, .8, 7, GOLD); [m.cy(0, y+1+j, 0, 2-.2*j, .35, GOLD) for j in range(5)]; m.ball(0, y+7.2, 0, 1, GOLD)
    emit(b, m); [lantern(b, x, 8, -8.6, 0xFF7A46, x > 0, 1.6) for x in (-5, 5)]
def torii(b, s=1.0):
    OLD['torii'](b, s); b = b.model('ToriiTrim'); b.box(0, 14.4*s, 0, 1.8*s, 3*s, .9*s, 0x2A2522, 'Wood', **Q); b.box(0, 14.8*s, -.5*s, 1.2*s, 2.2*s, .1, GOLD, **Q); n = 9
    for i in range(n): t = (i/(n-1)-.5)*2; b.ball(t*7*s, (12.6-1.3*(1-t*t))*s, -.3*s, 1.1*s, 0xD9C08A, 'Sand', **Q)
    for t in (-4, 0, 4): b.box(t*s, 8.9*s, -.4*s, .7*s, 2.2*s, .1, 0xF7F3EA, **Q)
def dutch_house(b, L=54, w=26, storeys=2):
    b = b.model('DutchHouse'); b.o.set('LevelOfDetail', Tok(1)); m = G().use(None); k = 1.57 if storeys > 1 else 1.08; W, Ln, h, c = w/k, L/k, 14, pick((0xA34A34, 0xB05A3E, 0x94402E)); WH = 0xF1EBDC; GR = 0x2F5A3E; GL = 0x9FC0C8
    with m.at(0, 0, 0, 0, k):
        m.use('Brick').b(0, 0, 0, W, h, Ln, c); m.use(None); m.b(0, -1, 0, W+.7, 2, Ln+.7, STONE); m.b(0, 6.6, 0, W+.35, .5, Ln+.35, WH); m.b(0, h-.5, 0, W+.5, .6, Ln+.3, WH); m.use('RoofShingles').slab((0, h+W*.62), (W/2+.3, h), 0, Ln-1, .6, 0x4A3A34); m.slab((0, h+W*.62), (-W/2-.3, h), 0, Ln-1, .6, 0x4A3A34, .95); m.use(None)
        for e in (-1, 1):
            n = 6
            for i in range(n): m.use('Brick').b(0, h+i*W*.72/n, e*(Ln/2-.3), W*(1-i/n)+.4, W*.72/n+.03, 1.2, c, f=1-.05*(i % 2)); m.use(None); [m.b(q*(W*(1-i/n)/2-.3), h+(i+1)*W*.72/n, e*(Ln/2-.3), 1.4, .35, 1.6, WH) for q in (-1, 1)]
            for f in range(2):
                for a in (-1, 0, 1):
                    if f == 0 and a == 0: m.b(0, 0, e*(Ln/2+.1), 3.4, 5.4, .3, GR); m.b(0, 5.4, e*(Ln/2+.2), 4.2, .7, .5, WH); [m.b(q*1.95, 0, e*(Ln/2+.2), .5, 5.6, .5, WH) for q in (-1, 1)]; m.b(0, .1, e*(Ln/2+.9), 4.4, .5, 1.6, STONE); continue
                    X, y = a*W*.31, 2+f*6.4; Z = lambda d: e*(Ln/2+d); m.b(X, y, Z(.1), 2.2, 3.4, .3, GL); m.b(X, y+3.4, Z(.15), 3, .5, .4, WH); m.b(X, y-.4, Z(.3), 3, .4, .6, WH); m.b(X, y, Z(.2), .2, 3.4, .3, WH); m.b(X, y+1.6, Z(.2), 2.2, .2, .3, WH); [m.b(X+q*1.6, y, Z(.15), .85, 3.4, .3, GR) for q in (-1, 1)]; [m.b(X-.8+j*.8, y, Z(.5), .6, .6, .5, (0xE8517A, 0xF2B632, 0xE8517A)[j]) for j in range(3)] if f else None
            m.b(0, h+W*.2, e*(Ln/2+.4), 2, 2.6, .3, 0x2A1A12); m.b(0, h+W*.2+2.6, e*(Ln/2+.45), 2.8, .4, .4, WH); m.bar((0, h+W*.46, e*(Ln/2)), (0, h+W*.46, e*(Ln/2+2.4)), .4, .4, WOOD)
        n = max(3, int(Ln/5.4))
        for q in (-1, 1):
            for f in range(2):
                for i in range(n): z, y = -Ln/2+(i+.5)*Ln/n, 2+f*6.4; m.b(q*(W/2+.1), y, z, .3, 3.4, 2, GL); m.b(q*(W/2+.15), y+3.4, z, .4, .5, 2.8, WH); m.b(q*(W/2+.3), y-.4, z, .6, .4, 2.8, WH); m.b(q*(W/2+.2), y, z, .3, 3.4, .2, WH); [m.b(q*(W/2+.15), y, z+a*1.45, .3, 3.4, .8, GR) for a in (-1, 1)]
        for z in (-Ln*.22, Ln*.22): m.use('Brick').b(W*.2, h+W*.28, z, 1.9, W*.5, 1.9, c, f=.85); m.use(None); m.b(W*.2, h+W*.78, z, 2.3, .4, 2.3, WH)
    emit(b, m, 'Brick')
    for sg in (-1, 1): [K_pot(b.at(x, 0, sg*(L/2+2.6)), 1.3) for x in (-5, 5)]; lantern(b, 4, 9.4*k*.62, sg*(L/2+1.2), 0xFFC27A, sg < 0, 1.3)
def pt_house(b, L=24, w=18):
    b = b.model('PortugueseHouse'); b.o.set('LevelOfDetail', Tok(1)); m = G(); tr = pick((0x2E6AA8, 0x2E6AA8, 0xD9A233, 0xC8553A, 0x3F8A6A)); h = 11; WH = 0xF6F1E4
    m.b(0, -1, 0, w+1.4, 1.8, L+1.4, 0xC9B48A); m.use('Plaster').b(0, .8, 0, w, h+.6, L, WH); m.use(None); m.b(0, .8, 0, w+.4, 1.7, L+.4, tr); m.b(0, h, 0, w+.5, .8, L+.5, tr); [m.b(q*w/2, .8, e*L/2, 1.4, h+.4, 1.4, tr) for q in (-1, 1) for e in (-1, 1)]
    m.use('ClayRoofTiles').roof(0, h+1, 0, w+2.6, L+3.4, w*.42, 0xD8683A, None, None, .8, 0, 0); m.use(None); [m.p('w', (q*w/4, h+1.2+w*.18, e*(L/2-.3)), (.6, w*.36, w/2), WH, (0, -90*q, 0)) for q in (-1, 1) for e in (-1, 1)]; m.b(0, h+.9+w*.42, 0, 1.2, .7, L+3.4, 0xB8522C)
    for e in (-1, 1):
        Z = lambda d: e*(L/2+d); m.b(0, .8, Z(.1), 4, 7, .3, 0x6B4326); m.b(0, .8, Z(.3), .25, 7, .2, 0x4A2C18); m.b(0, 7.8, Z(.2), 5.4, .7, .6, tr); [m.b(q*2.3, .8, Z(.2), .6, 7, .5, tr) for q in (-1, 1)]; m.b(0, 8.5, Z(.15), 3.6, 1.2, .4, tr); m.b(0, h+3.4, Z(.1), 2, 2, .3, tr, (0, 0, 45))
        for q in (-1, 1): X = q*w*.32; m.b(X, 4, Z(.1), 2.8, 4.2, .3, 0x4A6A7A); m.b(X, 8.2, Z(.15), 3.8, .6, .5, tr); m.b(X, 3.3, Z(.5), 3.6, .7, 1.1, 0x8A5A34); [m.b(X-1.2+j*.8, 4, Z(.6), .7, .7, .8, (0xE8517A, 0xF2B632, 0xF4F0E6, 0xE8517A)[j]) for j in range(4)]; m.b(X, 4, Z(.2), .25, 4.2, .25, WH)
    for q in (-1, 1):
        for z in (-L*.28, L*.28): m.b(q*(w/2+.1), 4, z, .3, 4.2, 2.8, 0x4A6A7A); m.b(q*(w/2+.15), 8.2, z, .5, .6, 3.8, tr); m.b(q*(w/2+.15), 3.4, z, .8, .6, 3.8, tr); [m.b(q*(w/2+.25), 4, z+a*1.8, .3, 4.2, 1, tr) for a in (-1, 1)]
    emit(b, m); [K_pot(b.at(q*(w/2+2), 0, L*.1), 1.4) for q in (-1, 1)]; vine(b, w/2+.3, 9.6, 0, 5, 'z', fl=0xD8488A) if gr.random() < .7 else None; lantern(b, 3.4, 8.6, -L/2-1, 0xFFC27A, gr.random() < .5, 1.2)
def church(b):
    b = b.model('Church'); b.o.set('LevelOfDetail', Tok(1)); m = G(); BL, W = 0x2E6AA8, 0xF7F2E6; k = 2.05
    with m.at(0, 0, 3, 0, k):
        m.b(0, -.6, 0, 22, 1.3, 35, 0xC9B48A); m.use('Plaster').b(0, 0, 0, 20, 15, 32, W); m.b(0, 0, -16.6, 22, 16, 2, W); [m.b(0, 16+i*1.7, -16.6, 18-i*3.6, 1.75, 2, W) for i in range(5)]; m.use('ClayRoofTiles').roof(0, 15, 0, 22, 32, 8, 0xD8683A, None, W, .7, 0, 0); m.use(None); [m.b(q*(9-1.8*i+.3), 17.6+i*1.7, -16.6, 1.2, .5, 2.4, BL) for i in range(5) for q in (-1, 1)]; m.b(0, 24.6, -16.6, .6, 4, .6, GOLD); m.b(0, 26.4, -16.6, 2.4, .6, .6, GOLD); [m.b(0, y, -16.6, 22.4, .5, 2.4, BL) for y in (0, 9.4, 15.6)]
        for q in (-1, 1):
            X = q*13.6; m.use('Plaster').b(X, 0, -14.4, 7, 22, 7, W); m.use(None); [m.b(X, y, -14.4, 7.6, .7, 7.6, BL) for y in (0, 9, 16, 21.6)]; [m.b(X+a, 17.2, -14.4+c, 2.4 if c else .3, 3.8, .3 if c else 2.4, DARK) for a, c in ((0, -3.6), (3.6, 0), (-3.6, 0))]; m.ball(X, 18.6, -14.4, 2, GOLD); m.b(X, 11, -18, 2, 3.4, .3, 0x4A6A7A); m.b(X, 14.4, -18, 2.8, .5, .4, BL); m.b(X, 3, -18, 2, 3.8, .3, 0x4A6A7A); m.b(X, 6.8, -18, 2.8, .5, .4, BL)
            m.use('ClayRoofTiles'); [m.b(X, 22.3+i*.92, -14.4, 7.6-i*.94, .95, 7.6-i*.94, 0xD8683A, f=1-.06*(i % 2)) for i in range(8)]; m.use(None); m.b(X, 29.6, -14.4, .4, 2.6, .4, GOLD); m.b(X, 30.8, -14.4, 1.6, .4, .4, GOLD)
            for i in range(4): m.b(q*10.1, 4, -8+i*7, .3, 6.6, 2.4, 0x3D6E9A); m.b(q*10.15, 10.6, -8+i*7, .5, .6, 3.2, BL); m.b(q*10.15, 3.4, -8+i*7, .6, .6, 3.2, BL); m.b(q*10.2, 7, -8+i*7, .3, .2, 2.4, GOLD); m.b(q*10.2, 4, -8+i*7, .3, 6.6, .2, GOLD); m.b(q*10.6, 0, -4.5+i*7, 1.4, 12, 1.2, W); m.b(q*10.6, 12, -4.5+i*7, 1.7, .5, 1.5, BL)
        m.b(0, 0, -17.7, 5, 8.4, .4, 0x6B4326); [m.b(x, .4, -17.95, 1.9, 7.4, .2, 0x53331C) for x in (-1.15, 1.15)]; m.b(0, 8.4, -17.8, 6.4, .8, .6, BL); [m.b(q*2.9, 0, -17.8, .8, 8.6, .6, W) for q in (-1, 1)]; [m.b(q*7, 3, -17.7, 2.4, 5, .3, 0x3D6E9A) or m.b(q*7, 8, -17.8, 3.2, .6, .5, BL) for q in (-1, 1)]
        m.rod((0, 12.9, -17.5), (0, 12.9, -17.9), 4.8, BL); m.rod((0, 12.9, -17.6), (0, 12.9, -18.05), 3.7, 0xD9B84A); [m.bc(0, 12.9, -18.1, 3.6, .26, .1, BL, (0, 0, a)) for a in (0, 45, 90, 135)]; temples.step(m, -17.6, .7, 14, 2)
    emit(b, m); [K_pot(b.at(x, 0, -41), 1.8) for x in (-20, -12, 12, 20)]; [hedge(b, q*24, -16, q*24, 34, 0xF4F0E6) for q in (-1, 1)]

# ================= เรือ ปืนใหญ่ =================
def vehicle(b, kind):
    if kind not in ('Boat', 'BigBoat'): return OLD['vehicle'](b, kind)
    m = b.model(kind); o = m.o; o.tag('Vehicle').attr(Kind=kind); big = kind == 'BigBoat'; size = (12, 3, 40) if big else (6, 2, 22)
    r = m.part(0, 2, 0, *size, 0x888888, name='Root', tr=1.0, solid=False); o.set('PrimaryPart', Raw('<Ref name="@">%s</Ref>' % r.id)); g = G()
    def seat(x, y, z, drv=False):
        s = m.part(x, y, z, 2.2, .5, 2, 0x8C2A22, 'Fabric', cls='VehicleSeat' if drv else 'Seat', name='Driver' if drv else 'Passenger', anchored=True)
        if drv: s.set('HeadsUpDisplay', False)
    if big:
        with g.at(0, 0, 0, 0, .64): junk = boats.b7(); [g.p(k, c, s, 0, R) or g.__setitem__(-1, g[-1][:4]+(col,)) for k, c, s, R, col in junk]
        emit(m.at(0, 1.5, 0), g, solid=False); seat(0, 4.7, 7, True); [seat(-2 if i % 2 else 2, 4.7, z) for i, z in enumerate((2.6, -3, -7.4, -10.4))]; [lantern(m, q*4, 9.4, 17.6, 0xFF7A46, False) for q in (-1, 1)]
    else:
        boats.hull(g, [(-11, .5, 1.5, 3), (-9, 1.4, .3, 2.2), (-5.4, 2.2, -.7, 1.5), (0, 2.5, -.9, 1.35), (5.4, 2.2, -.7, 1.5), (8.6, 1.5, .1, 2.2), (11, .7, 1.6, 3.3)], 0x7A4A2A, 0x3F2616, 4, .3, deck=.15)
        for z in (-9, 9): g.b(0, 1.2, z, 2, .25, 2.4, 0x8A5A34)
        for q in (-1, 1): g.bc(q*1.45, 2, -9.2, .15, .8, .8, GOLD, (45, 0, 0)); g.bar((q*.5, 2.9, -10.8), (0, 4.2, -11.8), .4, .5, GOLD)
        n = 7
        for i in range(n):          # ประทุนสาน
            z = -6.2+i*1.3
            for a in range(6): t0, t1 = math.pi*a/6, math.pi*(a+1)/6; g.use('Sand').slab((2.35*math.cos(t0), 1.9+4.1*math.sin(t0)), (2.35*math.cos(t1), 1.9+4.1*math.sin(t1)), z, 1.32, .22, THATCH, (1, .88)[i % 2]); (g.use('Wood').slab((2.45*math.cos(t0), 1.9+4.25*math.sin(t0)), (2.45*math.cos(t1), 1.9+4.25*math.sin(t1)), z, .22, .2, 0x7A5A30) if i % 2 == 0 else None)
        g.use(None); g.rod((2.2, 3.6, 7.6), (4, -.8, 10.4), .22, TEAK); g.b(4.1, -1.6, 10.6, .2, 1.8, 1, TEAK, (30, 0, 0)); emit(m.at(0, 1.5, 0), g, solid=False)
        seat(0, 2, 4.8, True); [seat(0, 2, z) for z in (0, -4)]; lantern(m, 0, 6.6, 3.2, d=.9)
    return m
def sampan(b, kind=0):
    b = b.model('Sampan'); m = G(); k = .64
    with m.at(0, .05, 0, 0, k):
        c = pick((0x8A5A34, 0x7A4A2A, 0x6B3F20, 0x5B7A6A)); boats.hull(m, [(-13, .5, 1.6, 2.9), (-11, 1.3, .2, 2.3), (-7, 2.2, -.6, 1.7), (0, 2.6, -.8, 1.5), (7, 2.2, -.6, 1.7), (11, 1.3, .2, 2.3), (13, .5, 1.6, 2.9)], c, 0x5E3A20, 3, deck=.5)
        for i in range(5):
            z, x = -7.5+i*2.4, (-.7, .8)[i % 2]
            if kind % 3 == 1: m.pot(x, z, .75, .5, pick((0xA5603A, 0x7A8C6A, 0x5A6B7A))); continue
            m.cy(x, .5, z, 2.3, .7, 0xB08A4E); m.cy(x, 1.1, z, 2.5, .2, 0x8A6636); f = ((0xE8892B, 0xF2C230, 0xB5332B, 0x6FA03C), (0,), (0xF08FB4, 0xF4F0E6, 0xF2B632, 0xE8517A))[kind % 3]
            for j in range(5): a = j*1.257; m.ball(x+.62*math.cos(a), 1.5, z+.62*math.sin(a), .8, f[i % 4])
            m.ball(x, 1.95, z, .8, f[i % 4])
        if kind % 2 == 0:
            [m.rod((q*1.9, .8, z), (q*1.9, 6.6, z), .22, WOOD) for q in (-1, 1) for z in (3.6, 9.4)]; m.use('Fabric'); [m.b(0, 6.6+.25*(1-abs(j-2)/2)*2, 4+j*1.3, 5, .22, 1.4, ((0xB3261E, WHITE), (0x2F6B4A, 0xF1E6CE), (0x24407A, WHITE))[kind % 3][j % 2]) for j in range(5)]; m.use(None)
        m.rod((1.4, 3.3, 7.4), (3.6, -.6, 5.6), .22, TEAK)
    emit(b, m); lantern(b, 0, 3.6, 2, d=.8, lit=kind % 3 == 0) if kind % 2 == 0 else None
def cannon(b):
    """จุดยืน/แกนยิงเท่าของเดิม: ชิ้น Barrel ล่องหนเป็น PrimaryPart"""
    m = b.model('Cannon'); m.o.tag('Cannon'); r = m.part(0, 3.5, -.6, 9, 1.9, 1.9, 0x5E4B2F, 'Metal', r=(0, 90, 0), shape=2, name='Barrel', tr=1.0); m.o.set('PrimaryPart', Raw('<Ref name="@">%s</Ref>' % r.id)); g = G()
    cannons.barrel(g, 3.8, -.6, 11, 1.9, 0x8A6A35, 0, 4, ring=0xD0A24A, dol=True)
    for q in (-1, 1): g.bar((q*1.35, 3.4, -3), (q*1.25, 2.9, 2.6), .6, 1.2, 0x7E2A1E); g.bar((q*1.25, 2.9, 2.4), (q*.9, .5, 6.4), .6, 1.1, 0x7E2A1E); cannons.wheel(g, q*2.7, 2.5, -.6, 5, 0x6B4326, 8, .6, IRON); g.b(q*1.7, 3, -1, .15, .9, .4, GOLD)
    g.rod((-3, 2.5, -.6), (3, 2.5, -.6), .5, IRON); cannons.balls(g, 4.6, 3, .8); emit(m, g); return m
def ship(b, fn, k=1., men=True, name='Ship'): b = b.model(name); G.men = men; m = fn(); G.men = False; q = G(); q.mat = None; emit(b, m) if k == 1 else scaled(b, m, k); return b
def scaled(b, m, k, earth='Wood'):
    g = G()
    for (a, c, s, R, col), mt in zip(m, m.ms): list.append(g, (a, c*k, s*k, R, col)); g.ms.append(mt)
    emit(b, g, earth)

# ================= ติดตั้ง =================
OLD, PATHS, LOG, REG, BOATS = {}, [], [], [], []; STREET = lambda b: None; NEW = [0]
def home(folder, kind, x, z, ex, ez):
    """บ้านหนึ่งหลังตามผังเมือง หันหน้าไปทาง (ex, ez)"""
    a = lambda s, c: math.degrees(math.atan2(s, c)); fz, fx, bx = a(-ex, -ez), a(-ez, ex), a(ez, -ex); at = lambda yaw: B(folder, x, 0, z, yaw); k = gr.random()
    if kind == 'shop': b = at(fz); f = lambda: shophouse(b)
    elif kind == 'smith': b = at(fz); f = lambda: K.forge(b.at(-2.5, 0, 0))
    elif kind == 'noble': b = at(fz if k < .55 else fx); f = lambda: cluster(b, False) if k < .55 else thai_house(b, True, False, True)
    elif kind == 'jp': b = at(bx); f = lambda: jp_house(b, False)
    elif kind == 'pt': b = at(fz); f = lambda: pt_house(b, 24 if k < .7 else 22, 18)
    elif kind in ('army', 'village') and k < .4: b = at(fx); f = lambda: hut(b, 14, 18)
    else: b = at(fx); f = lambda: thai_house(b, False, k < .8 if kind == 'village' else k < .3, True)
    NEW[0] += 1; register('thai_house', b, f); NEW[0] -= 1
def log_parts():
    """จดกรอบของทุกชิ้นไว้หาที่ว่าง: x y z ครึ่งขนาด แข็งไหม ของใหม่ไหม ชื่อโมเดล"""
    old = B.part
    def part(s, x, y, z, sx, sy, sz, color, mat='SmoothPlastic', r=None, cls='Part', shape=None, name='P', solid=True, tr=0.0, shadow=True, anchored=True):
        i = old(s, x, y, z, sx, sy, sz, color, mat, r, cls, shape, name, solid, tr, shadow, anchored); R = mm(s.R, rot(*r)) if r else s.R; p = s.world(x, y, z)
        LOG.append((*p, *(abs(R[3*k])*sx/2+abs(R[3*k+1])*sy/2+abs(R[3*k+2])*sz/2 for k in range(3)), solid, NEW[0] > 0, s.o.name)); return i
    B.part = part
def register(kind, b, run):
    a, n = len(LOG), len(b.o.kids); run(); REG.append(dict(kind=kind, p=(b.p[0], b.p[2]), a=a, b=len(LOG), o=b.o, kids=set(b.o.kids[n:])))
def install():
    for n in ('thai_house', 'roof_thai', 'hall', 'chedi', 'prang', 'buddha', 'sema_wall', 'fort', 'gate', 'bridge', 'pier', 'lamp', 'jp_house', 'jp_pagoda', 'torii', 'dutch_house', 'pt_house', 'church', 'vehicle', 'cannon', 'tree', 'bush'): OLD[n] = getattr(K, n)
    OLD['sampan'] = D.sampan
    def wrap(n, mod, new):
        old = OLD[n]; R = (K.rnd, K.rd, D.rx)
        def f(b, *a, **kw):
            s0 = [r.getstate() for r in R]; k = STATS['parts']; l0 = len(LOG); busy = f.on
            if not busy: orig(n, mod, old, b, a, kw); s1 = [r.getstate() for r in R]; [r.setstate(s) for r, s in zip(R, s0)]; STATS['parts'] = k; del LOG[l0:]
            NEW[0] += 1; o0 = []
            if n == 'thai_house': register(n, b, lambda: o0.append(new(b, *a, **kw)))
            else: o0.append(new(b, *a, **kw))
            NEW[0] -= 1; out = o0[0]
            if not busy: [r.setstate(s) for r, s in zip(R, s1)]
            return out
        f.on = False; setattr(mod, n, f); return f
    def orig(n, mod, old, b, a, kw):      # รันของเดิมลงถังทิ้ง โดยให้ฟังก์ชันย่อยเป็นของเดิมทั้งหมด
        cur = {q: getattr(K, q) for q in OLD if q != 'sampan'}; [setattr(K, q, OLD[q]) for q in cur]
        try: old(B(Inst('Folder', 'x'), *b.p, R=b.R), *a, **kw)
        finally: [setattr(K, q, v) for q, v in cur.items()]
    for n in OLD:
        if n in ('tree', 'bush'): continue
        wrap(n, D if n == 'sampan' else K, globals()[n])
    def noted(n):                          # ต้นไม้จำตำแหน่งไว้ ย้ายออกได้เมื่อมีสิ่งก่อสร้างใหม่
        old = OLD[n]; setattr(K, n, lambda b, *a, **kw: register(n, b, lambda: old(b, *a, **kw)) if b.o.name == 'Nature' else old(b, *a, **kw))
    noted('tree'); noted('bush'); log_parts()
    import json; d = json.load(open(os.path.join(os.path.dirname(os.path.abspath(__file__)), 'keep.json'))); KEEP[:] = [(p[0], p[2]) for k in ('Mounts', 'NPCs') for p in d[k]]+[tuple(p) for p in json.load(open(os.path.join(os.path.dirname(os.path.abspath(__file__)), 'plan.json')))['herbs']]+[(p[0], p[2]) for p in d['Vehicles'] if p[1] > 0]; BOATS[:] = [(p[0], p[2]) for p in d['Vehicles'] if p[1] <= 3]
