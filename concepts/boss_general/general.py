"""แม่ทัพอังวะ 6 แบบ ขนาด และสกิล (ภาพให้เลือก ยังไม่อยู่ในเกม)   python general.py f1..f6 b1..b6 size k1..k6"""
import os, sys
_G = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, os.path.join(_G, '..', 'boss_tiger'))
from panther import *
from war import beasts, cannons, logs, tent
FI, FY, BK = 0xFF6A1E, 0xFFC23A, 0x211A1C
PO = dict(R=(2.7, 2.4, -1.1), L=(-2.7, 2.2, -.9), fr=(1.1, -.5), fl=(-1.1, .5))
def cloak(m, c, t, w=3.0, L=3.8):
    with m.at(0, 4.0, .74, 0, 1, -10):
        for i in range(6): m.b(0, -L*(i+1)/6, .03*(i % 2), w+.1*i, L/6+.03, .16, c, f=1-.06*(i % 2))
        m.b(0, -L-.1, 0, w+.66, .24, .24, t); [m.b(q*(w/2+.12), -L, .02, .2, L, .24, t, (0, 0, q*3)) for q in (-1, 1)]; m.bc(0, -L*.45, .14, 1.2, 1.2, .1, t, (0, 0, 45)); m.bc(0, -L*.45, .18, .75, .75, .1, c, (0, 0, 45))
def wing(m, w, A, T, n=3, up=1.):
    """บ่าเกราะพม่า ปลายงอนขึ้น"""
    for q in (-1, 1):
        for i in range(n):
            y = 3.3+.36*i; x = w+.95-.18*i; m.b(q*(w+.42), y, 0, 1.4-.14*i, .34, 1.5-.12*i, A if i % 2 == 0 else T, (0, 0, q*5)); m.bar((q*x, y+.18, 0), (q*(x+.55), y+.62*up, 0), 1.3-.14*i, .2, A if i % 2 == 0 else T, .96); m.bar((q*(x+.5), y+.56*up, 0), (q*(x+.6), y+1.1*up, 0), .8-.1*i, .2, T)
def gen(A, T, C, sk=SK2, w=1.38, em=None, eg=1, wings=True, clk=None, boot=0x2A2024, skirt=True, **kw):
    p = dict(PO); p.update(kw); m = M(); H = fig(m, sk, ('chong', C, T), A, 2, w=w, boot=boot, hr=(1, -.4, .4), hl=(-1, -.4, .4), **p)
    for i in range(4): m.b(0, 2.2+.44*i, 0, (2.1+.03*(i % 2))*w, .42, 1.22, A, f=1-.12*(i % 2)); m.b(0, 2.2+.44*i, -.02, 2.12*w, .08, 1.24, T)
    m.two(.62, 3.0, -.56, 1.05, .8, .2, A, f=1.12); m.bc(0, 3.2, -.72, .95, .95, .14, T, (0, 0, 45)); m.bc(0, 3.2, -.8, .6, .6, .12, em or 0xB3261E, (0, 0, 45), eg); m.b(0, 3.86, 0, 1.7, .26, 1.3, T)
    m.b(0, 1.86, 0, 2.2*w, .42, 1.34, C); m.b(0, 2.2, 0, 2.18*w, .1, 1.32, T); m.bc(0, 2.06, -.76, .7, .6, .16, T); m.bc(0, 2.06, -.85, .34, .34, .08, em or 0xB3261E, (0, 0, 45), eg)
    if skirt: [m.b(x, .75+.12*abs(x), -.78+.12*abs(x), .62, 1.3-.12*abs(x), .16, A if abs(x) > .1 else C, (-4, 0, x*5)) or m.b(x, .72+.12*abs(x), -.8+.12*abs(x), .66, .18, .18, T, (-4, 0, x*5)) for x in (-1.3, -.66, 0, .66, 1.3)]
    for s in 'RL':
        el, hn = H['e'+s]; limb(m, lerp(el, hn, .1), lerp(el, hn, .98), 1.08, 1.12, A); [limb(m, lerp(el, hn, t), lerp(el, hn, t+.1), 1.18, 1.22, T) for t in (.1, .5, .86)]
    for q, (x, z) in ((1, p['fr']), (-1, p['fl'])): limb(m, (x*.8, 1.35, z*.6-.42), (x*.98, .45, z-.5), .84, .18, A); m.bc(x*.86, 1.25, z*.7-.58, .42, .42, .14, T, (0, 0, 45))
    cloak(m, clk or C, T); wing(m, w, A, T) if wings else None; return m, H
# ---- อาวุธ ----
def gglaive(c=0x7A2620, T=GOLD, b=STEEL, e=0xEEF2F5, g=1, fl=False):
    def f(m):
        m.cy(0, -2.0, 0, .28, 5.2, c); m.cy(0, -2.25, 0, .46, .4, T); [m.cy(0, y, 0, .42, .16, T) for y in (-1.3, .9, 2.9)]; m.cy(0, 3.1, 0, .6, .3, T); m.bc(0, 3.3, .45, .16, .3, .9, T, (30, 0, 0))
        P = [(0, 3.3, 0), (0, 4.3, -.12), (0, 5.3, -.5), (0, 6.1, -1.15), (0, 6.6, -1.9)]; W = (.8, 1.1, 1.0, .55); [limb(m, p, q, .18, W[i], b, .96, .1) for i, (p, q) in enumerate(zip(P, P[1:]))]; [limb(m, V(*p)+V(0, -.12, -W[min(i, 3)]*.5), V(*q)+V(0, -.12, -W[min(i+1, 3)]*.45), .1, .2, e, g, .08) for i, (p, q) in enumerate(zip(P, P[1:]))]
        m.bc(0, 4.5, .62, .14, .7, .34, b, (-34, 0, 0)); m.bc(0, 3.9, 0, .26, .4, .4, 0xB3261E if not fl else FI, (45, 0, 0), g); [m.b(x, 2.1, z, .16, .9, .16, 0xB3261E) for x, z in ((.2, 0), (-.2, 0), (0, .2), (0, -.2))]
        if fl: [fire(m, 0, y, z, k) for y, z, k in ((4.2, .1, .55), (5.1, -.2, .6), (6.1, -.9, .5))]
    return f
def maul(m): m.cy(0, -1.6, 0, .3, 5.0, WOOD); m.cy(0, -1.8, 0, .5, .4, GOLD); m.bc(0, 3.7, 0, 1.5, 1.7, 2.6, 0x77777C); [m.bc(0, 3.7, z, 1.66, 1.86, .3, GOLD) for z in (-1.0, 0, 1.0)]; [m.bc(x, 3.7+y, q*1.45, .36, .36, .5, 0xF3E6CE) for q in (-1, 1) for x, y in ((-.4, .45), (.4, .45), (-.4, -.45), (.4, -.45))]; m.b(0, 4.5, 0, .4, .7, .4, 0xF3E6CE)
def dha(m): sword(m, 4.0, GOLD, 0x7A2620, .5, 0xDDE3E8, .42)
def trident(m): m.cy(0, -2.2, 0, .26, 5.6, 0xF1E6CE); [m.cy(0, y, 0, .4, .2, GOLD) for y in (-2.2, -1, 1, 3.1)]; m.bc(0, 3.5, 0, 1.7, .26, .26, GOLD); [m.b(x, 3.5, 0, .2, 1.5+.5*(x == 0), .34, STEEL) or m.b(x, 4.9+.5*(x == 0), 0, .14, .5, .2, 0xEEF2F5) for x in (-.75, 0, .75)]
# ---- หัว (กรอบ y=4) ----
def spire(m, A, T, y=.9, n=6, tip=1.):
    for i in range(n): m.cy(0, y+i*.26, .02, 1.6-i*.24, .27, A if i % 2 == 0 else T)
    m.cy(0, y+n*.26, .02, .16, .9*tip, T); m.ball(0, y+n*.26+.35, .02, .4, T)
def v1(wpn=(0, -5), **kw):   # แม่ทัพทองคำ
    A, T, C = 0xD29A2C, 0xFFD87A, 0x9C1F1B; m, H = gen(A, T, C, em=0xD8382E, **kw); head(m, SK2, 'crew', BLK, 'curl', face='angry')
    with m.at(0, 4, 0):
        m.b(0, .1, .46, 1.36, .9, .6, A); m.cy(0, .8, 0, 1.75, .24, T); spire(m, A, 0x9C1F1B, .98, 6, 1.2); m.bc(0, 1.12, -.86, .6, .7, .12, T, (0, 0, 45)); m.ball(0, 1.12, -.94, .32, 0xD8382E)
        for q in (-1, 1): m.b(q*.74, -.1, .05, .16, .95, .7, A); m.path([(q*.8, .8, .1), (q*1.3, 1.2, .15), (q*1.35, 1.9, .1)], (.34, .24), T); m.path([(q*.6, 1.1, .3), (q*1.0, 1.9, .4), (q*.85, 2.6, .3)], (.3, .2), T)
    with hold(m, H['R'], *wpn): gglaive(0x7A2620, T, STEEL)(m)
    return m
def v2():   # ขุนศึกงาช้าง
    A, T, C = 0x6F7078, GOLD, 0x5A2A6A; IV = 0xF3E6CE; m, H = gen(A, T, C, SK3, 1.5, em=IV, clk=0x4A4A52); head(m, SK3, 'crew', BLK, 'full', face='angry')
    with m.at(0, 4.92, .15, 0, 1.0, 14):
        m.b(0, .2, .1, 1.8, 1.15, 1.5, 0x74757D); m.b(0, 1.3, .1, 1.4, .24, 1.2, 0x74757D, f=1.05); m.two(.42, 1.3, .1, .66, .32, .9, 0x74757D, f=1.03); m.bc(0, 1.0, -.72, .9, .9, .12, GOLD, (0, 0, 45)); m.bc(0, 1.0, -.8, .5, .5, .1, 0xB45CFF, (0, 0, 45), 1.2)
        m.path([(0, .45, -.6), (0, .4, -1.3), (0, .95, -1.85), (0, 1.7, -1.9), (0, 2.2, -1.5)], (.7, .6, .5, .42), 0x74757D)
        for q in (-1, 1): m.bc(q*.58, .75, -.7, .26, .18, .1, FY, (0, 0, q*14), 1.2); m.bc(q*1.45, .75, .25, 1.3, 1.5, .2, 0x676870, (0, q*24, q*8)); m.bc(q*1.4, .7, .14, .85, 1.0, .1, 0xA8848A, (0, q*24, q*8)); m.path([(q*.68, .3, -.6), (q*1.1, .1, -1.4), (q*1.25, .6, -2.1), (q*1.1, 1.3, -2.4)], (.36, .3, .22), IV)
    for q in (-1, 1): [m.path([(q*(1.75+.4*i), 4.1, .1), (q*(2.2+.5*i), 4.7-.1*i, 0), (q*(2.1+.55*i), 5.5-.3*i, -.3)], (.34, .24), IV) for i in range(2)]
    with hold(m, H['R'], -8, -14): maul(m)
    return m
def v3(wpn=True, **kw):   # แม่ทัพเพลิง
    A, T, C = 0x2B2326, 0x8A2A1C, 0x4A1614; m, H = gen(A, T, C, 0x5A3A30, 1.44, em=FI, eg=1.2, clk=0x3A1210, boot=0x1C1618, **kw)
    [bolt(m, a, b, FI, 4, .14, .12, i) for i, (a, b) in enumerate((((-.7, 3.1, -.74), (-1.4, 2.4, -.7)), ((.7, 3.1, -.74), (1.4, 2.5, -.7)), ((-.2, 2.8, -.72), (-.5, 2.2, -.72)), ((.3, 2.8, -.72), (.6, 2.2, -.72))))]
    for s in 'RL': el, hn = H['e'+s]; limb(m, lerp(el, hn, .3), lerp(el, hn, .44), 1.16, 1.2, FI, 1.2)
    head(m, 0x5A3A30, 'crew', BLK, None, face='angry', eye=FY)
    with m.at(0, 4, 0):
        m.b(0, -.05, .1, 1.5, 1.25, 1.3, A); m.b(0, -.1, -.58, 1.3, .5, .36, A); [m.b(-.42+.28*i, -.06, -.78, .12, .38, .06, FI, f=1.2) for i in range(4)]; m.b(0, .42, -.62, 1.2, .34, .2, 0x120C0E); m.two(.32, .5, -.74, .36, .16, .08, FY, (0, 0, -14), 1.2); m.b(0, .78, -.62, 1.4, .24, .3, T); m.b(0, .5, -.76, .2, .6, .16, T)
        m.cy(0, 1.1, 0, 1.6, .26, T); [m.path([(q*.7, .95, 0), (q*1.45, 1.25, -.1), (q*1.75, 2.0, -.3), (q*1.4, 2.8, -.5)], (.5, .4, .26), 0x3A2A28) for q in (-1, 1)]; [m.bc(q*1.38, 2.86, -.52, .2, .4, .2, FI, f=1.2) for q in (-1, 1)]; [m.path([(x*.8, 1.3, z), (x*1.05, 1.3+h*.55, z+.1), (x*.8, 1.3+h, z)], (.5, .3), c, (1.2, 1.2)) for x, z, h, c in ((-.7, .1, 1.3, 0xFF5A1E), (.7, .1, 1.3, 0xFF5A1E), (-.36, .25, 1.9, 0xFF8A1E), (.36, .25, 1.9, 0xFF8A1E), (0, 0, 2.5, FY), (0, .5, 1.7, 0xFF5A1E))]
    [fire(m, q*(2.1), 4.45, .1, .5) for q in (-1, 1)]
    if wpn:
        with hold(m, H['R'], *(wpn if isinstance(wpn, tuple) else (0, -5))): gglaive(0x2A1A18, T, 0x3A2E30, FI, 1.2, True)(m)
    return m
def v4():   # ขุนพลธงศึก ดาบคู่
    A, T, C = 0x9C2A24, 0xF1E6CE, 0x2E2A3A; m, H = gen(A, GOLD, C, SK2, 1.34, em=GOLD, wings=False, clk=0x9C2A24, L=(-2.7, 2.4, -1.1)); [m.b(q*(1.78), 3.36+.3*i, 0, 1.4-.12*i, .32, 1.44-.1*i, (A, GOLD, T)[i], (0, 0, -q*8)) for q in (-1, 1) for i in range(3)]
    head(m, SK2, 'crew', BLK, 'walrus', face='angry')
    with m.at(0, 4, 0):
        m.b(0, .74, .42, 1.3, .5, .72, T); [m.cy(0, .78+i*.24, 0, 1.75-.16*i, .26, T if i % 2 == 0 else A) for i in range(4)]; m.bc(0, 1.15, -.86, .56, .56, .12, GOLD, (0, 0, 45)); [m.path([(.2*i, 1.6, .2), (.42*i, 2.6-.12*abs(i), .5), (.6*i, 3.0-.2*abs(i), 1.1)], (.24, .2), (A, GOLD, T, GOLD, A)[i+2]) for i in range(-2, 3)]
    for i, a in enumerate((-46, -28, -10, 10, 28, 46)):   # ธงหลัง
        with m.at(a/46*.8, 2.6, 1.15, 0, 1, 6, -a): m.cy(0, 0, 0, .14, 6.0, DARK); m.ball(0, 6.1, 0, .34, GOLD); c = (0x9C2A24, 0xE0A030, 0x2E2A3A)[i % 3]; [m.b(math.copysign(.62, a), 3.4+.62*j, .03*(j % 2), 1.1, .64, .1, c, f=1-.08*(j % 2)) for j in range(4)]; m.bc(math.copysign(.62, a), 4.7, -.08, .5, .5, .1, T, (0, 0, 45))
    for s, p in (('R', (-14, -16)), ('L', (-14, 16))):
        with hold(m, H[s], *p, 0, 1.15): dha(m)
    return m
def v5():   # ราชสีห์อังวะ
    A, T, C = 0xEDE4D2, GOLD, 0x1F5A6A; m, H = gen(A, T, C, SK2, 1.42, em=0x2FA6D8, clk=0x1F5A6A, L=(-2.3, 2.6, -1.5)); head(m, SK2, 'crew', BLK, 'goat', face='angry')
    with m.at(0, 4.82, .1, 0, 1.05, 9):   # หัวสิงห์
        for i, r_ in enumerate((1.25, 1.02)): [m.bc(r_*math.cos(a), .62+r_*.95*math.sin(a), .35-.3*i, .56, .56, .5, GOLD if (j+i) % 2 else 0xB8791E, (0, 0, math.degrees(a)+45)) for j, a in enumerate(np.linspace(-.5, math.pi+.5, 12))]
        m.b(0, .1, 0, 1.55, 1.05, 1.3, A); m.b(0, .1, -.95, 1.0, .5, .8, A, f=1.04); m.b(0, .5, -1.36, .44, .22, .2, 0x9C1F1B); m.b(0, .04, -1.0, 1.06, .14, .84, 0x9C1F1B); m.b(0, 1.1, -.5, .3, .6, .4, GOLD); m.b(0, 1.6, -.4, .2, .5, .24, GOLD)
        for q in (-1, 1): m.ball(q*.42, .78, -.66, .4, 0xFFFFFF); m.ball(q*.42, .78, -.82, .2, BLK_); m.bc(q*.44, 1.05, -.68, .56, .16, .24, GOLD, (0, 0, q*20)); m.b(q*.36, -.4, -1.22, .2, .52, .2, WHITE); m.ball(q*.5, .3, -1.25, .3, GOLD)
    with hold(m, H['R'], 0, -5): trident(m)
    x, y, z = H['L']
    with m.at(x, y+.1, z-.35, 8): 
        for r_, d, c in ((3.7, .3, GOLD), (3.3, .36, 0x1F5A6A), (2.0, .46, GOLD), (1.6, .52, A)): m.rod((0, 0, d/2), (0, 0, -d/2), r_, c)
        m.bc(0, 0, -.3, .95, .95, .16, 0x9C1F1B, (0, 0, 45)); m.bc(0, 0, -.4, .55, .55, .16, GOLD, (0, 0, 45)); [m.bc(1.4*math.cos(a), 1.4*math.sin(a), -.2, .26, .26, .14, GOLD, (0, 0, 45)) for a in np.arange(0, 6.2, .785)]
    return m
def handgun(m):
    m.rod((0, 0, .9), (0, 0, -2.9), 1.15, IRON); [m.rod((0, 0, z), (0, 0, z-.3), 1.4, GOLD) for z in (.9, -.5, -1.7, -2.7)]; m.rod((0, 0, -2.9), (0, 0, -3.3), 1.55, IRON); m.rod((0, 0, -3.28), (0, 0, -3.34), 1.0, FI, 1.2); m.bc(0, .7, -.9, .3, .4, .9, GOLD); m.cy(0, .55, .5, .16, .5, ROPE); m.bc(0, 1.1, .5, .2, .24, .2, FY, f=1.2)
def v6():   # แม่ทัพปืนใหญ่
    A, T, C = 0x4E565E, 0xB8893A, 0x5A3A22; m, H = gen(A, T, C, SK3, 1.5, em=FI, eg=1.2, clk=0x6A3A22, R=(2.7, 2.4, -1.5), L=(-2.8, 2.0, -.8)); [cannons.keg(m, q*.85, 1.35, .62, 2.6) for q in (-1, 1)]; m.b(0, 2.6, 1.0, 3.2, .3, 1.2, LTH); m.b(0, 3.7, .95, 3.4, .24, 1.3, LTH); m.path([(-.85, 4.35, 1.35), (-.6, 5.0, 1.3), (0, 5.3, 1.35)], (.12, .12), ROPE); m.bc(.05, 5.35, 1.35, .3, .3, .3, FY, f=1.2)
    head(m, SK3, 'crew', BLK, 'full', face='angry')
    with m.at(0, 4, 0): m.cy(0, .86, 0, 2.5, .16, A); [m.cy(0, 1.0+.24*i, 0, 1.6-.3*i, .26, A if i % 2 == 0 else T) for i in range(4)]; m.cy(0, 1.9, 0, .2, .6, T); m.b(0, .42, -.64, 1.3, .36, .16, 0x3A2A20); [m.rod((q*.32, .6, -.7), (q*.32, .6, -.86), .46, T) or m.rod((q*.32, .6, -.85), (q*.32, .6, -.9), .32, FI, 1.2) for q in (-1, 1)]
    x, y, z = H['R']
    with m.at(x, y, z, 0, 1.15, 0): handgun(m)
    [m.ball(-2.4+.0*i, .62+.0*i, .0, .01, IRON) for i in range(1)]
    with hold(m, H['L'], -20, 14, 0, 1.0): dha(m)
    return m
VG = [v1, v2, v3, v4, v5, v6]
def one_(a):
    k = a[0]; i = a[1:]
    if a == 'size':
        m = M(); m.b(-4, -.6, 0, 92, .6, 14, 0x8E8478); [add(m, v3(), x, 1, 0, s) for x, s in ((35, 1.5), (20, 2.2), (-3, 3.0), (-33, 4.0))]; [add(m, player(), x, -4, 0) for x in (41, 28, 9.4, -16)]; return shot(m, 2600, 930, -6, 5, (.95, .93, .98), 2, .98)
    if k in 'fb': m = M(); m.cy(0, -.8, 0, 11, .8, 0x6E655C); add(m, VG[int(i)-1](), 0, 0, 0, 1.35); return shot(m, *((760, 860, -24, 6) if k == 'f' else (540, 860, 155, 8)), (.95, .93, .98), 2, 1.0)
    return shot(globals()['g'+i](), 1000, 720, -12, 20, (.78, .7, .8), 2, 1.3)
# ---- สกิล ----
S3 = 2.8
def camp(seed, W=54, D=36):
    m = M(); ground(m, W, D, 0x9A8258, 0x5A4030, seed, 0x86704A); logs(m, (-W/2+1.5, 15.5), (W/2-1.5, 15.5), 8); tent(m, -17, 20.5, 0x8A2A24, 1.1, 4); tent(m, 17, 20.5, 0x8A2A24, 1.1, -4); [banner(m, x, 14, 14, 0x9C1F1B) for x in (-W/2+4, W/2-2)]; [brazier(m, x, 12.6, 1.2) for x in (-13, 13)]; return m
def G_(m, x, z, yaw, y=0, k=S3, **kw): add(m, v3(**kw), x, z, yaw, k, y)
def g1():   # ง้าวเพลิงกวาดทัพ: คลื่นไฟวงกลมขยายออก
    m = camp(21); G_(m, 0, 4, 52, R=(3.0, 2.8, -1.0), L=(-2.6, 2.6, -1.2), wpn=(-86, -40))
    for r_, w, c in ((8.4, .9, FI), (9.1, .5, FY)): circ(m, 0, .5, 3, r_, c, w, 44)
    [fire(m, 8.8*math.cos(a), .3, 3+8.8*math.sin(a), .8) for a in np.arange(0, 6.28, .39)]; circ(m, 0, .14, 3, 14.5, CR, .3, 60); slash(m, 0, 6.2, 4, 10.5, FI, -30, 0, 0, 180, 330, 1.5, 18)
    P_(m, -5.4, -4.4, 200, y=2.9, fr=(.9, -1.1), fl=(-.9, .9)); P_(m, -15.5, -5, -60); return m
def g2():   # ดงหอกทะลุดิน: ตารางสลับช่อง
    m = camp(22); G_(m, 0, 9.4, 0, fr=(1.1, -1.3), fl=(-1.1, .6), wpn=(0, -5)); r = random.Random(4)
    for i in range(6):
        for j in range(3):
            x, z = -15+6*i, 1-5.4*j
            if (i+j) % 2: m.b(x, .03, z, 5.7, .06, 5.1, CR, f=1.2); [spear_(m, x+a, z+b, 3.6+r.uniform(-.5, .5), r.uniform(-9, 9), r.uniform(-9, 9)) for a in (-1.4, 1.4) for b in (-1.3, 1.3)]
            else: m.b(x, .02, z, 5.5, .04, 4.9, 0xC9BC8E)
    P_(m, 3, -4.4, 180); P_(m, -9, -4.4, 170); return m
def spear_(m, x, z, h, a, b):
    with m.at(x, 0, z, 0, 1, a, b): m.cy(0, 0, 0, .26, h, 0x4A2A1C); m.b(0, h, 0, .3, 1.0, .5, STEEL); m.b(0, h+.9, 0, .16, .5, .26, 0xEEF2F5); m.cy(0, h-.3, 0, .5, .3, 0xB3261E)
def arrow_(m, x, y, z, k=1.):
    with m.at(x, y, z, 0, k, 0, 28): m.cy(0, 0, 0, .16, 2.8, DARK); m.b(0, -.4, 0, .4, .5, .4, IRON); fire(m, 0, -.3, 0, .55); m.b(0, 2.5, 0, .6, .5, .08, 0xB3261E)
def g3():   # ฝนธนูเพลิง: รอดเฉพาะในวงฟ้า
    m = camp(23); G_(m, 0, 9.4, 0, R=(2.4, 4.8, -.6), wpn=(10, -14)); r = random.Random(8); m.b(0, .03, -3.5, 50, .05, 19, 0xB3402A, f=.95); safe = ((10, -6), (-11, -2))
    for x, z in safe: m.cy(x, .08, z, 6.4, .08, 0x9A8258, 1.1); circ(m, x, .2, z, 3.2, CY, .34, 28)
    for _ in range(34):
        x, z = r.uniform(-23, 23), r.uniform(-12, 4)
        if min(math.hypot(x-a, z-b) for a, b in safe) > 4.4: arrow_(m, x, r.choice((.4, .4, 4, 8, 12))+r.uniform(0, 1.5), z)
    P_(m, 10, -6, 180); P_(m, -11, -2, 170); P_(m, 1, -8.6, -90, R=(1.9, 3.4, -.6), fr=(.9, -1.1), fl=(-.9, 1.1)); return m
def g4():   # ปืนใหญ่ระดมยิง: ยิงเป็นช่องสลับกัน
    m = camp(24); G_(m, 14, 3.4, 58, k=2.4, R=(2.4, 4.4, -1.6), wpn=(-40, -10))
    for i, x in enumerate((-21, -12, -3)):
        put(m, cannons.c1, x, 10.5, .8, 0 if True else 180, 0, 1)
        if i != 1: m.b(x, .04, -4.5, 5.4, .06, 24, CR, f=1.2); burst(m, x, 2.6, 4.4, 3.2, FI, 14, i, .4, .5); m.ball(x, 2.0, -2, 1.5, 0x2A2426); [m.ball(x+.2*j, 2.0+.1*j, -.4+1.3*j, 1.0-.15*j, FI, 1.2) for j in range(1, 4)]; burst(m, x, .6, -12, 3.4, FY, 16, i+9, .5, .4); fire(m, x, .2, -12, 2)
    P_(m, -12, -5, 180); P_(m, 3.4, -8, 120); return m
def g5():   # ช้างศึกเหยียบค่าย
    m = camp(25); [m.b(-24+7*i, .04, 0, 5.8, .06, 10, CR, f=1.2) for i in range(4)]; put(m, beasts.e5, 9, 0, 1.25, 90, 0, 2); add(m, v3(R=(2.6, 3.8, -1.2), wpn=(-20, -14)), 3.2, 0, 90, 1.7, 14.4)
    [m.ball(20+1.5*i, .7, -3+2*(i % 4), 2.6-.2*i, 0xC8B088) for i in range(5)]; P_(m, -12, -9.4, 140, fr=(.9, -1.1), fl=(-.9, 1.1)); P_(m, -18, 1, -90, R=(1.9, 3.4, -.6)); return m
def g6():   # วงไฟล้อมกรุง: ฟันธง 3 ต้นเพื่อดับไฟ
    m = camp(26); G_(m, 0, 4, 0, R=(2.3, 5.0, -.6), wpn=(4, -10))
    n = 34
    for i in range(n): a = 2*math.pi*i/n; x, z = 19*math.cos(a), -.5+12.5*math.sin(a); fire(m, x, .1, z, 1.5+.4*(i % 3)) if z < 9.6 else None
    circ(m, 0, .16, 0, 9.4, CR, .28, 46)
    for x, z in ((12.4, -4), (-12.4, -4), (0, -9.8)): m.cy(x, 0, z, 2.2, .6, STONE); banner(m, x, z, 9, 0x9C1F1B); fire(m, x, 9.2, z, .9); circ(m, x, .2, z, 1.9, CY, .22, 20)
    P_(m, 9.4, -5.6, -70); P_(m, -9.2, -5.2, 70); P_(m, 3.4, -9.6, -90); return m
if __name__ == '__main__':
    for a in sys.argv[1:]: one_(a).save(os.path.join(_G, f'gen_{a}.png'))
