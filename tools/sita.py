"""บ้านสีทา หมู่บ้านเริ่มต้นริมแม่น้ำลพบุรี แบบที่เจ้าของเลือก (design/78-start-village.png)
พิกัดในไฟล์นี้เป็นของหมู่บ้านเอง: -Z = แม่น้ำ  +Z = ประตูหมู่บ้าน (ไปลพบุรี)  0,0 = กลางหมู่บ้าน  พื้นสูง 0"""
import math, os, random, sys
import numpy as np
from rbx import *
import kit as K, decor as D, sites as SI, grand as GR
from grand import G, emit, guess
_C = os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', 'concepts')
C, YAW = (-364, -1840), 113
_a = math.radians(YAW); _c, _s = math.cos(_a), math.sin(_a)
Q = dict(solid=False, shadow=False); r = random.Random(1767)
WOOD, WOOD2, DARK, GOLD, RED, BRICK, EARTH, STONE, THATCH, BAM = 0x6B4326, 0x8A5A34, 0x3A2415, 0xD9A233, 0xA8231E, 0xA8593C, 0xB08E5C, 0xA9A294, 0xB99A5B, 0xC9AE6A
def world(x, z): return C[0]+_c*x+_s*z, C[1]-_s*x+_c*z
def local(X, Z): X, Z = X-C[0], Z-C[1]; return _c*X-_s*Z, _s*X+_c*Z
BANK, BACK, SIDE = -60, 88, 98          # ริมน้ำ รั้วหลัง รั้วข้าง
RING, GATE, TREE = (0, -10), (-30, BACK), (2, 31)
BUA, SENG, SHOP = (-26.5, -16), (38.4, -19.8), (42, -18)
# ---------------- ถนนกับพื้น ----------------
PATHS = [[world(-30, 84), world(-30, 104), (-176, -1802), (-62, -1762), (20, -1716), (96, -1704), (170, -1700)]]
WALK = [([(-30, 100), (-30, 88), (-29, 50), (-22, 18), (0, -10)], 8), ([(0, -10), (0, -57)], 6.5), ([(-66, -20), (-40, -30), (0, -29), (34, -31), (66, -30)], 5.5), ([(-52, 4), (-24, 8)], 3.6), ([(-48, 46), (-28, 46)], 3.6),
        ([(54, 14), (26, 4), (0, -6)], 4.2), ([(50, 56), (43, 32), (27, 8)], 3.6), ([(10, 53), (-10, 54), (-28, 50)], 3.6), ([(38, 62), (45, 48)], 3)]
def near(x, z, P):
    d = np.full(np.shape(x), 1e9)
    for (ax, az), (bx, bz) in zip(P, P[1:]): vx, vz = bx-ax, bz-az; t = np.clip(((x-ax)*vx+(z-az)*vz)/(vx*vx+vz*vz), 0, 1); d = np.minimum(d, np.hypot(x-ax-vx*t, z-az-vz*t))
    return d
def flat(x, z, m=0): return (np.abs(x) < SIDE+6+m) & (z < BACK+10+m) & (z > BANK-m)
def water(W, X, Z):
    """ตลิ่งหน้าหมู่บ้านให้ตรงพอดีกับท่าน้ำ ปลายสองข้างค่อย ๆ กลืนกับตลิ่งเดิม"""
    x, z = local(X, Z); k = np.abs(x) < 104; return np.where(k & (z > BANK) & (z < 0), False, np.where(k & (z <= BANK) & (z > BANK-34), True, W))
def paint(S, X, Z, rag, W):
    """2 หญ้า 6 ทราย 14 ดิน 19 หญ้าใบ"""
    x, z = local(X, Z); a = flat(x, z) & ~W; e = rag*2.6
    S[a & (S != 14)] = 2; S[a & (rag < .1)] = 19; S[a & (z < BANK+9+e)] = 6
    for P, w in WALK: d = near(x, z, P)+e; S[a & (d < w+2.6)] = np.where(S[a & (d < w+2.6)] == 6, 6, 14); S[a & (d < w)] = 6
    d = np.hypot(x-RING[0], z-RING[1])+e; S[a & (d < 27)] = np.where(S[a & (d < 27)] == 6, 6, 14); S[a & (d < 24)] = 6
    for cx, cz, w, h in DIRT: S[a & (np.abs(x-cx) < w/2+1-e) & (np.abs(z-cz) < h/2+1-e)] = 14
    return S
DIRT = [(31, -43, 26, 14), (42, -18, 16, 24), (43, 4, 12, 14), (-24, -41, 16, 12), (-45, -41, 16, 12), (-77, -21, 14, 20), (-50, 27, 13, 18), (39, 74, 15, 12), (80, -29, 22, 15)]
# ---------------- ของตกแต่งจากแบบที่เจ้าของเก็บไว้ (design/84-90) ----------------
_kit = {}
def kit():
    if _kit: return _kit
    for d in ('world_models', 'start_warp', 'scenery'): sys.path.append(os.path.join(_C, d))
    import k3, misc, misc2, dress, start, towns, small
    old = k3.M; none = lambda *a, **k: None
    for n, m in list(sys.modules.items()):
        f = getattr(m, '__file__', None) or ''
        if 'concepts' not in f.replace('\\', '/') or m is k3: continue
        if getattr(m, 'M', None) is old: m.M = G
        for q in ('act', 'motes', 'newbie', 'mark'): hasattr(m, q) and setattr(m, q, none)
    start.CY, start.CY2 = 0xFFC458, 0xFFE08A; _kit.update(misc=misc, dress=dress, start=start, towns=towns, small=small, IT=misc.IT+misc2.IT2, glow={tuple(int(v) for v in k3.rgb(c)) for c in misc.GLOW | {0xFFC23A}}); return _kit
def put(b, m, name, keep=None, lights=1, k=None):
    """ชุดบล็อกของแบบ -> ชิ้นส่วนจริง ตัดแผ่นพื้นตัวอย่างทิ้ง ของเรืองแสงเป็นไฟ ควันเป็นควันจริง"""
    q = b.model(name); q.o.set('LevelOfDetail', Tok(1)); o = G(); gl = kit()['glow']; smoke = None; n = 0
    for p, mt in zip(m, m.ms):
        t, c, s, R, col = p; ci = tuple(int(v) for v in col); lo, hi = c[1]-s[1]/2, c[1]+s[1]/2
        if max(s[0], s[2]) > 9 and hi < .2 and lo < -.6 or keep and not keep(c, s, ci): continue
        if t == 'e' and min(ci) > 200 and s[0] < 1.4 and c[1] > 1.8 and abs(ci[0]-0xF6) < 14 and abs(ci[2]-0xDC) < 14: smoke = c if smoke is None else smoke; continue
        if ci in gl:
            x = q.part(0, 0, 0, .1, .1, .1, ci, 'Neon', **Q); q.o.kids.remove(x); STATS['parts'] -= 1
            w = B(q.o, *q.world(*map(float, c)), R=mm(q.R, tuple(float(v) for v in np.asarray(R).flatten()))).part(0, 0, 0, *(float(v) for v in s), ci, 'Neon', **Q)
            if n < lights and min(s) > .3: q.light(w, 0xFFA04A, 20, 1.2); n += 1
            continue
        list.append(o, p); o.ms.append(mt)
    emit(q, o)
    if smoke is not None: D.smoke(q.part(*map(float, smoke), .3, .3, .3, 0xFFFFFF, tr=1.0, **Q), rate=4, size=1.3)
    return q
def deco(b, i, x, z, yaw=0, k=1., lights=1, keep=None):
    t = kit(); m = t['IT'][i-1][2](); i in t['dress'].ADD and t['dress'].ADD[i](m); n = G()
    if k != 1: n[:] = [(q, c*k, s*k, R, col) for q, c, s, R, col in m]; n.ms = m.ms; m = n
    return put(b.at(x, 0, z, yaw), m, 'Deco_%d' % i, keep, lights)
# ---------------- บ้านบนฐาน ----------------
def plinth(b, x0, z0, x1, z1, h=.9):
    """ฐานดินอัดขอบศิลาแลง เรียบเสมอกันทั้งหลัง"""
    cx, cz, w, d = (x0+x1)/2, (z0+z1)/2, x1-x0, z1-z0; b.box(cx, -2, cz, w-.6, 2+h-.12, d-.6, EARTH, 'Ground')
    for s in (-1, 1):
        for L, f in ((w, lambda t: b.at(cx+t, 0, cz+s*(d/2-.5))), (d-2, lambda t: b.at(cx+s*(w/2-.5), 0, cz+t, 90))):
            n = max(2, round(L/3.4)); [f(-L/2+(j+.5)*L/n).box(0, -2, 0, L/n-.06, 2+h, 1.0, shade(BRICK, .88+.06*((j*3) % 5)), 'Brick') for j in range(n)]
def house(b, W=14, L=20, thatch=True, wood=0x8A5230, extra=0, gable=False):
    """เรือนใต้ถุนสูง: ฐานดิน ตอม่อหินรองเสาทุกต้น ชานกับบันไดหันไป +X"""
    b = b.model('SitaHouse'); b.o.set('LevelOfDetail', Tok(1)); c, rc = wood, (0xB99A5B, 0xA8894C, 0xC1A060)[extra % 3] if thatch else (0xB4532E, 0xA84A2A)[extra % 2]; m = G(); g, fy, h, rh, X, vw = .9, 7, 8, W*.72, W/2, 7; xe = X+vw+.3; sz = -L*.28
    plinth(b, -X-3.2, -L/2-3.2, xe+1.4, L/2+3.2, g); xs, zs = (-X+.7, X-.7, X+vw-.8), (-L/2+.9, 0, L/2-.9)
    for x in xs:
        for z in zs: m.b(x, g-.2, z, 2, .75, 2, STONE, f=.96); m.rod((x, g+.4, z), (x, fy-.45, z), 1.05, WOOD)
    [m.bar((-X-.4, fy-.75, z), (xe-.1, fy-.75, z), .5, .6, WOOD) for z in zs]; [m.bar((x, fy-1.2, -L/2+.5), (x, fy-1.2, L/2-.5), .4, .45, WOOD, .92) for x in xs]
    m.b(0, fy-.55, 0, W+.8, .6, L+.8, c, f=.75); GR.body(m, fy, W, L, h, c, 3 if L > 21 else 2); n = 6; [m.use('WoodPlanks').b(X+.6+(i+.5)*vw/n, fy-.65, 0, vw/n-.07, .5, L+.4, 0x9A6238, f=1-.09*(i % 3)) for i in range(n)]; m.use(None)
    GR.rail(m, (xe, -L/2), (xe, sz-2.2), fy-.15, c); GR.rail(m, (xe, sz+2.2), (xe, L/2), fy-.15, c); [GR.rail(m, (X+.5, z), (xe, z), fy-.15, c) for z in (-L/2, L/2)]
    GR.stairs(m, xe+.1, fy-.1, sz, 4.2, 7, c, -90); m.thai(fy+h, W*1.32, L+3.4, rh, rc, DARK, c); m.b(0, fy+h-.4, 0, W+.5, .5, L+.5, c, f=.7)
    if gable:           # หลังคามุขคลุมหัวบันได
        GR.posts(m, (X+vw-.6,), (sz-3.2, sz+3.2), fy+6.4, WOOD, .5, fy-.2)
        with m.at(X+4.8, 0, sz): m.roof(0, fy+6.4, 0, 8.6, 9.6, 3.2, rc, DARK, c, .45, 90)
    else: m.slab((X+3, fy+h-1), (X+vw+1.4, fy+h-3.1), 0, L*.84, .35, rc, .92); GR.posts(m, (X+vw+.1,), (-L*.38, sz+2.6, L*.38), fy+h-2.6, WOOD, .45, fy-.2)
    for e in (-1, 1): m.b(0, fy+h+rh*.22, e*(L/2+.75), 2.2, .3, .3, DARK); m.bc(0, fy+h+rh*.42, e*(L/2+.82), 1.5, 1.5, .25, c, (0, 0, 45), .75); m.bc(0, fy+h+rh*.42, e*(L/2+.9), .8, .8, .25, GOLD, (0, 0, 45))
    emit(b, m); [b.box(x+(.34 if x > 0 else -.34), fy+3, z, .12, 2.6, 1.9, 0x2F2015, 'Wood', name='Window', **Q).tag('NightWindow') for x, z in ((X, L*.2), (-X, 0))]
    b.box(xe+9.1, -.6, sz, 3, .95, 6, STONE, 'Slate'); GR.lantern(b, X+3.4, fy+5.6, sz+3.4, lit=extra % 2 == 0)
    [GR.K_pot(b.at(X+vw-.6, fy-.1, L/2-1.6-i*2.2), .75) for i in range(2)]; [D.jar(b.at(xe-.8, g, z), .85) for z in (sz-4, sz-6.4) if z > -L/2-2]
    if extra % 3 == 0: D.firewood(b.at(-1, g, L*.24, 90)); D.basket(b.at(-3.4, g, -L*.3), 2.4, 1.2, 0xE9D9A8, 5, .7)
    elif extra % 3 == 1: D.bench(b.at(0, g, 2, 90), 8); D.jar(b.at(-X+3, g, -L*.32), 1.1); D.jar(b.at(-X+3, g, -L*.32+2.8), .8)
    else: D.mortar(b.at(0, g, -L*.2)); [D.basket(b.at(-3+i*2.8, g, L*.28), 2.2, 1.1, (0x8FBF4A, 0xE98A3A)[i], 5, .7) for i in range(2)]
    if extra % 2: b.box(X+3.6, fy-.1, L*.24, 3.4, .14, 5, 0x8C2F2A, 'Fabric', **Q); b.box(X+3.6, fy, L*.24, 1.8, .8, 1.8, 0x7A4A2A, 'WoodPlanks', **Q)
    else: b.box(X+.9, fy+5.4, L*.14, .12, .12, 6, 0xD9C9A0, **Q); [b.box(X+.9, fy+2.3, L*.14-2+i*1.9, .12, 3.1, 1.6, cc, 'Fabric', **Q) for i, cc in enumerate((0xA8231E, 0xF1E6CE, 0x24407A))]
    return b
def yard(b, x0, z0, x1, z1, gate, green=0xE8517A):
    """รั้วไม้ไผ่เตี้ยรอบแปลงบ้าน เว้นช่องตรงบันได (ด้าน +X)  หลังบ้านเป็นพุ่มดอกไม้"""
    b = b.model('Yard'); GR.fence(b, x1, z0, x1, gate-3.4, 0xA88C4A); GR.fence(b, x1, gate+3.4, x1, z1, 0xA88C4A); [GR.fence(b, x0, z, x1, z, 0xA88C4A) for z in (z0, z1)]; GR.hedge(b, x0, z0+1, x0, z1-1, green)
    [K.bush(b.at(x1-1.8, 0, gate+q*5.2), .7, green) for q in (-1, 1)]
# ---------------- โรงตีเหล็กลุงเส็ง ----------------
def forge(b):
    b = b.model('SitaForge'); b.o.set('LevelOfDetail', Tok(1)); plinth(b, -11, -7.5, 11, 7.5, .5); m = G(); y = .5
    for i in range(11):
        for j in range(3): m.use('WoodPlanks' if 0 else 'Brick').b(-9.2+i*1.84, .3, -4.6+j*4.6, 1.76, .24, 4.5, 0x9A6A4A, f=.9+.05*((i+j*2) % 4))
    m.use(None); [(m.b(x, y, z, 1.8, .6, 1.8, STONE), m.b(x, y+.5, z, .9, 8.6, .9, WOOD)) for x in (-9.6, 9.6) for z in (-6, 6)]; [m.b(0, 9.1, z, 20.4, .6, .7, WOOD) for z in (-6, 6)]; [m.b(x, 9.1, 0, .7, .6, 12.6, WOOD) for x in (-9.6, 0, 9.6)]
    m.roof(0, 9.6, 0, 17, 24, 5.6, THATCH, WOOD, None, .8, 90, 4)
    for j in range(5): m.b(-5.4, y+j*.9, 3.8, 7-.1*j, .9, 5-.1*j, BRICK, f=.9+.06*(j % 2))         # เตาอิฐกับปล่องไฟ
    m.b(-5.4, 5, 4.6, 4.6, 2, 3.2, BRICK, f=.92); m.b(-5.4, 7, 4.8, 2.8, 11, 2.6, BRICK, f=.86); m.b(-5.4, 17.8, 4.8, 3.6, .8, 3.4, STONE); m.b(-5.4, 1.9, 1.2, 4, 2.4, .5, 0x1E1512); m.b(-5.4, 4.3, 1.1, 5, .6, .9, STONE)
    m.b(8.6, y, 1.5, .5, 6, 7, WOOD); [m.b(8.2, y+1.2+j*2, 1.5, .5, .3, 6.6, WOOD2) for j in range(3)]                 # ราวดาบกับเครื่องมือ
    for i in range(4): m.bar((8, 2.1, -1+i*1.6), (8, 5.6, -1+i*1.6), .14, .46, (0xC98A4A, 0xD5DADE)[i % 2]); m.b(8, 1.5, -1+i*1.6, .3, .8, .3, DARK); m.b(8, 2.05, -1+i*1.6, .3, .16, .9, GOLD)
    m.cy(5.6, y, -4.6, 2.8, 2.2, WOOD2); m.cy(5.6, y+.5, -4.6, 2.95, .2, 0x4C535B); m.cy(5.6, y+1.6, -4.6, 2.95, .2, 0x4C535B)       # ถังน้ำชุบเหล็ก
    [m.b(-9+(i % 3)*.9, y+.5*(i//3), -2.4+(i*7 % 5)*.5, 1.1, .8, 1, 0x2A2624, (0, i*37, 0)) for i in range(8)]                          # กองถ่าน
    m.b(1.2, y, 5, 5, .4, 1.8, WOOD2); m.b(1.2, y+2.6, 5, 5.4, .35, 2.2, WOOD2); [m.b(1.2+q*2.3, y, 5, .4, 2.6, 1.8, WOOD) for q in (-1, 1)]; [m.b(-.6+i*1.2, y+2.95, 5, .4, .3, 1.5, (0x6E757C, 0xC98A4A, 0x6E757C, 0x8A5A34)[i]) for i in range(4)]
    emit(b, m, 'Wood'); p = b.box(-5.4, 2, .9, 3.6, 1.2, .5, 0xFF7A2A, 'Neon', **Q); b.light(p, 0xFF8A3A, 26, 1.6, tag='AlwaysLight'); Inst('Fire', 'Fire', p, size=3.0, heat=5.0); D.smoke(b.box(-5.4, 18.6, 4.8, 1, .2, 1, 0x2A2624, **Q), 0xB8B2A8, 4, 2.2, 5); b.cyl(5.6, y+2, -4.6, 2.4, .2, 0x3F7F95, 'Glass', **Q)
    ax, az = .6, -3.6; b.cyl(ax, y, az, 2, 1.4, WOOD, 'Wood'); b.box(ax, y+1.4, az, 1.4, .4, .9, 0x4A4E54, 'Metal', shadow=False); a = b.box(ax, y+1.8, az, 2.7, .6, 1.2, 0x5E646B, 'Metal', name='Anvil'); b.box(ax-1.7, y+1.95, az, .9, .3, .6, 0x5E646B, 'Metal', **Q)
    GR.lantern(b, 9.6, 7.4, -7.4); b.sign(0, 8.2, -7.6, 8.4, 1.9, 'โรงตีเหล็กลุงเส็ง', color=0x5A3216); return b
def sala(b):
    """ศาลายายบัว: ฐานอิฐ พื้นไม้ ม้านั่งสามด้าน"""
    b = b.model('SitaSala'); b.o.set('LevelOfDetail', Tok(1)); plinth(b, -9.6, -7.6, 9.6, 7.6, 1.2); m = G()
    for i in range(12): m.use('WoodPlanks').b(-8+(i+.5)*16/12, 1.1, 0, 16/12-.06, .35, 12.6, 0x9A6238, f=1-.07*(i % 3))
    m.use(None); [(m.b(x, 1.3, z, 1.5, .5, 1.5, STONE), m.b(x, 1.7, z, .85, 7.6, .85, 0x7E1F1A), m.b(x, 3, z, .98, .3, .98, GOLD), m.b(x, 8.2, z, 1.2, .4, 1.2, GOLD)) for x in (-7.6, 0, 7.6) for z in (-5.8, 5.8) if not (x == 0 and z < 0)]
    [m.b(0, 9, z, 16.4, .6, .7, WOOD) for z in (-5.8, 5.8)]; [m.b(x, 9, 0, .7, .6, 12, WOOD) for x in (-7.6, 7.6)]
    m.b(0, 2.6, 5, 14.6, .35, 1.7, WOOD2); [m.b(x, 1.4, 5, .4, 1.3, 1.4, WOOD) for x in (-6.6, -2.2, 2.2, 6.6)]; [(m.b(x, 2.6, .6, 1.7, .35, 9, WOOD2), m.b(x, 1.4, -2.6, 1.4, 1.3, .4, WOOD), m.b(x, 1.4, 3.6, 1.4, 1.3, .4, WOOD)) for x in (-6.8, 6.8)]; GR.rail(m, (-7.4, 5.9), (7.4, 5.9), 3, WOOD2, 1.6)
    with m.at(0, 0, 0, 90): m.thai(9.5, 14.4, 20.4, 6.4, THATCH, GOLD, WOOD2)
    m.b(0, 3.2, 1.8, 0.01, .01, .01, WOOD2); m.b(0, 1.45, .6, 4, 1, 2.6, WOOD2); m.b(0, 2.45, .6, 4.3, .2, 2.9, RED); emit(b, m, 'Wood'); [b.box(0, -.4, -8.6-i*1.2, 6, 1.2-.45*i, 1.3, STONE, 'Slate') for i in range(2)]
    D.jar(b.at(-1.1, 2.65, .6), .4); D.basket(b.at(1, 2.65, .6), 1.4, .6, 0xE98A3A, 5, .5); [GR.lantern(b, x, 8, -7, lit=x > 0) for x in (-5.4, 5.4)]; [GR.K_pot(b.at(x, 0, -9), 1.2) for x in (-6.6, 6.6)]
    return b
def gate(b):
    """ซุ้มประตูไม้ซุง หน้า -Z มองเข้าหมู่บ้าน"""
    b = b.model('SitaGate'); m = G()
    for q in (-1, 1): m.b(q*9, -1, 0, 3.4, 2.6, 3.4, STONE, f=.95); m.b(q*9, 1.4, 0, 1.9, 13, 1.9, 0x7A5030); [m.b(q*9, y, 0, 2.2, .5, 2.2, c) for y, c in ((4.4, RED), (5, GOLD), (11, RED))]; m.bar((q*8.4, 10.6, 0), (q*5.4, 13.6, 0), .7, .7, WOOD); m.bar((q*9.4, 0, 3.6), (q*9, 7, .6), .8, .8, WOOD)
    m.b(0, 13.6, 0, 23, 1.2, 1.5, 0x7A5030); m.b(0, 10.4, 0, 14, .8, 1, WOOD); [m.b(x, 11.2, 0, .5, 2.4, .5, WOOD) for x in (-6, 6)]
    with m.at(0, 0, 0, 90): m.thai(14.8, 7, 24, 4, THATCH, DARK, WOOD2)
    emit(b, m); b.sign(0, 12.5, 0, 11, 2.2, 'บ้านสีทา', color=0x7E1F1A, thick=.9); [GR.lantern(b, x, 9, 0) for x in (-6.2, 6.2)]
def logs(b, x0, z0, x1, z1, h=8.4, d=1.75):
    L = math.dist((x0, z0), (x1, z1)); n = max(1, round(L/(d*1.02))); m = G(); ux, uz = (x1-x0)/L, (z1-z0)/L
    for i in range(n): t = (i+.5)*L/n; x, z = x0+ux*t, z0+uz*t; k = h+r.uniform(-.7, .8); f = r.uniform(.84, 1.1); m.cy(x, -1.4, z, d, k+1.4, 0x8A5E3A, f); m.b(x, k, z, d*.62, .9, d*.62, 0xD9B07A, (0, 45, 0), f); m.b(x, k+.8, z, d*.3, .7, d*.3, 0xD9B07A, (0, 45, 0), f)
    [m.bar((x0-uz*s*.9, y, z0+ux*s*.9), (x1-uz*s*.9, y, z1+ux*s*.9), .35, .55, WOOD) for y in (2.6, 6.2) for s in (-1, 1)]; b = b.model('Palisade'); b.o.set('LevelOfDetail', Tok(1)); emit(b, m); w = b.at((x0+x1)/2, 0, (z0+z1)/2, math.degrees(math.atan2(-(z1-z0), x1-x0))); w.box(0, -1, 0, L, 9, 1.6, 0xFFFFFF, tr=1.0, shadow=False, name='Wall')
# ---------------- ทั้งหมู่บ้าน ----------------
def build(root, ground):
    """คืน [(รหัส, ชื่อ, ตำแหน่ง, x, z, มุม, y)] ของคนให้เควส กับรายชื่อชาวบ้าน"""
    st = [q.getstate() for q in (K.rnd, K.rd, K.rx, GR.gr, D.rx, random)]; f = Inst('Folder', 'BanSita', root); b = B(f, C[0], 0, C[1], YAW); t = kit(); S = t['start']; T = t['towns']; IN = GR.NEW[0]; GR.NEW[0] = IN+1
    # ---- ลานเกิดลายดอกบัว ต้นไทร ศาลพระภูมิ ----
    m = G(); S.ring(m, *RING, 12); put(b, m, 'SitaRing', lights=0); K.tree(b.at(*(TREE[0], 0, TREE[1])), 'banyan', 1.15); D.shrine(b.at(-13, 0, 24, 14)); l = b.model('Bush_Lanterns')
    for x, y, z in ((-9, 11, 21), (-3.5, 12.6, 17.5), (7.5, 12.4, 18), (13, 11, 22), (15.5, 11.6, 34), (-12, 11.4, 36)): l.box(x, y+1, z, .12, 4, .12, 0x7A6248, **Q); GR.lantern(l, x, y, z, 0xFFB04A, lit=z < 23, d=1.7)
    for x, z, a in ((-6.5, 18.6, 8), (10.5, 19, -8), (17, 28, 80)): D.bench(b.at(x, 0, z, a), 6)
    # ---- ศาลา โรงตีเหล็ก ลานฝึก ----
    sala(b.at(-40, 0, -16, -90)); forge(b.at(SHOP[0], 0, SHOP[1], 90)); tr = b.model('Training'); m = G(); [S.dummy(m, 24+i*7, -42, 180) for i in range(3)]; put(tr, m, 'Dummies', lights=0); D.rack(tr.at(42.5, 0, -44, 90)); GR.fence(tr, 18, -49, 44, -49, 0xA88C4A); GR.fence(tr, 18, -49, 18, -39, 0xA88C4A)
    # ---- เรือนห้าหลัง ทุกหลังอยู่บนฐานของตัวเอง ----
    for i, (x, z, a, W, L, th, wd, gb, fl) in enumerate(((-70, 52, 0, 14, 20, True, 0x8A5230, True, 0xE8517A), (-74, 10, 0, 14, 20, True, 0x7E4A2A, False, 0xF2B632), (72, 50, 180, 15, 22, True, 0x9A5E36, False, 0xF4F0E6), (76, 8, 180, 14, 20, False, 0x8A5230, True, 0xE8517A), (16, 74, 90, 14, 18, True, 0x744425, True, 0xF2B632))):
        q = b.at(x, 0, z, a); house(q, W, L, th, wd, i, gb); yard(q, -W/2-7, -L/2-6.4, W/2+13.4, L/2+6.4, -L*.28, fl); g0 = W/2+16
        for k in range(3): q.at(g0+k*2.7, 0, -L*.28+(.5, -.5, .3)[k], k*23).box(0, -.3, 0, 2.2, .42, 1.8, 0xA59C8A, 'Slate', shadow=False)
    # ---- ของตกแต่งตามมุมบ้าน ----
    deco(b, 1, -24, -41, 180); deco(b, 25, -45, -41, 180, lights=2); deco(b, 31, -77, -21, -90, lights=2); deco(b, 9, -50, 27, -90); deco(b, 10, -64, 80, 200); deco(b, 7, 38, 41, 90); deco(b, 11, 43.5, 4.5, 90); deco(b, 35, 39, 74, 0, lights=2); deco(b, 5, 31, 22, 10); deco(b, 8, 80, -29, 0)
    deco(b, 14, -70, -47, 180); deco(b, 13, -82, -66, -90, keep=lambda c, s, col: not (max(s[0], s[2]) > 15 or s[1] > 2.5 and s[0] > 6) and not (s[1] < .1 and c[1] < .2)); deco(b, 32, 70, -48, 170); D.well(b.at(25, 0, 5, 20))
    [(D.jar(b.at(27.6+i*2.4, 0, 9.5-i), .9-.15*i)) for i in range(2)]; m = G(); S.w1(m, 1); put(b.at(-18, 0, -26), m, 'HongPost', lambda c, s, col: c[1] > 1.5 or s[1] > .15, 2); m = G(); t['dress'].pennants(m, 17.5, -27, 11); t['dress'].pennants(m, 20, -23.5, 9.5, (0x24407A, 0xF1E0B0)); put(b, m, 'Pennants', lights=0)
    K.bunting(b, -30, 13, 24, 13.5, 14, 13)
    # ---- ริมน้ำ: ท่าน้ำ เรือ กังหัน แพแตก ----
    p = b.at(0, .4, BANK+3); K.pier(p, 32, 11); [K.lamp(b.at(q*6.6, 0, BANK+5, 90+q*90), 8) for q in (-1, 1)]; pr = b.model('PierRail'); m = G(); [GR.rail(m, (q*5.3, BANK+1), (q*5.3, BANK-26), .5, WOOD2) for q in (-1, 1)]; emit(pr, m)
    for q in ((13, BANK-9, 82, 0), (-13, BANK-12, 96, 1), (50, BANK-10, 88, 2)): D.sampan(b.at(q[0], -.5, q[1], q[2]), q[3])
    K.vehicle(b.at(11, -2, BANK-22, 0, f), 'Boat')
    m = G(); S.wheel(m, 0, 0, 1.15); [m.rod((q*2, -9, e*2), (q*2, -1.6, e*2), .7, WOOD) for q in (-1, 1) for e in (-1, 1)]; [m.b(0, 5.2-.25*i, 5.6+i*3.2, 2, .4, 3.4, WOOD2) for i in range(4)]; [m.b(0, 0-1, 7+i*4.4, .5, 5.8-.4*i, .5, WOOD) for i in range(3)]; put(b.at(88, 0, BANK-6), m, 'WaterWheel', lights=0)
    m = G(); S.wreck(m, 0, 0, 0); put(b.at(24, .1, BANK+4, 24), m, 'Raft', lights=0)
    for x in (-58, -40, -24, 30, 58, 72): K.lotus(b.at(x, -.45, BANK-6-(x % 7))); K.reeds(b.at(x+5, -.6, BANK-2.4))
    # ---- รั้วไม้ซุง ประตู หอคอย ----
    gate(b.at(GATE[0], 0, GATE[1])); logs(b, -SIDE, BACK, -41, BACK); logs(b, -19, BACK, SIDE, BACK); logs(b, SIDE, BACK, SIDE, 34); logs(b, -SIDE, BACK, -SIDE, 34); m = G(); T.tower(m, 0, 0, 180, 13, 1, THATCH, (RED, GOLD)); put(b.at(-12, 0, 81), m, 'WatchTower', lights=0)
    [K.crates(b.at(x, 0, z), 3) for x, z in ((-46.5, 80),)]
    # ---- โคมทาง ป้าย ต้นไม้ ----
    for x, z, a in ((-19, 2, 180), (17, 4, 0), (-16, -34, 180), (9, -46, 0), (-41, 60, 0), (-18, 60, 180), (-39, 36, 0), (-60, -30, 180), (54, -34, 90), (48, 30, 0)): K.lamp(b.at(x, 0, z, a), 8)
    X = (150, -1716); SI.post_sign(B(f, X[0], ground(*X), X[1], 90), 'ไปบ้านสีทา', 12, 3)
    for k, x, z, s in (('palm', -92, -50, 1), ('palm', 60, -54, .95), ('palm', 94, -48, 1.05), ('palm', -34, -53, .85), ('banana', -93, 28, 1), ('banana', -93, 32.5, .85), ('banana', 95, 27, 1), ('banana', 92, 30.5, .85), ('mango', -92, 78, 1.1), ('mango', 90, 78, 1.1), ('bamboo', 58, 81, .9), ('frangipani', -62, -8, .7), ('golden', 26, 50, .85), ('flame', -44, 70, .8), ('mango', 95, -14, .95), ('golden', -93, -6, .8), ('frangipani', 60, -14, .6)): K.tree(b.at(x, 0, z, r.uniform(0, 360)), k, s)
    for x, z in ((-34, -1), (21, 12), (52, -8), (-56, -34), (56, 36), (-46.5, 58), (12, -50), (-38, 16)): K.bush(b.at(x, 0, z), r.uniform(.8, 1.1), r.choice((0xE8517A, 0xF2B632, 0xF4F0E6)))
    GR.NEW[0] = IN; [q.setstate(s) for q, s in zip((K.rnd, K.rd, K.rx, GR.gr, D.rx, random), st)]
    who = [('bua', 'ยายบัว', 'ผู้เฒ่าบ้านสีทา', *world(*BUA), YAW-90, .0), ('seng', 'ลุงเส็ง', 'ช่างตีเหล็กบ้านสีทา', *world(*SENG), YAW+90, .54)]
    folk = [('vendor1', -24, -44.6, 180), ('vendor3', -45, -45, 180), ('farmer', 72.5, -31, 200), ('cloth', 39, 75.4, 0), ('sweep', -20, 40, 60), ('farmer', -8, -52, 150), ('novice', 12, 16, 200)]
    return who, [(k, *world(x, z), YAW+a) for k, x, z, a in folk]
def data():
    """ตำแหน่งที่สคริปต์เกมใช้ (สตัดจริง)"""
    w = lambda *q: [round(v, 1) for v in world(*q)]; return dict(center=w(*RING), ring=w(RING[0], RING[1]+4), look=w(-24, 30), gate=w(*GATE), out=w(-30, BACK+20), inn=w(-29, 62), hall=w(-24, 22), bua=w(*BUA), range=118.0)
