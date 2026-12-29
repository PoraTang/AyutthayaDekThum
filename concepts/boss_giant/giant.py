"""ยักษ์ถ้ำนาคา 6 แบบ ขนาด และสกิล (ภาพให้เลือก ยังไม่อยู่ในเกม)   python giant.py f1..f6 b1..b6 size k1..k6"""
import os, sys
_Y = os.path.dirname(os.path.abspath(__file__)); [sys.path.insert(0, os.path.join(_Y, '..', d)) for d in ('boss_general', 'boss_spirit')]
from spirit import *
from general import *
from spirit import chadaT, skull, GN, GN2, RD, chain
EM, EM2, AQ = 0x3CF0A0, 0x1E9A66, 0x4AC8FF
def yhead(m, sk, dk, eye=0xFFC23A, y=4.0, k=1.12, lip=0x8A1E24, ear=GOLD, yaw=0, tilt=0):
    """หน้ายักษ์: ตาโปน คิ้วลุก จมูกบาน ปากแสยะ เขี้ยวโง้ง"""
    with m.at(0, y, 0, yaw, k, tilt):
        m.b(0, 0, 0, 1.5, 1.35, 1.35, sk); m.b(0, -.12, -.2, 1.34, .5, 1.2, sk, f=.94)
        for q in (-1, 1):
            m.ball(q*.38, .86, -.62, .52, 0xFFFFFF); m.ball(q*.38, .85, -.8, .3, eye, 1.2); m.bc(q*.38, .85, -.94, .1, .16, .04, 0x140E10); m.path([(q*.08, 1.02, -.78), (q*.5, 1.2, -.76), (q*.82, 1.5, -.6)], (.24, .16), dk); m.bc(q*.52, .46, -.68, .36, .3, .2, sk, f=1.07)
            m.path([(q*.44, .02, -.74), (q*.6, .36, -.95), (q*.56, .74, -.98)], (.2, .13), 0xFFF6E0); m.path([(q*.74, .5, .05), (q*1.05, .8, .1), (q*1.2, 1.25, .15)], (.36, .22), sk, (.95, .95)); m.ball(q*.92, .24, 0, .32, ear)
        m.b(0, .48, -.78, .5, .3, .3, sk, f=1.05); m.two(.16, .5, -.94, .12, .12, .04, 0x140E10); m.b(0, .02, -.7, 1.12, .34, .16, lip); m.b(0, .08, -.76, .94, .2, .1, 0x1A0A0C); [m.b(-.36+.18*i, .19, -.8, .13, .11, .06, 0xFFF6E0) for i in range(5)]; [m.b(-.27+.18*i, .06, -.8, .12, .09, .06, 0xFFF6E0) for i in range(4)]
def club(c=0x7A2A22, L=5.2, g=GOLD, gl=None):
    def f(m): m.cy(0, -1.6, 0, .34, 2.6, 0x3A2418); m.cy(0, -1.8, 0, .6, .36, g); m.cy(0, .5, 0, .8, .3, g); n = 6; [m.cy(0, .8+L*.8/n*i, 0, .72+.13*i, L*.8/n+.02, c, 1-.08*(i % 2)) for i in range(n)]; [m.cy(0, .8+L*.8*t, 0, .86+.72*t, .2, g) for t in (.3, .62, .96)]; m.cy(0, .9+L*.8, 0, 1.0, .4, g); m.cy(0, 1.3+L*.8, 0, .4, .5, g); [m.ball(.68*math.cos(a), .8+L*.8*.8, .68*math.sin(a), .3, gl or 0xD8382E, 1.2 if gl else 1) for a in np.arange(0, 6.2, 1.05)]
    return f
def nagah(m, h, c=EM2, b=0xE0C26A, gl=EM, bend=1.0, w=1.):
    """พญานาคชูคอ หันหน้าไปทาง -z"""
    P = [(0, -.4, .6), (0, h*.35, 1.0*bend), (0, h*.7, .6*bend), (0, h*.95, -.2)]; W = (1.25*w, 1.1*w, .95*w); m.path(P, W, c, (1, .92)); [m.bar(V(*p)+V(0, 0, -.5*W[i]), V(*q)+V(0, 0, -.5*W[i]), W[i]*.7, .2, b) for i, (p, q) in enumerate(zip(P, P[1:]))]
    with m.at(0, h, -.5, 0, w): m.b(0, -.1, 0, 1.2, .8, 1.3, c); m.b(0, .1, -1.0, .95, .42, 1.0, c, f=1.06); m.b(0, -.32, -.85, .85, .22, 1.2, b, (16, 0, 0)); m.b(0, -.1, -.95, .8, .2, .9, 0x8A1E24); [m.b(q*.34, -.12, -1.4, .12, .32, .12, 0xFFF6E0) for q in (-1, 1)]; m.two(.42, .52, -.58, .24, .24, .2, gl, f=1.2); m.path([(0, .7, -.5), (0, 1.5, -.1), (0, 2.3, -.4)], (.5, .3), GOLD); [m.path([(q*.5, .5, .1), (q*1.0, 1.0, .4), (q*.95, 1.7, .3)], (.34, .2), GOLD) for q in (-1, 1)]; m.path([(0, .3, -1.4), (0, .75, -1.7)], (.2,), GOLD)
def arm(m, q, a, h, sk, A, T, w=.95):
    el, hn = ik(a, h, 1.25, 1.25, (q, -.5, .5)); limb(m, a, el, w, w, sk); limb(m, el, hn, w*.92, w*.92, sk, .95, .1); limb(m, lerp(el, hn, .2), lerp(el, hn, .75), w*1.1, w*1.12, A); limb(m, lerp(el, hn, .55), lerp(el, hn, .66), w*1.18, w*1.2, T); m.bc(*hn, w, w*.9, w*.9, sk, f=1.05); return tuple(hn)
def y1(wpn=(0, -8), hd=True, eye=0xFFC23A, **kw):   # ยักษ์ทวารบาล
    A, T, C = 0x2E8A5A, GOLD, 0x9C1F2A; sk = 0x4FA66A; m, H = gen(A, T, C, sk, 1.5, em=EM, eg=1.2, clk=0x1E5A46, **kw)
    if hd: yhead(m, sk, 0x1E4A2E, eye); chadaT(m, GOLD, EM, 4.35, 1.08, 5)
    if wpn:
        with hold(m, H['R'], *wpn, 0, 1.1): club(0x9C1F2A, gl=EM)(m)
    return m
def y2():   # ยักษ์หกกร
    A, T, C = 0x4A2A6A, GOLD, 0x2A1E3E; sk = 0x7A5AB0; m, H = gen(A, T, C, sk, 1.45, em=0xFF4AC8, eg=1.2, clk=0x2A1E3E, wings=False, R=(2.8, 2.0, -1.3), L=(-2.8, 2.0, -1.3)); X = []
    for q in (-1, 1): X += [arm(m, q, (q*1.7, 3.5, .1), (q*3.9, 3.6, -.5), sk, A, T), arm(m, q, (q*1.5, 3.8, .2), (q*3.0, 5.6, -.2), sk, A, T)]; m.b(q*1.9, 3.75, 0, 1.3, .4, 1.4, A, (0, 0, -q*14)); m.b(q*1.9, 4.1, 0, 1.1, .16, 1.2, T, (0, 0, -q*14))
    yhead(m, sk, 0x2A1440, 0xFF5AB4); [m.at(0, 0, 0) and None for _ in ()]
    for q in (-1, 1):
        with m.at(q*.72, 4.3, .12, -q*62, .62): yhead(m, sk, 0x2A1440, 0xFF5AB4, 0, 1.0)
    chadaT(m, GOLD, 0xFF4AC8, 4.35, 1.08, 6)
    with hold(m, H['R'], -20, -8, 0, .8): club(0x4A2A6A, 4.4, gl=0xFF4AC8)(m)
    with hold(m, H['L'], -20, 8): sword(m, 3.6, GOLD, DARK, .5, 0xDDE3E8, .4)
    with hold(m, X[0], 0, 14): spear(m, 3.2, 2.4)
    with hold(m, X[2], 0, -14): trident(m)
    with hold(m, X[1], 0, 10): sword(m, 3.4, GOLD, DARK, .5, 0xDDE3E8, .4)
    x, y, z = X[3]; circ(m, x, y+1.2, z, 1.1, GOLD, .34, 18, pitch=90); [m.bc(x+1.45*math.cos(a), y+1.2+1.45*math.sin(a), z, .34, .34, .16, 0xFF4AC8, (0, 0, 45), 1.2) for a in np.arange(0, 6.2, .785)]; return m
def y3():   # ยักษ์นาคราช ครึ่งงู
    A, T, C = 0x1E6A7A, GOLD, 0x123E4A; sk = 0x3E9AA0; m, H = gen(A, T, C, sk, 1.45, em=AQ, eg=1.2, clk=0x123E4A, skirt=False); k = [q for q in m if q[1][1] > 1.95 and not (q[1][2] > .8)]; m[:] = k
    P = [(0, 2.3, 0), (0, 1.5, .5), (.9, .85, 1.3), (2.3, .75, .9), (2.7, .7, -.5), (1.6, .65, -1.7), (-.2, .62, -2.0), (-1.9, .6, -1.5), (-2.9, .55, 0), (-2.6, .5, 1.6), (-1.0, .45, 2.6), (.9, .4, 2.9), (2.6, .5, 2.9), (3.6, 1.1, 2.7), (4.0, 1.9, 2.5)]; W = (2.3, 2.0, 1.75, 1.7, 1.65, 1.6, 1.5, 1.4, 1.3, 1.15, .95, .75, .55, .34); [limb(m, p, q, w, w*.86, sk if i % 2 else A, over=.3) for i, (p, q, w) in enumerate(zip(P, P[1:], W))]
    [m.bc(*(V(*lerp(P[i], P[i+1], .5))+V(0, W[i]*.46, 0)), .3, .4, .3, GOLD, (0, 45, 0)) for i in range(2, 12)]; m.b(0, 1.9, 0, 3.1, .45, 1.5, GOLD); m.bc(0, 2.1, -.82, .7, .7, .14, AQ, (0, 0, 45), 1.2)
    m.bc(0, 5.2, .95, 3.4, 3.2, .4, A); m.bc(0, 5.3, .76, 2.7, 2.6, .1, 0xE0C26A)
    for a in (-58, -29, 0, 29, 58):   # แผงนาคห้าเศียร
        with m.at(1.9*math.sin(math.radians(a)), 5.2+1.6*math.cos(math.radians(a)), .95, 0, .62, 0, -a): nagah(m, 1.7, A, 0xE0C26A, AQ, .3)
    yhead(m, sk, 0x0E3A40, AQ); m.cy(0, 5.4, 0, 1.7, .3, GOLD); m.bc(0, 5.6, -.8, .6, .7, .14, GOLD, (0, 0, 45))
    with hold(m, H['R'], 0, -8, 0, 1.15): trident(m)
    x, y, z = H['L']; orb(m, x, y+.9, z-.5, 1.3, AQ); return m
def y4():   # ยักษ์ศิลา
    s, d = 0x6E766E, 0x545C56; m = M(); r = random.Random(4)
    for q, z in ((1, -.4), (-1, .4)): m.bc(q*1.1, .5, z, 1.5, 1.1, 1.9, d, (0, q*8, 0)); m.bc(q*1.0, 1.5, z*.5, 1.3, 1.2, 1.4, s, (0, -q*6, 4)); m.bc(q*1.1, 1.0, z-.5, .5, .1, 1.2, EM, (0, 0, q*20), 1.2)
    m.bc(0, 2.4, 0, 2.8, 1.0, 1.7, d); m.bc(0, 3.6, .1, 4.0, 1.9, 2.2, s, (4, 0, 0)); m.bc(0, 4.5, .3, 3.0, .7, 1.8, d); m.bc(0, 3.6, -1.05, 1.1, 1.1, .4, EM, (0, 0, 45), 1.2); m.bc(0, 3.6, -1.25, .6, .6, .2, 0xFFFFFF, (0, 0, 45), 1.2)
    [bolt(m, a, b, EM, 4, .16, .14, i) for i, (a, b) in enumerate((((-.6, 3.8, -1.06), (-1.8, 4.3, -1.0)), ((.6, 3.8, -1.06), (1.8, 4.2, -1.0)), ((-.5, 3.2, -1.05), (-1.4, 2.8, -1.0)), ((.5, 3.2, -1.05), (1.3, 2.7, -1.0))))]
    for q, h in ((1, (3.6, 1.5, -1.3)), (-1, (-3.5, 2.2, -1.9))):
        m.bc(q*2.4, 4.3, 0, 1.7, 1.5, 1.8, d, (0, 0, -q*12)); el = V(q*3.2, 2.9, 0); limb(m, (q*2.5, 4.0, 0), el, 1.1, 1.2, s); limb(m, el, h, 1.3, 1.4, d, 1, .1); m.bc(*h, 1.9, 1.8, 1.9, s, (10, q*12, 0)); [m.bc(h[0]-.6+.4*i, h[1]-.2, h[2]-1.0, .34, .7, .3, d) for i in range(4)]; [m.path([(q*(2.1+.6*i), 4.9, .2), (q*(2.3+.7*i), 6.0-.4*i, .1)], (.5,), EM, (1.2, 1.2)) or m.bc(q*(2.3+.7*i), 6.1-.4*i, .1, .26, .5, .26, EM, (0, 45, 0), 1.2) for i in range(2)]; m.bc(q*2.4, 5.05, .2, 1.5, .2, 1.5, 0x4E8A4A)
    yhead(m, 0x7E867E, d, EM, 4.7, 1.1, 0x3A403C, EM); m.b(0, 6.15, .05, 1.8, .4, 1.6, d); [m.path([(x, 6.4, 0), (x*1.4, 6.4+h, .1)], (.44,), s) for x, h in ((-.7, .9), (0, 1.5), (.7, .9))]; m.bc(0, 6.4, -.8, .5, .5, .2, EM, (0, 0, 45), 1.2); [m.bc(r.uniform(-1.8, 1.8), 4.6, r.uniform(-.4, 1.0), .8, .16, .7, 0x4E8A4A) for _ in range(5)]; return m
def y5():   # ยักษ์อสูรบาดาล เกราะดำเปลวเขียว
    A, T, C = 0x22262A, 0x2E8A6A, 0x10241E; sk = 0x2E3A3C; m, H = gen(A, T, C, sk, 1.55, em=EM, eg=1.2, clk=0x0E2A22, boot=0x14181A); yhead(m, sk, EM, EM, lip=0x1E9A66, ear=EM)
    [m.path([(q*.75, 5.2, 0), (q*1.7, 5.5, -.1), (q*2.3, 6.5, -.3), (q*1.9, 7.6, -.8)], (.7, .54, .32), 0x3A4448) for q in (-1, 1)]; [m.path([(x*.7, 5.4, z), (x*1.0, 5.4+h*.55, z+.2), (x*.7, 5.4+h, z+.1)], (.5, .3), c, (1.2, 1.2)) for x, z, h, c in ((-.7, .1, 1.2, EM2), (.7, .1, 1.2, EM2), (-.35, .2, 1.8, EM), (.35, .2, 1.8, EM), (0, .1, 2.4, 0xBFFFE0))]
    [bolt(m, (q*.7, 3.1, -.76), (q*1.5, 2.4, -.7), EM, 4, .14, .14, q+2) for q in (-1, 1)]; [m.path([(q*(1.9+.5*i), 4.1, .1), (q*(2.3+.6*i), 5.4-.3*i, 0)], (.4,), EM, (1.2, 1.2)) for q in (-1, 1) for i in range(2)]
    def ax(m): m.cy(0, -2.0, 0, .34, 6.4, 0x1A1E20); [m.cy(0, y, 0, .5, .2, 0x2E8A6A) for y in (-2, 0, 2)]; [(m.bc(0, 3.6, q*1.0, .3, 1.5, 1.4, 0x3A4448), m.bc(0, 3.6, q*1.8, .24, 2.5, .5, 0x3A4448), m.bc(0, 3.6, q*2.1, .14, 2.9, .2, EM, f=1.2)) for q in (-1, 1)]; m.b(0, 4.3, 0, .3, 1.2, .5, EM, f=1.2)
    with hold(m, H['R'], 0, -8): ax(m)
    return m
def y6():   # ยักษ์กินคน พุงโต
    sk = 0xB0604A; dk = 0x5A2A20; m = M(); H = fig(m, sk, ('chong', 0x6A4A2A, BONE), None, 0, w=1.7, fr=(1.2, -.5), fl=(-1.2, .5), R=(3.0, 2.3, -1.1), L=(-3.0, 2.5, -1.2), hr=(1, -.4, .4), hl=(-1, -.4, .4)); m.ball(0, 2.7, -.62, 2.75, sk, 1.03); m.ball(0, 2.35, -1.95, .24, dk); m.b(0, 1.7, 0, 3.5, .5, 1.9, 0x6A4A2A); m.b(0, .5, -1.05, 1.5, 1.4, .2, 0x7A5A34); [m.bc(x, 1.95, -1.3+.12*abs(x), .55, .55, .4, BONE) or [m.bc(x+q*.13, 1.98, -1.52+.12*abs(x), .13, .15, .05, 0x140E10) for q in (-1, 1)] for x in (-1.1, 0, 1.1)]
    for i in range(9): a = -1.2+.3*i; m.b(1.35*math.sin(a), 3.75-.65*math.cos(a), -.55-.95*math.cos(a), .2, .5, .2, 0xFFF6E0, (0, 0, a*20))
    for q in (-1, 1): m.bc(q*1.95, 3.7, 0, 1.4, 1.0, 1.5, sk, (0, 0, -q*14), 1.03); m.b(q*1.95, 4.0, 0, 1.5, .3, 1.5, 0x6A4A2A, (0, 0, -q*14)); [m.path([(q*(1.7+.5*i), 4.3, 0), (q*(1.95+.6*i), 5.1-.2*i, 0)], (.34,), BONE) for i in range(2)]
    for s in 'RL': el, hn = H['e'+s]; limb(m, lerp(el, hn, .3), lerp(el, hn, .8), 1.25, 1.28, 0x6A4A2A)
    yhead(m, sk, dk, 0xFFE05A, 3.95, 1.28); [m.path([(x*.7, 5.6, .1), (x*1.1, 6.4, .3), (x*1.5, 6.9, .7)], (.6, .4), 0x2A1814) for x in (-.8, -.4, 0, .4, .8)]; [m.path([(q*.7, 5.4, -.2), (q*1.2, 6.0, -.4), (q*1.1, 6.7, -.8)], (.4, .26), BONE) for q in (-1, 1)]
    with hold(m, H['R'], 0, -10): m.cy(0, -1.6, 0, .6, 3, 0x5A3A24); m.cy(0, 1.2, 0, 1.1, 2, 0x6A4630); m.cy(0, 3.1, 0, 1.5, 2.4, 0x5A3A24); [m.bc(.9*math.cos(a), 3.6+.6*(i % 3), .9*math.sin(a), .7, .24, .24, BONE, (0, -math.degrees(a), 0)) for i, a in enumerate(np.arange(0, 6.2, .7))]; m.cy(0, 2.4, 0, 1.3, .4, ROPE)
    return m
VY = [y1, y2, y3, y4, y5, y6]; CC = (.92, .98, .98)
def one_(a):
    k, i = a[0], a[1:]
    if a == 'size':
        m = M(); m.b(-3, -.6, 0, 92, .6, 14, 0x5E6A68); [add(m, y1(), x, 1, 0, s) for x, s in ((34, 1.55), (18, 2.3), (-3, 2.8), (-31, 3.6))]; [add(m, player(), x, -4, 0) for x in (41, 26.5, 8, -16)]; return shot(m, 2600, 930, -6, 5, CC, 2, .98)
    if k in 'fb': i = int(i)-1; m = M(); m.cy(0, -.8, 0, 11.5, .8, 0x4E5A58); circ(m, 0, .06, 0, 5.2, (EM, 0xFF4AC8, AQ, EM, EM, 0xFFB040)[i], .16, 40); add(m, VY[i](), 0, 0, 0, 1.3); return shot(m, *((760, 860, -24, 6) if k == 'f' else (540, 860, 155, 8)), CC, 2, .95)
    return shot(globals()['k'+i](), 1000, 720, -12, 20, (.68, .82, .84), 2, 1.42)
# ---- สกิล ----
SY = 2.3
def crystal(m, x, z, h, c=EM, k=1.): [limb(m, (x+a*k, -.3, z+b*k), (x+a*2.2*k, h*q, z+b*2.0*k), .8*k*q, .8*k*q, c, 1.2) for a, b, q in ((0, 0, 1), (.6, .2, .65), (-.6, -.1, .72), (.1, -.6, .45))]
def cave(seed, W=54, D=36, back=True):
    m = M(); ground(m, W, D, 0x4E5E5C, 0x26302E, seed, 0x425250); r = random.Random(seed)
    for i in range(14):
        x = -26+4*i
        if back or abs(x) > 15: h = r.uniform(8, 13)+(abs(x) > 14)*3; m.b(x, 0, 16.5+r.uniform(-.6, 1), 4.6, h, 3.4, 0x34403E, (0, r.uniform(-10, 10), 0), r.uniform(.85, 1.05)); m.b(x+r.uniform(-1, 1), h, 17, 2.6, r.uniform(1, 2.6), 2.2, 0x34403E, (0, 20, 0), .9)
    for x, z, h in ((-23, 11, 4.6), (23, 10, 5.2), (-24, 0, 3), (24.5, -2, 2.8)): crystal(m, x, z, h)
    if back: [put(m, lambda: _nag(9), x, 12.5, 1, 0, 0) for x in (-15, 15)]
    return m
def _nag(h): n = M(); n.b(0, 0, .5, 3, .9, 3, 0x5A6662); nagah(n, h, 0x5E7068, 0x7E8A78, EM, 1.1); return n
def Y_(m, x, z, yaw, y=0, k=SY, **kw): add(m, y1(**kw), x, z, yaw, k, y)
def k1():   # กระบองถล่มถ้ำ
    m = cave(61); Y_(m, 0, 8.5, 0, R=(1.5, 2.2, -2.3), L=(-.7, 2.6, -2.2), fr=(1.2, -1.3), fl=(-1.2, .9), wpn=(-96, 0)); [bolt(m, (0, .14, -4), (17*math.cos(a), .14, -4+8*math.sin(a)), EM, 7, .6, .34, i) for i, a in enumerate(np.linspace(math.pi, 2*math.pi, 7))]; burst(m, 0, .6, -4.5, 4, 0xC8D0B8, 18, 3, .6, .5); r = random.Random(3)
    for x, z, y in ((-15, -3, 4), (-9, -9, 9), (9, -9.5, 2.4), (15, -2, 7), (-19, -9, 1), (19.5, -8, 9.6)): circ(m, x, .16, z, 2.6, CR, .3, 26); m.cy(x, .03, z, 5, .05, 0x7A2E2A); [m.cy(x, y+1.5*i, z, .7+.75*i, 1.55, 0x5E6A66, 1-.07*(i % 2)) for i in range(4)]
    P_(m, 4.5, -11, 165, fr=(.9, -1.1), fl=(-.9, 1.1)); P_(m, -14, -9.5, -140); return m
def k2():   # คว้าแล้วขว้าง
    m = cave(62); Y_(m, 3, 7, 12, L=(-2.4, 4.7, -1.5), wpn=(-10, -10)); hx, hy, hz = -5.0, 11.2, 3.2
    add(m, player(R=(2.0, 4.6, -.4), L=(-2.0, 4.4, -.4), fr=(1.0, -.9), fl=(-1.0, .6)), hx+.4, hz-1.2, 20, 1.05, hy-3.0); P = [V(hx-1, hy+.5, hz)+(V(-19, .5, -6)-V(hx-1, hy+.5, hz))*t+V(0, 9*t*(1-t), 0) for t in np.linspace(.12, .96, 9)]; [m.bar(p, p+(q-p)*.6, .4, .3, WH, 1.2) for p, q in zip(P, P[1:])]; circ(m, -19, .16, -6, 3, CR, .34, 28)
    P_(m, 3.4, -6.5, 175, R=(1.6, 4.2, -1.2)); slash(m, 3, 4.6, -4, 2.8, WH, 20, 0, 50, 10, 170, .7); P_(m, 12, -6, 150); return m
def k3():   # น้ำบาดาลท่วมถ้ำ
    m = cave(63); m.b(0, .02, -2, 53.4, 1.5, 31, 0x2A86A8, f=1.0); [m.b(random.Random(i).uniform(-22, 22), 1.5, random.Random(i+40).uniform(-15, 8), 3.4, .08, .3, 0xBFF0FF, f=1.1) for i in range(26)]; Y_(m, 0, 9, 0, R=(2.5, 4.6, -.8), L=(-2.5, 4.6, -.8), wpn=(6, -12)); [circ(m, 0, 1.6, 9, r_, 0xBFF0FF, .2, 40) for r_ in (6.5, 9)]
    for x, z, k in ((12, -4, 1.1), (-3, -7.5, 1.0), (-14, -2, 1.15)): m.cy(x, 0, z, 7*k, 2.2, 0x66726C); m.cy(x, 2.2, z, 6*k, .9, 0x76827A); circ(m, x, 3.2, z, 2.8*k, CY, .22, 30)
    P_(m, 12, -4, 170, y=3.1); P_(m, -14, -2, 190, y=3.1); P_(m, 4, -9.6, -75, y=.1, R=(1.9, 4.2, -.5), fr=(.9, -1.1), fl=(-.9, 1.1)); return m
def k4():   # พญานาคทะลุดิน
    m = cave(64); Y_(m, 0, 9.5, 0, L=(-2.6, 4.4, -1.0)); r = random.Random(2)
    for x, z, y, h in ((-12, 0, -20, 8.5), (12.5, 0, 22, 8.5), (-5.6, -7, -10, 7)):
        m.cy(x, .02, z, 6.4, .1, 0x141E1C); circ(m, x, .18, z, 3.3, CR, .3, 30); add(m, _n2(h), x, z, y, 1.15); [m.bc(x+3*math.cos(a), .5, z+3*math.sin(a), 1.1, 1.0, 1.0, 0x3E4A48, (20, 40*a, 10)) for a in np.arange(0, 6.2, .8)]
    circ(m, 7, .18, -7.5, 3.3, CR, .4, 30); [bolt(m, (7, .16, -7.5), (7+3*math.cos(a), .16, -7.5+3*math.sin(a)), EM, 4, .3, .26, int(a*9)) for a in np.arange(0, 6.2, 1.25)]
    s, c = math.sin(math.radians(-10)), math.cos(math.radians(-10)); P_(m, 12.6, -10, 150, fr=(.9, -1.1), fl=(-.9, 1.1)); P_(m, .8, -4, 185, R=(1.6, 4.0, -1.2)); return m
def _n2(h): n = M(); nagah(n, h, EM2, 0xE0C26A, 0xFFE05A, 1.3, 1.3); return n
def k5():   # ตาสาปหิน
    m = cave(65); Y_(m, 0, 9, 0, eye=0xFF5A3A, R=(2.8, 2.0, -.9)); E_ = (0, 4.9*SY, 6.6)
    for q in (-1, 1): [m.path([(q*.95, 11.9, 6.6), (x, .4, -13)], (.34,), 0xFFB03A, (1.2, 1.2)) for x in (q*4, q*20)]
    n = 9; [m.b(-20+5*i, .05, -5, 4.7, .06, 18, 0xE8963A, f=1.02+.05*(i % 2)) for i in range(n)]
    for x, z, y in ((-13.5, -4.5, 10), (6, -8.5, -14)): s = player(R=(1.7, 3.8, -1.0), L=(-1.7, 3.6, -.9), fr=(.9, -.7), fl=(-.8, .8), wpn=sword, pr=(-20, 0)); g = M(); [g.append((a, b, c, d, rgb(0x8E938C)*(.9+.02*(i % 6)))) for i, (a, b, c, d, e) in enumerate(s)]; add(m, g, x, z, y+180, 1.05); m.cy(x, .05, z, 4, .3, 0x7E847E)
    P_(m, -4, -7, 0); P_(m, 14, -5, 0); return m
def k6():   # ร่างยักษ์เต็มถ้ำ
    m = cave(66, back=False); b = y1(wpn=None, R=(2.9, 2.35, -2.0), L=(-2.9, 2.35, -2.0), eye=0xFF5A3A); b[:] = [q for q in b if q[1][1] > 1.75]; add(m, b, 0, 21, 0, 4.6, -8.6)
    for x, z in ((12.6, 6), (-12.6, 6)): circ(m, x, .2, z-3, 5.2, CR, .4, 40); [bolt(m, (x, .16, z-4), (x+8*math.cos(a), .16, z-4+5.5*math.sin(a)), EM, 5, .5, .34, int(a*7)) for a in np.linspace(math.pi*1.05, math.pi*1.95, 5)]
    P_(m, 9, -6.5, 170, R=(1.6, 4.2, -1.1)); P_(m, -7, -6, 200); P_(m, 0, -9.5, 180); P_(m, -16, -9, 200, fr=(.9, -1.1), fl=(-.9, 1.1)); return m
if __name__ == '__main__':
    for a in sys.argv[1:]: one_(a).save(os.path.join(_Y, f'gi_{a}.png'))
