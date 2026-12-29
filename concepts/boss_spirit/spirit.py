"""ผีหลวงเฝ้ากรุ 6 แบบ ขนาด และสกิล (ภาพให้เลือก ยังไม่อยู่ในเกม)   python spirit.py f1..f6 b1..b6 size k1..k6"""
import os, sys
_S = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, os.path.join(_S, '..', 'boss_general'))
from general import *
from war import ghosts, grave
GN, GN2, RD = 0x6AF0B0, 0x2FBF88, 0xFF3A4A
PG = dict(R=(2.6, 2.6, -1.2), L=(-2.6, 2.5, -1.2), fr=(.6, 0), fl=(-.6, 0))
def torso(sk, w=1.2, sl=0, top=None, **kw):
    """ลำตัวผี ไม่มีขา"""
    p = dict(PG); p.update(kw); m = M(); H = fig(m, sk, ('short', sk, sk), top, sl, w=w, hr=(1, -.4, .4), hl=(-1, -.4, .4), **p); k = [q for q in m if q[1][1] > 1.7]; m[:] = k; return m, H
def tail(m, c, t, w=1.2, n=7, seed=1, gl=None, lo=-1.6):
    """ชายผ้าขาดปลายเรียว ลอยเหนือพื้น"""
    r = random.Random(seed); h = (2.1-lo)/n
    for i in range(n):
        q = i/(n-1); W = (2.3+.5*math.sin(math.pi*min(1, q*1.5)))*w*(1-.72*q**1.7); y = 2.1-h*(i+1); z = .5*q*q
        m.b(0, y, z, W, h+.05, 1.35*(1-.6*q), c, f=1-.07*(i % 2)); 
        for s in (-1, 1): m.b(s*W*.5, y-.35-.3*r.random(), z+r.uniform(-.2, .2), .42, h+.5, .5, c, (0, 0, s*8), .88); m.b(s*W*.26, y-.3, z-.72*(1-.6*q), .4, h+.4, .1, t, (0, 0, s*4)) if i in (0, 2, 4) else None
    if gl: [m.bc(r.uniform(-1, 1)*w, r.uniform(lo-.6, 1.4), r.uniform(-1, 1), .18, .3, .18, gl, (0, 40*i, 0), 1.2) for i in range(12)]
def ribs(m, c=BONE, w=1.2, core=VI, dark=0x1A1420):
    m.b(0, 2.2, -.44, 1.5*w, 1.6, .2, dark); m.b(0, 2.1, -.58, .24, 1.75, .16, c); [m.bc(q*.44*w, 2.45+.36*i, -.58, .8*w-.1*(i == 0), .17, .18, c, (0, 0, q*14)) for q in (-1, 1) for i in range(4)]
    if core: m.ball(0, 3.0, -.5, .62, core, 1.2); m.ball(0, 3.0, -.72, .3, 0xFFFFFF, 1.2)
def skull(m, eye, c=BONE, jaw=True, k=1., y=4.0, tilt=0):
    with m.at(0, y, 0, 0, k, tilt):
        m.b(0, .28, 0, 1.36, .95, 1.3, c); m.b(0, 1.2, .02, 1.1, .16, 1.05, c, f=1.04); m.b(0, -.02, -.12, 1.0, .34, 1.0, c, f=.95)
        for q in (-1, 1): m.bc(q*.32, .66, -.64, .4, .4, .1, 0x140E16); m.ball(q*.32, .66, -.68, .24, eye, 1.2); m.bc(q*.34, .93, -.68, .5, .13, .14, c, (0, 0, q*16), .92); m.bc(q*.7, .36, -.1, .14, .3, .8, c, f=.88)
        m.bc(0, .38, -.67, .16, .2, .06, 0x140E16); [m.b(-.36+.18*i, -.02, -.64, .13, .22, .08, 0xFFF8E6) for i in range(5)]
        if jaw: m.b(0, -.42, -.12, .92, .26, .95, c, (8, 0, 0), .9); [m.b(-.27+.18*i, -.2, -.6, .12, .16, .08, 0xFFF8E6) for i in range(4)]
def chadaT(m, c=GOLD, g=VI, y=4.0, k=1., n=7, broken=False):
    """ชฎายอดสูง"""
    with m.at(0, y, 0, 0, k):
        m.cy(0, .98, 0, 1.75, .26, c); [m.cy(0, 1.22+i*.3, 0, 1.45-i*.18, .32, c, 1-.14*(i % 2)) for i in range(n)]; m.cy(0, 1.22+n*.3, 0, .2, 1.1, c); m.bc(0, 1.3, -.84, .5, .66, .14, c, (0, 0, 45)); m.ball(0, 1.3, -.94, .34, g, 1.2)
        for q in (-1, 1): m.bc(q*.86, .7, 0, .14, .9, .5, c); m.path([(q*.9, 1.0, 0), (q*1.35, 1.5, .05), (q*1.25, 2.2, 0)], (.3, .2), c); [m.bc(q*.36*(j+1)*.8, 1.45, -.8+.14*j, .22, .5, .1, c, (0, 0, 45), 1.1) for j in range(2)]
def claws(m, H, c=BONE, n=3):
    for s in 'RL': x, y, z = H[s]; [limb(m, (x+.26*j, y, z-.3), (x+.34*j, y-.35, z-1.1), .15, .18, c) for j in ((-1, 0, 1) if n == 3 else (-1.2, -.4, .4, 1.2))]
def sleeves(m, H, c, t):
    for s in 'RL': el, hn = H['e'+s]; limb(m, lerp(el, hn, .1), lerp(el, hn, .85), 1.15, 1.3, c); m.b(*(lerp(el, hn, .8)[0], lerp(el, hn, .8)[1]-1.6, lerp(el, hn, .8)[2]), 1.0, 1.6, .5, c, f=.9); m.b(*(lerp(el, hn, .8)[0], lerp(el, hn, .8)[1]-1.75, lerp(el, hn, .8)[2]), 1.05, .2, .55, t)
def soulblade(c=VI, L=4.6):
    def f(m): m.cy(0, -1.1, 0, .3, 1.5, 0x2A1A30); m.cy(0, -1.25, 0, .46, .3, GOLD); m.bc(0, .5, 0, .4, .26, 1.5, GOLD); m.bc(0, .5, 0, .5, .5, .5, c, (45, 0, 0), 1.2); P = [(0, .6+L*t, -.7*t*t) for t in (0, .35, .7, 1)]; [limb(m, p, q, .16, (.7, .74, .5)[i], 0xD8D0F0, over=.06) or limb(m, V(*p)+V(0, 0, -.38), V(*q)+V(0, 0, -.38+.12*(i == 2)), .1, .16, c, 1.2, .06) for i, (p, q) in enumerate(zip(P, P[1:]))]
    return f
def pads(m, w, c, t, n=3): [m.b(q*(w+.42+.1*i), 3.4+.3*i, 0, 1.5-.16*i, .32, 1.5-.14*i, c if i % 2 == 0 else t, (0, 0, q*8)) for q in (-1, 1) for i in range(n)]; [m.path([(q*(w+1.0), 3.7, 0), (q*(w+1.6), 4.3, 0), (q*(w+1.55), 5.0, -.1)], (.4, .26), t) for q in (-1, 1)]
def s1(wp_=True, **kw):   # พญาผีชฎาทอง
    c, t = 0x3E2C66, 0x8A62D8; m, H = torso(0xA89CCE, 1.3, **kw); tail(m, c, GOLD, 1.3, gl=VI); ribs(m, BONE, 1.3); m.b(0, 1.9, 0, 2.8, .4, 1.35, GOLD); m.bc(0, 2.1, -.74, .7, .7, .14, GOLD, (0, 0, 45)); m.ball(0, 2.1, -.84, .34, VI, 1.2); m.two(1.1, 2.1, 0, .7, 1.8, 1.24, c); m.b(0, 3.86, .1, 2.1, .3, 1.3, GOLD)
    pads(m, 1.3, c, GOLD); sleeves(m, H, c, GOLD); m.b(0, 1.2, .66, 1.5, 3.4, .3, 0xE6E0F4); m.b(0, .4, .7, 1.0, .9, .26, 0xE6E0F4, f=.92); m.two(.74, 2.6, .2, .3, 1.9, .5, 0xE6E0F4, f=.96)
    skull(m, VI, 0xD8CEE6); chadaT(m)
    if wp_:
        with hold(m, H['R'], *(wp_ if isinstance(wp_, tuple) else (-10, -10))): soulblade()(m)
        x, y, z = H['L']; orb(m, x, y+.8, z-.4, 1.1, VI)
    else: claws(m, H)
    return m
def s2():   # เปรตหลวง ผอมสูง แขนยาว
    sk, d = 0x8FA88A, 0x5E7660; m = M(); r = random.Random(3)
    for q, (x, z) in ((1, (.8, -.6)), (-1, (-.8, .7))): limb(m, (q*.45, 3.4, 0), (q*.62, 1.9, z-.6), .62, .66, sk); limb(m, (q*.62, 1.9, z-.6), (x, .2, z), .5, .54, sk, .95, .1); m.b(x, 0, z-.35, .7, .24, 1.6, sk, f=.92)
    m.b(0, 3.2, 0, 1.9, .7, 1.0, 0x6A5A3A); [m.b(-.8+.4*i, 2.1-.3*(i % 2), -.5, .4, 1.3, .12, 0x6A5A3A, f=.85+.06*i) for i in range(5)]; m.b(0, 3.8, 0, 1.4, 1.4, .8, d); m.b(0, 4.9, 0, 2.2, 1.7, 1.1, sk); [m.bc(q*.5, 5.05+.36*i, -.58, .8, .16, .14, 0xC8D4B0, (0, 0, q*14)) for q in (-1, 1) for i in range(4)]; m.b(0, 4.8, -.56, .22, 1.8, .16, 0xC8D4B0); m.ball(0, 4.5, -.5, .6, GN, 1.2)
    for q, el, hn in ((1, (2.0, 3.9, .2), (2.5, 1.7, -1.0)), (-1, (-2.1, 4.2, -.4), (-2.7, 2.4, -2.0))):
        limb(m, (q*1.2, 6.3, 0), el, .62, .66, sk); limb(m, el, hn, .52, .56, sk, .95, .15); x, y, z = hn; m.bc(x, y-.1, z-.1, .9, .8, .7, sk); [limb(m, (x+.28*j, y-.3, z-.3), (x+.36*j, y-1.5, z-.8), .16, .18, 0xE4DCC0) for j in (-1.1, -.4, .4, 1.1)]; m.b(q*1.35, 5.9, 0, 1.1, .7, 1.1, 0x9A7A3A); m.b(q*1.35, 6.5, 0, .9, .24, .9, GOLD); limb(m, lerp(el, hn, .5), lerp(el, hn, .7), .74, .78, GOLD)
    m.b(0, 6.5, -.1, .6, .9, .6, sk, (10, 0, 0), .9)
    with m.at(0, 7.1, -.35, 0, 1.0, -8): m.b(0, .1, 0, 1.25, 1.2, 1.2, sk); [m.bc(q*.32, .78, -.62, .36, .42, .08, 0x140E16) or m.ball(q*.32, .74, -.64, .2, GN, 1.2) for q in (-1, 1)]; m.ball(0, .3, -.64, .22, 0x140E16); [m.b(q*.6, -1.0-.2*(i % 2), .0+.3*i, .2, 2.0, .2, 0x2A2C26) for q in (-1, 1) for i in range(3)]; m.b(0, -.6, .6, 1.2, 1.9, .24, 0x2A2C26)
    chadaT(m, 0xB8893A, GN, 7.0, .88, 5); return m
def s3(R=(2.7, 2.7, -1.3), L=(-2.7, 2.7, -1.3), pR=(-16, -18), pL=(-16, 18), hd=True, plain=False, fz=(-.4, .4)):   # จอมกระดูก ดาบคู่  plain = ทหารโครงกระดูก
    c, t = 0x6A2A2E, GOLD; m, H = torso(BONE, 1.3); 
    m[:] = []; H = {}
    for q in (1, -1):
        for a, b, ww in (((q*.5, 2.0, 0), (q*.8, 1.1, -.7*q), .34), ((q*.8, 1.1, -.7*q), (q*1.0, .2, -.4*q), .3)): limb(m, a, b, ww, ww, BONE); m.ball(*b, .5, BONE)
        m.b(q*1.0, 0, -.4*q-.3, .7, .26, 1.3, BONE, f=.92); a = (q*1.75, 3.6, 0); el, hn = ik(a, R if q > 0 else L, 1.0, 1.0, (q, -.6, .4)); limb(m, a, el, .36, .36, BONE); m.ball(*el, .52, BONE); limb(m, el, hn, .32, .32, BONE); m.bc(*hn, .7, .6, .6, BONE); H['R' if q > 0 else 'L'] = tuple(hn); None if plain else (limb(m, lerp(el, hn, .35), lerp(el, hn, .8), .78, .82, GOLD), limb(m, (q*.84, 1.0, -.75*q), (q*.96, .4, -.5*q), .8, .84, GOLD))
    m.b(0, 1.8, 0, 1.7, .5, .9, BONE); m.b(0, 2.0, .1, .4, 2.0, .4, BONE, f=.9); [m.b(0, 2.5+.36*i, 0, 2.0+.1*i, .17, 1.2, BONE, f=1-.05*(i % 2)) or m.b(0, 2.5+.36*i, 0, 1.75+.1*i, .19, .95, 0x140E16) for i in range(4)]; m.ball(0, 3.1, -.2, .95, GN, 1.2); m.b(0, 3.86, 0, 3.2, .26, .8, BONE)
    if plain: skull(m, GN, k=.96); m.b(0, 1.0, -.5, .8, .9, .12, 0x4A3A30); m.cy(0, 5.0, 0, 1.6, .4, 0x5A5A62); m.cy(0, 5.4, 0, .5, .5, 0x5A5A62)
    if plain:
        with hold(m, H['R'], *pR): sword(m, 3.0, 0x6E6E78, 0x3A2A20, .5, 0xA8ACB4, .34)
        return m
    m.b(0, 1.7, 0, 2.2, .3, 1.2, GOLD); [m.b(x, .55, z, .7, 1.3, .12, c, f=1-.1*(i % 2)) for i, (x, z) in enumerate(((-.6, -.62), (0, -.66), (.6, -.62), (-.5, .62), (.5, .62)))]; pads(m, 1.32, GOLD, 0xB8893A); cloak(m, c, GOLD, 2.8, 3.6); (skull(m, GN, k=1.08), chadaT(m, GOLD, GN, 4.0, 1.05, 5)) if hd else m.ball(0, 4.3, 0, .7, GN, 1.2); m.b(0, 3.95, 0, 1.6, .24, 1.3, GOLD)
    for s, p in (('R', pR), ('L', pL)):
        if p is None: continue
        with hold(m, H[s], *p): soulblade(GN, 4.0)(m)
    return m
def chain(m, P, c=0x5A5A62):
    for a, b in zip(P, P[1:]):
        n = max(1, int(np.linalg.norm(V(*b)-V(*a))/.46)); [limb(m, lerp(a, b, i/n), lerp(a, b, (i+.9)/n), .34 if i % 2 else .14, .14 if i % 2 else .34, c, 1-.12*(i % 2)) for i in range(n)]
def s4():   # ผีตายโหงโซ่ตรวน
    c = 0x2E2A32; m, H = torso(0x6E7686, 1.5, R=(2.9, 2.5, -1.3), L=(-2.9, 2.9, -1.2)); tail(m, c, 0x6A2026, 1.4, seed=5, gl=RD); m.b(0, 2.2, -.5, 2.6, 1.6, .16, 0x5E6676); [m.bc(x, y, -.6, .5, .1, .06, RD, (0, 0, a), 1.2) for x, y, a in ((-.7, 3.3, 30), (.5, 3.0, -40), (.1, 2.6, 20), (-.4, 2.5, -30))]
    [chain(m, [(q*1.4, 3.9, .3), (q*.5, 3.2, -.75), (-q*.6, 2.4, -.8), (-q*1.5, 1.9, -.2)]) for q in (-1, 1)]; m.b(0, 1.9, 0, 3.3, .4, 1.3, 0x4A4A52); [m.b(q*1.92, 3.4, 0, 1.4, .8, 1.4, 0x4A4A52) or [m.path([(q*(1.7+.5*i), 4.1, 0), (q*(1.9+.6*i), 5.0-.2*i, 0)], (.34,), 0x6E6E78) for i in range(2)] for q in (-1, 1)]
    for s in 'RL': el, hn = H['e'+s]; limb(m, lerp(el, hn, .4), lerp(el, hn, .9), 1.1, 1.14, 0x4A4A52)
    claws(m, H, 0x3A3A44); m.b(0, 3.85, 0, 1.7, .34, 1.5, 0x4A4A52)
    with m.at(0, 4.1, 0): m.b(0, 0, 0, 1.4, 1.3, 1.3, 0x5A5E6A); m.b(0, .5, -.6, 1.2, .3, .16, 0x0E0A10); m.two(.3, .54, -.7, .36, .2, .08, RD, (0, 0, -12), 1.2); [m.b(-.42+.28*i, 0, -.68, .1, .5, .08, 0x3A3A44) for i in range(4)]; m.b(0, .84, -.6, 1.5, .2, .3, 0x4A4A52); m.b(0, 1.2, 0, 1.5, .3, 1.4, 0x4A4A52); [m.path([(q*.7, 1.2, 0), (q*1.3, 1.7, -.1), (q*1.2, 2.5, -.4)], (.42, .28), 0x2A2A30) for q in (-1, 1)]; [m.b(-.6+.4*i, 1.45, 0, .2, .7+.3*(i % 2), .2, 0x6E6E78) for i in range(4)]
    x, y, z = H['R']; chain(m, [(x, y, z-.3), (x+.6, y-1.5, z-1.2), (x+1.1, y-1.7, z-2.2)]); m.ball(x+1.3, y-1.7, z-3.0, 1.9, 0x3A3A42); [m.bc(x+1.3+a, y-1.7+b, z-3.0+d, .3, .3, .3, 0x8A8A94, (45, 0, 45)) for a, b, d in ((1, 0, 0), (-1, 0, 0), (0, 1, 0), (0, 0, -1), (.6, .6, -.5), (-.6, .6, -.5))]
    x, y, z = H['L']; chain(m, [(x, y, z-.3), (x-.2, y+.9, z-1.0), (x-.9, y+1.2, z-1.8), (x-1.3, y+.2, z-2.4)]); m.path([(x-1.3, y+.1, z-2.4), (x-1.3, y-.5, z-2.5), (x-.8, y-.8, z-2.6), (x-.5, y-.3, z-2.6)], (.24, .24, .2), 0x9A9AA4); return m
def s5():   # นางพญาผีผมยาว
    c, t = 0x8A1E34, 0xE0B04A; m, H = torso(0xD8D4DE, 1.02, R=(2.4, 3.1, -1.6), L=(-2.4, 3.1, -1.6)); tail(m, c, t, 1.1, seed=8, gl=RD); sabai(m, c, t, 1.04); m.b(0, 1.95, 0, 2.3, .36, 1.2, GOLD); beads(m, GOLD, .7, 11, .24, 3.85, .8, RD); arms(m, H, GOLD, (.65, .8)); 
    for s in 'RL': x, y, z = H[s]; [limb(m, (x+.24*j, y, z-.3), (x+.34*j, y-.1, z-1.6), .13, .16, 0xB3263A) for j in (-1.2, -.4, .4, 1.2)]
    head(m, 0xE6E2EA, 'long', 0x14101A, None, face='lady', eye=0x14101A); m.two(.25, 4.52, -.68, .2, .24, .06, RD, f=1.2); [m.two(.25, 4.05-.0*i, -.68, .07, .44, .05, 0x8A1E34) for i in range(1)]
    r = random.Random(4)
    for i in range(9): a = -1.25+.312*i; P = [(.62*math.sin(a*1.1), 4.7, .45+.2*math.cos(a)), (1.1*math.sin(a), 3.0, 1.0), (1.7*math.sin(a), 1.2, 1.35), (2.3*math.sin(a), -.6+r.uniform(-.4, .4), 1.7+.3*(i % 2)), (2.9*math.sin(a), -1.5+r.uniform(-.3, .3), 1.9)]; m.path(P, (.62, .66, .56, .36), 0x14101A, (1, 1.3))
    chadaT(m, GOLD, RD, 4.0, .92, 5); [m.ball(q*1.0, 5.0, -.3, .4, 0xF7F2E6) for q in (-1, 1)]; return m
def scythe(m):
    m.cy(0, -2.6, 0, .28, 6.6, 0x2A1A18); [m.cy(0, y, 0, .42, .2, GOLD) for y in (-2.6, -.8, 1.0, 3.6)]; P = [(0, 3.9, .3), (0, 4.4, -.8), (0, 4.4, -2.0), (0, 3.9, -3.1), (0, 3.0, -3.9)]; [limb(m, p, q, .16, (.9, .84, .66, .4)[i], 0x3A3844, over=.12) or limb(m, V(*p)+V(0, -.42, .1), V(*q)+V(0, -.36+.12*i, .1), .1, .16, RD, 1.2, .1) for i, (p, q) in enumerate(zip(P, P[1:]))]; m.bc(0, 3.9, 0, .6, .7, .6, BONE)
def s6():   # ยมทูตเฝ้ากรุ
    c, t = 0x1E1A24, 0x7A1E26; m, H = torso(0x4A3A44, 1.36, L=(-2.5, 3.2, -1.5)); tail(m, c, t, 1.45, seed=9, gl=RD); m.b(0, 2.0, 0, 2.9, 2.0, 1.3, c); [m.b(q*.5, 2.0, -.68, .2, 2.0, .1, t) for q in (-1, 1)]; m.b(0, 1.85, 0, 3.0, .4, 1.4, t); [m.bc(x, 2.05, -.78, .46, .5, .26, BONE) or [m.bc(x+q*.11, 2.1, -.92, .12, .14, .05, 0x140E16) for q in (-1, 1)] for x in (-.9, 0, .9)]
    pads(m, 1.36, c, t); sleeves(m, H, c, t); m.b(0, 3.7, .1, 2.2, .7, 1.7, c); m.b(0, 4.0, .28, 1.9, 1.5, 1.4, c); m.b(0, 5.4, .1, 1.7, .3, 1.7, c); m.two(.86, 4.0, -.2, .26, 1.5, 1.0, c); skull(m, RD, k=.98)
    [m.path([(q*.8, 5.2, .1), (q*1.8, 5.5, .1), (q*2.4, 6.3, -.1), (q*2.1, 7.2, -.5)], (.62, .48, .3), 0x5A4A40) for q in (-1, 1)]; [m.bc(q*2.08, 7.25, -.52, .24, .4, .24, RD, f=1.2) for q in (-1, 1)]; m.bc(0, 5.5, -.76, .5, .5, .14, GOLD, (0, 0, 45)); m.ball(0, 5.5, -.86, .26, RD, 1.2)
    with hold(m, H['R'], 0, -6): scythe(m)
    x, y, z = H['L']; chain(m, [(x, y, z-.2), (x, y-1.1, z-.5)]); m.cy(x, y-1.5, z-.5, .9, .2, GOLD); m.b(x, y-2.5, z-.5, .8, 1.0, .8, RD, f=1.2); m.cy(x, y-2.7, z-.5, 1.0, .2, GOLD); return m
VS = [s1, s2, s3, s4, s5, s6]; UP = [1.9, .0, 0, 1.9, 1.9, 1.9]
CT = (.94, .9, 1.06)
def one_(a):
    k, i = a[0], a[1:]
    if a == 'size':
        m = M(); m.b(-1, -.6, 0, 82, .6, 14, 0x6E6880); [add(m, s1(), x, 1, 0, s, 1.9*s) for x, s in ((31, 1.05), (18, 1.45), (0, 1.9), (-25, 2.5))]; [add(m, player(), x, -4, 0) for x in (36.5, 24.5, 9, -11.5)]; return shot(m, 2600, 930, -6, 5, CT, 2, .98)
    if k in 'fb':
        i = int(i)-1; m = M(); m.cy(0, -.8, 0, 9.5, .8, 0x5A5468); q = 1.0 if i == 1 else 1.25; add(m, VS[i](), 0, 0, 0, q, UP[i]*q); circ(m, 0, .06, 0, 4.2, (VI, GN, GN, RD, RD, RD)[i], .16, 34); return shot(m, *((760, 860, -24, 6) if k == 'f' else (540, 860, 155, 8)), CT, 2, .95)
    return shot(globals()['k'+i](), 1000, 720, -12, 20, (.5, .52, .78), 2, 1.3)
# ---- สกิล ----
SS = 1.9
def crypt(seed, W=50, D=36, g=0x5E6A58):
    m = M(); ground(m, W, D, g, 0x3E3A40, seed, 0x4E5A4C); r = random.Random(seed)
    m.b(0, 0, 14.5, 22, 1, 6, 0x77736C); m.b(0, 1, 15, 18, .9, 5, 0x6E6A64); [m.b(0, 1.9+1.6*i, 16, 12-2.2*i, 1.6, 4.4-.5*i, 0x7A6A5E, f=1-.07*(i % 2)) for i in range(5)]; [m.cy(0, 9.9+1.2*i, 16, 2.6-.5*i, 1.2, 0x8A7A66) for i in range(4)]; m.b(0, 1.9, 13.6, 4, 5, .5, 0x1A1420); m.b(0, 1.9, 13.3, 3, 4.2, .2, VI, f=1.2)
    [grave(m, x, z, k, y) for x, z, k, y in ((-20, 12, 1.4, 10), (-15, 14, 1.1, -8), (17, 13, 1.2, 5), (22, 9, 1.0, 12), (-22, 3, 1.1, 0), (22.5, 1, 1.0, 8))]; [m.b(x, 0, z, 1.2, 8, 1.2, 0x3A2E2A) or [limb(m, (x, 5+i, z), (x+a, 9+i, z+.6*i), .5, .5, 0x3A2E2A) for i, a in enumerate((3, -2.6, 1.6))] for x, z in ((-23, 15), (22, 15.5))]; return m
def Sx(m, x, z, yaw, y=0, k=SS, **kw): add(m, s1(**kw), x, z, yaw, k, 1.9*k+y)
def k1():   # ดาบวิญญาณร้อยเล่ม
    m = crypt(31); Sx(m, 0, 8.5, 0, 1, R=(2.6, 4.2, -.8), L=(-2.6, 4.2, -.8), wp_=(0, -20)); r = random.Random(1)
    for i, a in enumerate(np.linspace(-72, 72, 9)):
        with m.at(9.5*math.sin(math.radians(a)), 6+9.5*math.cos(math.radians(a)), 11, 0, .75, 0, -a+180): soulblade()(m)
    for j, x in enumerate((-15, -9, -3, 3, 9, 15)):
        if j in (1, 4): continue
        m.b(x, .04, -4, 4.4, .06, 17, CR, f=1.2)
        for z in (-10, -5, 0):
            with m.at(x+r.uniform(-.8, .8), 4.4+r.uniform(-.4, .4), z, 0, .85, 180+r.uniform(-9, 9), 0): soulblade()(m)
    P_(m, 9, -5, 180); P_(m, -9, -7, 180); return m
def hand(m, x, z, k=1., yaw=0, c=GN2):
    with m.at(x, 0, z, yaw, k): m.b(0, -.4, 0, .9, 2.6, .8, c, f=1.2); m.b(0, 2.1, 0, 1.5, 1.2, .7, c, f=1.2); [limb(m, (-.55+.37*i, 3.2, 0), (-.7+.47*i, 4.3-.3*abs(i-1.5), -.2), .3, .34, GN, 1.2) or limb(m, (-.7+.47*i, 4.2-.3*abs(i-1.5), -.2), (-.5+.34*i, 4.6-.3*abs(i-1.5), -1.0), .26, .3, GN, 1.2) for i in range(4)]; limb(m, (.7, 2.5, 0), (1.25, 3.3, -.4), .3, .34, GN, 1.2)
def k2():   # มือผีฉุดลงหลุม
    m = crypt(32); Sx(m, 0, 8.5, 0, .4, L=(-2.5, 1.6, -1.8), R=(2.5, 1.6, -1.8), wp_=False)
    for x, z, k, y in ((-13, -1, 1.2, 10), (-6.5, -8, 1.3, -16), (7, -2.5, 1.2, 14), (14, -8, 1.3, -10), (15, 3, 1.1, 0), (-16, -9.5, 1.1, 12)): m.cy(x, .02, z, 5.4*k*.9, .08, 0x161020); circ(m, x, .16, z, 2.7*k*.92, CR, .26, 30); hand(m, x, z, k, y); [hand(m, x+a, z+b, .5, 30*a) for a, b in ((-1.6, .6), (1.5, -.7))]
    P_(m, -6.5, -9.4, 180, y=1.6, w=False, R=(1.6, 4.6, -.4), L=(-1.6, 4.6, -.4)); P_(m, .6, -7.5, 170, fr=(.9, -1.1), fl=(-.9, 1.1)); return m
def coffin(m, x, z, yaw, k=1.):
    with m.at(x, 0, z, yaw, k):
        m.b(0, 0, .6, 4, 7.4, 1.6, 0x4A2E22); m.b(0, .5, -.25, 3.1, 6.4, .3, 0x140E16); m.b(0, .9, -.34, 2.3, 5.6, .2, VI, f=1.2); m.b(0, 1.8, -.46, 1.2, 3.6, .1, 0xE6CCFF, f=1.2); m.b(0, 7.4, .6, 4.4, .5, 1.9, GOLD); m.b(0, 7.9, .6, 2.6, .6, 1.3, GOLD); m.b(-2.7, .1, -.9, .3, 7, 3.4, 0x5A3A2A, (0, 24, 0)); [m.bc(-2.75, y, -1.0, .36, .6, .6, GOLD, (45, 24, 0)) for y in (2, 5)]
def k3():   # โลงดูดวิญญาณ
    m = crypt(33); Sx(m, 0, 9, 0, .6, R=(2.9, 3.6, -.8), L=(-2.9, 3.6, -.8), wp_=False)
    for q in (-1, 1):
        coffin(m, q*14, 1.5, q*-38 if False else q*38, 1.25)
        for i in range(5): t = i/4; circ(m, q*(12.4-7.5*t), 4.2-1.6*t, -.4-5*t, .7+.75*i*.6, VI, .16, 18, pitch=80, yaw=q*50)
    r = random.Random(3); [m.bc(q*(12-9*t)+r.uniform(-1, 1), 4-2*t+r.uniform(-1, 1), -.5-5*t+r.uniform(-1, 1), .24, .24, .8, WH, (0, q*50, 0), 1.2) for q in (-1, 1) for t in np.linspace(0, 1, 9)]
    P_(m, 2.6, -8, -110, fr=(.9, -1.3), fl=(-.9, 1.2)); P_(m, -5.4, -4.5, -60, y=.6, w=False, R=(1.8, 3.8, -.6), L=(-1.8, 3.4, .6)); circ(m, 14, .14, 1.0, 3.8, CY, .24, 30); return m
def k4():   # ไฟผีวนก้นหอย
    m = crypt(34); Sx(m, 0, 1.5, 0, .8, R=(2.8, 3.8, -.6), L=(-2.8, 3.8, -.6), wp_=False)
    for arm in range(3):
        Q = []
        for i in range(17):
            t = 4.4+1.05*i; a = math.radians(120*arm+35+13.5*i); x, z = t*math.cos(a)*1.1, -1+t*math.sin(a)*.82
            if z > 11 or abs(x) > 23 or z < -16: break
            Q.append((x, .14, z))
            if i % 2 == 0: m.ball(x, 1.9, z, 1.35, GN, 1.2); m.ball(x, 1.9, z, .8, 0xFFFFFF, 1.2); m.b(x, 2.3, z, .5, 1.0, .5, GN2, (0, 40, 0), 1.2)
        [m.bar(p, q, .5, .08, CR, 1.2, .1) for p, q in zip(Q, Q[1:])]
    P_(m, 3.4, -11.6, 170, fr=(.9, -1.1), fl=(-.9, 1.1)); P_(m, -16, -8, -120); return m
def k5():   # คืนมืดสนิท
    m = crypt(35, g=0x3A3E48)
    for x, z, on in ((-11, -3, 1), (9, -7, 1), (15, 4, 0), (-2, -9.5, 0)):
        m.cy(x, 0, z, 1.3, .5, STONE); m.cy(x, .5, z, .4, 4, DARK); m.b(x, 4.5, z, 1.3, 1.5, 1.3, LG if on else 0x2A2A30, f=1.2 if on else 1); m.b(x, 6, z, 1.7, .4, 1.7, DARK)
        if on: m.cy(x, .05, z, 9.4, .06, 0xE8C860, 1.2); circ(m, x, .16, z, 4.7, WH, .22, 36)
    Sx(m, 0, 8, 0, 1.6, R=(2.9, 4.2, -.9), L=(-2.9, 4.2, -.9), wp_=False)
    for x, y, z in ((19, 5, 8), (-19, 4, 6), (17, 3, -6), (-20, 5, -5), (3, 3.4, -3), (-20, 3, 11)): m.two(0, 0, 0, .01, .01, .01, DARK); [m.bc(x+q*.6, y, z, .7, .3, .1, RD, (0, 0, q*14), 1.2) for q in (-1, 1)]
    P_(m, -12, -4.4, 180); P_(m, -9.4, -2, 120); P_(m, 9, -8.6, 160); return m
def k6():   # ปลุกผีทั้งสุสาน
    m = crypt(36); Sx(m, 0, 8.5, 0, 1.2, R=(2.6, 4.4, -.6), L=(-2.6, 4.4, -.6), wp_=False); circ(m, 0, .16, 7.5, 6, GN, .3, 44)
    for f, x, z, y, h in ((ghosts.x1, 12, 1, 60, 1.4), (ghosts.x3, -12.5, 2, -60, 0), (ghosts.x2, 7, -3, 30, 1.0), (ghosts.x1, -6, -3.5, -30, 1.6), (ghosts.x2, 17, -4, 60, .8), (ghosts.x3, -18, -4, -60, 0)): npc(m, f, x, z, y+180 if False else y, 1.3, h); m.path([(x*.9, 3.2, z+1), (x*.55, 5.0, z*.5+4), (x*.2, 6.4, 7)], (.18, .18), GN, (1.2, 1.2)); m.cy(x, .02, z, 3, .06, 0x161020); [m.b(x+a, 0, z+b, .7, .8, .7, 0x4A4038, (0, 30*a, 12)) for a, b in ((1.4, .6), (-1.4, -.5), (.4, -1.5))]
    P_(m, 1, -8.5, 180, fr=(.9, -1.1), fl=(-.9, 1.1)); P_(m, -11.5, -8.5, -160); P_(m, 12, -9.5, 170); return m
if __name__ == '__main__':
    for a in sys.argv[1:]: one_(a).save(os.path.join(_S, f'sp_{a}.png'))
