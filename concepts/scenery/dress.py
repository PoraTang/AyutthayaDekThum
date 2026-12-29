"""ของเสริมให้ของตกแต่งแต่ละชิ้นเข้าธีม: หลังคาไทย ผ้าปูลายทอง โคม ธง ขอบพื้น  ADD[เลข](m) เรียกหลังต่อชิ้นหลักเสร็จ"""
import math, random
import misc, misc2, small
from misc import V, M, ang, GOLD, RED, WOOD, TEAK, THATCH, CLAY, BAM, DARK, GRASS, WATER, WHITE, STONE, BRICK, EMB, FLA, ROPE, LV
G2, POST, NAVY, TILE, MOSS = 0xE8B23A, 0x7E1F1A, 0x24407A, 0xB8502C, 0x2F7A52
def dia(m, x, y, z, s=.6, c=RED): m.bc(x, y, z, s, s, .12, GOLD, (0, 0, 45)); m.bc(x, y, z-.06, s*.55, s*.55, .1, c, (0, 0, 45))
def cloth(m, x, z, w, y, c=0xA8231E, h=1.15):   # ผ้าปูหน้าโต๊ะ
    m.b(x, y-h, z, w, h, .14, c); m.b(x, y-h, z-.03, w+.06, .2, .16, GOLD); m.b(x, y-.16, z-.03, w+.06, .18, .16, GOLD); n = max(1, int(w/1.5)); [dia(m, x+(i-(n-1)/2)*w/n, y-h*.5, z-.1, .52, (NAVY, MOSS)[i % 2]) for i in range(n)]; k = int(w/.5); [m.bc(x+(i-(k-1)/2)*w/k, y-h-.08, z, .3, .3, .1, c if i % 2 else GOLD, (0, 0, 45)) for i in range(k)]
def lamp(m, x, y, z, k=1.):   # โคมแขวน
    m.b(x, y, z, .08, .6*k, .08, DARK); m.b(x, y-.2*k, z, 1.05*k, .2*k, 1.05*k, CLAY); m.b(x, y-1.05*k, z, .72*k, .85*k, .72*k, 0xFFC458); [m.b(x+a*.4*k, y-1.05*k, z+b*.4*k, .1*k, .85*k, .1*k, POST) for a in (-1, 1) for b in (-1, 1)]; m.b(x, y-1.2*k, z, .95*k, .18*k, .95*k, GOLD); m.b(x, y-1.75*k, z, .16*k, .55*k, .16*k, RED)
def shop(m, w, d, h, z=0, c=TILE, rh=3.2, thai=True, lamps=True, back=None):   # หลังคาร้าน
    for a in (-1, 1):
        for b in (-1, 1): m.b(a*w/2, 0, z+b*d/2, .5, h, .5, POST if thai else WOOD); thai and (m.b(a*w/2, h*.62, z+b*d/2, .58, .22, .58, GOLD), m.b(a*w/2, 0, z+b*d/2, .8, .5, .8, STONE))
    m.b(0, h-.3, z-d/2, w+.8, .4, .4, POST if thai else WOOD); m.b(0, h-.3, z+d/2, w+.8, .4, .4, POST if thai else WOOD)
    if back: m.b(0, .1, z+d/2+.05, w, h-.4, .2, back)
    if thai:
        with m.at(0, h, z, 90): m.thai(0, d+2.6, w+2.6, rh, c, GOLD)
        k = int((w+1)/.8); [m.bc((i-(k-1)/2)*.8, h-.42, z-d/2-.12, .46, .46, .1, (GOLD, 0xA8231E)[i % 2], (0, 0, 45)) for i in range(k)]
    else: m.roof(0, h, z, d+3, w+2.4, rh, THATCH, WOOD, None, .7, 90, 4)
    if lamps: [lamp(m, a*(w/2+.95), h-.5, z-d/2-.6, .95) for a in (-1, 1)]
def pennants(m, x, z, h=8, c=(0xA8231E, 0xF1E0B0)): m.rod((x, 0, z), (x, h, z), .28, BAM); m.ball(x, h+.2, z, .5, GOLD); m.b(x+.8, h-.5, z, 1.7, .2, .2, BAM); [m.b(x+.85, h-1.3-j*.8, z, 1.3-.0*j, .78, .1, c[j % 2]) for j in range(5)]; [m.b(x+.85, h-1.3-j*.8, z-.04, 1.36, .12, .12, GOLD) for j in range(5)]; dia(m, x+.85, h-5, z, .8)
def pots(m, P): [m.pot(x, z, k, 0, c) for x, z, k, c in P]
def bigpot(m, x, z, c=0x2E7A80, fl=0xF09AB8, k=1.): m.pot(x, z, k, 0, c); m.cy(x, .85*k, z, 1.96*k, .2*k, GOLD); [misc.lotus(m, x+u*.3*k, z+w*.3*k, 1.4*k, .75*k, fl, 1.6*k) for u, w in (ang(i, 3) for i in range(3))]
def smoke(m, x, y, z, n=4, *a, **k): [m.ball(x+.28*math.sin(i*1.7), y+i*.62, z+.15*math.cos(i*2.1), .42+.14*i, 0xF6EEDC, 1-.02*i) for i in range(n)]
def monkey(m, x, z, y=0, a=0, k=.9):   # ลิงแสม
    F, F2, S = 0x8E7454, 0x6E5840, 0xE3B08C
    with m.at(x, y, z, a, k*1.15):
        m.b(0, .1, .3, 1.15, .7, 1.1, F2); m.bar((0, .5, .35), (0, 1.75, -.05), 1.05, .95, F, over=.2); m.b(0, .7, -.42, .7, .9, .2, 0xD9C4A0); m.b(0, 1.7, -.15, 1.25, 1.1, 1.05, F); m.b(0, 2.72, -.1, .8, .24, .8, F2); m.b(0, 2.9, -.1, .3, .22, .4, F2)
        m.b(0, 1.86, -.7, .95, .76, .16, S); m.b(0, 1.82, -.86, .56, .36, .24, S, f=1.06); m.two(.22, 2.3, -.8, .17, .22, .08, 0x15100E); m.two(.2, 2.4, -.85, .06, .07, .05, WHITE); m.b(0, 2.58, -.74, .84, .12, .12, F2); m.b(0, 1.9, -1, .3, .07, .06, 0x7A3A30); m.two(.72, 2.0, -.1, .22, .46, .36, S)
        for q in (-1, 1): m.bar((q*.6, 1.5, -.1), (q*.72, .85, -.7), .34, .36, F, .96, .1); m.bar((q*.72, .85, -.7), (q*.3, 1.05, -1.15), .3, .3, F, 1, .1); m.b(q*.28, .95, -1.22, .3, .3, .26, S); m.bar((q*.5, .4, .2), (q*.75, .75, -.55), .46, .46, F, .92, .1); m.b(q*.72, 0, -.62, .4, .24, .75, S, f=.9)
        m.path([(0, .3, .8), (.2, .35, 1.6), (.5, 1.1, 2.1), (.35, 1.9, 1.95), (.1, 2.1, 1.6)], (.24, .22, .2, .18), F2)
small.smoke = smoke; misc2.monkey = monkey; misc.monkey = monkey
def a1(m): cloth(m, 0, -2.1, 10, 1.9); pennants(m, -8, 3.5, 9); bigpot(m, 7.4, 3.6, 0x8A4A2E, k=.9)
def a2(m): shop(m, 12, 6, 7.6, .6, thai=False); cloth(m, -4, -1.2, 3.6, 1.7, NAVY, .9); pots(m, ((6.6, -2.6, .8, 0x2E7A80),))
def a3(m): shop(m, 14.6, 6.4, 8.6, 0); cloth(m, 0, -3.9, 11, 1.8, MOSS)
def a4(m): shop(m, 14.6, 6.6, 8, .8, thai=False); dia(m, 0, 6.9, -2.75, 1.4)
def a5(m): m.roof(0, 8.9, 0, 4.4, 14, 2.2, THATCH, WOOD, None, .6, 90, 3); [m.b(x, 3, 0, .62, .22, .62, GOLD) for x in (-5, 5)]; bigpot(m, -6.6, 2.6, 0xA5542E, k=.9)
def a6(m): cloth(m, 0, -2.95, 10, 1.85); m.b(0, 7.6, 1.4, 13, .2, .7, GOLD); [lamp(m, x, 7.2, .8, .95) for x in (-6.8, 6.8)]; dia(m, 0, 8.2, 1.3, 1.5); [m.bar((q*.7, 7.8, 1.4), (q*2.6, 8.8, 1.4), .4, .3, GOLD) for q in (-1, 1)]
def a7(m): bigpot(m, 1.2, 4.2, 0x8A4A2E, k=1)
def a9(m): m.roof(-3.2, 8.4, .4, 9, 9.6, 3.4, THATCH, WOOD, None, .7, 90, 4); [m.b(-3.2+a*4.2, 0, .4+b*3.6, .5, 8.4, .5, WOOD) for a in (-1, 1) for b in (-1, 1)]
def a11(m): m.roof(-2.4, 5.6, 2.6, 7, 12, 2.4, THATCH, WOOD, None, .7, 90, 3); [m.b(x, 0, .1, .45, 5.6, .45, WOOD) for x in (-7.6, 2.8)]; [m.b(x, 0, 5.2, .45, 5.6, .45, WOOD) for x in (-7.6, 2.8)]
def a15(m): [misc.lotus(m, x, z, 2, .95, c, -.4) for x, z, c in ((-6.5, -4, 0xF09AB8), (5.6, 4.4, 0xF6E0E8), (-7, 3, 0xF09AB8))]
def a17(m): [pennants(m, x, 4.6, 8.4, c) for x, c in ((-7.6, (0xA8231E, 0xF1E0B0)), (6.4, (NAVY, 0xF1E0B0)))]
def a18(m): [dia(m, x, 1.0, -2.4, .9) for x in ()]; bigpot(m, 0, -3.6, 0x2E7A80, k=1)
def a19(m): [bigpot(m, x, 5, 0xA5542E, k=.9) for x in (-7.6, 7.6)]
def a21(m):   # จอสว่าง กับตัวหนังทรงเครื่องสองตัว
    S_ = 0x24140C; m[:] = [p for p in m if tuple(int(v) for v in p[4]) != (0x2A, 0x18, 0x10)]; m.b(0, 2.05, 2.5, 14.4, 6.9, .1, 0xE0A048)
    for q, x in ((1, 3.5), (-1, -3.5)):
        P = lambda u, y: (x-q*u, y, 2.4); L = lambda a, b, w: m.bar(P(*a), P(*b), w*1.5 if w > .2 else w*1.2, .1, S_)
        L((0, 4.5), (0, 6.0), 1.0); L((0, 4.3), (0, 4.8), 1.25); L((-.75, 6.15), (.75, 5.95), .34); L((0, 6), (.1, 6.9), .72); L((.3, 6.4), (.62, 6.35), .24); [L((.1-.04*i, 6.9+.42*i), (.1-.04*i, 7.4+.42*i), .8-.2*i) for i in range(4)]
        L((.2, 4.4), (1.25, 4.1), .62); L((1.25, 4.2), (1.15, 2.9), .46); L((1.0, 2.85), (1.75, 3.0), .26); L((-.2, 4.4), (-1.15, 4.0), .62); L((-1.15, 4.1), (-1.5, 2.9), .46); L((-1.3, 2.85), (-2.0, 2.95), .26)
        L((.4, 5.8), (1.2, 6.3), .36); L((1.2, 6.3), (1.9, 5.8), .3); L((-.4, 5.8), (-1.2, 5.4), .36); L((-1.2, 5.4), (-1.5, 6.4), .3); L((1.9, 4.6), (2.05, 7.6), .15) if q > 0 else (L((1.75, 5.4), (2.2, 5.9), .16), L((2.2, 5.9), (2.0, 7.4), .16), L((1.75, 5.4), (1.4, 4.4), .16)); L((-.5, 4.6), (-1.6, 5.1), .22); L((-1.6, 5.1), (-1.8, 5.7), .16); [m.bc(x-q*u, y, 2.32, .2, .2, .06, 0xE0A048, (0, 0, 45)) for u, y in ((0, 5.6), (0, 5.1), (0, 4.6), (.1, 7.1))]
    [m.b(x, 9, 2.4, .9, .5, .9, GOLD) for x in (-6.4, 6.4)]
def b1(m): shop(m, 13, 6.6, 8, .4, thai=False); dia(m, 0, 7.1, -3, 1.3, FLA); cloth(m, 6, -1.4, 3.8, 1.8, NAVY, .9)
def b2(m): small.basket if 0 else pots(m, ((6.6, -4, .8, CLAY),))
def b3(m): cloth(m, 0, -3.2, 13, 1.9, 0x7A3A8A); [m.bc(-6.2+i*.95, 7.0, -4.35, .5, .5, .1, (GOLD, 0xA8231E)[i % 2], (0, 0, 45)) for i in range(14)]; [lamp(m, x, 6.9, -4.6, .9) for x in (-6.9, 6.9)]; [m.b(x, 4.4, z, .5, .2, .5, GOLD) for x in (-6.6, 6.6) for z in (2.4, -3.4)]
def b4(m): shop(m, 13.4, 7, 10.6, .4, MOSS, 3); cloth(m, .8, -2.7, 7, 2, MOSS)
def b5(m): m.b(0, 10.7, 2, 14, .3, 2.4, GOLD); m.F.append(m.F[-1]); m.F.pop(); cloth(m, 0, -3.9, 6, 1.6); [m.b(x, y, 1.1, .6, .24, .6, GOLD) for x in (-6.4, 6.4) for y in (1.9, 5.9)]; roofx(m, 0, 11, 2, 4.4, 14, 2.8)
def roofx(m, x, y, z, d, w, h, c=TILE):
    with m.at(x, y, z, 90): m.thai(0, d, w, h, c, GOLD)
def b6(m): m.roof(0, 9.7, 3, 4.4, 17.4, 2.2, THATCH, WOOD, None, .6, 90, 3)
def b7(m): m.roof(-3.4, 7.4, .4, 8, 8.6, 2.8, THATCH, WOOD, None, .7, 90, 4); [m.b(-3.4+a*3.7, 0, .4+b*3.1, .45, 7.4, .45, WOOD) for a in (-1, 1) for b in (-1, 1)]
def b10(m): [dia(m, x, 1.2, -4.25, .9, c) for x, c in ((-5.4, 0x24408A), (-1.2, 0xB3201C), (3, 0xE0A020))]; [m.ball(x, 8.9, 3, .6, GOLD) for x in (-8, 0, 8)]
def b11(m): m.roof(0, 7.2, 1.6, 8, 11.6, 2.8, THATCH, WOOD, None, .7, 90, 4); [m.b(a*5, 0, 1.6+b*2.9, .45, 7.2, .45, WOOD) for a in (-1, 1) for b in (-1, 1)]
def b15(m): cloth(m, 0, -1.25, 9, 2.6, MOSS); shop(m, 11.6, 5.4, 8.2, 1.4, thai=False, lamps=False)
def b16(m): [m.b(0, y, 0, 1.2, .3, 1.2, GOLD) for y in (2, 4.4, 6.4)]; [m.bar((a*.4, 4.8, 0), (a*2.2, 7, 0), .35, .35, POST) for a in (-1, 1)]
def b17(m): [pennants(m, x, 5.6, 8, c) for x, c in ((-7.8, (0xA8231E, 0xF1E0B0)), (7, (NAVY, 0xF1E0B0)))]
def b18(m): cloth(m, 0, -4.62, 14, 1.6, 0xA8231E, 1.4); [lamp(m, a*6.5, 7.9, 1+b*5-.0, .01) for a in () for b in ()]
def b19(m): [bigpot(m, x, -4.4, 0xA5542E, k=.9) for x in (-7.6, 7.6)]
def b20(m): [m.b(-7.2+i*4.8, 1.0, -1.3, 4, .3, .3, GOLD) for i in range(4)]; [bigpot(m, x, -4, 0x2E7A80, k=.7) for x in (-7.2, 7.2)]; m.roof(0, 9.6, 2.4, 7, 22, 2.8, TILE, GOLD, None, .7, 90, 3); [m.b(-9.6+i*4.8, 0, -1.6, .5, 9.6, .5, POST) for i in ()]; [m.b(x, 7.5, 3.4, .6, 2.1, .6, POST) for x in (-9, -4.8, 0, 4.8, 9)]
def b22(m): d = V(7.4, 8.4, .8); d = d/np.linalg.norm(d); h = V(3.8, 12.6, 1)+d*2.4; m.b(*(h+V(0, -.2, 0)), 2.2, 1.9, 1.9, MOSS, (0, 0, 40)); m.bar(tuple(h+d*.6), tuple(h+d*2.6), 1.1, 1.3, MOSS, 1.05); m.bar(tuple(h+d*.8-V(-.4, .6, 0)), tuple(h+d*2.2-V(-.7, .7, 0)), .35, 1.1, RED); [m.bc(*(h+d*.7+V(-.35, .8, q*.85)), .5, .5, .16, 0xFFC23A) for q in (-1, 1)]; [m.path([tuple(h+V(-.6, .6, q*.5)), tuple(h+V(-1.6, 1.7, q*.6)), tuple(h+V(-1.3, 3-abs(q), q*.6))], (.5, .3), GOLD) for q in (-1, 0, 1)]
import numpy as np
ADD = {1: a1, 2: a2, 3: a3, 4: a4, 5: a5, 6: a6, 7: a7, 9: a9, 11: a11, 15: a15, 17: a17, 18: a18, 19: a19, 21: a21, 25: b1, 26: b2, 27: b3, 28: b4, 29: b5, 30: b6, 31: b7, 34: b10, 35: b11, 39: b15, 40: b16, 41: b17, 42: b18, 43: b19, 44: b20, 46: b22}
def edge(m, i):
    """ตัดพื้นว่างให้พอดีของ แล้วใส่ขอบหินหรือกอหญ้าตามชนิดพื้น"""
    pads = [j for j, (q, c, s, R, col) in enumerate(m) if max(s[0], s[2]) > 9 and c[1]+s[1]/2 < .15 and c[1]-s[1]/2 < -.6]; rest = [p for j, p in enumerate(m) if j not in pads and p[1][1] < 9 and max(p[2][0], p[2][2]) < 9]
    if len(pads) not in (1, 2) or not rest or any(m[j][4][2] > m[j][4][0]+10 for j in pads): return m      # มีน้ำ ไม่ตัด
    L = np.array([np.r_[c-np.abs(R)@s/2, c+np.abs(R)@s/2] for q, c, s, R, col in rest]); x0, z0, x1, z1 = L[:, 0].min()-.9, L[:, 2].min()-.9, L[:, 3].max()+.9, L[:, 5].max()+.7
    for j in pads: q, c, s, R, col = m[j]; a0, a1, b0, b1 = max(x0, c[0]-s[0]/2), min(x1, c[0]+s[0]/2), max(z0, c[2]-s[2]/2), min(z1, c[2]+s[2]/2); m[j] = (q, V((a0+a1)/2, c[1], (b0+b1)/2), V(a1-a0, s[1], b1-b0), R, col); P = (a0, a1, b0, b1, col)
    a0, a1, b0, b1, col = P; top = m[pads[0]][4]; r = random.Random(i); green = top[1] > top[0]
    for t in range(int((a1-a0)*2+(b1-b0)*2)):
        u = r.random(); x, z = ((a0+.4+u*(a1-a0-.8), b0+.35) if t % 2 else (a1-.35, b0+.4+u*(b1-b0-.8)))
        if green: r.random() < .5 and [m.b(x+(k-1)*.22, 0, z, .2, r.uniform(.6, 1.3), .2, 0x5E9440, (0, 0, (k-1)*-14)) for k in range(3)]
        elif r.random() < .3: m.b(x, 0, z, r.uniform(.3, .7), r.uniform(.15, .4), r.uniform(.3, .6), 0xA89A84, (0, r.uniform(0, 90), 0), r.uniform(.85, 1.1))
    return m
