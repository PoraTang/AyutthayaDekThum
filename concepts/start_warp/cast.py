"""ตัวละครฉากเปิดเรื่อง 5 กลุ่ม กลุ่มละ 3 แบบ หุ่นชุดเดียวกับโจรเขาควาย (ภาพให้เลือก ยังไม่อยู่ในเกม)   python cast.py <โฟลเดอร์> 1a 1b ... 5c"""
import os, sys
_D = os.path.dirname(os.path.abspath(__file__)); [sys.path.insert(0, os.path.join(_D, '..', d)) for d in ('boss_general', 'mini_boss')]
import general as G
from mini import *
from general import gen, spire, gglaive, dha, wing, cloak
from body import *
RD, NAVY, IVO, STL, CLO = 0xB3261E, 0x24344F, 0xF3E9D2, 0xA9B1B8, 0xE9E0CC
P0 = dict(fr=(.8, -.4), fl=(-.8, .4), hr=(1, -.5, .4), hl=(-1, -.5, .4))
def scarf(m, c, L=2.6):      # ผ้าผูกคอปลิวหลัง
    m.cy(0, 3.82, 0, 1.36, .34, c); m.path([(.2, 3.95, .62), (.6, 3.7, 1.3), (.5, 3.2, 1.9), (.9, 2.9, L)], (.62, .56, .44), c); m.path([(-.2, 3.95, .62), (-.3, 3.4, 1.2), (-.6, 3.0, 1.7)], (.5, .4), c, .9)
def scale_(m, w, c, c2, y0=2.25, n=4):    # เกราะเกล็ด
    for j in range(n):
        for i in range(6): m.bc((i-2.5+.5*(j % 2)-.25)*.36*w, y0+.4*j, -.56, .3, .34, .1, c if (i+j) % 2 else c2, (0, 0, 45))
def tass(m, w, c, t, n=5, L=1.05):    # ชายเกราะรอบเอว
    for i in range(n): x = (i-(n-1)/2)*2.0*w/n; m.b(x, 1.85-L, -.74+.1*abs(x), 1.86*w/n, L, .14, c, (-5, 0, x*4), 1-.07*(i % 2)); m.b(x, 1.82-L, -.79+.1*abs(x), 1.9*w/n, .15, .16, t, (-5, 0, x*4))
    for q in (-1, 1): m.b(q*(1.06*w+.1), 1.85-L, 0, .16, L, 1.0, c, (0, 0, q*6)); m.b(q*(1.08*w+.12), 1.82-L, 0, .18, .15, 1.04, t, (0, 0, q*6))
def gem(m, y, z, s=.5, c=RD): diamond(m, y, z, s, c)
def spike(m, c, t, plume=None, brow=True, n=4):    # หมวกเหล็กทรงแหลม เห็นหน้า
    m.cy(0, .82, .02, 1.56, .34, c); [m.cy(0, 1.14+.21*i, .02, 1.42-.27*i, .23, c, 1-.08*(i % 2)) for i in range(n)]; m.cy(0, 1.14+.21*n, .02, .16, .5, t); m.cy(0, .8, .02, 1.62, .13, t); m.two(.7, .1, .14, .2, .8, .82, c, f=.94); m.two(.72, .06, .14, .22, .12, .86, t); m.b(0, .1, .5, 1.3, .8, .46, c, f=.92)
    if brow: m.bc(0, 1.08, -.8, .44, .44, .12, t, (0, 0, 45)); m.bc(0, 1.08, -.87, .24, .24, .08, RD, (0, 0, 45))
    if plume is not None: m.path([(0, 1.5+.21*n, .02), (0, 2.0+.21*n, .28), (0, 1.8+.21*n, .85), (0, 1.1+.21*n, 1.25)], (.36, .5, .34), plume)
def shin(m, c, t, p=P0):
    for q, (x, z) in ((1, p['fr']), (-1, p['fl'])): m.b(x, .42, z-.5, .84, .95, .16, c, (5, 0, 0)); m.bc(x, 1.36, z-.52, .46, .46, .14, t, (0, 0, 45))
def guard(m, H, c, t): arms(m, H, c, (.12, .98), d=1.02); [arms(m, H, t, k, d=1.1) for k in ((.1, .2), (.84, .95))]
# ---------- 1 เรา ทหารเอก ----------
def h1():   # เกราะเงิน ผ้าแดง
    m = M(); w = 1.08; H = fig(m, SK, ('chong', 0x8C1F1C, GOLD), 0x8C1F1C, 2, (1.95, 2.45, -1.1), (-1.9, 2.0, -.7), w=w, boot=0x3A2418, **P0); plate(m, STL, GOLD, w, False); wing(m, w-.12, STL, GOLD, 2, .7); tass(m, w, STL, GOLD); belt(m, w, LTH); m.b(0, .62, -.92, .56, 1.3, .1, RD, (-5, 0, 0)); gem(m, 3.2, -.68, .66); guard(m, H, STL, GOLD); shin(m, STL, GOLD); cloak(m, RD, GOLD, 1.9, 3.0)
    head(m, SK, 'crew', BLK, None, face='calm', hat=lambda m: spike(m, STL, GOLD, RD)); wp_(m, H['R']); return m
def wp_(m, h, f=lambda m: sword(m, 3.2, GOLD, 0x7A1F1C, .4, 0xE4E9EE, .32), p=-22, r=-12):
    with hold(m, h, p, r): f(m)
def h2():   # เสื้อยันต์แดง ผ้าประเจียด ดาบคู่
    m = M(); w = 1.05; H = fig(m, SK, ('chong', 0x33303A, GOLD), None, 0, (1.95, 2.6, -1.1), (-1.95, 2.6, -1.1), w=w, **P0); vest(m, RD, GOLD, w); [m.bc(q*.72, 2.55+.5*i, -.6, .26, .26, .06, GOLD, (0, 0, 45)) for q in (-1, 1) for i in range(3)]; tattoo(m, 0x2A2220); beads(m, 0x5A3420, .6, 11, .18, 3.86, .75, GOLD); belt(m, w, 0x4A2C1A); m.b(0, .66, -.76, .7, 1.24, .12, RD, (-5, 0, 0)); m.b(0, .66, -.8, .74, .16, .13, GOLD, (-5, 0, 0))
    for q in 'RL': arms(m, H, IVO, (.2, .92), q, .96); arms(m, H, RD, (.34, .5), q, 1.0); arms(m, H, RD, (.66, .8), q, 1.0)
    for q in (-1, 1): m.b(q*(w+.44), 3.3, 0, .98, .24, 1.0, RD); m.bar((q*(w+.9), 3.4, .1), (q*(w+1.25), 2.9, .5), .26, .1, RD)
    head(m, SK, 'crew', BLK, None, face='calm', hat=band(RD, GOLD)); m.bar((0, 4.9, .7), (.8, 4.5, 1.6), .34, .1, RD); m.bar((0, 4.9, .7), (-.4, 4.3, 1.5), .3, .1, RD, .88); [wp_(m, H[q], lambda m: sword(m, 2.9, GOLD, 0x3A2418, .35, 0xE4E9EE, .3), -24, r) for q, r in (('R', -14), ('L', 14))]; return m
def h3():   # เกราะดำทอง
    m = M(); w = 1.1; H = fig(m, SK, ('chong', 0x7A1F1C, GOLD), 0x2B2A32, 2, (1.95, 2.45, -1.1), (-1.9, 2.0, -.7), w=w, boot=0x1C1618, **P0); scale_(m, w, 0x3A3A46, GOLD); m.b(0, 3.82, 0, 1.5, .24, 1.24, GOLD); wing(m, w-.1, 0x2F2E38, GOLD, 3, .75); tass(m, w, 0x2F2E38, GOLD); belt(m, w, 0x7A1F1C); guard(m, H, 0x2F2E38, GOLD); shin(m, 0x2F2E38, GOLD); cloak(m, 0x7A1F1C, GOLD, 2.0, 3.1)
    head(m, SK, 'crew', BLK, None, face='calm', hat=lambda m: (spike(m, 0x2F2E38, GOLD, None, n=5), [m.path([(q*.66, 1.0, -.2), (q*1.15, 1.35, -.1), (q*1.2, 2.0, .1)], (.28, .18), GOLD) for q in (-1, 1)])); wp_(m, H['R'], gglaive(0x7A2620), 0, -6); return m
# ---------- 2 ขุนศึกที่ฟันเราตกม้า ----------
Q0 = dict(R=(2.35, 2.5, -1.15), L=(-2.2, 2.1, -.9), fr=(1., -.5), fl=(-1., .5))
def k1():   # หน้ากากเหล็กดำ
    A, T = 0x26252D, 0x8E2620; m, H = gen(A, T, 0x1A1920, SK3, 1.26, em=0xFF5A2A, eg=1.2, clk=0x5A1614, boot=0x15131A, **Q0); head(m, SK3, 'crew', BLK, None, face='angry')
    with m.at(0, 4, 0): spike(m, A, T, 0xB3261E, False); m.b(0, -.1, -.62, 1.1, .5, .2, 0x3A3A44); [m.b(x, -.08, -.74, .1, .4, .06, 0x15131A) for x in (-.33, -.11, .11, .33)]; m.b(0, .4, -.7, .2, .5, .14, 0x3A3A44); m.b(0, .74, -.72, 1.2, .2, .16, 0x3A3A44); m.two(.27, .53, -.68, .24, .13, .06, 0xFF6A2A, f=1.25); [m.path([(q*.7, 1.0, 0), (q*1.3, 1.3, 0), (q*1.6, 2.1, -.1)], (.36, .22), 0x3A3A44) for q in (-1, 1)]
    wp_(m, H['R'], lambda m: dha(m), -20, -12); return m
def k2():   # โพกผ้าขาว เคราดก ดาบคู่
    A, T = 0x9C2A22, GOLD; m, H = gen(A, T, 0x5A2418, SK2, 1.3, clk=0xD9A441, **{**Q0, 'L': (-2.35, 2.5, -1.15)}); head(m, SK2, 'crew', BLK, 'full', face='angry')
    with m.at(0, 4, 0): m.b(0, .74, .42, 1.3, .5, .74, IVO); [m.cy(0, .8+i*.22, 0, 1.64-.16*i, .24, IVO, 1-.07*(i % 2)) for i in range(4)]; m.bar((-.66, .9, -.5), (.66, 1.3, -.44), .5, .16, T); m.bc(0, 1.14, -.86, .5, .5, .12, T, (0, 0, 45)); m.bc(0, 1.14, -.93, .28, .28, .08, 0x2FA08A, (0, 0, 45)); [m.bc(.3*i, 2.0-.12*abs(i), -.2, .28, 1.3, .1, 0x2FA08A if i % 2 else 0x1F6A68, (6, 0, -15*i)) for i in (-2, -1, 0, 1, 2)]
    [wp_(m, H[q], lambda m: dha(m), -22, r) for q, r in (('R', -14), ('L', 14))]; return m
def k3_():   # คลุมหนังเสือดาว หอกยาว
    A, T = 0x3E4A3A, 0xC9A24A; m, H = gen(A, T, 0x2E2A22, SK3, 1.28, em=0x2F8A5A, wings=False, clk=0xC98A3A, **Q0); r = random.Random(4); C = 0xD39A45
    for q in (-1, 1): [m.b(q*(1.72), 3.25+.3*i, 0, 1.36-.14*i, .33, 1.44-.12*i, C, (0, 0, -q*8), 1-.07*i) for i in range(3)]; [m.bc(q*(1.35+.25*i), 4.12-.05*i, -.4+.35*j, .2, .1, .2, 0x3A2418, (0, 20*i, -q*8)) for i in range(3) for j in range(3)]; [m.bc(q*(1.35+.3*i), 3.45+.25*(i % 2), -.76, .2, .2, .06, 0x3A2418) for i in range(3)]
    [m.bc(r.uniform(-1.3, 1.3), r.uniform(.6, 3.5), 1.0+.14*(3.7-0)*.1+.06, .3, .3, .1, 0x3A2418) for _ in range(0)]; head(m, SK3, 'long', BLK, 'thick', face='angry')
    with m.at(0, 4, 0): m.b(0, .82, .06, 1.62, .6, 1.44, C); m.b(0, 1.42, .1, 1.3, .22, 1.14, C, f=1.06); m.b(0, .92, -.86, .9, .4, .5, 0xF0DDB0); m.bc(0, 1.2, -1.12, .3, .18, .12, 0x2A1A14); [m.b(x, .72, -1.02, .13, .24, .12, IVO) for x in (-.33, .33)]; m.two(.4, 1.32, -.7, .24, .18, .1, 0x9FE05A, f=1.2); m.two(.6, 1.6, .1, .4, .44, .24, C); m.two(.6, 1.62, -.03, .22, .26, .08, 0x3A2418); [m.bc(x, 1.62, z, .2, .1, .2, 0x3A2418) for x, z in ((-.25, -.1), (.2, .15), (.1, -.35), (-.35, .4))]
    wp_(m, H['R'], lambda m: spear(m, 4.6, 2.6, 0x4A2E1A, STEEL, 0xB3261E), 0, -6); return m
# ---------- 3 ทหารข้าศึก ----------
def sol(top, bot, hat, belt_, wpn, armor=None, beard='curl', msk=None, L=(-1.75, 2.1, -.7), boot=None, sk=SK2, p=-22, r=-8):
    m = M(); H = fig(m, sk, bot, top, 2, (1.8, 2.6, -1.05), L, w=1.06, boot=boot, **P0); armor and armor(m); sash(m, belt_, GOLD, 1.08); arms(m, H, LTH); head(m, sk, 'crew', BLK, beard, face='angry', hat=hat); msk is not None and foes.mask(m, msk); wp_(m, H['R'], wpn, p, r); return m, H
def s1(): m, H = sol(0xAA2D26, ('chong', 0x463224, 0xD9A441), foes.turban(IVO), IVO, sword, lambda m: vest(m, 0x7A1F1C, GOLD, 1.06)); return m
def s2():
    m, H = sol(NAVY, ('chong', 0x1C2434, 0xB3261E), warhat(0x7A1F1C, 0xF1E6CE), 0xB3261E, lambda m: spear(m, 3.8, 2.4), lambda m: (plate(m, 0x33476A, 0xC9A24A, 1.06, False), m.two(1.5, 3.62, 0, 1.12, .3, 1.16, 0x33476A), m.two(1.54, 3.56, 0, 1.2, .1, 1.22, 0xC9A24A)), 'thick', L=(-1.55, 2.6, -1.15), p=0, r=-5)
    with m.at(-1.6, 2.55, -1.55): shield(m, 0x7A1F1C, 0x33476A, 2.3)
    return m
def s3():
    m, H = sol(0x2B2A30, ('long', 0x222126), lambda m: (m.cy(0, .84, .02, 1.5, .34, 0x35343C), m.cy(0, 1.16, .02, 1.26, .24, 0x35343C, 1.12), m.cy(0, .82, .02, 1.56, .12, 0x7A1E1A)), 0x7A1E1A, lambda m: sword(m, 2.8, 0x8A857E, DARK, .4), lambda m: (plate(m, 0x3A3942, 0x8A857E, 1.06, True, 4), strap(m, LTH)), None, 0x7A1E1A, L=(-1.6, 3.2, -1.0), boot=0x15131A)
    with hold(m, H['L'], -8, 10): torch(m)
    return m
# ---------- 4 แม่ทัพของเราบนหลังช้าง ----------
def c1():   # เกราะทองชฎา
    m, H = gen(0xD29A2C, 0xFFD87A, 0x9C1F1B, SK, 1.14, R=(2.1, 2.5, -1.1), L=(-2.0, 2.1, -.8), fr=(.9, -.4), fl=(-.9, .4)); head(m, SK, 'crew', BLK, 'thick', face='calm')
    with m.at(0, 4, 0): chada(m)
    wp_(m, H['R'], gglaive(0x9C1F1B), 0, -6); return m
def c2():   # ลอมพอกขาว เสื้อขาวทอง
    m = M(); w = 1.12; H = fig(m, PALE, ('chong', 0x24506A, GOLD), IVO, 2, (2.0, 2.5, -1.1), (-1.95, 2.0, -.7), w=w, shoe=RD, **P0); coat(m, 0xFBF6EA, GOLD, w, .85); plate(m, 0xE6C368, 0xFFF0B8, w*.9, False, 3); wing(m, w-.12, IVO, GOLD, 2, .7); belt(m, w, RD); guard(m, H, 0xFBF6EA, GOLD); cloak(m, 0x24506A, GOLD, 2.0, 3.1); m.cy(0, 3.86, 0, 1.34, .18, GOLD); head(m, PALE, 'crew', BLK, 'curl', face='calm', hat=lomphok); wp_(m, H['R'], gglaive(0x24506A), 0, -6); return m
def c3():   # ขุนพลเฒ่าเคราขาว
    m = M(); w = 1.18; H = fig(m, SK2, ('chong', 0x4A1614, GOLD), 0x5A1A17, 2, (2.05, 2.5, -1.1), (-2.0, 2.0, -.7), w=w, boot=0x2A1A14, **P0); scale_(m, w, 0x7A2A20, 0x9A6A3A); m.b(0, 3.82, 0, 1.5, .24, 1.24, GOLD); wing(m, w-.1, 0x6A2018, 0xC9A24A, 3, .6); tass(m, w, 0x6A2018, 0xC9A24A); belt(m, w, 0x2F2A24, 0x2F8A5A); guard(m, H, 0x6A2018, 0xC9A24A); shin(m, 0x6A2018, 0xC9A24A); cloak(m, 0x3A2A22, 0xC9A24A, 2.1, 3.1); WH = 0xE6E2DA
    head(m, SK2, 'crew', WH, 'sage', WH, face='angry', hat=lambda m: spike(m, 0x6A2018, 0xC9A24A, WH, n=5)); wp_(m, H['R'], gglaive(0x4A2E1A), 0, -6); return m
# ---------- 5 เราตอนถูกจับและหนี ----------
def cuffs(m, H, which='RL', n=3):    # ปลอกเหล็ก โซ่ขาด
    for q in which:
        arms(m, H, IRON, (.72, .92), q, 1.02); x, y, z = lerp(*H['e'+q], .82); [m.b(x+(.06 if i % 2 else -.06), y-.75-.27*i, z+.05*i, .24 if i % 2 else .13, .3, .13 if i % 2 else .24, 0x8A9096) for i in range(n)]
def wraps(m, H, q='L', k=(.1, .7)): arms(m, H, IVO, k, q, .96); arms(m, H, IVO, (k[0]+.2, k[0]+.28), q, 1.0, .86); arms(m, H, IVO, (k[1]-.12, k[1]-.05), q, 1.0, .86)
RUN = dict(fr=(.62, -.8), fl=(-.62, .75), hr=(1, -.3, .7), hl=(-1, -.3, .7))
def torn(m, c, y, n, w=1., z=-.6): [m.b((i-(n-1)/2)*2*w/n, y-(.5, .24, .42, .16, .36)[i % 5], s*.6, 1.9*w/n, .62, .1, c, f=1-.06*(i % 2)) for i in range(n) for s in (-1, 1)]
def p1_():   # เสื้อขาวขาด โจงแดง
    m = M(); H = fig(m, SK, ('chong', 0x7A1F1C, 0x5A1614), CLO, 1, (1.75, 2.7, -1.0), (-1.7, 2.3, .3), **RUN); torn(m, CLO, 1.95, 5, 1.02); m.bar((-.8, 3.7, -.56), (.6, 2.5, -.56), .16, .06, 0xB9AC92); sash(m, 0x4A3A2C, 0x6E523C, 1.02, 0); wraps(m, H, 'L'); head(m, SK, 'crew', BLK, None, face='calm', hat=band(IVO)); return m
def p2_():   # เปลือยอก พันแผล
    m = M(); H = fig(m, SK, ('chong', 0x4A3226, 0x33241C), None, 0, (1.75, 2.7, -1.0), (-1.7, 2.3, .3), **RUN)
    for i, a in enumerate((36, 42)): [m.bc(0, 3.02-.2*i, z*.55, .42, 2.5, .08, IVO, (0, 0, a), 1-.08*i) for z in (-1, 1)]
    m.b(0, 2.24, 0, 2.08, .42, 1.1, IVO); m.b(0, 2.4, 0, 2.11, .07, 1.13, IVO, f=.84); sash(m, 0x7A1F1C, None, 1.03); wraps(m, H, 'R', (.1, .75)); m.b(-1.42, 3.0, 0, .98, .34, 1.0, IVO); cuffs(m, H, 'L'); head(m, SK, 'crew', BLK, None, face='calm', hat=band(IVO)); return m
def p3_():   # เสื้อเชลยผ้ากระสอบ โซ่ขาดสองข้าง
    C = 0x9A7F58; m = M(); H = fig(m, SK, ('short', 0x5E4C36), C, 0, (1.75, 2.7, -1.0), (-1.7, 2.3, .3), **RUN); torn(m, C, 1.6, 5, 1.06); m.b(0, 1.98, 0, 2.12, .2, 1.16, 0xCDB98C); m.bar((.5, 2.1, -.64), (.8, 1.2, -.72), .14, .1, 0xCDB98C); m.b(-.45, 2.6, -.54, .6, .6, .06, 0x7A6242, (0, 0, 8)); m.b(0, 3.42, -.52, .5, .6, .06, SK); m.two(1.42, 3.32, 0, 1.0, .5, 1.02, C); m.two(1.46, 3.16, 0, 1.04, .12, 1.06, C, f=.84); cuffs(m, H); head(m, SK, 'crew', BLK, None, face='calm'); return m
ALL = {'1a': h1, '1b': h2, '1c': h3, '2a': k1, '2b': k2, '2c': k3_, '3a': s1, '3b': s2, '3c': s3, '4a': c1, '4b': c2, '4c': c3, '5a': p1_, '5b': p2_, '5c': p3_}
if __name__ == '__main__':
    out = os.path.abspath(sys.argv[1]); B = (.97, .94, .88)
    for k in sys.argv[2:]:
        big = k[0] == '2'; m = ped(ALL[k], 1.3, 8.4 if big else 7.4); shot(m, 860, 960, -24, 8, B, 2, 1.02).save(os.path.join(out, k+'.png'))
