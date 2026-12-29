"""ผีไทย 5 ชนิดในเกม รวม 8 แบบ"""
from body import *
OUT = dict(hr=(1, -.5, .3), hl=(-1, 0, .3)); GB = 0x3E4636
def hands(m, H, sk, claw=0x2A1A1A, k=1.):
    for s in 'RL':
        el, hn = H['e'+s]; u = V(*hn)-el; u /= np.linalg.norm(u); p = V(*H[s])+u*.15
        for i in range(4): a = p+V(.17*(i-1.5), 0, 0); limb(m, a, a+u*.42*k+V(0, -.08, 0), .13, .15, sk, .92); limb(m, a+u*.4*k+V(0, -.08, 0), a+u*.75*k+V(0, -.28, 0), .09, .1, claw)
def guts(m, y, seed=0, n=8, glow=0xFF7A2E):
    r = random.Random(seed); m.p('e', (0, y-.35, 0), (.85, 1.0, .75), 0xC03A34); m.two(.42, y-.75, 0, .5, .7, .45, 0xD9736A, (0, 0, 12)); m.ball(.05, y-.95, -.25, .5, glow, 1.25)
    for i in range(n):
        a = i*6.28/n; P = [(.2*math.cos(a), y-.6, .2*math.sin(a))]
        for j in range(4): P.append((P[-1][0]+.16*math.cos(a+j*1.6), P[-1][1]-.5-.1*(i % 3), P[-1][2]+.16*math.sin(a+j*1.6)))
        m.path(P, (.26, .22, .18, .13), (0xB02A2C, 0xD95A50, 0x8C1F28)[i % 3], rod=True)
def krasue(sk, hc, hair, face, seed, hat=None, eye=0xC8201A):
    m = M(); base(m, GB); y = 4.7; [m.b(-1.9+.55*i+.1*(i % 2), 0, .6-.5*(i % 3), .12, .9+.3*(i % 3), .12, 0x6F8A3A) for i in range(8)]
    head(m, sk, hair, hc, face=face, y=y, hd=1.25, eye=eye, hat=hat); m.two(.16, y+.06, -.82, .09, .24, .08, WHITE); guts(m, y, seed)
    for i in range(7): a = i*.9; m.bc(1.7*math.cos(a), 2.4+.5*(i % 3), 1.3*math.sin(a), .16, .22, .16, 0xFFA23C, (30, 40*i, 0), 1.2)
    return m
def x1(): return krasue(0xE6D2C0, BLK, 'long', 'lady', 1, flower(0xC8352B))
def x2():
    m = krasue(0x9A8F7A, 0xD8D4CC, 'long', 'ghost', 5, eye=0xFFD23C); m.b(0, 4.62, -.8, .7, .3, .1, 0x2A0F10); [m.b(x, 4.66+.1*(i % 2), -.86, .1, .18, .06, 0xE9E0C8) for i, x in enumerate((-.24, -.08, .08, .24))]; m.path([(0, 4.7, -.85), (0, 4.3, -1.1), (.1, 3.8, -1.05), (0, 3.4, -1.25)], (.24, .2, .14), 0xB3262E); return m
def x3():   # กระหัง บินด้วยกระด้ง ขี่สาก
    m = M(); base(m, GB)
    with m.at(0, 1.5, 0):
        H = fig(m, SK3, ('wrap', 0x8C2E22, 0xD9A233), None, 0, (2.3, 3.0, -.1), (-2.3, 3.0, -.1), (.7, .5), (-.7, .7), w=1.08, hr=(0, 1, .2), hl=(0, 1, .2)); sash(m, 0x8C2E22, None, 1.08); tattoo(m); head(m, SK3, 'crew', 0x4A443C, 'full', face='angry', eye=0xFFB52E, hat=band(0x8C2E22)); m.two(.16, 4.08, -.7, .1, .24, .08, WHITE); hands(m, H, SK3)
        for q in (-1, 1):
            with m.at(q*2.75, 3.0, .45, 0, 1, -80, q*12): m.cy(0, 0, 0, 3.0, .14, 0xB08E55); m.cy(0, .06, 0, 2.6, .12, 0xD0B070); [m.b(-1.0+.5*i, .13, 0, .09, .08, 2.3*math.cos((i-2)*.45), 0x9A7A42) for i in range(5)]; [m.b(0, .15, -1.0+.5*i, 2.3*math.cos((i-2)*.45), .07, .09, 0x9A7A42) for i in range(5)]
        m.rod((0, 1.35, -2.3), (0, 1.35, 2.3), .36, 0x7A5230); m.rod((0, 1.35, -2.3), (0, 1.35, -1.3), .56, 0x7A5230, 1.1); m.rod((0, 1.35, 1.3), (0, 1.35, 2.3), .56, 0x7A5230, 1.1)
    return m
def banana(m, x, z, k=1.):
    with m.at(x, 0, z, 0, k):
        [m.cy(0, i*1.3, 0, .95-.08*i, 1.32, 0x9AA85A, 1-.08*(i % 2)) for i in range(4)]
        for i in range(6): a = i*1.05+.3; u, w = math.cos(a), math.sin(a); m.bar((0, 5.1, 0), (1.2*u, 6.2, 1.2*w), .7, .1, 0x6FA83E, 1-.08*(i % 2)); m.bar((1.15*u, 6.2, 1.15*w), (2.2*u, 5.3, 2.2*w), .8, .1, 0x5C9434, 1-.08*(i % 2))
def tani(sk, c, c2, sb, hc, gold=False):
    m = M(); base(m, 0x4E6A3A); banana(m, 1.6, 1.3, .98)
    H = fig(m, sk, ('sarong', c, c2), None, 0, (1.45, 2.75, -1.1), (-1.6, 2.1, -.55), w=.92, **OUT); sabai(m, sb, c2, .92); sash(m, c2, None, .94, 0); head(m, sk, 'long', hc, face='lady', eye=0x1D5A2A if not gold else 0xC8201A, hat=chada if gold else flower(0xF2E27A)); arms(m, H, GOLD if gold else 0x9AC04A, (.8, .95)); hands(m, H, sk, 0x3F7A34 if not gold else GOLD, .8)
    x, y, z = H['R']; [m.bc(x-.3+.2*i, y+.3, z-.2, .16, .75, .18, 0xF2CE3A, (0, 0, 24-16*i), 1-.06*(i % 2)) for i in range(4)] if not gold else [m.bc(x+.22*math.cos(i*2.1), y+.45+.3*i, z-.2, .4-.08*i, .4-.08*i, .4-.08*i, 0x9BFF7A, (30*i, 45*i, 0), 1.2) for i in range(4)]
    [m.bc(-2+.6*i, .05, -1.5+.3*(i % 3), .8, .05, .3, 0x7FA83E, (0, 50*i, 0)) for i in range(5)]; return m
def x4(): return tani(0xB9D8A8, 0x3E8A46, 0xD9E27A, 0x6CBF5A, 0x141C14)
def x5(): return tani(0xD8E0B8, 0x2A6A3A, GOLD, 0x1F8A5A, 0x141C14, True)
def x6():   # นางตะเคียน
    m = M(); base(m, 0x4A5A4A); 
    with m.at(1.65, 0, 1.2): [m.cy(0, i*1.7, 0, 1.9-.12*i, 1.72, 0x5A3E28, 1-.08*(i % 2)) for i in range(4)]; [limb(m, (1.0*math.cos(a), .9, 1.0*math.sin(a)), (1.7*math.cos(a), 0, 1.5*math.sin(a)), .4, .4, 0x5A3E28) for a in np.arange(0, 6.2, 1.05)]; [m.cy(0, 3.6+.35*i, 0, 2.05, .34, c) for i, c in enumerate((0xD94A6A, 0xF2B632, 0x3FA06A))]; limb(m, (.3, 6, 0), (1.2, 7.2, .1), .5, .5, 0x5A3E28); limb(m, (-.3, 6, 0), (-1.0, 7.0, 0), .4, .4, 0x5A3E28)
    sk = 0xE8D8D0; H = fig(m, sk, ('sarong', 0xAA2846, GOLD), None, 0, (1.55, 2.9, -1.0), (-1.6, 2.1, -.5), w=.92, **OUT); sabai(m, 0xD94A6A, GOLD, .92); sash(m, GOLD, 0xAA2846, .94, 0); head(m, sk, 'long', BLK, face='lady', eye=0xB3201A, hat=lambda m: (flower(0xF7F2E6)(m), m.cy(0, .84, 0, 1.46, .14, GOLD), [m.bc((i-1)*.3, 1.05+.08*(1-abs(i-1)), -.7, .2, .32, .08, GOLD, (0, 0, 45)) for i in range(3)])); beads(m, GOLD, .5, 9, .13, 3.85, .5, 0xC8201A); arms(m, H, GOLD, (.75, .95)); hands(m, H, sk, 0xB3201A, .7)
    r = random.Random(4); [m.bc(r.uniform(-2.2, 2.2), r.uniform(.8, 6), r.uniform(-1.6, .4), .2, .06, .2, 0xF2A0B8, (r.uniform(0, 90), 40*i, 20), 1.1) for i in range(12)]; return m
def pret(fire):
    m = M(); sk = 0x57524C if not fire else 0x3A2A26; k = 1.42; base(m, GB, 5.0)
    def L(a, b, w, c=sk, f=1.): limb(m, a, b, w, w, c, f, .12)
    hz = .1; J = {}
    for q in (-1, 1):
        L((q*.42, 3.9, hz), (q*.62, 2.1, -.25), .44); L((q*.62, 2.1, -.25), (q*.6, .25, .15), .38, f=.95); m.ball(q*.62, 2.1, -.25, .56, sk, 1.08); m.b(q*.6, 0, -.15, .6, .3, 1.3, sk, f=.95)
        s = (q*1.0, 6.6, -.05); e = (q*1.5, 4.7, .25); h = (q*1.45, 2.7, -.55); L(s, e, .38); L(e, h, .34, f=.95); m.ball(*e, .48, sk, 1.08); m.ball(*s, .7, sk, 1.05); m.b(h[0], h[1]-.7, h[2], .9, .75, .3, sk); [limb(m, (h[0]-.33+.22*i, h[1]-.6, h[2]), (h[0]-.4+.27*i, h[1]-1.5, h[2]-.12), .15, .17, sk, .9) for i in range(4)]
    m.b(0, 3.75, hz, 1.2, .5, .7, sk, f=.9); m.b(0, 4.1, hz, .66, 1.1, .45, sk, f=.85); m.b(0, 5.1, hz, 1.45, 1.7, .72, sk); m.b(0, 6.6, hz, 1.8, .3, .6, sk, f=1.05); [m.b(q*.4, 5.15+.32*i, -.3, .56, .13, .08, 0x9A9284 if not fire else 0xFF7A2E, (0, 0, q*9), 1 if not fire else 1.2) for q in (-1, 1) for i in range(5)]; m.b(0, 5.2, -.3, .12, 1.5, .08, sk, f=1.3)
    m.b(0, 3.3, hz, 1.25, .75, .8, 0x6B5A44 if not fire else 0x5A1F1A); m.b(.1, 2.5, -.32, .5, 1.0, .08, 0x6B5A44 if not fire else 0x5A1F1A, f=.85); m.rod((0, 6.7, hz), (0, 7.5, -.2), .34, sk)
    with m.at(0, 7.4, -.3, 0, .95): m.cy(0, 0, 0, 1.15, 1.35, sk); m.cy(0, 1.2, .02, .95, .25, sk, 1.05); m.two(.26, .72, -.52, .34, .36, .14, 0x120E0C); m.two(.26, .82, -.58, .14, .16, .08, 0xFF3A20 if not fire else 0xFFC83C, f=1.25); (m.b(0, .22, -.6, .16, .16, .12, 0x120E0C), m.bar((-.12, .3, -.62), (.12, .3, -.62), .08, .05, 0x8C1F1A)) if not fire else m.b(0, .1, -.54, .5, .4, .14, 0xFF7A2E, f=1.2); [m.b(x, .3, .52 if abs(x) < .5 else .1, .12, 1.0, .12, 0xB8B2A4 if not fire else 0x1E1512, (8, 0, 0)) for x in (-.6, -.35, 0, .35, .6)]; m.two(.6, .5, 0, .14, .5, .3, sk, f=.95)
    if fire: [m.bc(x, y, z, .5-.05*i % .2, .8, .4, (0xFF6A1E, 0xFFA82E, 0xFFD24A)[i % 3], (0, 40*i, 12*(i % 3-1)), 1.2) for i, (x, y, z) in enumerate(((0, 8.95, -.2), (-.3, 8.75, -.1), (.3, 8.75, -.1), (.05, 9.35, -.15), (-1.05, 7.0, 0), (1.05, 7.0, 0), (-1.1, 7.4, .05), (1.1, 7.4, .05)))]; [m.b(1.9*math.cos(a), 0, 1.7*math.sin(a), .35, .6+.3*(i % 2), .35, (0xFF6A1E, 0xFFA82E)[i % 2], (0, 40*i, 0), 1.2) for i, a in enumerate(np.arange(.4, 6.4, .9))]
    m.man(-1.9, -1.3, 0, 200, 0x8C2F2A) if False else None
    with m.at(-1.95, 0, -1.0, 200, .36): m.man(0, 0, 0, 0, 0x2B5F94, CREAM)
    return m
def x7(): return pret(False)
def x8(): return pret(True)
# ---------------- ผีแบบเหลี่ยม น่ากลัวขึ้น (แบบทดลอง) ----------------
from contextlib import contextmanager
@contextmanager
def T(m, t):
    o = getattr(m, 'tag', None); m.tag = t
    try: yield m
    finally: m.tag = o
HAIR, BRUISE, PIT, GORE, DRY = 0x15110F, 0x5B4048, 0x120C0E, 0x7A1218, 0x4A0E12
def dread(m, sk, eyes=(0xFF2A1A, 0xFF2A1A), mouth='smile', blood=1, bruise=BRUISE):
    """หน้าในกรอบหัว: เบ้าตาช้ำลึก ตาเรืองดวงเล็ก"""
    m.cy(0, -.3, 0, .72, .4, sk, .8); m.cy(0, .02, 0, 1.24, 1.12, sk); m.cy(0, -.06, 0, 1.0, 1.24, sk, .97); m.bc(0, .47, -.64, .13, .2, .1, sk, f=.82)
    for q, e in zip((-1, 1), eyes):
        m.bc(q*.27, .52, -.56, .4, .3, .1, bruise, (0, 0, q*16)); m.bc(q*.25, .4, -.565, .26, .22, .1, bruise, (0, 0, q*45), .9); m.bc(q*.27, .62, -.6, .34, .2, .1, PIT, (0, 0, q*16)); m.bc(q*.24, .53, -.6, .22, .2, .1, PIT, (0, 0, q*45)); m.bc(q*.27, .82, -.6, .42, .1, .14, sk, (0, 0, q*16), .7)
        if e: m.bc(q*.25, .59, -.65, .11, .1, .06, e, (0, 0, q*16), 1.1)
        m.b(q*.3, .16, -.6, .05, .28, .06, bruise, f=.8); m.b(q*.18, .27, -.6, .04, .15, .06, bruise, f=.8)
    if mouth == 'smile':
        m.b(0, .1, -.6, .5, .1, .08, PIT); m.two(.33, .19, -.585, .22, .09, .08, PIT, (0, 0, 40)); m.two(.45, .33, -.5, .06, .16, .1, GORE); [m.b(x, .11, -.63, .075, .07, .05, 0xCFC4A8, f=1-.1*(i % 2)) for i, x in enumerate((-.2, -.1, 0, .1, .2))]
    elif mouth == 'gape':
        m.b(0, -.12, -.58, .5, .42, .12, PIT); [m.b(x, .2, -.64, .08, .11+.05*(i % 2), .05, 0xD8CDB0) for i, x in enumerate((-.18, -.06, .06, .18))]; [m.b(x, -.12, -.64, .08, .1, .05, 0xC4B898) for x in (-.12, .02, .14)]
    elif mouth == 'fang':
        m.b(0, .02, -.6, .62, .24, .1, PIT); [m.b(x, .13, -.65, .08, .12, .05, 0xD8CDB0) for x in (-.12, 0, .12)]; m.two(.23, .04, -.655, .1, .26, .06, 0xE6DCC2); m.two(.13, .02, -.655, .08, .12, .05, 0xD0C4A4)
    else: m.b(0, .15, -.6, .42, .06, .08, PIT); m.two(.23, .11, -.59, .1, .06, .08, PIT, (0, 0, -30))
    if blood: m.b(.2, -.1, -.615, .08, .26, .05, GORE); m.b(.1, -.02, -.61, .06, .14, .05, GORE, f=.85); m.b(.21, -.24, -.55, .05, .2, .05, DRY)
def rags(m, hc, seed=0, L=2.6, n=15, cover=None, top=True):
    """ผมยาวยุ่งเป็นปอย cover = ข้างที่ผมปิดหน้า"""
    r = random.Random(seed)
    if top: m.cy(0, .94, .03, 1.38, .26, hc); m.cy(0, 1.14, .05, 1.12, .16, hc, 1.15); m.b(0, .1, .4, 1.16, 1.0, .46, hc); [m.bc(.42*math.sin(a), 1.24, .05-.42*math.cos(a), .24, .13, .62, hc, (r.uniform(14, 26), -math.degrees(a), r.uniform(-8, 8)), r.choice((1, 1.25, 1.4))) for a in np.arange(0, 6.2, .62)]; [m.bc(r.uniform(-.4, .4), 1.36, r.uniform(-.3, .4), .07, .34, .07, hc, (r.uniform(-40, 40), 0, r.uniform(-50, 50)), 1.3) for _ in range(5)]
    for i in range(n):          # จากข้างแก้มอ้อมไปด้านหลัง
        a = math.radians(-22+224*i/(n-1)); l = L*r.uniform(.62, 1.08); u, w = math.cos(a), math.sin(a); k = r.uniform(.22, .34)
        m.bc(.68*u+.05*u, 1.0-l/2, .62*w+.05, k, l, .16, hc, (r.uniform(-3, 4)-3*w, 90-math.degrees(a), r.uniform(-4, 4)), r.choice((1, 1.18, 1.4)))
        m.bc(.72*u, 1.0-l-.16, .66*w+.05, k*.45, .5, .1, hc, (0, 90-math.degrees(a), r.uniform(-9, 9)), 1.2)
    for q in (-1, 1): m.bc(q*.53, .35, -.5, .2, 1.4, .14, hc, (3, q*-30, q*3), 1.25); m.bc(q*.38, .98, -.55, .4, .22, .14, hc, (0, q*-18, q*24), 1.1)
    if cover: [m.bc(cover*(.1+.13*i), .28-.12*(i % 3), -.69-.02*(i % 2), .16, 1.62+.3*(i % 2), .09, hc, (2, 0, cover*(-3+2*i)), (1, 1.3, 1.12, 1.4)[i % 4]) for i in range(4)]
def claw(m, h, d, sk, nail, k=1., n=4):
    """มือนิ้วยาว h=ข้อมือ d=ทิศนิ้ว"""
    h, d = V(*h), V(*d); d = d/np.linalg.norm(d); limb(m, h-d*.05, h+d*.36*k, .5*k, .3*k, sk)
    for i in range(n): a = h+d*.32*k+V(.15*(i-(n-1)/2)*k, 0, 0); b = a+d*.5*k+V(.05*(i-(n-1)/2), 0, -.05); limb(m, a, b, .12*k, .13*k, sk, .9); limb(m, b, b+d*.42*k+V(0, -.1*k, .05), .085*k, .09*k, nail)
def arm3(m, s, e, h, sk, w=.5, nail=0x1E1412, k=1., f=1, dn=None):
    limb(m, s, e, w*1.05, w*1.1, sk, f, .12); limb(m, e, h, w*.86, w*.9, sk, f*.95, .1); m.bc(*e, w*.98, w*.98, w*.98, sk, (0, 45, 0), f*.9); claw(m, h, dn if dn is not None else V(*h)-V(*e), sk, nail, k)
def tatters(m, cols, y0, y1, rx, rz, seed, n=14, w=.42, flare=.12):
    """ชายผ้าขาดเป็นริ้ว"""
    r = random.Random(seed)
    for i in range(n): a = i*2*math.pi/n+r.uniform(-.1, .1); l = (y0-y1)*r.uniform(.6, 1.); m.bc(rx*math.sin(a), y0-l/2, rz*math.cos(a), w*r.uniform(.8, 1.1), l, .1, cols[i % len(cols)], (0, math.degrees(a), r.uniform(-5, 5)), r.uniform(.85, 1.1))
def torn(m, a, w, l, c, seed, rib=None):
    """ใบตองขาด a=(โคน, ปลาย)"""
    r = random.Random(seed); p, q = V(*a[0]), V(*a[1]); limb(m, p, q, .1, .1, rib or 0x6E6A3A); n = max(3, int(l))
    for i in range(n):
        t = (i+.5)/n; k = w*(1-abs(t-.42)*1.25)
        for s in (-1, 1):
            u = (q-p)/np.linalg.norm(q-p); c0 = p+(q-p)*t; x = np.cross(u, V(0, 0, 1)); x /= np.linalg.norm(x); b = c0+x*s*k*r.uniform(.8, 1.05)+V(0, -.12-.1*r.random(), .06); limb(m, c0, b, np.linalg.norm(q-p)/n*.8, .06, c, r.uniform(.78, 1.12))
def roots(m, c, seed, n=9, y=.75, rr=(.45, 1.5), w=.3):
    r = random.Random(seed)
    for i in range(n): a = i*2*math.pi/n+r.uniform(-.2, .2); u, v = math.cos(a), math.sin(a); R = rr[1]*r.uniform(.75, 1.1); P = [(rr[0]*u, y, rr[0]*.7*v), (.66*R*u, y*.38, .6*R*v), (R*u, -.12, R*.9*v)]; limb(m, P[0], P[1], w, w, c, r.uniform(.8, 1.05), .1); limb(m, P[1], P[2], w*.7, w*.7, c, r.uniform(.75, 1), .08)
def gore(m, y, seed, L=1.):
    """ไส้: หัวใจเรืองแดง ปอดคล้ำ ลำไส้ยาว"""
    r = random.Random(seed); m.cy(0, y-.5, 0, .5, .6, 0x8E3A36); [m.bc(.0, y-.55-.24*i, .22, .3-.02*i, .17, .26, 0xB9AE92, f=1-.06*(i % 2)) for i in range(9)]
    m.two(.4, y-1.45, .02, .46, .95, .42, 0x6E2529, (0, 0, 9)); m.two(.4, y-1.5, -.18, .3, .6, .16, 0x8E3438, (0, 0, 9)); m.bc(.04, y-.95, -.26, .36, .42, .32, 0xE0261C, (0, 0, 32), 1.05); m.b(-.02, y-.78, -.24, .13, .3, .13, 0x7A1A20)
    for i in range(8):
        a = i*6.28/8+.3; q = .24 if i % 2 else .34; P = [(q*math.cos(a), y-1.3, q*math.sin(a))]; l = L*(.62 if i % 2 else .85)*r.uniform(.85, 1.1)
        for j in range(4): P.append((P[-1][0]+.17*math.cos(a+j*1.7), P[-1][1]-.72*l*(.8+.1*j), P[-1][2]+.17*math.sin(a+j*1.7)))
        m.path(P, (.27, .23, .19, .12), (0x7E1C20, 0xA8524A, 0x541418, 0x8E3A36)[i % 4], rod=True)
def sparks(m, c, n, y0, y1, seed, R=1.7):
    r = random.Random(seed); [m.bc(R*math.cos(i*2.4), r.uniform(y0, y1), R*.8*math.sin(i*2.4), .1, .13, .1, c, (30, 40*i, 0), 1.1) for i in range(n)]
def lost(sk, hc, seed, eyes, mouth, L, extra=None, cover=None, n=15):
    m = M(); y = 4.7
    with T(m, 'head'), m.at(0, y, 0, 0, 1.3): dread(m, sk, eyes, mouth); rags(m, hc, seed, L, n, cover); m.cy(0, -.42, 0, .8, .2, DRY); [m.bc(.36*math.cos(a), -.45, .36*math.sin(a), .16, .34, .1, GORE, (0, 90-math.degrees(a), 0), .7+.3*(i % 2)) for i, a in enumerate(np.arange(0, 6.2, .8))]; extra and extra(m)
    guts(m, y, seed)
    with T(m, 'orbit'): sparks(m, 0xFF5A2A, 5, 1.6, 4.2, seed)
    return m
def x1(): return lost(0xCFC3B6, HAIR, 3, (0xFF2A1A, 0xFF2A1A), 'smile', 2.7)
def x2():
    def old(m):
        m.path([(0, .02, -.62), (0, -.35, -.86), (.08, -.85, -.8), (0, -1.35, -.98)], (.24, .2, .13), 0x8E2228); [m.b(q*.42, .3, -.52, .22, .04, .1, 0x5E5647, (0, 0, q*30)) for q in (-1, 1)]; [m.b(0, .98-.0*i+.07*i, -.58, .5-.1*i, .035, .1, 0x5E5647) for i in range(2)]
    return lost(0x857B69, 0x7F7A70, 8, (0xFFD23A, None), 'gape', 2.3, old, n=12)
def x3():
    m = M(); sk = 0x6E4E3A
    with m.at(0, 1.5, 0):
        with T(m, 'body'):
            H = fig(m, sk, ('wrap', 0x4A1A16, 0x2A1210), None, 0, (2.3, 3.0, -.1), (-2.3, 3.0, -.1), (.7, .5), (-.7, .7), w=1.1, hr=(0, 1, .2), hl=(0, 1, .2)); tatters(m, (0x4A1A16, 0x34120F, 0x5A241C), 1.95, .75, 1.08, .64, 4, 12, .4); [m.b(q*.42, 2.4+.24*i, -.5, .66-.05*(2-i), .08, .08, sk, (0, 0, q*8), .66) for q in (-1, 1) for i in range(3)]; [m.bc(q*.3, 3.3, -.55, .5, .06, .04, 0x2C2622, (0, 0, q*38)) for q in (-1, 1)]
            [m.bc(.62*math.sin(a), 3.86-.42*math.cos(a)*.8, -.56, .13, .24, .12, 0xCFC4A8, (0, 0, math.degrees(a)), 1-.08*(i % 2)) for i, a in enumerate(np.linspace(-1.15, 1.15, 8))]; m.bc(0, 3.38, -.6, .3, .32, .2, 0xCFC4A8); m.two(.07, 3.42, -.7, .08, .1, .04, PIT)
            m.rod((-1.25, 1.0, .78), (1.25, 4.9, .78), .3, 0x4E3520); m.rod((-1.25, 1.0, .78), (-.68, 1.9, .78), .5, 0x4E3520, 1.1); m.rod((.68, 4.0, .78), (1.25, 4.9, .78), .5, 0x4E3520, 1.1)
        with T(m, 'head'), m.at(0, 4, 0, 0, 1.12):
            dread(m, sk, (0xFF8A1E, 0xFF8A1E), 'fang', 1, 0x3A2622); rags(m, 0x1C1613, 6, 1.15, 13); [m.bc(-.4+.2*i, 1.28, -.1+.12*(i % 2), .16, .5, .16, 0x1C1613, (-14+10*(i % 3), 0, 24-12*i), 1.2) for i in range(5)]
        for q in (-1, 1):
            with T(m, 'armR' if q > 0 else 'armL'):
                claw(m, (q*2.3, 3.0, -.2), (q*.5, -.5, -.8), sk, 0x1A1210, 1.15)
                with m.at(q*3.0, 3.05, .4, 0, 1.12, -80, q*12):
                    m.cy(0, 0, 0, 3.1, .12, 0x6A5030); m.cy(0, .06, 0, 2.7, .1, 0x8C7448); [m.b(-1.0+.5*i, .13, 0, .09, .08, 2.4*math.cos((i-2)*.45), 0x5C4628) for i in range(5)]; [m.b(0, .15, -1.0+.5*i, 2.4*math.cos((i-2)*.45), .07, .09, 0x5C4628) for i in range(5)]
                    m.cy(q*.55, .1, .35, .8, .1, 0x1C1410); m.cy(-q*.5, .1, -.6, .5, .1, 0x1C1410); m.bc(q*.2, .24, -.2, 1.5, .05, .16, 0x4A1A16, (0, 35, 0))
    return m
def wraith(m, sk, skirt, seed, w=.86, hem=.35):
    """ลำตัวผอม ซี่โครงขึ้น ผ้านุ่งขาด"""
    m.b(0, 2.2, 0, 1.62*w, 1.15, .82, sk, f=.93); m.b(0, 3.0, 0, 1.98*w, .95, .95, sk); m.two(.62*w, 3.78, -.4, .56*w, .1, .1, sk, (0, 0, 9), .74)
    m.b(0, 1.0, 0, 1.96*w, 1.32, 1.12, skirt[0], f=.8); m.b(0, 2.08, 0, 2.02*w, .28, 1.14, skirt[1]); tatters(m, skirt, 2.12, .95, 1.03*w, .62, seed, 14, .44); tatters(m, skirt, 1.35, hem, 1.08*w, .68, seed+1, 15, .4)
def rag(m, c, c2, w=.86):
    """สไบเก่า พาดเฉียง ชายขาด"""
    m.b(0, 2.95, 0, 2.04*w, .78, 1.02, c, f=.88); m.b(0, 2.88, 0, 2.06*w, .1, 1.04, c2); [m.bc(-.1, 3.36, z*.56, .56, 1.7, .08, c, (0, 0, 44), .96) for z in (-1, 1)]; m.b(-.74*w, 3.92, 0, .56, .12, 1.16, c); [m.bc(-.95*w+.17*i, 3.2-.16*(i % 2), .6, .2, 1.7+.4*(i % 2), .07, c, (4, 0, 3*i-3), .8+.12*(i % 2)) for i in range(4)]
def x4():
    m = M(); sk = 0x8C9C7E; w = .86; leaf = (0x3E4F28, 0x5A5A2C, 0x4A3E22)
    with T(m, 'body'):
        wraith(m, sk, (0x2C3A22, 0x4A4A26, 0x38462A, 0x4A3A20), 11); rag(m, 0x4E5E34, 0x2C3A22); roots(m, 0x3E3220, 5, 10, .85)
        [torn(m, ((q*.35, 2.6, .7), (q*x, y, 1.0)), .5, 5, leaf[i % 3], 20+i) for i, (q, x, y) in enumerate(((-1, 1.75, 4.9), (1, 1.75, 5.1), (-1, 2.1, 3.3), (1, 2.15, 3.5)))]
        m.b(.5, 2.35, -.45, .3, .5, .05, 0x5F7050); m.b(-.3, 2.6, -.44, .06, .6, .06, 0x4A5A40)
    with T(m, 'armR'): arm3(m, (1.12, 3.62, 0), (1.62, 2.75, -.35), (1.55, 2.35, -1.45), sk, .44, 0x1E2614, 1.2, dn=(0, -.15, -1))
    with T(m, 'armL'): arm3(m, (-1.12, 3.62, 0), (-1.5, 2.45, .1), (-1.5, 1.25, -.3), sk, .44, 0x1E2614, 1.2)
    with T(m, 'head'), m.at(0, 4, 0, 0, 1.12, 5): dread(m, sk, (0xD8FF7A, 0xD8FF7A), 'slit', 1, 0x3E4A38); rags(m, HAIR, 13, 3.0, 17, -1)
    with T(m, 'orbit'): [m.bc(1.8*math.cos(i*1.6), .9+.8*i, 1.5*math.sin(i*1.6), .3, .04, .12, 0x5A5A2C, (20*i, 60*i, 25)) for i in range(5)]
    return m
def x5():
    m = M(); sk = 0x9AA07E; dull, leaf = 0x9A7A34, (0x2E4A26, 0x4A5A2A, 0x3A3A1E)
    with T(m, 'body'):
        wraith(m, sk, (0x24381E, 0x4E5424, 0x2E4A26, 0x3E3A1E), 31, hem=.1); m.b(0, 2.86, 0, 1.76, .86, 1.0, 0x24381E); [m.b(0, y, 0, 1.79, .09, 1.03, dull, f=.85) for y in (2.84, 3.66)]; m.b(0, 2.04, 0, 1.8, .34, 1.18, dull); m.bc(0, 2.2, -.62, .4, .4, .08, dull, (0, 0, 45), 1.15); beads(m, dull, .6, 9, .16)
        [m.bc(q*(.2+.32*i), 1.15, -.72, .3, 1.75-.2*i, .08, leaf[i % 3], (-4, 0, q*(4+5*i)), .95) for q in (-1, 1) for i in range(3)]; roots(m, 0x3A301E, 9, 12, .9, (.5, 1.9), .34)
        [torn(m, ((.25*math.sin(a), 2.7, .72), (2.9*math.sin(a), 3.0+2.9*math.cos(a), 1.15)), .62, 6, leaf[i % 3], 40+i) for i, a in enumerate(np.linspace(-1.5, 1.5, 7))]
    for q in (-1, 1):
        with T(m, 'armR' if q > 0 else 'armL'): arm3(m, (q*1.12, 3.62, 0), (q*1.75, 2.7, -.05), (q*1.95, 1.95, -.95), sk, .46, 0x2A1C10, 1.3, dn=(q*.15, -.55, -1)); limb(m, (q*1.3, 3.3, 0), (q*1.48, 3.05, 0), .62, .64, dull)
    with T(m, 'head'), m.at(0, 4, 0, 0, 1.12, 3):
        dread(m, sk, (0xFF2A1A, 0xFF2A1A), 'smile', 1, 0x3A4030); rags(m, HAIR, 17, 3.0, 17); m.cy(0, .98, 0, 1.46, .2, dull); m.cy(0, 1.18, 0, 1.14, .22, dull, .85); m.cy(0, 1.4, 0, .8, .24, dull, 1.05); m.cy(0, 1.64, 0, .46, .34, dull, .85); m.cy(0, 1.98, 0, .2, .5, dull); [m.bc((i-2)*.27, 1.24+.1*(2-abs(i-2)), -.7+.05*abs(i-2), .2, .36, .08, dull, (0, 0, 45), .9) for i in range(5)]; m.b(-.2, .1, -.655, .035, .42, .03, 0x2C3222); m.b(-.33, .3, -.64, .2, .035, .05, 0x2C3222, (0, 0, 35))
    with T(m, 'orbit'): sparks(m, 0xC8FF6A, 6, 1.2, 5.2, 3, 2.3)
    return m
def x6():
    m = M(); sk = 0xB7A594; bk, bk2 = 0x3E2C1E, 0x59402A; dull = 0x8E6E30
    with T(m, 'body'):
        wraith(m, sk, (0x4E1620, 0x6A4A24, 0x3A1018, 0x5C1E28), 51); rag(m, 0x6A2A38, dull); roots(m, bk, 14, 12, .95, (.5, 2.0), .36)
        [m.b(-.62+.2*(i % 2), 2.3+.36*i, -.47, .46-.08*(i % 2), .3, .14, (bk, bk2)[i % 2], (0, 0, 8*(i % 3-1))) for i in range(5)]; [m.b(-.86, 2.3+.4*i, -.05, .14, .36, .8, (bk2, bk)[i % 2]) for i in range(4)]
        [m.b(0, 1.72-.17*i, 0, 1.86, .15, 1.24, c, f=.8) for i, c in enumerate((0xA83A54, 0xB8862E, 0x2E6A4C))]; [m.bc(.55+.2*i, 1.0-.1*i, -.72, .17, 1.3, .05, c, (-3, 0, 5*i), .8) for i, c in enumerate((0xA83A54, 0xB8862E, 0x2E6A4C))]
    with T(m, 'armR'): arm3(m, (1.12, 3.62, 0), (1.6, 2.8, -.3), (1.5, 2.55, -1.35), sk, .44, 0x2A1412, 1.2, dn=(0, -.2, -1)); m.b(1.52, 2.62, -1.0, .54, .3, .16, dull)
    with T(m, 'armL'):
        S, E, H = (-1.15, 3.65, .05), (-1.95, 2.75, .1), (-2.1, 1.7, -.75); limb(m, S, E, .66, .68, bk, 1, .2); limb(m, E, H, .54, .56, bk2, .9, .16); m.bc(-1.55, 3.3, 0, .74, .34, .78, 0xA83A54, (0, 0, 48), .75); m.bc(-1.7, 3.1, 0, .72, .18, .76, 0xB8862E, (0, 0, 48), .75)
        for a, b, c in (((-1.75, 3.0, .1), (-2.6, 3.9, .3), (-2.7, 4.6, .1)), ((-2.0, 2.7, .1), (-2.9, 2.9, .4), (-3.3, 3.5, .3)), ((-1.5, 3.4, .1), (-1.75, 4.3, .4), (-2.1, 4.9, .4))): limb(m, a, b, .24, .24, bk, 1, .06); limb(m, b, c, .14, .14, bk2, .9)
        for i in range(4): b = V(-2.45+.24*i, 1.05-.08*(i % 2), -1.15); limb(m, H, b, .17, .17, bk, .9, .05); limb(m, b, b+V((i-1.5)*.1, -.55, -.12), .1, .1, bk2, .8)
    with T(m, 'head'), m.at(0, 4, 0, 0, 1.12, 4):
        dread(m, sk, (None, 0xFFC23A), 'slit', 1, 0x5E4640); rags(m, HAIR, 23, 3.0, 17); [m.b(-.42+.12*(i % 2), .02+.24*i, -.56-.02*(i % 2), .3, .22, .16, (bk, bk2)[i % 2], (0, 25, 6*(i % 3-1))) for i in range(5) if i != 2]
        [limb(m, (-.35-.1*i, 1.15, .1), (-.75-.25*i, 1.75+.25*(i % 2), .15), .15, .15, bk) or limb(m, (-.75-.25*i, 1.75+.25*(i % 2), .15), (-.7-.4*i, 2.25, .05), .09, .09, bk2) for i in range(2)]
    with T(m, 'orbit'): r = random.Random(4); [m.bc(2.1*math.cos(i*1.3), r.uniform(.8, 5), 1.8*math.sin(i*1.3), .2, .05, .15, 0x6A2A38, (r.uniform(0, 90), 40*i, 20)) for i in range(7)]
    return m
# ---------------- ผีพายุ 6 ตัว และเปรตยักษ์ แบบเหลี่ยม (แบบทดลอง) ----------------
BOLT, HOT, AQUA, AMB = 0x7FDCFF, 0xE8FBFF, 0x3CFFB0, 0xFFC860
SPIV = {}
def bolt(m, P, w=.09, c=BOLT):
    for a, b in zip(P, P[1:]): limb(m, a, b, w, w, c, 1, w*.5)
def zig(m, a, b, n, amp, w, seed, c=BOLT):
    r = random.Random(seed); a, b = V(*a), V(*b); P = [a]+[a+(b-a)*i/n+V(r.uniform(-amp, amp), r.uniform(-amp, amp)*.4, r.uniform(-amp, amp)) for i in range(1, n)]+[b]; bolt(m, P, w, c); return P
def leg2(m, q, sk, hip, kn, ft, w=.6, foot=None, toe=0x1E1412, f=1):
    with T(m, 'legR' if q > 0 else 'legL'):
        limb(m, hip, kn, w, w, sk, f, .12); limb(m, kn, ft, w*.84, w*.86, sk, f*.95, .1); m.bc(*kn, w*.95, w*.95, w*.95, sk, (0, 45, 0), f*.9); x, y, z = ft; m.b(x, 0, z-w*.35, w*1.15, .26, w*1.9, foot or sk, f=f*.95)
        if foot is None: [m.b(x+(i-1)*w*.36, 0, z-w*1.42, w*.22, .16, w*.42, toe) for i in range(3)]
def s1():   # เปรตยักษ์
    m = M(); sk, dk = 0x76827E, 0x3A4442
    for q in (-1, 1): leg2(m, q, sk, (q*.36, 3.95, .1), (q*.6, 2.1, -.22), (q*.56, .24, .14), .4)
    with T(m, 'body'):
        m.b(0, 3.75, .1, 1.05, .45, .62, sk, f=.9); m.b(0, 4.1, .1, .5, 1.2, .38, sk, f=.8); m.b(0, 5.15, .14, .98, 1.5, .5, dk); m.b(0, 5.1, -.2, .13, 1.6, .1, sk, f=1.1); m.b(0, 6.55, .1, 1.75, .28, .56, sk, f=1.06); m.two(.42, 6.76, -.2, .72, .1, .12, sk, (0, 0, -8), 1.2)
        [m.bc(q*.33, 6.35-.27*i, -.17, .62-.03*i, .13, .1, sk, (0, 0, q*13), 1.08) or m.b(q*(.56-.02*i), 6.26-.27*i, .12, .1, .13, .56, sk, f=.95) for q in (-1, 1) for i in range(5)]; [m.b(0, 4.15+.24*i, .4, .2, .15, .16, sk, f=1.12) for i in range(11)]
        tatters(m, (0x5A1C1E, 0x46151A, 0x6A2A24), 4.12, 2.7, .58, .42, 3, 13, .3); m.b(0, 4.0, .1, 1.16, .22, .72, 0x5A1C1E); [m.b(-.24+.17*i, 2.15-.25*(i % 2), -.36, .18, 1.9+.25*(i % 2), .07, (0x5A1C1E, 0x46151A)[i % 2], (-3, 0, 2*i-3)) for i in range(4)]
        limb(m, (0, 6.7, .1), (0, 7.2, -.08), .32, .32, sk, .95, .1); limb(m, (0, 7.1, -.06), (0, 7.6, -.25), .26, .26, sk, 1, .1); m.b(0, 7.05, -.24, .14, .2, .12, sk, f=1.15)
    with T(m, 'armL'): arm3(m, (-.98, 6.6, .05), (-1.5, 4.7, .3), (-1.5, 2.6, -.25), sk, .34, 0x15120F, .95)
    with T(m, 'armR'): arm3(m, (.98, 6.6, .05), (1.62, 5.1, -.3), (1.6, 3.75, -1.6), sk, .34, 0x15120F, .95, dn=(0, -1, -.45))
    with T(m, 'head'), m.at(0, 7.5, -.5, 0, .9, -24):
        dread(m, sk, (0xFF3A20, 0xFF3A20), 'pin', 0, 0x4A3638); m.b(0, .06, -.6, .2, .2, .1, sk, f=.7); m.b(0, .1, -.64, .1, .12, .07, PIT); m.two(.4, .12, -.5, .12, .36, .12, sk, f=.7); rags(m, 0x141414, 7, 2.3, 11)
    return m
def s2():   # ผีฟ้าผ่า
    m = M(); sk, dk = 0x2A2E36, 0x1C1F26
    for q in (-1, 1):
        leg2(m, q, sk, (q*.42, 2.0, 0), (q*.55, 1.1, -.2), (q*.55, .24, .08), .62)
        with T(m, 'legR' if q > 0 else 'legL'): zig(m, (q*.5, 1.7, -.42), (q*.6, .3, -.42), 4, .14, .07, 3+q); zig(m, (q*.6, .15, -.5), (q*1.5, .06, -1.1), 3, .16, .07, 6+q)
        with T(m, 'armR' if q > 0 else 'armL'):
            arm3(m, (q*1.15, 3.6, 0), (q*2.0, 3.75, -.15), (q*2.2, 5.0, -.35), sk, .5, 0x9FB4C4, 1.2); zig(m, (q*1.2, 3.62, -.32), (q*2.0, 3.8, -.46), 3, .1, .07, 9+q); zig(m, (q*2.0, 3.9, -.42), (q*2.2, 5.0, -.6), 3, .1, .07, 12+q)
            zig(m, (q*2.2, 5.5, -.4), (q*2.9, 9.4, .2), 7, .42, .16, 20+q, HOT); zig(m, (q*2.4, 7.2, 0), (q*3.4, 8.2, .3), 3, .25, .09, 24+q)
    with T(m, 'body'):
        m.b(0, 2.1, 0, 1.5, 1.2, .8, dk); m.b(0, 2.95, 0, 1.95, 1.0, .98, sk); m.two(.44, 3.3, -.46, .7, .5, .1, sk, f=1.25); [m.b(q*.36, 2.25+.24*i, -.42, .5, .1, .08, sk, (0, 0, q*9), 1.35) for q in (-1, 1) for i in range(3)]
        m.b(0, 1.72, 0, 1.75, .4, .98, 0x4A1E1C); tatters(m, (0x4A1E1C, 0x2E1514, 0x5C2A22), 2.0, .85, .9, .56, 5, 13, .38)
        for i, (a, b) in enumerate((((0, 3.9, -.54), (-.75, 3.1, -.54)), ((-.1, 3.6, -.54), (.7, 3.2, -.54)), ((-.3, 3.3, -.53), (.15, 2.2, -.48)), ((.2, 2.9, -.52), (.65, 2.3, -.46)), ((.9, 3.8, -.1), (.98, 2.9, .3)), ((-.5, 3.8, .52), (.4, 2.4, .45)))): zig(m, a, b, 4, .1, .075, 40+i)
        m.bc(0, 3.2, -.5, .26, .26, .16, HOT, (0, 0, 45))
    with T(m, 'head'), m.at(0, 4, 0, 0, 1.08):
        dread(m, sk, (HOT, HOT), 'gape', 0, dk); [m.bc(.45*math.sin(a), 1.35+.1*(i % 2), .05-.42*math.cos(a), .17, .85+.3*(i % 3), .17, 0x14161B, (28*-math.cos(a), 0, -28*math.sin(a)), 1.2) for i, a in enumerate(np.arange(0, 6.2, .57))]; m.cy(0, 1.0, .02, 1.32, .24, 0x14161B); zig(m, (.1, 1.0, -.66), (-.5, .75, -.62), 3, .08, .06, 61); zig(m, (.5, .5, -.58), (.3, 0, -.64), 3, .06, .06, 62)
    return m
s2.walk = True
def ring(m, r, y, c, n=18, w=.1): [m.bc(r*math.cos(a), y, r*math.sin(a), w, .05, 2*math.pi*r/n*.86, c, (0, -math.degrees(a), 0)) for a in np.arange(n)*2*math.pi/n]
def s3():   # พรายสายฝน
    m = M(); sk = 0x86AAA0; hc = 0x0E1514
    with T(m, 'body'):
        m.cy(0, .0, -.2, 6.2, .12, 0x1F4A4C); m.cy(0, .1, -.2, 4.4, .06, 0x2F6A68); ring(m, 1.7, .2, AQUA); ring(m, 2.6, .17, AQUA, 24, .08); [m.cy(x, .14, z, d, .08, 0x3E7A34, f) for x, z, d, f in ((2.4, -1.4, .9, 1), (-2.5, .4, 1.1, .85), (1.7, 1.7, .8, .9), (-1.4, -2.3, .6, 1.1))]
        m.b(0, 1.6, 0, 1.4, 1.3, .8, sk, f=.85); m.b(0, 2.7, -.06, 1.72, 1.15, .92, sk); m.b(0, 2.5, -.06, 1.8, .95, 1.0, 0x24504A); tatters(m, (0x24504A, 0x1B3C3A, 0x2F645A), 2.7, .15, .88, .56, 8, 16, .4); m.b(0, .1, 0, 1.6, 2.0, .9, 0x1B3C3A); [m.bc(q*.4, 3.4, z*.52, .3, 1.0, .07, 0x24504A, (0, 0, q*14)) for q in (-1, 1) for z in (-1, 1)]
    for q in (-1, 1):
        with T(m, 'armR' if q > 0 else 'armL'): arm3(m, (q*1.0, 3.5, 0), (q*2.05, 2.55, -.35), (q*1.9, .95, -1.55), sk, .42, 0x0E1514, 1.35, dn=(q*.1, -.7, -1)); [m.bc(q*(1.75+.12*i), 1.55-.1*i, -1.2, .07, .7, .07, 0x4E8A44, (0, 0, 12*i)) for i in range(3)]
    with T(m, 'head'), m.at(0, 3.8, -.3, 0, 1.15, -6):
        dread(m, sk, (0xE8FBFF, None), 'slit', 0, 0x2A4A46); rags(m, hc, 19, 3.7, 21, 1); rags(m, hc, 27, 3.0, 13, None, False); [m.bc(-.62+.05*i, -.1, -.66, .14, 2.0+.2*i, .09, hc, (3, 0, 3), 1.3) for i in range(2)]; m.path([(.45, .9, -.55), (.62, .3, -.7), (.5, -.5, -.76)], (.1, .08), 0x4E8A44)
    with T(m, 'orbit'): [m.bc(2.0*math.cos(i*1.05), .6+.7*(i % 5), 1.8*math.sin(i*1.05), .1, .3, .1, AQUA, (0, 30*i, 0)) for i in range(7)]
    return m
s3.walk = True; SPIV['s3'] = dict(head=(0, 3.8, -.2), armR=(1.0, 3.5, 0), armL=(-1.0, 3.5, 0))
def s4():   # ขุนศึกหัวขาด
    m = M(); sk, rd, ir, gd = 0x8E9486, 0x6A1A1C, 0x3A3E46, 0x9A7A34
    for q in (-1, 1): leg2(m, q, 0x4A1416, (q*.5, 2.1, 0), (q*.55, 1.15, -.15), (q*.55, .3, .1), .82, 0x2A2420); 
    with T(m, 'body'):
        m.b(0, 2.1, 0, 2.05, 1.85, 1.12, ir); [m.b(-.75+.3*i, 2.25+.32*j, -.6, .26, .26, .08, ir, f=1.25+.15*((i+j) % 2)) for i in range(6) for j in range(5)]; m.b(0, 3.75, 0, 1.7, .26, 1.2, rd); m.b(0, 1.95, 0, 2.15, .3, 1.24, gd); m.bc(0, 2.1, -.68, .5, .5, .1, gd, (0, 0, 45), 1.15); m.bc(0, 3.35, -.67, .36, .36, .1, 0xB3262E, (0, 0, 45))
        tatters(m, (rd, 0x4A1416, 0x7A2A24), 2.0, .7, 1.02, .62, 9, 14, .46); m.b(0, 1.5, 0, 1.95, .5, 1.1, rd, f=.8)
        for a, b in (((.55, 3.0, -.6), (1.2, 3.7, -1.9)), ((-.6, 2.7, .5), (-1.1, 3.5, 1.7)), ((.3, 3.5, .5), (.7, 4.5, 1.6))): limb(m, a, b, .09, .09, 0x6B4A2A); u = (V(*b)-V(*a)); limb(m, V(*b)-u*.2, b, .34, .05, 0xCFC4A8); limb(m, V(*b)-u*.2, b, .05, .34, 0xCFC4A8)
    with T(m, 'armR'):
        arm3(m, (1.3, 3.6, 0), (2.15, 3.3, -.3), (2.3, 4.45, -.8), sk, .62, 0x3A2A20, 1); m.b(1.45, 3.45, 0, 1.0, .3, 1.2, rd); m.b(1.6, 3.1, 0, .95, .34, 1.1, rd, (0, 0, -12), .8); m.b(1.45, 3.72, 0, 1.02, .08, 1.22, gd); m.b(2.2, 3.6, -.5, .7, .5, .72, ir)
        G = V(2.35, 4.85, -.95); U = V(.12, 1, -.12); limb(m, G-U*.55, G+U*.35, .2, .2, 0x4A2E1A); limb(m, G+U*.33, G+U*.45, .7, .7, gd); [limb(m, G+U*(.4+.62*i)+V(.05*i*i*.6, 0, 0), G+U*(.4+.62*(i+1))+V(.05*(i+1)**2*.6, 0, 0), (.34, .4, .46, .42, .22)[i], .1, (0x5E564E, 0x676460, 0x5C4A3C, 0x6A6864, 0x5E564E)[i], 1, .05) for i in range(5)]
    with T(m, 'armL'):
        arm3(m, (-1.3, 3.6, 0), (-2.1, 3.1, -.2), (-2.3, 3.3, -1.25), sk, .62, 0x3A2A20, 1, dn=(0, -.6, -1)); m.b(-1.45, 3.45, 0, 1.0, .3, 1.2, rd); m.b(-1.6, 3.1, 0, .95, .34, 1.1, rd, (0, 0, 12), .8); m.b(-1.45, 3.72, 0, 1.02, .08, 1.22, gd)
        with m.at(-2.35, 1.55, -1.55, 0, .95):
            dread(m, sk, (HOT, HOT), 'fang', 1, 0x3E4640); m.cy(0, .9, .03, 1.34, .3, 0x15110F); m.cy(0, 1.18, .02, .6, .2, 0x15110F); m.b(0, 1.3, 0, .3, .55, .3, 0x15110F); m.two(.14, .22, -.66, .26, .1, .08, 0x15110F, (0, 0, -16)); m.b(0, .2, .42, 1.16, .9, .42, 0x15110F); m.cy(0, -.46, 0, .7, .2, GORE); [m.b(x, -.95+.12*i, z, .1, .6, .1, GORE) for i, (x, z) in enumerate(((-.2, 0), (.15, -.15), (0, .2)))]; [m.bc(.6*math.cos(a), .2, .55*math.sin(a), .2, 1.2, .12, 0x15110F, (0, 90-math.degrees(a), 0), 1.2) for a in np.arange(.2, 3, .55)]
    with T(m, 'head'):
        m.cy(0, 3.95, 0, .8, .22, GORE); m.cy(0, 4.1, 0, .5, .16, 0xCFC4A8); r = random.Random(2)
        for i in range(9): a = i*.7; m.bc(.3*math.cos(a), 4.45+.12*(i % 3), .3*math.sin(a), .26, .75+.25*(i % 2), .22, BOLT, (12*math.sin(a), 40*i, -12*math.cos(a)))
        [m.bc(r.uniform(-.1, .1), 4.7+.38*i, 0, .42-.1*i, .7, .42-.1*i, HOT, (0, 35*i, 6-4*i)) for i in range(4)]
    return m
s4.walk = True; SPIV['s4'] = dict(head=(0, 4, 0), armR=(1.4, 3.6, 0), armL=(-1.4, 3.6, 0))
def s5():   # ปอบคลั่ง คลานสี่ขา
    m = M(); sk, dk = 0xA8958C, 0x5E4A48; S, E = V(0, 2.85, -.9), V(0, 3.15, 1.9)
    with T(m, 'body'):
        limb(m, S, V(0, 3.2, .7), 1.7, 1.15, sk, 1, .1); limb(m, (0, 3.15, .6), E, 1.25, .85, sk, .92, .1); [m.b(q*.8, 2.35, -.7+.42*i, .16, 1.05-.06*i, .16, sk, (0, 0, q*6), 1.18) for q in (-1, 1) for i in range(5)]
        [m.bc(0, 3.85+.06*(2-abs(i-3)), -.75+.42*i, .16, .75-.07*abs(i-3), .2, 0xCFC4A8, (24, 0, 0), 1-.07*(i % 2)) for i in range(7)]; tatters(m, (0x4A1A1A, 0x34120F), 3.4, 2.1, .72, .4, 4, 1, .4); [m.bc(q*(.25+.25*i), 2.55, 1.85, .28, 1.2-.15*i, .08, (0x5A2022, 0x3E1518)[i % 2], (12, 0, q*6)) for q in (-1, 1) for i in range(3)]; m.b(0, 2.75, 1.55, 1.42, .95, .75, 0x5A2022)
    for q in (-1, 1):
        with T(m, 'armR' if q > 0 else 'armL'): arm3(m, (q*.85, 3.0, -.8), (q*1.75, 2.35, -.75), (q*1.65, .55, -1.75), sk, .5, 0x15100E, 1.4, dn=(q*.12, -.42, -1))
        with T(m, 'legR' if q > 0 else 'legL'): limb(m, (q*.6, 3.0, 1.6), (q*1.45, 2.6, .95), .56, .6, sk, .95, .1); limb(m, (q*1.45, 2.6, .95), (q*1.35, .4, 1.75), .44, .46, sk, .9, .1); m.bc(q*1.45, 2.6, .95, .55, .55, .55, sk, (0, 45, 0), .85); claw(m, (q*1.35, .35, 1.7), (q*.15, -.2, -1), sk, 0x15100E, 1.1)
    with T(m, 'head'), m.at(0, 2.5, -1.75, 0, 1.45, -3):
        m.cy(0, .3, 0, 1.24, .92, sk); m.cy(0, .1, .05, 1.1, .3, sk, .92); m.b(0, .12, -.42, 1.06, .16, .42, sk, f=.9); m.bc(0, .56, -.66, .16, .14, .1, dk)
        for q in (-1, 1): m.bc(q*.28, .68, -.57, .38, .3, .12, dk, (0, 0, q*18)); m.bc(q*.28, .69, -.6, .28, .2, .12, PIT, (0, 0, q*18)); m.bc(q*.27, .69, -.655, .13, .11, .06, 0xFF3A20, (0, 0, q*18)); m.bc(q*.28, .92, -.58, .46, .13, .16, sk, (0, 0, q*20), .72); m.bc(q*.78, .78, .12, .1, .5, .34, sk, (-20, 0, q*-52), .9); m.bc(q*1.02, .98, .16, .08, .4, .18, sk, (-20, 0, q*-52), .8)
        m.b(0, -.42, -.3, .86, .55, .62, PIT); m.bc(0, -.5, -.36, .98, .2, .86, sk, (14, 0, 0), .88); [m.b(-.44+.126*i, -.1-.08*(i % 2), -.63, .09, .28+.1*(i % 2), .08, 0xE0D4B4, f=1-.07*(i % 3)) for i in range(8)]; [m.b(-.38+.15*i, -.44, -.74, .085, .24+.07*(i % 2), .08, 0xD0C4A0) for i in range(6)]
        m.path([(0, -.35, -.55), (.05, -.5, -1.0), (.12, -.95, -1.15), (.02, -1.35, -1.05)], (.24, .22, .13), 0x9A2228); m.two(.34, -.72, -.76, .06, .3, .06, GORE); m.cy(0, 1.18, .06, 1.0, .1, 0x1A1412); [m.bc(.36*math.sin(a), 1.28, .06-.34*math.cos(a), .2, .12, .5, 0x1A1412, (20, -math.degrees(a), 0), 1.2) for a in np.arange(0, 6.2, .8)]
        r = random.Random(3); [m.bc(.58*math.cos(a), .72, .5*math.sin(a)+.08, .22, r.uniform(.8, 1.5), .1, 0x1A1412, (0, 90-math.degrees(a), r.uniform(-6, 6)), r.choice((1, 1.3))) for a in np.arange(.25, 3, .34)]
    return m
s5.walk = True; SPIV['s5'] = dict(head=(0, 2.9, -1.2), armR=(.85, 3.0, -.8), armL=(-.85, 3.0, -.8), legR=(.6, 3.0, 1.6), legL=(-.6, 3.0, 1.6))
def s6():   # กองกอยพายุ ขาเดียว
    m = M(); fur = (0x2E2118, 0x3E2D20, 0x241A14, 0x4A3828); sk = 0x7A5E48
    with T(m, 'body'):
        limb(m, (0, 2.1, .05), (0, 1.15, -.25), .85, .85, fur[1], 1, .15); limb(m, (0, 1.15, -.25), (0, .25, .1), .62, .64, sk, .85, .1); m.b(0, 0, -.25, 1.15, .32, 1.5, sk, f=.8); [m.b(-.42+.28*i, 0, -1.2, .2, .2, .5, 0x15100E) for i in range(4)]
        m.b(0, 2.0, 0, 1.6, 1.9, 1.0, fur[2]); [tatters(m, fur, 4.0-.52*i, 2.75-.52*i, 1.0-.03*i+.03*(i % 2), .64, 20+i, 13, .42) for i in range(4)]; [m.bc(q*.75, 3.95, .05*i, .3, .5, .3, fur[i % 4], (0, 30*i, q*-35)) for q in (-1, 1) for i in range(3)]
        m.path([(-.7, 3.7, -.6), (0, 2.9, -.78), (.7, 3.6, -.6)], (.09, .09), 0x3E6A34)
    for q in (-1, 1):
        with T(m, 'armR' if q > 0 else 'armL'):
            e, h = ((1.7, 2.6, .1), (1.75, 1.3, -.5)) if q > 0 else ((-1.85, 3.1, -.3), (-2.0, 3.2, -1.65)); arm3(m, (q*1.1, 3.6, 0), e, h, fur[1], .52, 0x15100E, 1.35, dn=(0, -1, -.25) if q > 0 else (0, -.3, -1)); s = V(q*1.1, 3.6, 0); r = random.Random(q)
            for A, B in ((s, V(*e)), (V(*e), V(*h))): [m.bc(*(A+(B-A)*(.2+.3*i)+V(r.uniform(-.1, .1), -.3, r.uniform(-.1, .1))), .3, .55, .5, fur[(i+1) % 4], (0, 20*i, r.uniform(-10, 10))) for i in range(3)]
    with T(m, 'head'), m.at(0, 4, 0, 0, 1.15):
        m.cy(0, .02, 0, 1.3, 1.15, fur[1]); m.cy(0, 1.12, .02, 1.05, .2, fur[2]); m.b(0, .38, -.56, .98, .56, .14, sk, f=.8)
        for q in (-1, 1): m.cy(q*.28, .5, -.6, .1, .1, PIT) if False else m.bc(q*.27, .68, -.62, .42, .42, .1, PIT, (0, 0, 45)); m.bc(q*.27, .68, -.66, .22, .22, .08, AMB, (0, 0, 45)); m.bc(q*.27, .68, -.705, .06, .2, .04, PIT); m.bc(q*.3, .96, -.62, .5, .15, .18, fur[2], (0, 0, q*22)); m.bc(q*.78, 1.3, 0, .3, .95, .24, fur[1], (0, 0, q*-38)); m.bc(q*1.02, 1.72, 0, .16, .55, .14, fur[2], (0, 0, q*-34))
        P = [(0, .3, -.6), (0, .22, -.95), (0, .05, -1.3)]; limb(m, *P[:2], .3, .3, 0x7E1C20, 1, .1); limb(m, *P[1:], .36, .36, 0x9A2A28, 1, .1); limb(m, (0, .06, -1.27), (0, -.02, -1.45), .52, .52, 0x7E1C20); limb(m, (0, -.005, -1.42), (0, -.03, -1.48), .36, .36, PIT); [m.bc(.17*math.cos(a), -.02+.17*math.sin(a), -1.5, .07, .07, .16, 0xE0D4B4) for a in np.arange(0, 6.2, .9)]
        r = random.Random(5); [m.bc(.66*math.cos(a), .55, .62*math.sin(a), .3, r.uniform(.9, 1.5), .16, fur[i % 4], (r.uniform(-8, 0), 90-math.degrees(a), r.uniform(-8, 8))) for i, a in enumerate(np.arange(-.35, 3.6, .36))]; [m.bc(.4*math.sin(a), 1.35, -.35*math.cos(a), .16, .5, .16, fur[i % 4], (-22*math.cos(a), 0, -25*math.sin(a))) for i, a in enumerate(np.arange(0, 6.2, .7))]
    return m
s6.walk = True; s6.hop = True
def s7():   # รามสูร เจ้าพายุ
    m = M(); sk, gd, rd = 0x2C6A50, 0xB08A34, 0x6A1A1C; r = random.Random(8)
    with T(m, 'body'):
        [m.bc(1.7*math.cos(a)*k, .55-.35*(1-k)+.12*(i % 2), 1.35*math.sin(a)*k, 1.35, .8, 1.2, (0x39424F, 0x2B333F, 0x465262)[i % 3], (r.uniform(-14, 14), 50*i, r.uniform(-14, 14))) for i, (a, k) in enumerate([(t, 1) for t in np.arange(0, 6.2, .63)]+[(t, .45) for t in np.arange(0, 6.2, 1.3)])]; [zig(m, (1.6*math.cos(a), .5, 1.3*math.sin(a)-.5), (2.3*math.cos(a+.5), -.35, 1.7*math.sin(a+.5)-.4), 4, .2, .08, 70+i) for i, a in enumerate((3.4, 4.3, 5.2, 6.0))]
        m.b(0, 1.0, 0, 1.9, 1.0, 1.15, rd); tatters(m, (rd, 0x8A6A2A, 0x4A1416), 2.1, .85, 1.0, .64, 6, 14, .44); m.b(0, 1.95, 0, 2.1, .34, 1.24, gd); m.bc(0, 2.12, -.68, .5, .5, .1, gd, (0, 0, 45), 1.2)
        m.b(0, 2.2, 0, 1.75, .95, .95, sk, f=.92); m.b(0, 2.95, 0, 2.35, 1.0, 1.12, sk); m.two(.54, 3.3, -.53, .86, .52, .12, sk, f=1.15); [m.b(q*.26, 2.28+.24*i, -.46, .4, .16, .1, sk, f=1.12) for q in (-1, 1) for i in range(3)]; [m.bc(0, 3.05, z*.63, .16, 2.3, .06, gd, (0, 0, q*46)) for q in (-1, 1) for z in (-1, 1)]; m.bc(0, 3.1, -.68, .4, .4, .1, gd, (0, 0, 45), 1.2); m.bc(0, 3.1, -.74, .2, .2, .06, 0xFF3A20, (0, 0, 45)); beads(m, gd, .66, 9, .2)
    for q in (-1, 1):
        with T(m, 'armR' if q > 0 else 'armL'):
            s = (q*1.45, 3.65, 0); e, h = ((2.35, 3.5, -.2), (2.45, 4.9, -.5)) if q > 0 else ((-2.3, 3.0, -.2), (-2.45, 3.05, -1.5)); arm3(m, s, e, h, sk, .72, 0x1A1412, 1.2, dn=None if q > 0 else (0, .15, -1)); m.b(q*1.55, 3.95, 0, 1.0, .2, 1.1, gd); [m.bc(q*(1.75+.2*i), 4.2, 0, .16, .5-.08*i, .6, gd, (0, 0, q*-28)) for i in range(2)]; S, E_, H_ = V(*s), V(*e), V(*h); limb(m, S+(E_-S)*.55, S+(E_-S)*.75, .86, .88, gd); limb(m, E_+(H_-E_)*.68, E_+(H_-E_)*.92, .74, .76, gd)
            if q > 0:
                B = V(2.45, 5.35, -.65); limb(m, B-V(0, 1.0, 0), B+V(0, 2.5, 0), .22, .22, 0x5A3820); C_ = B+V(0, 1.75, 0); limb(m, C_-V(0, .7, 0), C_+V(0, .7, 0), .44, .44, gd); m.bc(*(C_+V(0, 1.0, 0)), .3, .6, .3, gd, (0, 45, 0)); m.bc(*(C_+V(0, 0, -.26)), .3, .3, .14, 0xFF3A20, (0, 0, 45))
                for d in (-1, 1):
                    m.bc(*(C_+V(d*.55, 0, 0)), .7, 1.0, .2, 0x4E7A9A); m.bc(*(C_+V(d*1.02, 0, 0)), .4, 1.7, .16, 0x6A9ABA); m.bc(*(C_+V(d*1.12, .82, 0)), .34, .5, .14, 0x6A9ABA, (0, 0, d*-24)); m.bc(*(C_+V(d*1.12, -.82, 0)), .34, .5, .14, 0x6A9ABA, (0, 0, d*24))
                    for z in (-.13, .13): zig(m, C_+V(d*.3, .1, z), C_+V(d*1.2, .75, z), 3, .06, .06, 80+d); zig(m, C_+V(d*.3, -.1, z), C_+V(d*1.2, -.7, z), 3, .06, .06, 84+d)
                zig(m, C_+V(0, 1.3, 0), C_+V(.7, 4.6, .3), 6, .4, .15, 90, HOT)
            else: O = V(-2.5, 3.75, -2.2); m.ball(*O, .62, HOT); [zig(m, O, O+V(1.0*math.cos(a), .9*math.sin(a), -.2), 3, .16, .06, 95+i) for i, a in enumerate(np.arange(.3, 6.2, 1.2))]
    with T(m, 'head'), m.at(0, 4.02, 0, 0, 1.22):
        dread(m, sk, (HOT, HOT), 'fang', 0, 0x1C3E30); m.two(.3, .1, -.7, .13, .55, .1, 0xE6DCC2, (0, 0, -8)); m.two(.3, 1.0-.12, -.66, .46, .14, .14, 0x1A1412, (0, 0, 20)); m.two(.48, .28, -.52, .2, .12, .12, 0x9A2A28, (0, 0, 40)); m.two(.68, .3, .02, .12, .7, .34, gd)
        for i, (d, hh) in enumerate(((1.5, .22), (1.24, .24), (.96, .26), (.7, .28), (.46, .34), (.26, .55))): m.cy(0, .98+sum((.22, .24, .26, .28, .34)[:i]), 0, d, hh, gd, 1 if i % 2 else .82)
        [m.bc(.72*math.sin(a), 1.28+.1*(1 if i == 3 else 0), -.72*math.cos(a), .24, .42, .1, gd, (0, -math.degrees(a), 45), 1.15) for i, a in enumerate(np.arange(-1.5, 1.6, .5))]; m.bc(0, 1.34, -.78, .18, .18, .08, 0xFF3A20, (0, 0, 45)); r = random.Random(6); [m.bc(.66*math.cos(a), .2, .56*math.sin(a)+.05, .26, r.uniform(1.4, 2.1), .13, 0x15110F, (0, 90-math.degrees(a), r.uniform(-5, 5)), r.choice((1, 1.25))) for a in np.arange(.2, 3, .36)]
    return m
x9, x10, x11, x12, x13, x14, x15 = s1, s2, s3, s4, s5, s6, s7
SPIV['s7'] = dict(head=(0, 4, 0), armR=(1.45, 3.65, 0), armL=(-1.45, 3.65, 0))
guts = lambda m, y, seed: gore(m, y, seed)
X = [('กระสือสาว', 'ผมยาวทัดดอกไม้ ไส้เรืองไฟ', x1), ('กระสือเฒ่า', 'ผมขาว ลิ้นยาว ตาเหลือง', x2), ('กระหัง', 'ปีกกระด้ง ขี่สากตำข้าว', x3), ('ผีตานี', 'ผิวเขียว สไบใบตอง ต้นกล้วย', x4), ('นางพญาตานี', 'ชฎาทอง ไฟเขียว', x5), ('นางตะเคียน', 'สไบชมพู ต้นตะเคียนผูกผ้า', x6), ('เปรต', 'สูงผอม ปากเท่ารูเข็ม', x7), ('เปรตไฟ', 'ซี่โครงเรืองไฟ', x8)]
