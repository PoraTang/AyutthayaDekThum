"""เมืองนอกกรุง ให้แต่ละที่มีเอกลักษณ์ + ค่ายบางระจัน (แบบบล็อก)   python towns.py [t yaw] | camp | quest"""
import small
from small import *
import cities as C, houses, temples, boats, cannons
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', 'elephant_buffalo'))
import beasts
def beast(m, f, x, z, yaw=0, k=1., y=0, skip=0):
    with m.at(x, y, z, yaw, k):
        for t, c, s, R, col in f()[skip:]: m.p(t, c, s, 0, R); m[-1] = m[-1][:4]+(col,)
hut, folk, road, boat, pier = C.hut, C.folk, C.road, C.boat, C.pier
def it(m, f, x, z, yaw=0, k=1., n=2, R=99, low=0): 
    with m.at(x, 0, z, yaw, k):
        for t, c, s, r, col in f()[n:]:
            if math.hypot(c[0], c[2]) < R and c[1] > low: m.p(t, c, s, 0, r); m[-1] = m[-1][:4]+(col,)
def stilt(m, x, z, yaw=0, k=1., r=CLAY, c=TEAK, W=10, L=14):
    """เรือนไทยย่อ มีชานและบันได"""
    with m.at(x, 0, z, yaw, k):
        [m.b(a, 0, b, .7, 4, .7, WOOD) for a in (-W/2+.6, W/2-.6) for b in (-L/2+.6, 0, L/2-.6)]; m.b(0, 4, 0, W, .5, L, WOOD); m.b(0, 4.5, 1, W-1, 5, L-3, c); [m.b(q*(W/2-.4), 6, z_, .25, 2, 1.8, DARK) for q in (-1, 1) for z_ in (-1, 4)]; m.b(0, 4.5, -L/2+2.3, 2, 3.8, .3, DARK); m.b(0, 4, -L/2-2.4, W, .5, 5, TEAK); [m.b(a, 0, -L/2-4.4, .6, 4, .6, WOOD) for a in (-W/2+.5, W/2-.5)]
        [m.b(q*(W/2-.2), 4.5, -L/2-2.4, .3, 1.7, 4.8, TEAK) for q in (-1, 1)]; [m.b(q*(W/4+.8), 4.5, -L/2-4.7, W/2-1.8, 1.7, .3, TEAK) for q in (-1, 1)]; [m.b(0, .6+i*.85, -L/2-8+i*.75, 2.2, .3, .8, TEAK) for i in range(4)]
        with m.at(0, 9.3, 1): m.thai(0, W+1, L, 7, r, DARK, c)
def fence(m, P, h=3, c=BAM, gap=1.5):
    for a, b in zip(P, P[1:]):
        L = math.dist(a, b); n = max(1, int(L/gap)); [m.b(a[0]+(b[0]-a[0])*i/n, 0, a[1]+(b[1]-a[1])*i/n, .5, h+.4*(i % 2), .5, c, f=.9+.12*(i % 2)) for i in range(n+1)]; [m.bar((a[0], y, a[1]), (b[0], y, b[1]), .3, .3, c, .85) for y in (h*.35, h*.8)]
def logs(m, P, h=9, d=1.3, c=0x8A5E3A, seed=1):
    """ระเนียดไม้ซุงปลายแหลม"""
    r = random.Random(seed)
    for a, b in zip(P, P[1:]):
        L = math.dist(a, b); n = max(1, round(L/(d*1.02)))
        for i in range(n): t = (i+.5)/n; x, z = a[0]+(b[0]-a[0])*t, a[1]+(b[1]-a[1])*t; k = h+r.uniform(-.6, .7); f = r.uniform(.82, 1.12); m.cy(x, -.2, z, d, k, c, f); m.b(x, k-.3, z, d*.62, .8, d*.62, 0xD9B07A, (0, 45, 0), f); m.b(x, k+.4, z, d*.3, .7, d*.3, 0xD9B07A, (0, 45, 0), f)
        [m.bar((a[0], y, a[1]), (b[0], y, b[1]), d*1.35, .5, ROPE if y > h*.5 else WOOD) for y in (h*.3, h*.75)]
def tower(m, x, z, yaw=0, h=13, k=1., r=THATCH, fl=None):
    with m.at(x, 0, z, yaw, k):
        [m.bar((a*3, 0, b*3), (a*2.3, h, b*2.3), .8, .8, WOOD) for a in (-1, 1) for b in (-1, 1)]; [m.bar((-2.8, h*.2, q*2.8), (2.4, h*.75, q*2.4), .35, .35, TEAK) for q in (-1, 1)]; m.b(0, h, 0, 7, .5, 7, TEAK)
        for q in (-1, 1): m.b(q*3.3, h+.5, 0, .4, 1.9, 7, BAM); m.b(0, h+.5, q*3.3, 7, 1.9, .4, BAM, f=.93); [m.b(q*3, h+.5, e*3, .5, 5.4, .5, WOOD) for e in (-1, 1)]
        m.hip(h+5.9, 9, 9, 3.6, r, 5); m.man(0, 0, h+.5, 0, 0x7E1F1A, None); [m.b(0, 1+i*1.1, -3.4+i*.05, 1.8, .22, .3, BAM) for i in range(int(h/1.1))]; [m.bar((q*.9, 0, -3.5), (q*.9, h, -2.9), .3, .3, BAM) for q in (-1, 1)]; fl and m.flag(3, h+5, 3, 8, *fl, k=1.2)
def fighter(m, x, z, yaw=0, y=0, c=0x3A4A2A, top=None, hat=None, w='sword', k=1., band=RED):
    with m.at(x, y, z, yaw, k):
        m.man(0, 0, 0, 0, c, top, hat); band and hat is None and m.b(0, 4.3, 0, 1.25, .35, 1.25, band); m.b(0, 2.9, -.48, 1.75, .3, .1, band or c, (0, 0, 30)); q = 1.25; m.bar((q, 2.4, -.1), (q, 2.6, -1.5), .55, .55, 0xC68E63); hx = (q, 2.7, -1.7)
        if w == 'sword' or w == 'two': 
            for e in ((1, -1) if w == 'two' else (1,)): e < 0 and m.bar((-q, 2.4, -.1), (-q, 2.6, -1.5), .55, .55, 0xC68E63); m.bar((e*q, 2.2, -1.6), (e*q, 3.2, -1.8), .28, .28, DARK); m.bar((e*q, 3.2, -1.8), (e*q*1.1, 6, -2.8), .16, .45, 0xD5DADE)
        if w == 'spear': m.bar((q, -.2, -1.7), (q, 7, -1.7), .22, .22, WOOD); m.bar((q, 7, -1.7), (q, 8.3, -1.7), .5, .15, 0xD5DADE); m.b(q, 6.6, -1.7, .5, .5, .5, band or RED)
        if w == 'axe': m.bar((q, 1, -1.7), (q, 6, -1.9), .28, .28, WOOD); m.b(q, 4.9, -2.5, .25, 1.6, 1.3, 0xD5DADE)
        if w == 'gun': m.bar((q, 2.8, -.4), (q-.3, 3, -4.4), .3, .35, 0x3A3A3E); m.bar((q, 2.7, .6), (q, 2.8, -1.6), .4, .6, WOOD)
        if w == 'bow': m.path([(q, 1, -1.4), (q, 2.6, -2.2), (q, 4.2, -1.4)], (.25, .25), WOOD); m.rod((q, 1, -1.4), (q, 4.2, -1.4), .08, WHITE)
BUR = dict(c=0x7A3A5A, top=0xB8862E, hat=None, band=0xE8E0D0)
def grassy(m, W, D, n, seed=0, keep=lambda x, z: True):
    r = random.Random(seed)
    for i in range(n):
        x, z = r.uniform(-W/2+2, W/2-2), r.uniform(-D/2+2, D/2-2)
        if keep(x, z): [m.b(x+(k-1)*.5, 0, z, .4, r.uniform(1, 2.2), .4, 0x6F9E44, (0, 0, (k-1)*-14), r.uniform(.85, 1.15)) for k in range(3)]; i % 4 == 0 and m.bc(x, 2, z, .9, .6, .9, (0xF3C030, 0xF1EBDC, 0xE07A9A)[i//4 % 3])
def n1():   # หมู่บ้านเหนือ: ย่านเตาเผา
    m = M(); m.land(112, 96, 0xA3AE62); m.b(0, -.9, -41, 112, 1.1, 14, WATER); road(m, (-50, -20), (50, -20), 7); road(m, (0, -34), (0, 34), 7)
    for x, z, k in ((-32, 16, 1.25), (-10, 24, 1), (14, 24, 1)):      # เตาทุเรียง
        with m.at(x, 0, z, 0, k):
            for i in range(7): w = 15*math.sqrt(1-(i/7.4)**2); m.b(0, i*1.35, 0, w, 1.4, w*1.15, 0xA8593C, f=.9+.1*(i % 2)); m.b(0, i*1.35, 0, w*.72, 1.38, w*1.36, 0xA8593C, f=.94)
            m.b(0, 0, -9.6, 5, 4.4, 3, BRICK, f=.85); m.b(0, .3, -11.2, 3, 3, .3, 0x2A1410); fire(m, 0, -11.2, .3, 1.5); m.b(0, 8, 5, 3.4, 8, 3.4, BRICK, f=.9); smoke(m, 0, 16.6, 5, 5); [m.b(-5.5+i*1.2, 0, -13+(i % 2), 2.4, .8, .8, WOOD, (0, 20*i, 0)) for i in range(3)]
    r = random.Random(4)
    for i in range(9):
        for j in range(4): m.pot(16+i*3.8, -14+j*3.6, 1.15+.25*((i+j) % 3 == 0), 0, (0xA5603A, 0x8A4A30, 0x2F6A72, 0xC98A4A)[(i*3+j) % 4])
    with m.at(-28, 0, -7): m.b(0, 0, 0, 24, .5, 9, TEAK); [m.pot(-10+i*3.3, -2+j*4, .9, .5, (0xC98A4A, 0xA5603A)[(i+j) % 2]) for i in range(7) for j in range(2)]; [m.b(a*11, 0, b*4, .7, 7, .7, WOOD) for a in (-1, 1) for b in (-1, 1)]; m.roof(0, 7, 0, 13, 28, 4, THATCH, WOOD, None, .7, 90, 4)
    [m.b(-46+i*4, .1, 2-abs(i-2), 6-i*.4, .9, 6, 0xB0623A, (0, 20*i, 0)) for i in range(4)]; m.b(-42, 1, 2, 5, 1.4, 5, 0xB0623A)
    with m.at(0, 0, -30): m.pot(0, 0, 4.6, 0, 0xA5603A); m.cy(0, 0, 0, 9, 1, BRICK); [m.b(math.cos(a)*4.3, 4.5, math.sin(a)*4.3, 1, 1, .3, GOLD, (0, 90-math.degrees(a), 45)) for a in (i*math.pi/6 for i in range(12))]
    for i, (x, z, y) in enumerate(((34, 12, 0), (48, 16, 10), (36, 34, 0), (50, 36, 0), (-48, 38, 0), (-30, 40, 0), (-48, -10, 90), (-12, 41, 0), (14, 42, 0))): stilt(m, x, z, y, .74, (CLAY, THATCH)[i % 3 == 0])
    boat(m, 2, -22, -41, .55, 90); boat(m, 0, 24, -40, .7, 80); [pier(m, x, -33, 7) for x in (-10, 12)]; [m.tree(x, z, 1.1) for x, z in ((-52, 20), (54, 0), (26, 40), (-20, 38), (-52, -28), (52, -28))]; folk(m, ((-6, -12), (6, -8), (-26, 0), (-4, 6), (24, -20), (-18, -21), (10, 8), (-32, -1)), .85); return m
def n2():   # หมู่บ้านเลี้ยงช้าง
    m = M(); m.land(118, 100, 0x8FAE5C); m.b(-6, 0, -8, 54, .2, 46, 0xC9A878); n = 40
    for i in range(n):
        a = 2*math.pi*i/n; x, z = -6+25*math.cos(a), -8+21*math.sin(a)
        if abs(x+6) < 5 and z < 0: continue
        m.b(x, 0, z, 1.5, 6.4, 1.5, 0x7A5030, (0, 9*i, 0), .9+.12*(i % 2)); m.b(x, 6.4, z, 1, .8, 1, 0xC4312B)
    [m.b(-6+q*5.6, 0, -29, 2, 10, 2, 0x7A5030) for q in (-1, 1)]; m.b(-6, 9, -29, 15, 1.3, 2, 0x7A5030); m.b(-6, 6.6, -29.3, 7, 2, .5, 0x7E1F1A); m.b(-6, 7.1, -29.7, 5, .9, .2, GOLD)
    for f, x, z, y, k in ((beasts.e1, -16, -4, 40, .62), (beasts.e2, 4, -14, -50, .62), (beasts.e1, -2, 2, 160, .45), (beasts.e3, 32, -32, 20, .66), (beasts.e1, 20, 8, -60, .6)): beast(m, f, x, z, y, k)
    m.b(42, -.6, 26, 32, .8, 34, 0x8A6A48); m.b(42, -.45, 26, 29, .8, 31, WATER); beast(m, beasts.e1, 38, 22, 30, .6, -2.4); beast(m, beasts.e1, 47, 32, -60, .42, -1.6); [m.b(38+.8*i, 3.4+1.6*i-.3*i*i, 16-i*1.1, .5, .5, .5, 0xBFE8E4) for i in range(6)]
    with m.at(-44, 0, -30): [m.b(q*5, 0, 0, 6, 2, 9, BRICK) for q in (0,)]; it(m, s21, 0, 0, 0, 1.6, 2, 5)
    with m.at(-44, 0, 6): [m.b(a*6.5, 0, b*8, 1, 10, 1, WOOD) for a in (-1, 1) for b in (-1, 0, 1)]; m.roof(0, 10, 0, 18, 22, 7, THATCH, WOOD, None, .9, 0, 5); beast(m, beasts.e1, 0, 1, 0, .58); [m.b(-5, i*1.2, 5, 3, 1.2, 4, 0x8AA84A, (0, 12*i, 0)) for i in range(3)]
    for i, (x, z, y) in enumerate(((-46, 34, 0), (-28, 36, 0), (-8, 38, 0), (12, 36, 0), (22, 20, -90), (54, -26, 90))): stilt(m, x, z, y, .95, (THATCH, CLAY)[i % 2], 0x9A6238)
    for x, z in ((18, -26), (22, -24), (20, -28)): [m.b(x+a*.8, 0, z+b*.8, .5, 7, .5, 0x9CB44A, (5*a, 0, 4*b)) for a in (-1, 0, 1) for b in (-1, 0, 1)]
    [m.tree(x, z, 1.4) for x, z in ((-55, -14), (28, 42), (-54, 20), (54, 6), (0, 30))]; [m.palm(x, z, 1.1) for x, z in ((26, 6), (56, 44), (24, 44))]; folk(m, ((-8, -34), (-10, -10), (8, -22), (28, -26), (36, 8), (-38, -4), (-24, 24), (4, 24)), .9); grassy(m, 118, 100, 40, 2, lambda x, z: abs(x+6) > 28 or abs(z+8) > 25); return m
def n3():   # ชานเมืองตะวันตก: ทอผ้าย้อมคราม
    m = M(); m.land(114, 96, 0x9AB062); road(m, (-54, -16), (54, -16), 8); CC = (0x1F4C9E, 0xC4312B, 0xE8B22E, 0x2F8A7A, 0x7A3A8A, 0xE8702A)
    for j, z in enumerate((-32, -25)):
        for i in range(8):
            x = -47+i*13.2; [m.rod((x+q*5.4, 0, z), (x+q*5.4, 11, z), .7, BAM) for q in (-1, 1)]; m.rod((x-6, 10.6, z), (x+6, 10.6, z), .6, BAM)
            for k in range(3): m.b(x-3.6+k*3.6, 2.6, z+.25*math.sin(k+i), 3.2, 8, .25, CC[(i*2+j+k) % 6], (4*(-1)**k, 0, 0), .94+.06*(k % 2)); m.b(x-3.6+k*3.6, 3.4, z-.3, 3.2, .7, .2, GOLD, (4*(-1)**k, 0, 0))
    for i in range(6): x = 4+i*7.6; m.cy(x, 0, -4, 5.6, 2.6, BRICK, .95); m.cy(x, 2.5, -4, 4.6, .25, CC[i]); m.bar((x-1, 2.7, -4), (x+2.4, 5.4, -3), .3, .3, WOOD)
    m.man(12, -.4, 0, 0, 0x1F4C9E, None, 0xD0B070); m.man(27, -.4, 0, 0, 0xC4312B, 0xF1EBDC, 0xD0B070)
    with m.at(-28, 0, 2):
        [m.b(a*15, 0, b*7, 1, 9, 1, WOOD) for a in (-1, 0, 1) for b in (-1, 1)]; m.b(0, 0, 0, 33, .5, 17, TEAK); [it(m, s13, x, 0, 0, .95, 2) for x in (-8, 7)]; m.roof(0, 9, 0, 21, 36, 6, CLAY, GOLD, None, .8, 90, 5)
    for i in range(12):
        for j in range(6): x, z = 12+i*3.6, 30+j*3; m.b(x, 0, z, .4, 1.5, .4, 0x5E7A3A); m.bc(x, 1.9, z, 1.4, 1, 1.4, 0xFBF8F0, (0, 30*i, 0))
    for i, (x, z, y) in enumerate(((-46, 28, 0), (-28, 30, 0), (-10, 30, 0), (18, 14, 0), (36, 14, 0), (-46, 44, 0), (-14, 45, 0))): stilt(m, x, z, y, .85, (CLAY, THATCH)[i % 2])
    m.b(52, 0, -4, 5, 1.6, 4, TEAK); [m.cy(50.6+i*1.2, 1.6, -4, 1, 1.4, CC[i]) for i in range(3)]; [m.tree(x, z, 1.1) for x, z in ((-54, 14), (2, 42), (54, 16), (0, 14), (-54, -6))]; folk(m, ((-30, -18), (-8, -14), (20, -17), (44, -15), (-20, -28), (6, -29), (-44, -20)), .9); return m
def n4():   # ชานเมืองตะวันออก: ข้าวกับตลาดน้ำ
    m = M(); m.b(0, -3.4, 0, 118, 2.4, 100, 0x8A6A48); m.b(0, -1, 14, 118, 1, 72, 0x9AB45A); m.b(0, -1, -46, 118, 1, 8, 0x9AB45A); m.b(0, -1.4, -32, 118, 1, 20, WATER); r = random.Random(3)
    for i, (n, x, z, k, y) in enumerate(((0, -44, -34, .8, 80), (0, -30, -29, .8, 100), (1, -14, -35, .75, 88), (0, 2, -29, .8, 95), (0, 15, -36, .8, 80), (0, 30, -29, .8, 98), (2, 46, -34, .55, 90))):
        with m.at(0, -.5, 0): boat(m, n, x, z, k, y)
    for i in range(6): x = -48+i*12; m.b(x, 0, -18.6, 9, .5, 7, TEAK); [m.b(x+a*4, 0, -18.6+b*3, .5, 7+b*.6, .5, BAM) for a in (-1, 1) for b in (-1, 1)]; [m.bar((x-4.4+k*1.25, 8.4, -14.6), (x-4.4+k*1.25, 6.4, -23), 1.25, .3, (0xC4312B, 0xE8B22E, 0x2F8A8A, 0xD9702A, 0x6A4A9A, 0x5C8F43)[i] if k % 2 else 0xF1E6CC) for k in range(8)]; [m.cy(x-2.6+k*2.6, .5, -20.6, 2, .8, 0xB08A4E) or m.ball(x-2.6+k*2.6, 1.6, -20.6, 1.6, (0xE8541E, 0xF3C030, 0x8AB040, 0xC4312B)[(i+k) % 4]) for k in range(3)]
    with m.at(40, 0, 0):       # ยุ้งใหญ่
        [m.b(a*8, 0, b*9, 1.4, 4, 1.4, WOOD) for a in (-1, 0, 1) for b in (-1, 0, 1)]; m.b(0, 4, 0, 19, 1, 22, WOOD); [m.b(0, 5+i*1.3, 0, 16+i*.5, 1.32, 19+i*.4, (0xA06A3E, 0x8A5832)[i % 2]) for i in range(7)]; m.b(0, 5, -11, 5, 6, .8, DARK); m.thai(14, 24, 26, 12, THATCH, GOLD, 0xA06A3E); [small.sack(m, -6+i*2.4, -14) for i in range(3)]
    m.cy(2, 0, 4, 24, .3, 0xE0C07A); m.b(2, 0, 4, 1, 6, 1, WOOD); [beast(m, beasts.b1, 2+7*math.cos(a), 4+7*math.sin(a), 180-math.degrees(a), .62, .3) for a in (.3, 2.4, 4.5)]; [m.b(2+r.uniform(-10, 10), .3, 4+r.uniform(-9, 9), 1.8, .3, .6, 0xD9B45A, (0, 40*i, 0)) for i in range(22)]
    for x, z, k in ((-18, 0, 1.3), (-24, 8, 1), (18, 14, 1.1)): [m.cy(x, i*1.8*k, z, (9-i*1.5)*k, 1.85*k, 0xD9B45A, 1-.08*(i % 2)) for i in range(6)]
    with m.at(-44, 0, 2):      # ระหัดลม
        [m.bar((a*4, 0, b*4), (a*.8, 17, b*.8), .7, .7, WOOD) for a in (-1, 1) for b in (-1, 1)]; m.rod((0, 17, 1), (0, 17, -4), 1.1, DARK)
        for i in range(6): a = i*math.pi/3+.2; u, w = math.cos(a), math.sin(a); m.bar((0, 17, -4), (12*u, 17+12*w, -4), .4, .4, BAM); m.p('b', (7.6*u-1.7*w, 17+7.6*w+1.7*u, -4), (8, 3.2, .2), (0xF1E6CC, 0xE8B22E)[i % 2], (0, 0, math.degrees(a)))
    for i in range(4):
        for j in range(2):
            x, z = -48+i*18, 26+j*13; m.b(x, -.02, z, 16.6, .3, 11.4, 0x7FB4A6); [m.b(x-7+a*2, .2, z-4.4+b*2.2, .5, 1.6+.4*((a+b) % 2), .5, (0x9CBF4A, 0xC9B84A)[(i+j) % 2]) for a in range(8) for b in range(5)]
    for i, (x, z, y) in enumerate(((30, 28, 0), (46, 32, 0), (30, 44, 0))): stilt(m, x, z, y, .85, (THATCH, CLAY)[i % 2])
    it(m, s3, -21, 32.5, 0, 1.4, 72, 4); [m.palm(x, z, 1.1) for x, z in ((-56, -14), (22, -10), (56, 14), (20, 40), (-56, 14))]; folk(m, ((-40, -14), (-26, -13), (-2, -14), (10, -10), (28, -14), (-30, 20)), .9); return m
def n5():   # บ้านบาทหลวง
    m = M(); m.land(112, 98, 0x93B062); Y, BL, W = 0xF0D9A0, 0x4A6478, 0xF7F2E6; road(m, (0, -46), (0, -10), 9, 0xDCCDA6); m.b(0, 0, -14, 46, .2, 26, 0xDCCDA6)
    with m.at(0, 0, 18):       # โบสถ์หอเดียว
        m.b(0, 0, 0, 22, 1.4, 38, STONE); m.b(0, 1.4, 0, 18, 15, 34, Y); m.roof(0, 16.4, 0, 21, 35, 9, BL, None, Y, .7, 0, 6); [m.b(q*9.1, 5, -11+i*7.4, .4, 7, 2.6, 0x5A8AA8) or m.b(q*9.2, 11.8, -11+i*7.4, .5, 1.9, 1.9, 0x5A8AA8, (45, 0, 0)) or m.b(q*9.8, 1.4, -14.6+i*7.4, 1.6, 13, 1.6, W) for q in (-1, 1) for i in range(4)]
        m.b(0, 1.4, -19, 10, 27, 9, Y, f=1.03); [m.b(0, y, -19, 10.8, .9, 9.8, W) for y in (1.4, 13, 21, 28)]; m.b(0, 1.6, -23.7, 4.4, 7.4, .4, 0x6B4326); m.b(0, 8.2, -23.7, 3.2, 3.2, .4, 0x6B4326, (0, 0, 45)); m.rod((0, 16.6, -23.4), (0, 16.6, -23.9), 4.4, W); m.rod((0, 16.6, -23.5), (0, 16.6, -24.1), 3.4, 0x5A8AA8); [m.b(a, 22.4, b, 3 if b < -20 else .4, 4.6, .4 if b < -20 else 3, DARK) for a, b in ((0, -23.6), (5.1, -19), (-5.1, -19))]
        [m.b(0, 28.9+i*1.9, -19, 9.6-i*1.35, 1.95, 8.8-i*1.25, BL, f=1-.07*(i % 2)) for i in range(7)]; m.b(0, 42, -19, .6, 5, .6, GOLD); m.b(0, 44.4, -19, 2.8, .6, .6, GOLD)
    for x, z, y in ((-38, -4, 90), (38, -4, -90)):     # โรงเรียน หอหนังสือ
        with m.at(x, 0, z, y): m.b(0, 0, 0, 30, 1, 13, STONE); m.b(0, 1, 2, 28, 9, 8, Y); [m.b(-13+i*4.33, 1, -5, 1, 8, 1, W) for i in range(7)]; m.b(0, 9, -5, 29, 1, 1.4, W); [m.b(-10.8+i*4.33, 2.6, -2.1, 2.2, 5, .3, 0x5A8AA8 if i != 2 else 0x6B4326) for i in range(6)]; m.roof(0, 10, 0, 16, 31, 5, BL, None, Y, .6, 90, 4)
    m.cy(0, 0, -16, 11, 1.6, W); m.cy(0, 1.4, -16, 9.6, .3, WATER); m.cy(0, 0, -16, 1.8, 5, W); m.cy(0, 5, -16, 5, .6, W); m.cy(0, 5.5, -16, 4.2, .2, WATER); [m.b(1.4*u, 6, -16+1.4*w, .4, 1.8, .4, 0xCFF0EE) for u, w in (ang(i, 6) for i in range(6))]
    for i in range(5):
        for j in range(2): x = (-46+i*5) if j == 0 else 26+i*5; m.b(x, 0, 32, 3.4, .5, 22, 0x7A5A3A); [m.b(x, .5, 23+k*2.6, 2.6, 1.3+.4*(k % 2), 1.6, (0x5E9440, 0x7E9A46, 0x4F8A3A)[i % 3]) or m.bc(x, 2, 23+k*2.6, .8, .6, .8, (0x8A5AC0, 0xF1EBDC, 0xE07A9A)[(i+j) % 3]) for k in range(8)]
    for q in (-1, 1): m.wall((q*8, -34), (q*54, -34), 4, 1.4, Y, gap=3, cap=W); m.b(q*7, 0, -34, 3, 9, 3, Y); m.b(q*7, 9, -34, 3.8, .8, 3.8, W); m.ball(q*7, 10.8, -34, 2, W)
    m.path([(-7, 9, -34), (-4, 11.5, -34), (0, 12.4, -34), (4, 11.5, -34), (7, 9, -34)], (.6,)*4, IRON); m.b(0, 12.4, -34, .5, 2.6, .5, GOLD); m.b(0, 13.6, -34, 1.7, .5, .5, GOLD)
    for x in (-18, 18): [(m.b(x, 0, z, 1, 3, 1, WOOD), [m.b(x, 2+i*2, z, 4.4-i*.95, 2.1, 4.4-i*.95, 0x3F7A3A, (0, 45*(i % 2), 0)) for i in range(5)]) for z in (-24, -8)]
    [m.tree(x, z, 1.1) for x, z in ((-52, -44), (30, -44), (52, -24), (-52, -24), (20, 40), (-19, 42))]; [m.man(x, z, 0, y, 0x2A2A30, 0x2A2A30) for x, z, y in ((-6, -28, 0), (12, -14, 60), (-14, -9, -40))]; folk(m, ((5, -30), (8, -22), (-12, -20), (3, -40)), .9); return m
def n6():   # ท่าสำเภา: ย่านจีน
    m = M(); m.b(0, -3.4, 0, 120, 2.4, 100, 0x8A6A48); m.b(0, -1, 16, 120, 1, 68, 0x9AAE68); m.b(0, -1.2, -34, 120, .8, 32, WATER); m.b(0, -1, -15, 120, 1.2, 8, STONE); m.b(0, 0, -2, 116, .2, 22, 0xB9907A); RD, GR, r = 0xB0261E, 0x2F6E52, random.Random(2)
    def croof(y, W, L, h, c=GR):
        m.roof(0, y, 0, W, L, h, c, None, RD, .7, 90, 5); m.b(0, y+h, 0, L+.6, 1, 1, RD)
        for q in (-1, 1): m.bar((q*L/2, y+h+.5, 0), (q*(L/2+2.4), y+h+3, 0), .9, .9, RD); [m.bar((q*L/2, y+.2, e*W/2), (q*(L/2+1.8), y+2.2, e*(W/2+1.6)), .7, .7, RD) for e in (-1, 1)]
    with m.at(0, 0, 30):       # ศาลเจ้า
        m.b(0, 0, 0, 40, 2, 24, STONE); m.b(0, 2, 3, 34, 11, 15, 0xE8D8B8); m.b(0, 2, -4.7, 34, 11, .4, RD); [m.b(-15+i*6, 2, -9, 1.5, 11, 1.5, RD) or m.path([(-15+i*6-.8, 3, -9.8), (-15+i*6+.8, 5.5, -9.8), (-15+i*6-.8, 8, -9.8), (-15+i*6+.6, 10.6, -9.8)], (.6,)*3, GOLD) for i in range(6)]; m.b(0, 2, -5, 6, 8, .4, DARK); m.b(0, 10.6, -9.8, 12, 2, .4, 0x1F2A3A); m.b(0, 11.1, -10.1, 8, 1, .2, GOLD); croof(13, 25, 38, 6)
        with m.at(0, 19, 2): m.b(0, 0, 0, 18, 4, 8, RD); croof(4, 13, 20, 4.4)
        for q in (-1, 1): m.path([(q*2, 25.5+3, 2), (q*5, 29.6, 2), (q*8, 28.6, 2), (q*10.4, 30.6, 2)], (1.1, 1, .8), GOLD); m.b(q*12, 0, -14, 3, 1.4, 3, STONE); m.b(q*12, 1.4, -14, 2, 2.6, 2.4, 0xCFC8B8); m.b(q*12, 3.8, -14.6, 2.4, 2.2, 2.2, 0xCFC8B8)
        m.cy(0, 0, -16, 4.4, 2.4, 0x8A6A35); m.cy(0, 2.4, -16, 5, .6, 0x8A6A35); [m.b(a, 3, -16, .2, 2, .2, RD) for a in (-1, 0, 1)]; small.smoke(m, 0, 5, -16, 4)
    with m.at(0, 0, -14):      # ซุ้มประตูจีน
        [m.b(x, 0, 0, 1.8, 13 if abs(x) < 10 else 9, 1.8, RD) for x in (-14, -6, 6, 14)]; m.b(0, 11, 0, 14, 1.8, 1.2, 0x1F2A3A); m.b(0, 11.4, -.7, 8, .9, .2, GOLD); 
        with m.at(0, 13, 0): croof(0, 5, 16, 2.6)
        for q in (-1, 1):
            with m.at(q*10, 9, 0): croof(0, 4.4, 9, 2)
    for i, (x, W_) in enumerate(((-47, 20), (-26, 18), (26, 18), (47, 20))):
        with m.at(x, 0, 12): m.b(0, 0, 0, W_, 10, 14, (0xE8D8B8, 0xD9C2A0)[i % 2]); m.b(0, 0, -7.2, 7, 7, .5, 0x7E1F1A); [m.b(q*W_*.36, 4, -7.2, 2.6, 3, .4, DARK) for q in (-1, 1)]; croof(10, 18, W_+1, 5, 0x4A5560); [m.b(q*4.8, 6, -8.6, 1.5, 1.9, 1.5, 0xD8281E) or m.b(q*4.8, 5.3, -8.6, .4, .7, .4, GOLD) for q in (-1, 1)]
    for i, (x, z) in enumerate(((-46, 34), (-32, 38), (34, 38), (48, 34))): hut(m, x, z, 0, 1.25, 0xE8D8B8, 0x4A5560, st=0)
    for z, y0 in ((-4, 0),): 
        for a, b in ((-56, -30), (-30, -8), (8, 30), (30, 56)):
            [m.b(x, 0, z, .7, 11, .7, WOOD) for x in (a, b)]; P = [(a+(b-a)*i/8, 10.6-2.6*(1-((i-4)/4)**2), z) for i in range(9)]; m.path(P, (.18,)*8, ROPE, rod=True); [m.b(p[0], p[1]-2.2, z, 1.6, 1.8, 1.6, 0xD8281E) or m.b(p[0], p[1]-.4, z, 1, .3, 1, GOLD) or m.b(p[0], p[1]-2.9, z, .4, .7, .4, GOLD) for p in P[1:-1:2]]
    for i in range(34): x, z = r.choice((-1, 1))*r.uniform(17, 56), r.uniform(-17, -8); (cannons.keg(m, x, z, 1.1, .2) if i % 3 == 0 else small.crate(m, x, z, 1.4, .2, 25*i)); i % 5 == 0 and m.pot(x+3, z, 1.3, .2, 0x3A7A9A)
    with m.at(0, -.9, 0): boat(m, 6, -32, -35, .82, 92); boat(m, 6, 30, -38, .7, 84); boat(m, 0, 4, -29, .8, 70)
    [pier(m, x, -18, 9, 0, 5) for x in (-6, 8)]; [m.tree(x, z, 1.1) for x, z in ((-56, 46), (56, 46), (-22, 44), (22, 44))]; folk(m, ((-3, -6), (6, 2), (-20, -2), (22, -4), (-40, -2), (40, 0), (4, 12), (-6, 8), (12, -20)), .9); return m
def n7():   # ด่านทหาร
    m = M(); m.land(112, 98, 0x8FA860); m.b(0, 0, 0, 78, .2, 62, 0xC2A070); Q = [(-40, -32), (40, -32), (40, 32), (-40, 32)]; F_ = (RED, GOLD)
    logs(m, [(-40, -32), (-9, -32)], 9, 1.7); logs(m, [(9, -32), (40, -32)], 9, 1.7, seed=2); [logs(m, [Q[i], Q[(i+1) % 4]], 9, 1.7, seed=i) for i in (1, 2, 3)]; [tower(m, x, z, 0, 13, 1, CLAY, F_) for x, z in ((-36, -28), (36, -28), (36, 28), (-36, 28))]
    for q in (-1, 1): m.b(q*8, 0, -32, 5, 15, 6, BRICK); m.b(q*8, 15, -32, 6, .8, 7, SAND); m.b(q*4.6, 0, -34.4, .5, 9.6, 5, TEAK, (0, q*24, 0)); fire(m, q*8, -32, 15.8, 1.8)
    m.b(0, 11, -32, 12, 3.6, 4.4, BRICK); 
    with m.at(0, 14.6, -32, 90): m.thai(0, 8, 14, 4.6, CLAY, GOLD)
    with m.at(0, 0, 18): m.b(0, 0, 0, 26, 1.6, 15, BRICK); m.b(0, 1.6, 1, 22, 8, 11, TEAK); [m.b(-10+i*5, 1.6, -6.4, .9, 8, .9, 0x7E1F1A) for i in range(5)]; m.b(0, 1.6, -4.7, 4, 6, .4, DARK); [m.p('c', (q*6, 6, -4.8), (3.4, .4, 3.4), RED, (90, 0, 0)) or m.p('c', (q*6, 6, -5), (1.2, .4, 1.2), GOLD, (90, 0, 0)) for q in (-1, 1)]
    with m.at(0, 9.6, 18, 90): m.thai(0, 17, 27, 7, CLAY, GOLD)
    for i in range(4): x = -30+i*5; m.b(x, 0, -13, .7, 5.4, .7, WOOD); m.b(x, 3.8, -13, 3.4, .6, .6, WOOD); m.b(x, 2, -13, 1.7, 2.8, 1.3, 0xD9B45A); m.b(x, 5.2, -13, 1.2, 1.2, 1.2, 0xD9B45A); fighter(m, x, -18, 180, .2, 0x7E1F1A, RED, None, ('sword', 'spear', 'two', 'axe')[i], .9)
    for i in range(3): z = -16+i*7; m.p('c', (32, 3.6, z), (5, .8, 5), 0xF1E6CC, (0, 0, 90)); m.p('c', (31.7, 3.6, z), (3.2, .8, 3.2), RED, (0, 0, 90)); m.p('c', (31.4, 3.6, z), (1.3, .8, 1.3), GOLD, (0, 0, 90)); m.b(32.8, 0, z, .6, 6, .6, WOOD); fighter(m, 14, z, -90, .2, 0x7E1F1A, RED, None, 'bow', .9)
    it(m, s14, -27, 4, 90, 1.15); it(m, s2, 26, 14, -90, 1); C.put(m, cannons.c2, -13, -44, .5, 20, 0, 1); C.put(m, cannons.c2, 13, -44, .5, -20, 0, 1)
    with m.at(0, 0, 3): m.b(0, 0, 0, 5, 1.2, 5, STONE); m.rod((0, 1, 0), (0, 24, 0), .9, 0x7E1F1A); m.ball(0, 24.4, 0, 1.6, GOLD); [m.b(1.8+i*2.4, 17+.35*(i % 2), 0, 2.45, 6-.5*i, .25, (RED, GOLD, RED, GOLD)[i]) for i in range(4)]
    for q in (-1, 1): [m.bar((q*(16+i*5), 0, -39), (q*(16+i*5), 4, -42), .7, .7, WOOD) for i in range(6)]; m.bar((q*14, 2, -40.5), (q*43, 2, -40.5), .6, .6, WOOD)
    [fighter(m, q*5, -40, 0, 0, 0x7E1F1A, RED, 0xD9A233, 'spear') for q in (-1, 1)]; [m.tree(x, z, 1.2) for x, z in ((-52, -40), (52, -40), (-50, 20), (51, 8), (-52, 44), (50, 42))]; road(m, (0, -48), (0, -34), 8); return m
def camp():   # ค่ายบางระจัน
    m = M(); m.land(150, 124, 0x96A85A); r = random.Random(7); m.p('c', (0, .1, 8), (103, .2, 83), 0xC2A070); R = lambda a, rx=52, rz=42, cz=8: (rx*math.cos(a), cz+rz*math.sin(a))
    n = 22; P = [R(-math.pi/2+.19+(2*math.pi-.38)*i/n) for i in range(n+1)]; logs(m, P, 10, 1.8, 0x86583A); Pi = [R(-math.pi/2+.3+(2*math.pi-.6)*i/16, 48.4, 38.4) for i in range(17)]; [m.bar((*(a[0], 4.6, a[1]),), (*(b[0], 4.6, b[1]),), 3, .4, TEAK, over=.6) for a, b in zip(Pi, Pi[1:])]; [m.b(a[0], 0, a[1], .8, 4.6, .8, WOOD) for a in Pi]
    for q in (-1, 1): m.cy(q*8, 0, -33.4, 2.8, 17, 0x7A4E30); m.cy(q*8, 17, -33.4, 1.6, 1.4, 0xD9B07A); m.b(q*4.4, 0, -36, .8, 10, 6.6, 0x86583A, (0, q*22, 0)); [m.b(q*4.4, y, -36, 1, .7, 6.8, DARK, (0, q*22, 0)) for y in (2, 7)]
    m.b(0, 12.4, -33.4, 21, 1.6, 2.2, 0x7A4E30); m.b(0, 14.6, -33.8, 13, 3, .7, TEAK); m.b(0, 15.4, -34.3, 9.4, 1.3, .2, GOLD); [m.b(q*8.6, 10.6, -35, 1.4, 1.8, 1.6, 0xE8DCC4) or m.bar((q*8.6-.6, 11.4, -35), (q*8.6-3.4, 13.4, -35), .5, .5, 0x2A2726) or m.bar((q*8.6+.6, 11.4, -35), (q*8.6+3.4, 13.4, -35), .5, .5, 0x2A2726) for q in (-1, 1)]
    for a in (.25, 1.2, 2.2, 3.05, 3.95): x, z = R(a, 47, 37); tower(m, x, z, 0, 14, 1.05, THATCH, (0xE8B22E, 0xA3201C))
    with m.at(-20, 0, 26):     # โบสถ์วัดโพธิ์เก้าต้น
        m.b(0, 0, 0, 22, 1.6, 32, BRICK); m.b(0, 1.6, 0, 14, 9, 24, 0xE4D9C4); [m.b(q*7.2, 4.6, -7+i*7, .3, 4, 2, DARK) for q in (-1, 1) for i in range(3)]; m.b(0, 1.6, -12.2, 3.6, 6.4, .5, 0x7E1F1A); m.b(0, 8, -12.3, 5, 1, .5, GOLD); [m.b(x, 1.6, -15, 1.3, 8.6, 1.3, 0xE4D9C4) for x in (-6, 6)]; m.wat(10.4, 24, 34, 9, 0xA8502E, 0x7A3A22, 2, RED, k=.9); [temples.bai(m, a*12.6, b*14) for a in (-1, 1) for b in (-1, 1)]
    m.b(5, 0, 24, 15, 1.4, 13, BRICK); m.b(5, .3, 24, 12.4, 1.3, 10.4, WATER); [m.cy(5+a, 1.6, 24+b, 1.8, .12, 0x5E9A4A) or m.bc(5+a, 2.1, 24+b, .9, .8, .9, 0xE888A8, (0, 45, 0)) for a, b in ((-3, 2), (3, -2), (1, 3))]     # สระศักดิ์สิทธิ์
    for i in range(9): u, w = ang(i, 9); x, z = 5+15*u, 30+14*w; (abs(x+20) > 15 and z < 46) and (m.b(x, 0, z, 1.6, 9, 1.6, BARK), leaves(m, x, 10, z, 4.6, 3, 0x5E9440, 13, 3.2, i))
    with m.at(27, 0, 4):      # หล่อปืน
        m.b(0, .05, 0, 19, .2, 15, 0x7A5A3A); m.b(5, 0, 3, 6, 6, 6, BRICK); m.b(5, 1, -.2, 3, 2.6, .5, 0xFF7A2A); m.b(5, 6, 4, 3, 7, 3, BRICK); small.smoke(m, 5, 13.6, 4, 5, 0x9A948A); fire(m, 5, -.4, .6, 1.1); m.bar((3, 3, -1), (-3, 1.2, -3), 1, .5, 0xFF8A2A); m.b(-5, 0, -3, 5, 1.4, 9, WOOD); m.rod((-5, 1.8, -7), (-5, 1.8, 1), 1.9, 0x8A6A35); m.rod((-5, 1.8, -7.6), (-5, 1.8, -6.8), 2.4, 0x8A6A35); [m.b(-8+i, 0, 4+i % 2, 1.2, .8, 1.2, (0xC08A3A, 0x8A6A35)[i % 2], (0, 30*i, 20)) for i in range(6)]; fighter(m, 0, 1, 130, 0, 0x5A3A22, None, None, 'axe'); fighter(m, -8, -8, -20, 0, 0x5A3A22, None, None, 'none')
    for i, (x, z, y) in enumerate(((-41, 12, 60), (-38, -4, 75), (40, 30, -120), (30, 38, -150), (-2, 42, 180))): hut(m, x, z, y, 1.15, 0x9A6A3E, THATCH, st=1.6)
    with m.at(-8, 0, -4): fire(m, 0, 0, .2, 2); [m.b(1.7*u, 0, 1.7*w, 1, .8, 1, STONE) for u, w in (ang(i, 7) for i in range(7))]; [fighter(m, 6*u, 6*w, -math.degrees(math.atan2(w, u))-90+180, .2, c, t, None, wp) for (u, w), c, t, wp in zip((ang(i, 6) for i in range(6)), (0x3A4A2A, 0x2D3F6B, 0x5A3A22, 0x7E1F1A, 0x3A4A2A, 0x2D3F6B), (None, 0x3A3A3E, None, 0x5A6B2F, None, None), ('two', 'spear', 'axe', 'sword', 'two', 'spear'))]
    beast(m, beasts.b5, 9, -15, 8, 1.05, .2); fighter(m, 9, -14.6, 8, 6, 0x7E1F1A, None, None, 'two')      # ขี่ควายศึก
    [fighter(m, x, z, 0, .2, c, None, None, w) for x, z, c, w in ((-17, -22, 0x3A4A2A, 'sword'), (-11, -24, 0x5A3A22, 'axe'), (18, -22, 0x2D3F6B, 'spear'), (24, -20, 0x3A4A2A, 'two'))]; it(m, s14, -26, -16, 20, 1.1); it(m, s10, 14, 4, 0, 1)
    for i in range(26):        # ขวากหนาม
        a = -math.pi/2+(i-12.5)*.085; x, z = R(a, 61, 53)
        if abs(x) > 6: [m.bar((x+q*1.4, 0, z+1), (x-q*1, 4, z-1.4), .5, .5, 0xA87A4A) for q in (-1, 1)]
    for x, z in ((-58, -50), (56, -48), (-64, 30), (66, 26), (-62, 54), (62, 54), (-68, -12), (68, -12)): m.b(x, 0, z, 2, 11, 2, BARK); leaves(m, x, 12, z, 6, 4, 0x5C8F43, 15, 4, int(x))
    road(m, (0, -61), (0, -34), 9); grassy(m, 150, 124, 90, 5, lambda x, z: (x/56)**2+((z-8)/46)**2 > 1 and abs(x) > 6); return m
def one(a): f, kw, w, h, ss = a; return render(f(), w, h, ss=ss, **kw)
def big(L, name, title, w=1240, h=800, per=4, ss=2, head=None):
    """ภาพใหญ่ แผ่นละ 4 ช่อง"""
    from multiprocessing import Pool
    F = lambda s, b=0: ImageFont.truetype(r'C:\Windows\Fonts\%s.ttf' % ('LeelaUIb' if b else 'LeelawUI'), s)
    with Pool(8) as p: out = p.map(one, [(f, k, w, h, ss) for _, _, f, k in L], 1)
    for g in range(0, len(L), per):
        G = L[g:g+per]; S = Image.new('RGB', (w*2+30, (h+130)*-(-len(G)//2)+10), '#3a2415'); d = ImageDraw.Draw(S)
        for i, ((t, s, _, _), im) in enumerate(zip(G, out[g:])): x, y = 10+i % 2*(w+10), 10+i//2*(h+130); S.paste(im, (x, y)); d.rectangle((x, y+h, x+w-1, y+h+119), fill='#f3ebd9'); label(d, x+26, y+h+10, f'{title} {g+i+1}. {t}', F(46, 1), '#3a2415'); label(d, x+26, y+h+70, s, F(32), '#6b513a')
        S.save(f'{name}_{g//per+1}.png')
v = dict(yaw=32, el=28, pad=.98)
def o2(): return C.c2()
def o3(): return C.c3()
def o5(): return C.c5()
def o6(): return C.c6()
def o7(): return C.c7()
L = [('หมู่บ้านเหนือ', 'ย่านปั้นหม้อ เตาเผาสามลูก หม้อยักษ์หน้าหมู่บ้าน', n1, v), ('หมู่บ้านเลี้ยงช้าง', 'เพนียดไม้ซุง ช้างอาบน้ำ โรงช้าง', n2, v), ('ชานเมืองตะวันตก', 'ย่านทอผ้า ผ้าสีตากเต็มทาง ไร่ฝ้าย', n3, v), ('ชานเมืองตะวันออก', 'ตลาดน้ำ ลานนวดข้าว ระหัดลม ยุ้งใหญ่', n4, v), ('บ้านบาทหลวง', 'โบสถ์สีครีมหลังคาฟ้า โรงเรียน สวนสมุนไพร', n5, v), ('ท่าสำเภา', 'ย่านจีน ศาลเจ้า โคมแดง โกดัง สำเภา', n6, v), ('ด่านทหาร', 'ระเนียดไม้ซุง หอคอย ลานฝึก ธงใหญ่', n7, v), ('ลพบุรี', 'พระปรางค์สามยอด ลิง วังกำแพงขาว ทุ่งทานตะวัน', o2, v), ('บางสะพาน', 'ถ้ำทอง คนร่อนทอง หาดทราย', o3, v), ('หมู่บ้านญี่ปุ่น', 'เจดีย์ห้าชั้น ซากุระ ซุ้มประตูแดง', o5, v), ('หมู่บ้านฮอลันดา', 'ตึกอิฐแดง ท่าเรือ เรือกำปั่น', o6, v), ('หมู่บ้านโปรตุเกส', 'โบสถ์ขาว บ้านหลังคาส้ม', o7, v)]
if __name__ == '__main__':
    os.chdir(os.path.dirname(os.path.abspath(__file__)))
    if 'camp' in sys.argv: ss = 1 if 't' in sys.argv else 2; m = camp(); print(len(m)); render(m, 2200, 1400, 24, 34, ss=ss, pad=.98).save('tmp/camp.png' if ss == 1 else 'camp.png')
    elif 't' in sys.argv: sheet(L, 'towns', 'town_one', 'เมือง', 560)
    else: big(L, 'towns', 'เมือง')
