"""ศัตรู 5 กลุ่มตาม G.enemies  กลุ่มละ 3 แบบ (ทหารผีนาคา 4 แบบ)"""
from body import *
OUT = dict(hr=(1, -.5, .3), hl=(-1, 0, .3))
def turban(c, c2=None, tall=False, horn=None, feather=None):
    def f(m):
        m.b(0, .74, .42, 1.27, .5, .72, c)
        for i in range(4 if tall else 3): m.cy(0, .8+i*.2, 0, 1.5-.13*i, .22, c, 1-.08*(i % 2))
        m.bar((-.6, .9, -.45), (.6, 1.2, -.4), .5, .14, c2 or c, 1.12); m.ball(.66, 1.0, .1, .36, c2 or c); m.bar((.7, 1.0, .1), (1.05, 1.5, .3), .3, .12, c2 or c)
        if horn: [m.path([(q*.5, 1.3, 0), (q*1.0, 1.6, 0), (q*1.15, 2.2, -.1)], (.26, .18), horn) for q in (-1, 1)]
        if feather: [m.bc(.24*i, 1.75-.1*abs(i), .1, .2, 1.0, .08, feather, (0, 0, -16*i), 1-.1*(i % 2)) for i in (-1, 0, 1)]
    return f
def mask(m, c): m.b(0, 3.98, -.5, 1.0, .5, .5, c); m.cy(0, 3.95, 0, 1.4, .46, c); m.bar((.3, 4.1, .7), (.6, 3.2, .95), .3, .12, c)
def foe(sk, top, bot, w=1., sl=1, b=0xA8916A, R=(1.7, 2.7, -.95), L=(-1.7, 2.2, -.7), hair='crew', beard='curl', hat=None, eye=0x15100E, hc=BLK, fr=(.7, -.35), fl=(-.65, .35), face='angry', **kw):
    m = M(); base(m, b); H = fig(m, sk, bot, top, sl, R, L, fr, fl, w=w, **{**OUT, **kw}); head(m, sk, hair, hc, beard, face=face, hat=hat, eye=eye); return m, H
def wp(m, h, f, p=-25, r=0, *a):
    with hold(m, h, p, r): f(m, *a)
# ---- พม่า แดง ----
BU = (0xAA2D26, ('chong', 0x463224, 0xD9A441))
def e1(): m, H = foe(SK, *BU, hat=turban(0xF0E8D6)); sash(m, 0xF0E8D6, 0xAA2D26); vest(m, 0x7A1F1C, GOLD); arms(m, H, LTH); wp(m, H['R'], sword); return m
def e2(): m, H = foe(SK2, *BU, hat=turban(0xF0E8D6, 0xAA2D26), beard='walrus'); sash(m, 0xD9A441, None); strap(m, LTH); wp(m, H['R'], spear, 0, -4); arms(m, H, LTH); m.b(-.1, 2.1, .62, .9, 1.5, .3, LTH); return m
def e3():
    m, H = foe(SK, 0x8C1F1A, ('chong', 0x8C1F1A, GOLD), 1.18, hat=turban(0xF0E8D6, GOLD, True, feather=0x2FA08A), beard='full', boot=0x3A2418, L=(-1.75, 2.3, -.9)); plate(m, 0x6A2420, GOLD, 1.18); sash(m, 0xF0E8D6, GOLD, 1.2); m.b(0, .7, .74, 2.4, 3.1, .12, 0xAA2D26); m.b(0, .7, .76, 2.44, .2, .12, GOLD); arms(m, H, GOLD); wp(m, H['R'], glaive, 0, -6); wp(m, H['L'], sword, 60, 0); return m
# ---- ขเมร น้ำเงิน ----
KH = (0x2D5A8A, ('wrap', 0x343C2C, 0xB42828))
def e4(): m, H = foe(SK3, None, KH[1], 1.08, 0, hat=band(0xB42828), beard=None, L=(-1.7, 2.7, -.95)); sash(m, 0xB42828, None, 1.08); drape(m, 0x2D5A8A, WHITE, 1.05); tattoo(m, 0xD8D0B8); arms(m, H, 0xC98A3A, (.6, .95)); wp(m, H['R'], axe, -20, -8); wp(m, H['L'], axe, -20, 8); return m
def e5():
    m, H = foe(SK3, *KH, hat=turban(0xB42828, WHITE), beard='goat', L=(-1.35, 2.6, -1.1)); sash(m, 0xB42828, WHITE); wp(m, H['R'], spear, 0, -4, 3.4, 2.4, WOOD, STEEL, 0x2D5A8A)
    with m.at(-1.35, 2.5, -1.5): m.b(0, -1.5, 0, 1.5, 3.2, .16, 0x7A4A2A); m.b(0, -1.5, -.06, 1.2, 2.9, .16, 0x2D5A8A); m.b(0, 1.6, 0, .9, .3, .16, 0x7A4A2A); m.ball(0, .1, -.12, .6, 0xC98A3A); [m.bc(0, y, -.1, .5, .5, .14, 0xC98A3A, (0, 0, 45)) for y in (-.9, 1.0)]
    return m
def e6():
    m, H = foe(SK3, None, ('chong', 0x24406A, 0xC98A3A), 1.2, 0, hair='knot', beard='thick', hat=lambda m: (m.cy(0, .84, 0, 1.5, .3, 0xC98A3A), [m.bc((i-2)*.27, 1.24+.12*(2-abs(i-2)), -.72+.1*abs(i-2), .22, .5, .1, 0xC98A3A, (0, 0, 45)) for i in range(5)], m.cy(0, 1.14, .1, .9, .4, 0xC98A3A, .9), m.cy(0, 1.5, .1, .5, .4, 0xC98A3A))); m.cy(0, 3.72, 0, 1.9, .18, 0xC98A3A); m.cy(0, 3.56, 0, 1.6, .18, 0xC98A3A, .85); cross(m, 0xC98A3A, 1.1); m.bc(0, 3.0, -.62, .6, .6, .12, 0xB42828, (0, 0, 45)); sash(m, 0xB42828, 0xC98A3A, 1.2); arms(m, H, 0xC98A3A, (.45, .95))
    with hold(m, H['R'], 0, -6): m.cy(0, -2.6, 0, .26, 5.6, 0x4A2E1A); m.b(0, 2.2, -.5, .16, .9, 1.0, IRON); m.b(0, 1.9, -1.05, .12, 1.6, .36, STEEL); m.b(0, 2.3, .5, .16, .5, .6, IRON); m.cy(0, 3.0, 0, .34, .3, 0xC98A3A)
    return m
# ---- ลาว เหลือง-ม่วง ----
LA = (0xD9A233, ('chong', 0x54305A, 0xD9A233))
def e7(): m, H = foe(PALE, *LA, hat=band(0x54305A), beard=None); sash(m, 0x54305A, WHITE); drape(m, 0x7A4A84, WHITE); arms(m, H, 0x54305A); wp(m, H['R'], machete, -20, -6); m.b(-1.1, 1.3, .3, .5, 1.0, .8, 0xB08E55); return m
def e8(): m, H = foe(PALE, 0x54305A, ('wrap', 0xD9A233, 0x54305A), .98, 0, hat=turban(0x54305A, 0xD9A233), beard='curl', L=(-1.7, 2.7, -.95)); vest(m, 0x3E2444, 0xD9A233); sash(m, 0xD9A233, None); arms(m, H, LTH); wp(m, H['R'], sword, -20, -10); wp(m, H['L'], sword, -20, 10); return m
def e9():
    m, H = foe(PALE, 0x54305A, ('chong', 0xD9A233, 0x54305A), 1.16, 1, hat=turban(0x54305A, 0xD9A233, True, horn=0xE9E0C8), beard='full', boot=0x3A2418); plate(m, 0x7A5A2A, 0x54305A, 1.16, False); T_ = 0xD98A2E; [m.bc(q*1.5, 3.85, 0, 1.3, .4, 1.3, T_, (0, 0, -q*10)) or [m.bc(q*(1.15+.32*i), 3.9-.055*i, 0, .12, .44, 1.34, INK, (0, 0, -q*10)) for i in range(3)] for q in (-1, 1)]; m.b(0, .9, .72, 1.8, 3.0, .16, T_); [m.b(0, 1.2+.55*i, .78, 1.84-.4*(i % 2), .18, .1, INK) for i in range(5)]; m.path([(0, 1, .8), (0, .4, 1.1), (0, .3, 1.7)], (.24, .2), T_); beads(m, 0xE9E0C8, .6, 7, .24, 3.75, .7); sash(m, 0x54305A, 0xD9A233, 1.18); arms(m, H, T_); wp(m, H['R'], glaive, 0, -6, 2.7, 2.6, 0x54305A); return m
# ---- โจรเฝ้าถ้ำ ดำ ----
CV = (0x35302E, ('long', 0x262220))
def e10(): m, H = foe(SK2, *CV, sl=2, b=0x5A5450, hat=band(0x7A1E1A), beard=None, shoe=0x15100E); mask(m, 0x7A1E1A); sash(m, 0x7A1E1A); strap(m, LTH); arms(m, H, LTH); wp(m, H['R'], sword); return m
def e11(): m, H = foe(SK2, None, CV[1], 1.14, 0, b=0x5A5450, hair='bald', beard='full', L=(-1.7, 2.7, -.95), shoe=0x15100E); cross(m, LTH, 1.12); m.bc(0, 3.05, -.62, .5, .5, .1, IRON); sash(m, 0x7A1E1A, None, 1.14); m.bc(.3, 4.72, -.68, .07, .8, .06, 0x7A3A30, (0, 0, 14)); arms(m, H, IRON, (.4, .95)); wp(m, H['R'], axe, -20, -8); wp(m, H['L'], axe, -20, 8); return m
def e12():
    m, H = foe(SK2, *CV, 1.18, 2, b=0x5A5450, beard='full', L=(-1.6, 3.3, -1.0), boot=0x15100E, hat=lambda m: (m.cy(0, .84, 0, 1.52, .5, IRON), m.cy(0, 1.3, 0, 1.2, .24, IRON, 1.15), m.cy(0, .84, 0, 1.56, .12, 0x7A1E1A), [limb(m, (q*.6, 1.1, 0), (q*1.2, 1.7, -.1), .22, .22, 0xE9E0C8) for q in (-1, 1)])); plate(m, 0x44484E, 0x7A1E1A, 1.18); [m.bc(q*(1.4+.35*i), 4.2-.08*i, 0, .16, .5, .16, STEEL, (0, 0, -q*20)) for q in (-1, 1) for i in range(2)]; m.b(0, .5, .74, 2.3, 3.3, .14, 0x26201E); sash(m, 0x7A1E1A, GOLD, 1.2); [m.cy(-.9-.25*i, 1.2, -.62, .05, .7, GOLD) or m.b(-.9-.25*i, 1.1, -.62, .16, .2, .06, GOLD) for i in range(2)]; arms(m, H, IRON); wp(m, H['R'], glaive, 0, -6, 2.6, 2.6, 0x26201E)
    with hold(m, H['L'], -8, 10): torch(m)
    return m
# ---- ทหารผีถ้ำนาคา เขียวมรกต ----
GH, NG, NB = 0x78B09C, 0x22544A, ('chong', 0x1C2C2E, 0xD6A636); EY = 0x6BFFC8; GR = 0x49E8A0
def naga(c=GOLD, big=1.):
    def f(m):
        m.cy(0, .82, 0, 1.52, .34, NG); m.cy(0, 1.12, .02, 1.2, .22, NG, 1.2); m.cy(0, .8, 0, 1.56, .1, c)
        with m.at(0, 1.1, -.2, 0, big): m.path([(0, 0, .2), (0, .5, .1), (0, .8, -.35)], (.42, .36), 0x2F8A70); m.b(0, .6, -.75, .5, .3, .7, 0x2F8A70); m.two(.18, .84, -.6, .1, .12, .12, EY, f=1.2); m.path([(0, .85, -.2), (0, 1.3, .0), (0, 1.55, .3)], (.16, .1), c)
        for q in (-1, 1): m.bc(q*.8, .75, .1, .1, .7, .5, c, (0, 0, -q*20))
    return f
def scales(m, w=1.):
    for j in range(4):
        for i in range(5): m.bc((i-2+.5*(j % 2)-.25)*.42*w, 2.4+.42*j, -.54, .3, .3, .08, 0x2F8A70, (0, 0, 45), 1-.14*((i+j) % 2))
    m.b(0, 3.84, 0, 1.4, .2, 1.18, GOLD); m.bc(0, 3.1, -.62, .4, .4, .1, GR, (0, 0, 45), 1.2)
def wisp(m): [m.bc(2.2*math.cos(a), .4+.35*(i % 3), 2.2*math.sin(a), .2, .3, .2, GR, (0, 40*i, 0), 1.2) for i, a in enumerate(np.arange(.3, 6.3, 1.0))]
def ng(w=1.04, **kw): m, H = foe(GH, NG, NB, w, 1, b=0x3E5A54, eye=EY, hat=kw.pop('hat', naga()), hair='bald', beard=None, cuff=GOLD, **kw); scales(m, w); sash(m, 0xD6A636, NG, w); arms(m, H, GOLD, (.4, .95)); wisp(m); return m, H
def e13(): m, H = ng(); wp(m, H['R'], spear, 0, -4, 3.4, 2.6, NG, GR, GOLD); return m
def e14():
    m, H = ng(L=(-1.4, 2.6, -1.05)); wp(m, H['R'], sword, -25, -8, 2.8, GOLD, NG, .35, 0x9FF2D0)
    with m.at(-1.45, 2.6, -1.45): shield(m, NG, 0x2F8A70, 2.4); m.bc(0, 0, -.56, .4, .4, .12, GR, (0, 0, 45), 1.2)
    return m
def e15():
    m, H = ng(.98, L=(-1.35, 3.2, -1.35), R=(1.0, 3.0, -1.1))
    with hold(m, H['L']): bow(m, NG)
    a = V(*H['R']); b = V(*H['L'])+V(0, 0, -.5); limb(m, a, b, .1, .1, GR, 1.2); limb(m, b, b+(b-a)*.14, .2, .2, EY, 1.2); return m
def e16():
    m, H = ng(1.2, hat=naga(GOLD, 1.35), boot=0x1C2C2E, L=(-1.75, 2.4, -.95)); [m.bc(q*(1.62), 3.95+.2*i, 0, 1.3-.2*i, .22, 1.3-.12*i, (NG, GOLD, 0x2F8A70)[i], (0, 0, -q*8)) for q in (-1, 1) for i in range(3)]; m.b(0, .4, .74, 2.5, 3.4, .12, 0x1C4A40); m.b(0, .4, .76, 2.54, .2, .12, GOLD)
    with hold(m, H['R'], 0, -6): m.cy(0, -2.6, 0, .24, 5.4, NG); m.cy(0, 2.7, 0, .4, .24, GOLD); m.b(0, 2.9, 0, .16, 1.5, .34, GR, f=1.15); [m.path([(q*.1, 2.9, 0), (q*.6, 3.1, 0), (q*.55, 4.0, 0)], (.2, .16), GR, (1.15, 1.05)) for q in (-1, 1)]
    x, y, z = H['L']; [m.bc(x+.26*math.cos(i*2), y+.4+.28*i, z+.2*math.sin(i*2), .46-.09*i, .46-.09*i, .46-.09*i, (GR, EY)[i % 2], (30*i, 45*i, 0), 1.2) for i in range(4)]; return m
E = [('พลดาบพม่า', 'เสื้อแดง ผ้าโพกขาว', e1), ('พลหอกพม่า', 'หอกยาว ย่ามหลัง', e2), ('หัวหน้าโจรพม่า', 'เกราะแดงทอง ง้าว ขนนก', e3), ('พลขวานคู่ขเมร', 'ผ้าคาดหัวแดง รอยสัก', e4), ('พลโล่ขเมร', 'โล่สูงลายทองแดง', e5), ('หัวหน้าโจรขเมร', 'มงกุฎทองแดง ขวานยักษ์', e6), ('พลพร้าลาว', 'มีดพร้า ผ้าม่วง', e7), ('ดาบคู่ลาว', 'ดาบสองมือ เสื้อกั๊กม่วง', e8),
     ('หัวหน้าโจรลาว', 'หนังเสือ เขาสัตว์', e9), ('โจรเฝ้าถ้ำ', 'ชุดดำปิดหน้า', e10), ('โจรถ้ำขวานคู่', 'หัวโล้น แผลเป็น', e11), ('หัวหน้าโจรถ้ำ', 'เกราะเหล็กหนาม คบเพลิง', e12), ('ผีนาคาถือหอก', 'เกราะเกล็ด หมวกหัวนาค', e13), ('ผีนาคาดาบโล่', 'โล่มรกต', e14), ('ผีนาคาธนู', 'ศรแสงเขียว', e15), ('แม่ทัพผีนาคา', 'ตรีศูล ไฟมรกต', e16)]
