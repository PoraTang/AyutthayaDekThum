"""ที่เรียนวิชากับอาจารย์ 8 คน: ภูเขากับเหวใหม่ และสนามทดสอบ (กติกาอยู่ที่ src/server/Trials.lua ตัวเลขวิชาอยู่ที่ src/shared/Arts.lua)"""
import math, random
import numpy as np
from rbx import *
import kit as K, decor as D, sites as SI
Q = dict(solid=False, shadow=False); WOOD, DARK, ROPE, GOLD = 0x6B4A2C, 0x4A2E1A, 0xC9B48A, 0xD9A233
COL = dict(fist=0xD8382E, tiger=0xE08A2E, fire=0xF06A1E, shade=0x9A5CE0, stone=0x96A6A0, hawk=0x6EB042, naga=0x2FA6D8, bolt=0x3F8AF0)
FIST, TIGER, FIRE, SHADE, STONE, HAWK, NAGA, BOLT = (603, 186), (800, -1990), (277, -2237), (-1072, -470), (1072, -655), (-1400, 1535), (1066, 1593), (-1200, -2270)
# ทางเดินไปหาอาจารย์ (สตัด)
PATHS = [[(784, 120), (655, 130)], [(702, -1860), (752, -1885), (790, -1922)], [(-1332, -1645), (-1300, -1810), (-1240, -1960), (-1215, -2070)], [(-1012, -575), (-1050, -546)], [(868, -756), (960, -753), (1050, -712)], [(-1268, 1380), (-1272, 1440), (-1285, 1482)]]
FLAT = [(TIGER, 62), ((-1210, -2075), 20), (STONE, 44)]
RES = [(*FIST, 60, 60), (*TIGER, 92, 84), (*STONE, 66, 66), (*HAWK, 70, 100), (*BOLT, 170, 170), (-1062, -505, 90, 110)]     # กันต้นไม้กับบ้าน (กว้าง ลึก)
TOP, DECK = 118, 92                     # ความสูงยอดเขาฟ้าผ่า และสะพานเหว
SPIRAL = [(BOLT[0]+math.cos(a)*r, BOLT[1]+math.sin(a)*r, h) for t in np.linspace(0, 1, 260) for a, r, h in [(math.pi*.5+t*math.pi*1.55, 200-t*138, t*TOP)]]
CLIMB = [(-1285+t*(-1400+1285), 1482+t*(1499-1482), t*DECK) for t in np.linspace(0, 1, 80)]
SHADEWAY = [(-1042, -545), (-1062, -530), (-1088, -540), (-1112, -515), (-1092, -495), (-1062, -500), (-1047, -475), (-1072, -462)]
def shape(H, X, Z, noise, water):
    """ปรับความสูงพื้น: เขาฟ้าผ่าพร้อมทางวนขึ้น เหวกับทางขึ้นสะพาน และลานเรียบ  คืน (H, เป็นภูเขา)"""
    r = np.hypot(X-BOLT[0], Z-BOLT[1]); t = 1-r/205; hill = np.where(t > 0, TOP*np.clip(t*1.62, 0, 1)**.92 + noise*3*np.clip(t*3, 0, 1)*np.clip((r-70)/20, 0, 1), 0); H = np.where(t > 0, np.maximum(H, hill), H); H = np.where(r < 74, TOP, H); mt = r < 205
    def ramp(H, P, w, soft):
        best = np.full(H.shape, 1e9); lev = np.zeros(H.shape)
        for x, z, h in P:
            j0, j1 = int((z-Z[0, 0])/4)-10, int((z-Z[0, 0])/4)+11; i0, i1 = int((x-X[0, 0])/4)-10, int((x-X[0, 0])/4)+11; s = np.s_[max(0, j0):j1, max(0, i0):i1]
            d = np.hypot(X[s]-x, Z[s]-z); m = d < best[s]; best[s] = np.where(m, d, best[s]); lev[s] = np.where(m, h, lev[s])
        k = np.clip((w+soft-best)/soft, 0, 1); return H*(1-k)+lev*k
    m = (abs(Z-HAWK[1]+noise*2) < 19) & (X > -1455) & (X < -1290); H = np.where(m, np.minimum(H, 40), H)
    for q in (-1, 1): d = np.hypot(X-HAWK[0], (Z-HAWK[1]-q*34)*1.2); k = np.clip((22-d)/7, 0, 1)*(q*(Z-HAWK[1]) > 17); H = H*(1-k)+DECK*k
    H = ramp(H, SPIRAL, 7, 7); H = ramp(H, CLIMB, 6, 6); H = np.where(r < 72, TOP, H)
    for (x, z), rr in FLAT: k = np.clip((rr+14-np.hypot(X-x, Z-z))/14, 0, 1)*~water; H = H*(1-k)
    return H, mt
def start(b, id_, text):
    """แท่นเริ่มด่าน"""
    m = b.model('TrialStart'); c = COL[id_]; m.cyl(0, 0, 0, 5, .5, 0x8E8878, 'Slate'); m.cyl(0, .5, 0, 2.6, 2.3, 0xA49C88, 'Slate'); m.cyl(0, 2.8, 0, 3.1, .4, GOLD, 'Metal'); p = m.part(0, 4.7, 0, 1.5, 1.5, 1.5, c, 'Neon', r=(45, 0, 35), name='Start', **Q); m.light(p, c, 20, 1.4)
    m.o.tag('TrialStart').attr(Trial=id_); m.o.set('PrimaryPart', Raw('<Ref name="@">%s</Ref>' % p.id)); s = b.at(4.6, 0, .8, 0); s.box(0, -.5, 0, .5, 5.4, .5, DARK, 'Wood'); s.sign(0, 5.6, 0, 7.4, 2.4, text)
def glowstone(b, c, h=4): b.box(0, -1, 0, 1.6, h+1, 1.6, 0x6A6670, 'Slate'); p = b.box(0, h, 0, 1.1, 1.3, 1.1, c, 'Neon', **Q); b.light(p, c, 22, 1.3)
def area(b, id_): m = b.model('Trial_'+id_); m.o.attr(Trial=id_).tag('Trial'); return m
def fist(F, B_):
    r = random.Random(3); x, z = FIST; b = area(B_(F['Outskirts'], x, 0, z), 'fist')
    b.box(18, 1.2, -41, 22, .8, 14, 0x9A6C40, 'WoodPlanks'); [b.box(18+a, -14, -41+c, 1.2, 15.4, 1.2, DARK, 'Wood') for a in (-10, 0, 10) for c in (-6, 6)]; [b.box(29.4+i*1.1, .2+(1-i)*.5, -47+i*0, 1.2, .5, 9, 0x8A5E38, 'WoodPlanks', shadow=False) for i in (0, 1)]
    P = [(6, -31, 2.6), (3.6, -22.6, 3.4)]+[(7.8*(q+s/2), 7.8*.88*s, 3.4+r.random()*2.4 if (q, s) != (0, 0) else 5) for q in range(-2, 3) for s in range(-2, 3) if abs(q+s) < 3]
    for px, pz, h in P:
        c = shade(0x8A5A34, r.uniform(.88, 1.08)); b.cyl(px, -22, pz, 5.2, 22+h-.35, c, 'Wood', name='Post'); b.cyl(px, h-.35, pz, 5.8, .35, 0xD0B070, 'Wood', name='Pole'); [b.cyl(px, h-y, pz, 5.45, .5, ROPE, 'Fabric', **Q) for y in (1.5, 2.3)]
    for px, pz in ((-22, -20), (22, -18), (-24, 18), (22, 20)): b.cyl(px, -20, pz, .6, 38, DARK, 'Wood'); b.box(px+1.7, 9, pz, 3, 8, .15, 0xB3262E, 'Fabric', **Q); b.box(px+1.7, 12.2, pz, 1.3, 1.3, .2, GOLD, 'Fabric', **Q)
    start(b.at(11, 2, -40), 'fist', 'ด่าน ต่อยบนเสา'); K.lamp(b.at(27, 2, -36), 6); return (x+24, z-43, 90+60, 2.0)
def tiger(F, B_):
    r = random.Random(4); x, z = TIGER; b = area(B_(F['Outskirts'], x, 0, z), 'tiger'); C = 0x77695C
    for t, (y, h, d) in enumerate(((-3, 21, 0), (17.6, 17, 1.4), (34, 14.6, 2.6))):       # หน้าผาสามชั้น
        for i in range(8): b.part(-28+8*i, y+h/2, -d/2, 8.4, h+r.uniform(-.5, .5), 40-d+r.uniform(-1, 1), shade(C, r.uniform(.84, 1.08)), 'Slate', r=(0, r.uniform(-2, 2), 0), name='Rock')
    b.box(0, 48.4, -1.4, 63, 1.4, 38, 0x6E8A42, 'Grass', name='Top')
    L = [(21, 4.4), (10, 10), (-1.5, 15.6), (-13, 21.2), (-23, 26.8), (-12, 32.4), (-.5, 38), (11, 43.6)]
    for i, (lx, y) in enumerate(L): b.box(lx, y-1.4, 22.4, 8.4, 1.4, 6.4, shade(C, 1.05), 'Slate', name='Ledge'); b.box(lx, y-.1, 22.4, 8.6, .3, 6.6, 0x8E9A4E, 'Grass', shadow=False)
    for px, pz, s in ((-37, 8, 7), (38, 6, 8), (-34, -14, 9), (36, -14, 7)): b.part(px, s*.3, pz, s, s, s*.9, shade(C, .92), 'Slate', r=(8, 24, 6))
    K.tree(b.at(20, 49.8, -10), 'mango', .8); f = b.at(-22, 49.8, -6); f.box(0, 0, 0, .5, 15, .5, DARK, 'Wood'); f.box(2.1, 6.5, 0, 3.6, 7.6, .15, COL['tiger'], 'Fabric', **Q); f.box(2.1, 9.6, 0, 1.4, 1.4, .2, GOLD, 'Fabric', **Q)
    g = b.at(11, 49.8, 2); g.cyl(0, 0, 0, 13, .16, GOLD, 'Neon', tr=.35, name='Goal', **Q); [K.lamp(b.at(q, 49.8, 14), 6) for q in (-24, 26)]
    start(b.at(29, 0, 33, 180), 'tiger', 'ด่าน ไต่ผาหลบซุง'); return (x+4, z-2, 180, 49.8)
def fire(F, B_):
    x, z = FIRE; b = area(B_(F['Caves'], x, 0, z), 'fire'); y = 2.8
    b.box(0, y-5, 0, 40, 5, 30, 0x5E5048, 'Slate', name='Floor'); [b.box(-21.4-i*1.5, y-5.6-i*.7, 6, 1.6, 5, 11, 0x6E5E52, 'Slate') for i in range(3)]
    for q in (-1, 1): b.box(0, y, q*15.4, 40, 2.2, 1.2, 0x4A3E38, 'Slate'); [glowstone(b.at(a, y, q*15.4), 0xFF8A2E, 3.4) for a in (-19, 0, 19)]
    for i in range(5):
        for j in range(4):
            vx, vz = -12+i*6.2, -10.2+j*6.8; b.box(vx, y, vz, 5.4, .12, 6, 0x7A6A5C, 'Slate', shadow=False); b.cyl(vx, y+.1, vz, 5, .14, 0x3A3634, 'Metal', name='Vent_%d_%d' % (i, j), solid=False, shadow=False); b.cyl(vx, y+.2, vz, 3.4, .08, 0x2A1E1A, 'Metal', **Q)
    b.box(23.4, y-5, 0, 9, 6.4, 18, 0x7A6A5C, 'Slate'); b.box(23.4, y+1.4, 0, 9.4, .4, 18.4, GOLD, 'Metal'); b.box(18.2, y-.1, 0, 1.6, .8, 10, 0x7A6A5C, 'Slate'); b.cyl(21.5, y+1.8, 0, 8, .1, GOLD, 'Neon', tr=.35, name='Goal', **Q)
    start(b.at(-20.5, y-1.2, -8.4, -90), 'fire', 'ด่าน ฝ่าช่องไฟ'); return (x+25, z, 90, y+1.8)
def shade_(F, B_, ground):
    b = area(B_(F['Outskirts'], *(SHADE[0], 0, SHADE[1])), 'shade'); W = [(x-SHADE[0], z-SHADE[1]) for x, z in SHADEWAY]
    g = lambda x, z: ground(SHADE[0]+x, SHADE[1]+z)
    for i, (x, z) in enumerate(W):
        b.cyl(x, g(x, z)-.05, z, 3, .1, 0x8E86A8, 'Neon', tr=.75, name='Way_%d' % (i+1), **Q); n = W[min(i+1, len(W)-1)]; p = W[max(0, i-1)]; a = math.atan2(n[1]-p[1], n[0]-p[0])+math.pi/2
        for q in (-1, 1):
            lx, lz = x+math.cos(a)*q*5, z+math.sin(a)*q*5; y = g(lx, lz); c = COL['shade'] if i > 2 else 0xFFA23C; b.cyl(lx, y-.4, lz, 1.5, .8, DARK, 'Wood', shadow=False); k = b.box(lx, y+.4, lz, .9, 1.5, .9, c, 'Neon', **Q); b.box(lx, y+1.9, lz, 1.4, .3, 1.4, DARK, 'Wood', **Q); q > 0 and b.light(k, c, 18, 1.2)
        if i < len(W)-1:
            L = math.dist((x, z), n); [b.part(x+(n[0]-x)*t, g(x+(n[0]-x)*t, z+(n[1]-z)*t)+.03, z+(n[1]-z)*t, 3.4, .14, 2.6, shade(0x6E6A78, .9+.2*(k % 2)), 'Cobblestone', r=(0, -math.degrees(a)+k*17 % 9, 0), shadow=False) for k, t in enumerate(np.linspace(.12, .88, max(2, int(L/6))))]
    x, z = W[-1]; b.box(x, g(x, z)-1, z+7, 11, 2, 9, 0x77736C, 'Slate'); b.cyl(x, g(x, z)+.05, z, 7, .1, GOLD, 'Neon', tr=.4, name='Goal', **Q)
    for dx, dz in ((-46, -20), (28, 2), (-12, 18)): K.tree(b.at(dx, g(dx, dz), dz), 'dead', .9)
    x, z = W[0]; start(b.at(x+7, g(x+7, z-1), z-1, 90), 'shade', 'ด่าน ห้ามหันหลัง'); x, z = W[-1]; return (SHADE[0]+x, SHADE[1]+z+7, 0, g(x, z)+1)
def stone(F, B_):
    x, z = STONE; b = area(B_(F['Outskirts'], x, 0, z), 'stone'); C = 0xA89C86; r = random.Random(3); T = 8
    for q in (-1, 1): b.box(q*22.5, -1, 0, 7, T+1, 44, 0x8A7A5E, 'Brick'); b.box(q*22.5, T, 0, 7.2, .2, 44.2, 0x7E9A4E, 'Grass', shadow=False)
    b.box(0, -1, -18.6, 38.2, T+1, 6.8, 0x8A7A5E, 'Brick'); b.box(0, -1, 18, 38.2, T+1, 8, 0x8A7A5E, 'Brick'); b.box(0, T, 18, 38, .2, 8, 0x9A9A6A, 'Cobblestone', shadow=False); b.box(0, T, -18.6, 38, .2, 6.8, 0x9A9A6A, 'Cobblestone', shadow=False); b.box(0, -.8, 0, 38, 1, 31, 0x3A322A, 'Slate')
    [b.box(0, -1, 22+1.6*i, 16, T-i*1.15, 1.7, shade(C, .92), 'Brick') for i in range(1, 7)]
    for i in range(6):
        for j in range(5): b.box(-15.6+6.24*i, T-.8, 11.2-5.8*j, 5.9, 1, 5.5, shade(C, r.uniform(.9, 1.07)), 'Slate', name='Tile_%d_%d' % (i, j)); 
    for q in (-1, 1):
        for a in (-13, 2): s = b.at(q*22.5, T+.2, a); s.box(0, 0, 0, 4, .8, 4, 0x6E7672, 'Slate'); K.person(s.at(0, .8, 0, q*90), 'StoneGuard', cloth=0x7E8683, top=0x8E9390, skin=0x8E9390, hair=0x6E7672, prop='spear')
    b.cyl(0, T+.2, -18.6, 7, .1, GOLD, 'Neon', tr=.35, name='Goal', **Q); [glowstone(b.at(a, T, 18.5), COL['stone'], 3) for a in (-17, 17)]
    start(b.at(10.5, T+.2, 19.4, 180), 'stone', 'ด่าน จำแผ่นหิน'); return (x+7, z-19, 180, T+.2)
def hawk(F, B_):
    x, z = HAWK; b = area(B_(F['Outskirts'], x, DECK, z), 'hawk'); n = 18; L = 46
    P = [(-L/2+L*i/n, .4-2.4*math.sin(math.pi*i/n)) for i in range(n+1)]
    for (z0, y0), (z1, y1) in zip(P, P[1:]):
        a = math.degrees(math.atan2(y1-y0, z1-z0)); b.part(0, (y0+y1)/2-.2, (z0+z1)/2, 7, .45, L/n-.05, shade(0x8A5A34, .9+.12*(z0 % 2)), 'WoodPlanks', r=(-a, 0, 0), name='Plank', shadow=False)
        for q in (-3.5, 3.5): b.part(q, (y0+y1)/2+3.2, (z0+z1)/2, .28, .28, L/n+.1, ROPE, 'Fabric', r=(-a, 0, 0), **Q); b.box(q, y0, z0, .18, 3.3, .18, ROPE, 'Fabric', **Q); b.part(q, (y0+y1)/2+2, (z0+z1)/2, .3, 5, L/n, 0xFFFFFF, tr=1.0, shadow=False, name='Rail')
    for q in (-1, 1):
        [b.box(s*3.9, -3, q*(L/2+.4), 1.1, 9.4, 1.1, WOOD, 'Wood') for s in (-1, 1)]; b.box(0, 6.2, q*(L/2+.4), 10, .9, 1, WOOD, 'Wood', shadow=False)
        K.lamp(b.at(8, 0, q*30), 6)
    b.cyl(0, -1.95, 0, 5, .1, COL['hawk'], 'Neon', tr=.5, name='Mark', **Q)
    for i, (px, py, pz) in enumerate(CLIMB[8::16]): K.lamp(B_(b.o, px, py, pz-8), 6)
    start(b.at(-8, 0, -30, -20), 'hawk', 'ด่าน ยิงเป้าบนสะพาน'); b.cyl(3, -5, -32, 8, 5.2, 0x77736C, 'Slate'); return (x+3, z-32, 180, DECK+.2)
def naga(F, B_, fy):
    x, z = NAGA; b = area(B_(F['Caves'], x, fy(x+4, z+3), z), 'naga'); start(b.at(4, 0, 3, 200), 'naga', 'ด่าน ดำเก็บมุก'); [glowstone(b.at(dx, 0, dz), COL['naga'], 3) for dx, dz in ((-3, 9), (9, -6))]; b.cyl(11, -3, 7, 8, 4.4, 0x4E6670, 'Slate'); return (x+11, z+7, 120, fy(x+11, z+7)+1.4)
def bolt(F, B_):
    x, z = BOLT; b = area(B_(F['Outskirts'], x, TOP, z), 'bolt'); r = random.Random(7)
    b.cyl(0, -3, 0, 72, 3.4, 0x6E6E7A, 'Slate', name='Arena'); b.cyl(0, .4, 0, 70, .1, 0x5E5E6A, 'Cobblestone', shadow=False); [b.part(r.uniform(-28, 28), .5, r.uniform(-28, 24), r.uniform(4, 9), .1, r.uniform(3, 6), 0x565662, 'Slate', r=(0, r.uniform(0, 90), 0), **Q) for _ in range(14)]
    b.cyl(0, .4, -28, 15, 1.4, 0x77778A, 'Slate'); b.cyl(0, 1.8, -28, 12, .4, GOLD, 'Metal')
    for i in range(8):
        a = (i+.5)*math.pi/4; q = b.at(math.cos(a)*39, -1, math.sin(a)*39); h = r.uniform(9, 17); q.box(0, 0, 0, 4, 1.6, 4, 0x5E5E6A, 'Slate'); q.cyl(0, 1.6, 0, 2.6, h, 0x8A8A9A, 'Slate'); q.cyl(0, 1.6+h, 0, 3.4, .7, GOLD, 'Metal'); p = q.ball(0, 3.6+h, 0, 1.8, 0x6FC8FF, 'Neon', **Q); i % 2 and q.light(p, 0x6FC8FF, 34, 1.4)
    for px, py, pz, w in ((-30, 74, -20, 40), (4, 82, -34, 46), (34, 76, 6, 42), (-14, 80, 26, 44)): [b.box(px+i*5, py+i*4.4, pz, w*(1-.26*i), 5, w*.6*(1-.2*i), shade(0x4A4E62, 1+.12*i), 'SmoothPlastic', **Q) for i in range(3)]
    start(b.at(-13, .5, 26, 180), 'bolt', 'ด่าน อยู่ใต้ฟ้าผ่า')
    for i in range(20, 250, 32): px, pz, h = SPIRAL[i]; a = math.atan2(pz-z, px-x); K.lamp(B_(b.o, px+math.cos(a)*9, h, pz+math.sin(a)*9), 6)
    return (x, z-28, 180, TOP+2.2)
WHO = dict(fist=('ครูหมัดเหล็ก', 'อาจารย์มวย'), tiger=('ครูเสือผา', 'อาจารย์วิชาเสือ'), fire=('ฤๅษีตาไฟ', 'อาจารย์วิชาไฟ'), shade=('แม่เฒ่าเงา', 'อาจารย์วิชาเงา'), stone=('พ่อเฒ่าหิน', 'อาจารย์วิชาหิน'), hawk=('พรานเหยี่ยว', 'อาจารย์วิชาเหยี่ยว'), naga=('แม่ย่านาค', 'อาจารย์วิชาน้ำ'), bolt=('ขุนอัสนี', 'อาจารย์วิชาสายฟ้า'))
def build(F, B_, ground, fy):
    """คืน [(รหัส, ชื่อ, ตำแหน่ง, x, z, หันหน้า, y)] ของอาจารย์"""
    at = dict(fist=fist(F, B_), tiger=tiger(F, B_), fire=fire(F, B_), shade=shade_(F, B_, ground), stone=stone(F, B_), hawk=hawk(F, B_), naga=naga(F, B_, fy), bolt=bolt(F, B_)); return [('m_'+k, *WHO[k], *v) for k, v in at.items()]
