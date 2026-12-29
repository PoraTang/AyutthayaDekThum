"""ตัวละครและฉากของคัตซีนเปิดเรื่อง -> src/shared/IntroArt.lua (คน) กับ src/shared/IntroSets.lua (ฉาก + ทหารไกล ๆ)   python tools/introart.py
คนมาจากแบบที่เจ้าของเลือก: concepts/start_warp/cast.py (1ก 2ก 3 ทั้งสาม 5ค) และ commander2.py (แม่ทัพแบบ 1)
ฉากทุกฉากหันหน้าไปทาง -Z พื้นสูง 0"""
import os, sys, math, random
import numpy as np
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
for d in ('npcs', 'war_gate', 'class_yant', 'skill_masters', 'boss_tiger', 'boss_general', 'mini_boss', 'start_warp'): sys.path.insert(0, os.path.join(ROOT, 'concepts', d))
import foeart as FA, body, foes, fx, war, people, boss, mini, general, cast, commander2 as C2, town
from body import V, rgb
MODS = (fx, war, people, boss, mini, general, cast, C2); FA.MODS = FA.MODS+MODS; FA.GLOW |= {0xFF5A2A, 0xFF6A2A, 0xFFB02A}
body.M.tag = None
SKIN = {'%02X%02X%02X' % tuple(int(round(x)) for x in rgb(body.SK, f)) for f in (1, 1.05, .94, .9, .8, .85, .95, .86, .97)}
def run(fn, **k):
    mods = [q for q in MODS if hasattr(q, 'limb')]; keep = [q.limb for q in mods]
    def limb_(m, *a, **kw): n = len(m.out); FA.real['limb'](m, *a, **kw); [o.update(limb=1) for o in m.out[n:]]
    for q in mods: q.limb = limb_
    try: return FA.person(fn, **k)
    finally:
        for q, v in zip(mods, keep): q.limb = v
def helmet(m, sk, *a, hat=None, **k):       # หน้ากับผมเป็นของผู้เล่นเอง เอาแต่หมวก
    old, m.tag = m.tag, 'Head'
    F = m.F; m.F = [(np.eye(3), V(0, 0, 0), 1)]
    with m.at(0, 4, 0): hat and hat(m)
    m.F, m.tag = F, old
def bare(fn):       # แบบเดิมที่ไม่วาดหน้า
    def f():
        old = cast.head; cast.head = helmet
        try: return fn()
        finally: cast.head = old
    return f
def lord():
    C2.RIDE[0] = True
    try: return C2.n1()
    finally: C2.RIDE[0] = False
# ---------------- ทหารไกล ๆ: หุ่นท่าเดียว ขาแกว่งได้ (B = ตัว, L R = ขา) ----------------
def crowd(fn, n=30):
    m = fn(); P = []
    for k, c, s, R, col in m:
        if c[1] < .12 and max(s[0], s[2]) > 2.2: continue       # แท่นหรือเงาใต้เท้า
        s = V(*s); a = sorted(s)[1:]; P.append((a[0]*a[1], k, V(*c), s, np.array(R, float), col))
    P.sort(key=lambda q: -q[0]); out = []
    for _, k, c, s, R, col in P[:n]:
        t = 'B' if c[1] > 1.75 or abs(c[0]) > 1.25 or s[1] > 2.2 else 'R' if c[0] > 0 else 'L'
        out.append(FA.row(t, dict(k=k, col=col, glow=False), c, s, R))
    return out
# ---------------- ฉาก ----------------
import story as S
from story import M, BRICK, CLAY, GOLD, TEAK, WOOD, ROPE, RED, DARK, STONE
def put(k, c, s, R, col):       # ชิ้นฉาก -> แถวข้อมูล
    s = V(*s); R = np.array(R, float)
    if k == 'c': s = V(s[1], s[0], s[2]); R = R@body.rot(0, 0, 90)
    e = FA.euler(R); n = FA.n; h = '%02X%02X%02X' % tuple(int(max(0, min(255, round(float(x))))) for x in col); hv = int(h, 16); glow = hv in (S.EMB, S.FLA, 0xFFC458, 0xFFE08A)
    big = {'b': 'B', 'c': 'C', 'e': 'E', 'w': 'W', 'k': 'K'}[k]; return '{"%s",%s,%s,%s,"%s"%s}' % (big, ','.join(n(v, 2) for v in c), ','.join(n(max(v, .05), 2) for v in s), ','.join(n(v, 1) for v in e), h, ',1' if glow else '')
def grass(m, r, n, X, Z, c, keep, h=(1, 2.6)):
    for _ in range(n):
        x, z = r.uniform(*X), r.uniform(*Z)
        if keep(x, z): [m.b(x+(k-1)*.4, 0, z, .3, r.uniform(*h), .3, c, (r.uniform(-10, 10), 0, (k-1)*-14), r.uniform(.8, 1.2)) for k in range(3)]
def city():     # หน้ากรุง: กำแพง ประตู วัด หลังคาเมือง ถนนออกศึก
    m = M(); r = random.Random(3); m.b(0, -2, -60, 560, 2, 620, 0x93994E); m.b(0, -2, -60, 46, 2.06, 620, 0xB08A58); m.b(0, -2, -60, 22, 2.12, 620, 0xC79A62); S.city(m)
    [m.roof(x, 0, z, 12, 18, 13, (CLAY, 0xA8522E)[i % 2], GOLD, TEAK) for i, (x, z) in enumerate((r.uniform(-150, 150), r.uniform(112, 230)) for _ in range(34)) if abs(x) > 14]
    [m.palm(q*r.uniform(34, 130), r.uniform(-220, 80), 2.2) for q in (-1, 1) for _ in range(10)]; [m.tree(q*r.uniform(40, 170), r.uniform(-280, 80), 2.4) for q in (-1, 1) for _ in range(34)]
    grass(m, r, 170, (-60, 60), (-200, 80), 0x7E8E3E, lambda x, z: abs(x) > 24)
    for q in (-1, 1):       # ธงริมทาง
        for i in range(9): z = 84-i*24; m.b(q*22, 0, z, .34, 15, .34, WOOD); m.b(q*22, 9.6, z+2.1, .16, 5, 4, (0xB3261E, 0xE0A92E)[i % 2]); m.b(q*22, 9.6, z+3.8, .18, 5, .5, GOLD)
    return m
def field():    # ทุ่งสนามรบ ใช้ทั้งฉากรบและฉากพลาดท่า
    m = M(); r = random.Random(7); m.b(0, -2, 0, 620, 2, 620, 0x84703F)
    for _ in range(60): x, z = r.uniform(-120, 120), r.uniform(-240, 240); m.b(x, -1.97, z, r.uniform(8, 30), 2, r.uniform(8, 26), (0x77643A, 0x94804C, 0x6E6A36)[_ % 3], (0, r.uniform(0, 90), 0))
    grass(m, r, 260, (-90, 90), (-240, 240), 0x7E7A3A, lambda x, z: abs(x) > 7)
    [m.tree(q*r.uniform(110, 220), r.uniform(-260, 260), 2.8) for q in (-1, 1) for _ in range(26)]
    for i in range(26): x, z = r.choice((-1, 1))*r.uniform(9, 60), r.uniform(-220, 200); m.rod((x, 0, z), (x-1.5, 5, z+2.6), .14, WOOD)      # หอกปักดิน
    for i in range(9):      # ธงล้ม โล่ เกวียนไหม้
        x, z = r.choice((-1, 1))*r.uniform(16, 70), -200+i*46; m.b(x, 0, z, .34, 13, .34, WOOD, (0, 0, r.uniform(-26, 26))); m.b(x+1.6, 8, z+1.6, .16, 4, 3.4, (0xB3261E, 0xE8E0D0)[i % 2], (r.uniform(-8, 8), 0, r.uniform(-20, 20)))
        m.b(x+7, .6, z-6, 9, 1, 5, 0x3A2A20, (0, 30*i, 12)); m.cy(x+4, 1.6, z-3, 4, .5, 0x2E211A, 1, (90, 30*i, 0)) if 0 else m.b(x+4, .2, z-3, 4, 4, .5, 0x2E211A, (20, 30*i, 8))
    return m
def camp():     # ค่ายข้าศึกกลางคืน: กรงเชลยอยู่ที่ 0,0 มองออกทาง +Z
    m = M(); r = random.Random(11); m.b(0, -2, 20, 340, 2, 340, 0x3E362C); S.puddles(m, r, 34, (-26, 26), (6, 50)); m.b(0, 0, -.5, 19, .8, 12, WOOD)
    bars = (-8.8, -6.6, -4.4, -2.2, 0, 2.2, 4.4, 6.6, 8.8); m.b(0, 11.6, -.5, 20, .6, 13, 0x6A5A34)
    for z in (5, -6): [m.rod((x, .8, z), (x, 11.6, z), .55, 0x8A7038, .9+.1*(i % 2)) for i, x in enumerate(bars) if z < 0 or abs(x) > 2.5]; [m.rod((-9.4, y, z), (9.4, y, z), .5, 0x7A6030) for y in (1.6, 9.4)]
    for q in (-1, 1): [m.rod((q*9.2, .8, z), (q*9.2, 11.6, z), .55, 0x8A7038) for z in (-3.6, -1.4, .8, 3)]
    for gx, gz in ((-22, 21), (24, 23)): m.b(gx, .8, gz, 13, .5, 8, WOOD); [m.rod((gx-6+i*1.7, 1, z), (gx-6+i*1.7, 9, z), .42, 0x8A7038) for i in range(8) for z in (gz-4, gz+4)]; m.b(gx, 9, gz, 14, .5, 9, 0x6A5A34)
    for x, z in ((4, 34), (-10, 40)): S.fire(m, x, z, 0, 2.4)
    for i, (x, z, k) in enumerate(((-34, 50, 1.4), (4, 62, 1.5), (34, 54, 1.4), (-12, 82, 1.5), (24, 84, 1.6))):
        with m.at(x, 0, z, r.uniform(-20, 20), k): m.roof(0, 0, 0, 14, 16, 9, (0x9A8A6A, 0x8A3A34)[i % 2], WOOD, (0x8A7A5A, 0x7A302C)[i % 2], .4, 0, 0); m.b(0, 0, -7.4, 3.4, 5, .4, DARK)
    [m.rod((x, 0, 98), (x, 13+(i % 3), 98), 1.5, (0x5A4630, 0x4E3C2A)[i % 2]) for i, x in enumerate(range(-90, 91, 3))]; [S.tower(m, x, 92, 0, 22, 1.4) for x in (-40, 40)]
    return m
def wood():     # ทางในป่า ยาวตามแกน Z วิ่งไปทาง -Z
    m = M(); r = random.Random(13); m.b(0, -2, -70, 360, 2, 460, 0x2E3C28); m.b(0, -2, -70, 15, 2.08, 460, 0x4A3A2A); S.puddles(m, r, 40, (-6, 6), (-240, 60))
    for q in (-1, 1):
        for i in range(44):
            x, z = q*(9.5+r.uniform(0, 3) if i % 2 else 14+r.uniform(0, 30)), 70-i*7.4+r.uniform(-2, 2); w = r.uniform(1.6, 2.8); m.b(x, 0, z, w, 34, w, 0x3A2E28, (r.uniform(-4, 4), 20*i, r.uniform(-4, 4))); [m.b(x+r.uniform(-4, 4), 20+j*4.5, z+r.uniform(-4, 4), 11, 5, 11, 0x26402A, (0, 30*j, 0)) for j in range(3)]
            if i % 2: m.b(x, 0, z+1, w*1.8, .9, w*1.6, 0x32281F, (0, 40*i, 8))
        for i in range(30):     # เฟิร์นข้างทาง
            x, z = q*r.uniform(7.6, 9.6), 66-i*10.4+r.uniform(-3, 3); [m.bar((x, .2, z), (x+u*2.6, 1.6+abs(w)*1.2, z+w*2.6), .8, .1, (0x2A5230, 0x34603A)[i % 2]) for u, w in (S.ang(k, 6) for k in range(6))]
    m.bar((-6.5, .7, -96), (6.5, 1.5, -99), 1.7, 1.7, 0x3A2E28)      # ขอนไม้ล้มขวางทาง (กระโดดข้าม)
    return m
def cliff():    # หน้าผาเหนือแม่น้ำ ขอบผาอยู่ที่ Z = 0 ผืนดินอยู่ทาง +Z ผิวน้ำต่ำ 62
    m = M(); r = random.Random(17); G3 = (0x4A4650, 0x3E3A46, 0x565060)
    m.b(0, -3, 74, 260, 3, 146, 0x33422E); m.b(0, -.6, 3.2, 40, .7, 6, 0x4A4650, (0, 0, 0)); m.b(0, -62.5, -200, 1200, .5, 1200, 0x1E4660)
    for i in range(20):
        w = 230-i*2
        for x in np.arange(-w/2, w/2, 23): m.b(x+r.uniform(-3, 3), -3-(i+1)*3.15, 9-i*.12+r.uniform(-1.8, 1.8), 25, 3.3, 22, G3[(i+int(x)) % 3], (r.uniform(-3, 3), r.uniform(-9, 9), r.uniform(-2, 2)), r.uniform(.86, 1.12))
    [m.b(r.uniform(-40, 40), -61.6, r.uniform(-20, -3), r.uniform(3, 9), r.uniform(1, 5), r.uniform(3, 8), G3[i % 3], (r.uniform(-12, 12), 30*i, r.uniform(-12, 12))) for i in range(16)]       # หินโคนผา
    [m.b(r.uniform(-70, 70), -61.94, r.uniform(-60, -4), r.uniform(4, 15), .14, r.uniform(.5, 1.6), 0xB8D0E4 if i % 3 else 0xE6F0F8, (0, r.uniform(-14, 14), 0)) for i in range(110)]       # ฟองคลื่นซัดหินใต้ผา
    [m.b(r.uniform(-120, 120), -61.96, r.uniform(-240, -8), r.uniform(5, 22), .12, .6, 0x6A90B0) for _ in range(120)]; S.puddles(m, r, 26, (-30, 30), (3, 40)); grass(m, r, 90, (-60, 60), (4, 60), 0x3A5A30, lambda x, z: abs(x) > 5)
    for q in (-1, 1):
        for i in range(16): x, z, a = q*r.uniform(17, 70), r.uniform(12, 80), r.uniform(-4, 4); m.b(x, -.4, z, 2.4, 34, 2.4, 0x2E2628, (0, 0, a)); [m.b(x, 21+j*4, z, 13-j, 5, 13-j, 0x1E3828, (0, 30*j, 0)) for j in range(3)]
        for i in range(8): m.b(q*r.uniform(90, 330), -63, -330+r.uniform(-60, 60), 90, r.uniform(20, 58), 60, 0x1A2A3A, (0, 20*i, 0))      # ฝั่งตรงข้าม
    m.b(9, -.2, 26, 2.6, 30, 2.6, 0x2A2224, (0, 0, -9)); [m.bar((9+2.2, 17+i*4, 26), (9+2.2+q*(7-i), 21+i*4.4, 26+i), .8, .8, 0x2A2224) for i, q in ((0, -1), (1, 1), (2, -1))]      # ต้นไม้ตายริมผา
    return m
SETS = dict(city=city, field=field, camp=camp, wood=wood, cliff=cliff)
if __name__ == '__main__':
    out = ['-- สร้างจาก tools/introart.py (อย่าแก้ตรงนี้): ตัวละครของฉากเปิดเรื่อง  ("SKIN" = ใช้สีผิวผู้เล่น)', 'local A = {}']
    for k, fn, kw in (('hero', bare(cast.h1), {}), ('cap', bare(cast.p3_), {}), ('black', cast.k1, {}), ('s1', cast.s1, {}), ('s2', cast.s2, {}), ('s3', cast.s3, {}), ('lord', lord, {})):
        t = run(fn, **kw)
        if k in ('hero', 'cap'): t = t.split('p = {\n', 1); body_ = t[1]; [None for _ in ()]; body_ = '\n'.join(q.replace('"%s"' % c, '"SKIN"') if (c := next((h for h in SKIN if '"%s"' % h in q), None)) else q for q in body_.split('\n')); t = t[0]+'p = {\n'+body_
        print(k, t.count('\n'), t[:230].replace('\n', ' ')); out.append('A.%s = %s' % (k, t))
    open(os.path.join(ROOT, 'src', 'shared', 'IntroArt.lua'), 'w', encoding='utf8', newline='\n').write('\n'.join(out+['return A', '']))
    out = ['-- สร้างจาก tools/introart.py (อย่าแก้ตรงนี้): ฉากของคัตซีนเปิดเรื่อง และทหารไกล ๆ', '-- ชิ้นฉาก = { ทรง, x, y, z, กว้าง, สูง, ลึก, หมุน x y z, สี, 1 = เรืองแสง }', 'local S = { crowd = {} }']
    for k, fn in (('a1', town.t13), ('a2', town.t14), ('a3', town.t16), ('f1', cast.s1), ('f2', cast.s2), ('f3', cast.s3), ('c1', cast.p3_)): q = crowd(fn); print('crowd', k, len(q)); out.append('S.crowd.%s = {\n%s }' % (k, ',\n'.join(q)))
    for k, fn in SETS.items(): m = fn(); print(k, len(m)); out.append('S.%s = {\n%s }' % (k, ',\n'.join(put(*p[:5]) for p in m)))
    open(os.path.join(ROOT, 'src', 'shared', 'IntroSets.lua'), 'w', encoding='utf8', newline='\n').write('\n'.join(out+['return S', '']))
