"""ตัวละครหญิง (ภาพให้เลือก ยังไม่อยู่ในเกม)  python female.py [t] [เลข...]   หัวกลาง = 0,0,0  หน้า = -z  มือขวา = +x  พื้น y = -4.72"""
import os, sys, math, inspect, time
from functools import partial
D = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, D+'/../hair')
import hair, modern
from modern import *
from modern import shot as _shot
D = os.path.dirname(os.path.abspath(__file__)); FL = -4.72
CR, RD, DK_, LE, ST, WD = 0xF3E8D2, 0xB03028, 0x2A2024, 0x74492C, 0xC4CAD0, 0x7A4E2C
# ---- กล่องมนที่หมุนและสอบได้ ----
def supers(P, G, eye, R, fl, W, H):
    T, N, I = G; r, u, f = R
    for i, q in P:
        c, h, Q, pw = q[1], q[2]/2, q[3], q[5]; tp = q[6] if len(q) > 6 else 0; hh = h*V(1+abs(tp), 1, 1); C = (V(*[(a, b, d) for a in (-1, 1) for b in (-1, 1) for d in (-1, 1)]).reshape(-1, 3)*hh)@Q.T+c-eye; z = C@f; a = C@r/z*fl+W/2; b = H/2-C@u/z*fl; x0, x1, y0, y1 = max(0, int(a.min())), min(W, int(a.max())+2), max(0, int(b.min())), min(H, int(b.max())+2)
        if x1 <= x0 or y1 <= y0: continue
        X, Y = np.meshgrid((np.arange(x0, x1)+.5-W/2)/fl, (H/2-np.arange(y0, y1)-.5)/fl); d = (f+X[..., None]*r+Y[..., None]*u)@Q/h; o = (eye-c)@Q/h
        def pt(p): s = np.clip(1+tp*p[..., 1], .35, 2); return np.stack([p[..., 0]/s, p[..., 1], p[..., 2]], -1), s
        F = lambda t: (np.abs(pt(o+t[..., None]*d)[0])**pw).sum(-1); m = np.linalg.norm(hh); z0 = (c-eye)@f; lo, hi_ = np.full(X.shape, z0-m*1.1), np.full(X.shape, z0+m*1.1); l0 = lo.copy()
        for _ in range(30): m1, m2 = lo+(hi_-lo)*.4, lo+(hi_-lo)*.6; g = F(m1) < F(m2); hi_ = np.where(g, m2, hi_); lo = np.where(g, lo, m1)
        tm = (lo+hi_)/2; ok = F(tm) < 1; a, b = l0, tm
        for _ in range(24): m = (a+b)/2; g = F(m) < 1; b = np.where(g, m, b); a = np.where(g, a, m)
        Z = T[y0:y1, x0:x1]; g = ok & (b < Z); Z[g] = b[g]; I[y0:y1, x0:x1][g] = i; p, s = pt(o+b[g][:, None]*d[g]); n = np.sign(p)*np.abs(p)**(pw-1); n[:, 1] -= np.abs(p[:, 0])**pw*tp/s; n[:, 0] /= s; n = n/h@Q.T; N[y0:y1, x0:x1][g] = n/np.linalg.norm(n, axis=-1, keepdims=True)
    return T, N, I
hair.supers = supers
# ---- ตัวเรนเดอร์: ของเดิมจาก modern.shot เปลี่ยนเฉพาะตัวและสีผิว ----
s = inspect.getsource(_shot)
for a, b in (('def shot(', 'def draw('), ('bust(k, cl)', 'cl(k)'), ("col = {'skin': sk, 'face': sk,", "col = {1: rgb(hc[0]), 2: rgb(hc[0])*.45+rgb(hc[1])*.55, 's': sk+(rgb(hc[0])-sk)*.55, 'skin': sk, 'face': sk,"), ('seed=3):', 'seed=3, skin=SKIN):'), ('rgb(SKIN)', 'rgb(skin)'), ('n_*30/6.4', 'n_*30/9.6'), ('n_ = 800', 'n_ = 1100'), ('T, J, B = rast(X, F_, eye', 'N = np.array(N); T, J, B = rast(X, F_, eye')): assert s.count(a) == 1, a; s = s.replace(a, b)
exec(s)
def old(f):          # ทรงแบบชิ้นส่วน ใช้กับตัวเรนเดอร์เดียวกัน
    def g(o, k): f(k); o.strand(curve([(0, 0, 0), (0, .02, 0), (0, .03, .01)], 5), .01, [V(0, 0, -1)]*5)
    return g
# ---- หุ่น ----
BODY = dict(block=dict(s=1., w=1., h=1., d=.5, a=.48, l=.49, p=9), slim=dict(s=.86, w=.70, h=.80, d=.43, a=.35, l=.385, p=8), round=dict(s=.84, w=.62, h=.80, d=.40, a=.31, l=.37, p=4))
WA = -2.0            # ระดับเอว
class Bd:
    def __init__(o, k, kind='slim', R=None, L=None, step=0):
        o.k = k; o.__dict__.update(BODY[kind]); a = o.a; x = o.s+a+.02; o.J = {}
        for q, P in ((1, R), (-1, L)): P = P or ((x+.05, -1.72, 0), (x+.08, -2.62, -.06)); o.J[q] = [V(q*x, -.72-a*.75, 0), V(P[0][0]*q, *P[0][1:]), V(P[1][0]*q, *P[1][1:])]
        o.G = {q: [V(q*(o.h-o.l), -2.62, 0), V(q*(o.h-o.l+.02), -3.65, -q*step*.5-.02), V(q*(o.h-o.l+.05), FL+.14, -q*step)] for q in (1, -1)}
        k.S((.6, .6, .6, 0, 0, 0, 3.6), 'face'); k.E(0, -.66, 0, .56, .3, .56, t='skin', k='c'); o.wrap(-.72, -2.74, 'skin', 0)
        for q in (1, -1): o.arm(q, 0, 2, 'skin'); o.leg(q, 0, 2, 'skin'); f = o.G[q][2]; o.bx(V(f[0], FL+.14, f[2]-.1), (o.l*1.02, .15, o.d*1.16), 'skin', pw=5)
    def bx(o, c, h, t, R=None, pw=None, tp=0): o.k.append(('s', V(*c), V(*h)*2, np.eye(3) if R is None else R, t, pw or o.p, tp))
    def wd(o, y): return mix(o.w, o.s, min(1, max(0, (y-WA)/(-.72-WA)))) if y > WA else mix(o.w, o.h, min(1, (WA-y)/.6))
    def wrap(o, y0, y1, t, g=.05, x=None):
        """หุ้มลำตัวจากระดับ y0 ลงไป y1"""
        L = [y for y in (y0, WA, -2.6, y1) if y1 <= y <= y0]
        for a, b in zip(L, L[1:]):
            if a-b > .01: A, B = o.wd(a)+g, o.wd(b)+g; o.bx((0, (a+b)/2, 0), ((A+B)/2, (a-b)/2+.035, o.d+g), t, None, 12 if g else None, (A-B)/(A+B))
    def pipe(o, P, t0, t1, w, d, t, w1=None, over=.05, pw=None, side=None):
        at = lambda u: P[0]+(P[1]-P[0])*u if u <= 1 else P[1]+(P[2]-P[1])*(u-1)
        for a, b in ([(t0, 1), (1, t1)] if t0 < 1 < t1 else [(t0, t1)]):
            A, B = at(a), at(b); y = A-B; L = np.linalg.norm(y); y = y/L; x = V(1, 0, 0); x = x-(x@y)*y; x /= np.linalg.norm(x); wa, wb = (mix(w, w1 or w, (u-t0)/(t1-t0)) for u in (a, b)); o.bx((A+B)/2, ((wa+wb)/2, L/2+over, d*(wa+wb)/2/w), t, np.stack([x, y, np.cross(x, y)], 1), pw, (wa-wb)/(wa+wb))
    def arm(o, q, t0, t1, t, g=0, g1=None, **k): w = o.a+g; o.pipe(o.J[q], t0, t1, w, w*1.05, t, None if g1 is None else o.a+g1, **({'over': .1} if t0 == 0 else {}) | k)
    def leg(o, q, t0, t1, t, g=0, g1=None, **k): w = o.l+g; o.pipe(o.G[q], t0, t1, w, (o.d*.96+g), t, None if g1 is None else o.l+g1, **k)
    def hand(o, q): return o.J[q][2]
    def dot(o, x, y, r, t, z=None): o.k.E(x, y, -(o.d+.07) if z is None else z, r, r, r*.6, t=t)
    def bar(o, a, b, w, th, t, nor=(0, 0, -1), k='b'):
        a, b = V(*a), V(*b); y = b-a; L = np.linalg.norm(y); y = y/L; x = np.cross(y, V(*nor)); x /= np.linalg.norm(x); o.k.E(*((a+b)/2), w, L, th, np.stack([x, y, np.cross(x, y)], 1), t, k)
# ---- เสื้อผ้า ----
def drape(o, w, c, e=None, y0=-2.06, z=.085):
    """ผ้าเฉียงจากเอวขวาขึ้นไหล่ซ้าย ทั้งหน้าและหลัง แบ่งเป็นริ้วให้ปลายเสมอไหล่"""
    A, B = V(o.w*.95, -2.0, 0), V(-o.s*.64, -.74, 0); u = (B-A)/np.linalg.norm(B-A); n = V(u[1], -u[0], 0); N_ = 7
    for q in (-1, 1):
        for i in range(N_):
            f = (i/(N_-1)-.5)*w; tr = e is not None and i in (0, N_-1); T = [t for t in np.linspace(-1, 3, 400) if y0 <= (p := A+n*f+u*t)[1] <= -.74 and -o.s-.02 <= p[0] <= o.wd(p[1])+.05]
            if len(T) > 3: a, b = A+n*f+u*T[0], A+n*f+u*T[-1]; zz = q*(o.d+z+(.02 if tr else .012*(i % 2))); o.bar((a[0], a[1], zz), (b[0], b[1], zz), w/(N_-1)*1.06, .07, e if tr else c if i % 2 else shade(c, .9))
def sabai(o, c, e, tail=True, c2=None):
    o.wrap(-1.12, -2.3, c, .05); o.wrap(-1.1, -1.18, e, .075); z = o.d+.085; S = o.s
    drape(o, .66, c2 or c, e)
    o.k.E(-S*.64, -.72, 0, .68, .1, o.d*2+.24, t=c2 or c, k='b'); [o.k.E(-S*.64+x, -.715, 0, .07, .115, o.d*2+.27, t=e, k='b') for x in (.33, -.33)]
    if tail: o.k.E(-S*.62, -2.0, o.d+.12, .62, 2.6, .07, (3, 0, 0), c2 or c, 'b'); [o.k.E(-S*.62, y, o.d+.13+(-.72-y)*-.0, .64, .1, .1, (3, 0, 0), e, 'b') for y in (-3.12, -3.26)]
def skirt(o, c, e, y1=-4.36, n=4, dark=None):
    A, B = o.h+.06, o.h+.10; o.bx((0, (-2.2+y1)/2, 0), ((A+B)/2, (-2.2-y1)/2, o.d+.09), c, None, 12, (A-B)/(A+B)); o.wrap(-2.12, -2.7, c, .055); o.bx((0, y1+.12, 0), (B+.015, .12, o.d+.105), e, None, 12); o.bx((0, y1+.32, 0), (B+.012, .035, o.d+.1), e, None, 12)
    dk = dark or shade(c, .8); [o.k.E((i-(n-1)/2)*.15, (-2.3+y1)/2, -(o.d+.11+.02*(i % 2)), .13, -2.3-y1, .08, t=c if i % 2 else dk, k='b') for i in range(n)]; [o.k.E((i-(n-1)/2)*.15, y1+.12, -(o.d+.13+.02*(i % 2)), .135, .24, .08, t=e, k='b') for i in range(n)]
def shade(c, f): r = rgb(c)*f; return int(r[0]) << 16 | int(r[1]) << 8 | int(r[2])
def chong(o, c, e=None, low=1.32):
    o.wrap(-2.12, -2.74, c, .06)
    for q in (1, -1): o.leg(q, 0, 1.0, c, .06, .15, pw=6); o.leg(q, .93, low, c, .15, .06, pw=6); o.leg(q, low-.05, low+.05, e or shade(c, .8), .075); [o.leg(q, .12, .98, shade(c, .84), .0, pw=6) for _ in ()]
    for q in (1, -1): g = o.G[q]; [o.bar((g[0][0]+x*.6, -2.72, -(o.d+.05)+g[0][2]), (g[1][0]+x, -3.6, -(o.d+.13)+g[1][2]), .07, .06, shade(c, .8)) for x in (-.2, .0, .2)]
    [o.k.E((i-1)*.13, -2.85+.06*abs(i-1), -(o.d+.1), .13, 1.0-.14*abs(i-1), .13, (-3, 0, (i-1)*7), c if i == 1 else shade(c, .84), 'b') for i in range(3)]; o.k.E(0, -2.9, o.d+.1, .4, .9, .12, (4, 0, 0), c, 'b')
def belt(o, c=GOLD, j=RD, h=.13, y=-2.12): o.wrap(y+h, y-h, c, .1); o.k.E(0, y, -(o.d+.13), .36, .36, .14, t=c); o.k.E(0, y, -(o.d+.19), .17, .17, .1, t=j); [o.k.E(q*x, y, -(o.d+.11), .13, .13, .06, (0, 0, 45), j if i % 2 else 0xFFF0C0, 'b') for q in (1, -1) for i, x in enumerate((.3, .48, .66))]
def sash(o, c, e, x=.24, L=(1.15, .9)): o.wrap(-1.96, -2.3, c, .1); o.k.E(0, -2.2, 0, (o.w+.115)*2, .06, (o.d+.115)*2, (0, 0, 2), shade(c, .78), 'b'); o.k.E(x, -2.13, -(o.d+.15), .34, .32, .26, t=c); [(o.k.E(x+i*.2, -2.2-l/2, -(o.d+.15-.02*i), .24, l, .07, (-3, 0, 5+9*i), c, 'b'), o.k.E(x+i*.2+math.sin(rad(5+9*i))*l*.42, -2.2-l*.93, -(o.d+.17-.02*i)-l*.02, .25, .1, .09, (-3, 0, 5+9*i), e, 'b')) for i, l in enumerate(L)]
def neck(o, c=GOLD, r=.5, dr=.34, n=13, d=.12, pend=RD, y=-.78): [o.k.E(-math.cos(a)*r, y-math.sin(a)*dr, -(o.d+.05+.05*math.sin(a)), d, d, d*.8, t=c) for a in (pi*i/(n-1) for i in range(n))]; pend and (o.k.E(0, y-dr-.1, -(o.d+.12), .2, .24, .1, t=GOLD), o.k.E(0, y-dr-.1, -(o.d+.16), .1, .13, .08, t=pend))
def rings(o, t, L, g=.03, h=.05): [o.arm(q, x-h, x+h, t, g, over=0) for q in (1, -1) for x in L]
def ears(o, c=GOLD, j=RD): [(o.k.E(q*.62, -.18, -.02, .1, .18, .18, t=c), o.k.E(q*.62, -.33, -.02, .08, .15, .1, t=j)) for q in (1, -1)]
def blouse(o, c, e, long=True, v=True, y1=-2.55, g=.055):
    o.wrap(-.715, y1, c, g); o.wrap(y1+.1, y1, e, g+.025)
    for q in (1, -1): o.arm(q, 0, 1.72 if long else .82, c, .045, .06 if long else .07); a = 1.72 if long else .82; o.arm(q, a-.12, a, e, .085, over=0)
    if v: z = -(o.d+.075); [o.bar((q*.34, -.72, z), (0, -1.28, z), .09, .05, e) for q in (1, -1)]; [o.bar((q*(.3-.055*i), -.74-.09*i, z+.012), (0, -.74-.09*i, z+.012), .1, .03, 'skin') for q in (1, -1) for i in range(5)]; o.k.E(0, (-1.28+y1)/2, z, .07, -1.28-y1, .05, t=e, k='b')
# ---- ของในมือ ----
def sword(o, p, d, nor=(1, 0, 0), L=2.3): p, d = V(*p), V(*d)/np.linalg.norm(d); o.bar(p-d*.42, p+d*.4, .17, .17, DK_, nor); o.bar(p-d*.46, p-d*.38, .22, .22, GOLD, nor); o.bar(p+d*.38, p+d*.47, .38, .24, GOLD, nor); n = np.cross(d, V(*nor)); n = n/np.linalg.norm(n); P = [p+d*(.45+L*t)+n*(.32*t*t) for t in (0, .25, .5, .75, .92, 1)]; [o.bar(a, b+(b-a)*.08, w, .055, ST, nor) for a, b, w in zip(P, P[1:], (.2, .21, .23, .23, .13))]
def spear(o, p, d, up=2.15, dn=2.3): p, d = V(*p), V(*d)/np.linalg.norm(d); o.bar(p-d*dn, p+d*up, .14, .14, 0x7A2A20, (0, 0, -1), 'c'); [o.bar(p+d*(up+a), p+d*(up+b), w, th, c, (0, 0, -1), 'b') for a, b, w, th, c in ((-.12, .1, .24, .24, GOLD), (.08, .75, .3, .08, ST), (.72, 1.05, .19, .07, ST), (1.02, 1.2, .09, .06, ST))]; [o.k.E(*(p+d*(up-.28)+V(x, -.1, z)), .12, .42, .12, t=RD) for x, z in ((.1, 0), (-.1, 0), (0, .1), (0, -.1))]
def bow(o, p): P = [(0, 1.75, .62), (0, 1.6, .3), (0, .9, -.05), (0, 0, -.12), (0, -.9, -.05), (0, -1.6, .3), (0, -1.75, .62)]; [o.bar(V(*p)+a, V(*p)+b, .13, .17, GOLD if i in (0, 5) else 0x7A3420, (1, 0, 0)) for i, (a, b) in enumerate(zip(map(lambda q: V(*q), P), map(lambda q: V(*q), P[1:])))]; o.bar(V(*p)+V(0, 1.72, .6), V(*p)+V(0, -1.72, .6), .03, .03, CR, (1, 0, 0)); o.k.E(p[0], p[1], p[2]-.12, .2, .5, .24, t=LE, k='b')
def basket(o, p, r, fill): [o.k.E(p[0], p[1]+i*.13, p[2], r*(1.5+.16*i), .14, r*(1.5+.16*i), t=(0xC29A5C, 0xA98148)[i % 2], k='c') for i in range(4)]; [o.k.E(p[0]+r*.55*math.cos(a)*(i < 6), p[1]+.56+.12*(i > 5), p[2]+r*.55*math.sin(a)*(i < 6), r*.62, r*.6, r*.62, t=fill[i % len(fill)]) for i, a in ((i, i*pi/3) for i in range(8))]
# ---- 8 ชุด ----
def f1(k, b='slim'):     # แม่ค้าตลาด
    o = Bd(k, b, R=((1.3, -1.7, -.1), (.62, -1.98, -.78)), L=((1.3, -1.7, -.1), (.62, -1.98, -.78))); chong(o, 0x2F4B7C, GOLD); o.wrap(-1.08, -2.05, 0xE0802E, .055); o.wrap(-1.06, -1.14, 0xF6D27A, .08); o.wrap(-1.96, -2.2, 0xF6D27A, .09)
    z = o.d+.08; S = o.s; [(o.k.E(-S*.62, -1.45 if q < 0 else -1.6, q*z, .5, 1.5 if q < 0 else 1.8, .08, (0, 0, 0), 0x3E8F7A, 'b'), o.k.E(-S*.62, -2.13 if q < 0 else -2.42, q*z, .52, .12, .1, (0, 0, 0), CR, 'b')) for q in (-1, 1)]; o.k.E(-S*.62, -.7, 0, .5, .09, o.d*2+.24, t=0x3E8F7A, k='b')
    neck(o, GOLD, .44, .22, 11, .09, None); rings(o, GOLD, (1.62,)); basket(o, (0, -2.16, -1.0), .62, (0xF0A02E, 0xE86A2A, 0x8DB33A, 0xF4C63A)); return o
def f2(k, b='slim'):     # สาวชาววัง
    o = Bd(k, b, R=((1.3, -1.68, .02), (1.02, -2.2, -.66))); skirt(o, 0x5B2C6E, GOLD); sabai(o, 0xE0608C, GOLD, c2=0xEE87A8); belt(o); neck(o); ears(o); rings(o, GOLD, (.48, 1.55, 1.68)); return o
def f3(k, b='slim'):     # นักดาบหญิง
    o = Bd(k, b, R=((1.42, -1.6, .1), (1.6, -2.0, -.72)), L=((1.42, -1.6, .1), (1.6, -2.0, -.72)), step=.2); chong(o, 0x2B2A33, RD); o.wrap(-.74, -2.2, 0xA82A26, .055); z = -(o.d+.08); o.wrap(-1.0, -1.08, GOLD, .08); [o.bar((q*.62, -.8, z), (-q*.5, -1.95, z-.01*q), .17, .06, DK_) for q in (1, -1)]; [o.bar((q*.62, -.8, -z), (-q*.5, -1.95, -z), .17, .06, DK_) for q in (1, -1)]; o.k.E(0, -1.37, z-.05, .3, .3, .1, t=GOLD)
    sash(o, GOLD, RD); [o.arm(q, 1.12, 1.72, CR, .035, over=0) for q in (1, -1)]; rings(o, 0xD8C49A, (1.24, 1.42, 1.6), .05, .025); rings(o, RD, (.5,), .035, .07); [o.leg(q, 1.45, 1.86, CR, .03) for q in (1, -1)]; [sword(o, o.hand(q), (q*.28, .85, -.75), (1, 0, 0)) for q in (1, -1)]; return o
def f4(k, b='slim'):     # ทหารหญิงเกราะเกล็ด
    o = Bd(k, b, R=((1.42, -1.55, 0), (1.5, -1.75, -.74)), step=.1); chong(o, 0x7A1F1C, GOLD); c = (0x2F6F8C, 0x25586F); o.wrap(-.72, -2.3, 0x1E3E50, .05)
    for r in range(5):
        for i in range(6): x = (i-2.5)*(o.wd(-.98-r*.25)*2+.02)/6; [o.k.E(x, -.98-r*.25, q*(o.d+.09), (o.wd(-1-r*.25)*2)/6*.95, .27, .07, (q*8, 0, 0), c[(r+i) % 2], 'b') for q in (-1, 1)]
    o.wrap(-.72, -.82, GOLD, .09); [o.arm(q, t, t+.24, c[i % 2] if i < 2 else GOLD, .09+.025*i, over=.02) for q in (1, -1) for i, t in enumerate((0, .22, .44))]; belt(o, GOLD, RD, .14, -2.18); [(o.k.E(x, -2.68, -(o.d+.15), .34, .8, .09, (-5, 0, x*8), c[i % 2], 'b'), o.k.E(x*1.03, -3.04, -(o.d+.19), .35, .1, .1, (-5, 0, x*8), GOLD, 'b')) for i, x in enumerate((-.56, 0, .56))]
    [o.arm(q, 1.1, 1.72, LE, .04, over=0) for q in (1, -1)]; rings(o, GOLD, (1.14, 1.68), .06, .03); [o.leg(q, 1.4, 1.88, LE, .04) for q in (1, -1)]; [o.leg(q, 1.38, 1.46, GOLD, .06, over=.01) for q in (1, -1)]; spear(o, o.hand(1), (.05, 1, .02)); return o
def f5(k, b='slim'):     # นางรำ
    o = Bd(k, b, R=((1.55, -1.42, -.1), (1.5, -.72, -.62)), L=((1.42, -1.62, -.05), (1.25, -2.05, -.8))); skirt(o, 0x9C1F2E, GOLD, n=5); sabai(o, 0x1F7A5C, GOLD, c2=0x2E9A72); belt(o, GOLD, 0x2E9A72, .15); neck(o, GOLD, .56, .2, 15, .12, None, -.74); neck(o, GOLD, .52, .42, 15, .13, RD, -.76); ears(o); rings(o, GOLD, (.42, .54, 1.5, 1.62, 1.74), .035, .035)
    o.k.E(0, -2.75, -(o.d+.2), .34, 1.1, .08, (-3, 0, 0), GOLD, 'b'); o.k.E(0, -3.34, -(o.d+.23), .26, .26, .08, (-3, 0, 45), RD, 'b'); return o
def f6(k, b='slim'):     # หมอยาหญิง
    o = Bd(k, b, R=((1.3, -1.68, .02), (.98, -2.15, -.7))); skirt(o, 0x35543A, 0xE6C36A); blouse(o, CR, 0x8FAE6A); z = o.d+.09; drape(o, .42, 0x6E9A56, 0xE6C36A); o.k.E(-o.s*.7, -.7, 0, .4, .09, o.d*2+.24, t=0x6E9A56, k='b'); o.wrap(-2.06, -2.24, 0xE6C36A, .08)
    h = o.hand(1); basket(o, (h[0]-.1, h[1]-.62, h[2]-.12), .46, (0x5F9A45, 0x7FB356, 0xE7C24A, 0xF2F0E4)); [o.bar((h[0]-.1+q*.38, h[1]-.1, h[2]-.12), (h[0]-.1, h[1]+.12, h[2]-.12), .08, .1, 0xA98148) for q in (1, -1)]; return o
def f7(k, b='slim'):     # พรานหญิง
    o = Bd(k, b, L=((1.45, -1.55, 0), (1.55, -1.75, -.76)), step=.15); chong(o, 0x4B5A34, 0xC9A45C); blouse(o, 0xCDB98C, 0x8A6A3C, False); z = o.d+.09; o.wrap(-1.02, -2.3, LE, .075); [o.bar((q*.46, -.78, s_*z), (q*.5, -1.1, s_*z), .18, .06, LE) for q in (1, -1) for s_ in (1, -1)]; [o.k.E(0, -1.22-i*.22, -(o.d+.1), .3, .05, .05, (0, 0, 16*(-1)**i), CR, 'b') for i in range(4)]; o.wrap(-2.1, -2.3, DK_, .1); o.k.E(0, -2.2, -(o.d+.13), .28, .28, .08, t=GOLD, k='b')
    [o.arm(q, 1.05, 1.72, LE, .04, over=0) for q in (1, -1)]; [o.leg(q, 1.4, 1.95, LE, .05) for q in (1, -1)]; bow(o, o.hand(-1)); o.bar((-.45, -2.2, o.d+.34), (.5, -.62, o.d+.34), .4, .4, LE, (0, 0, -1), 'c'); [o.bar((.5+dx, -.65, o.d+.34+dz), (.78+dx, -.18, o.d+.34+dz), .05, .05, 0xD8C49A) or o.bar((.7+dx, -.32, o.d+.34+dz), (.82+dx, -.12, o.d+.34+dz), .14, .05, RD if dx else CR) for dx, dz in ((0, 0), (-.12, .1), (.1, -.08))]; return o
def f8(k, b='slim'):     # ขุนนางหญิง
    o = Bd(k, b); skirt(o, 0x1F3F73, GOLD); blouse(o, 0xF6F0E2, GOLD, True, True, -2.75); sabai(o, 0x2C62A8, GOLD, True, 0x3A78C4) if 0 else None; z = o.d+.1; drape(o, .6, 0x2C62A8, GOLD, z=.1); o.k.E(-o.s*.62, -.69, 0, .6, .09, o.d*2+.26, t=0x2C62A8, k='b')
    belt(o); ears(o); [(o.k.E(q*(o.s+.12), -.72, 0, .62, .2, o.d*2+.2, (0, 0, -q*10), GOLD)) for q in (1,)]; neck(o, GOLD, .4, .3, 11, .1, None); return o
B_, BR = (0x17130F, 0x4A3528), (0x2C1D18, 0x6A4634)
def crown(o, k): t16(o, k)
L8 = [('แม่ค้าตลาด', 'ผ้าแถบ โจงกระเบน ผมปีกทัดดอกไม้', f1, old(h8), BR, 0xC68E63), ('สาวชาววัง', 'สไบชมพู ผ้านุ่งยาว มวยสูงปิ่นทอง', f2, old(h7), BR, 0xE9BE98), ('นักดาบหญิง', 'เสื้อแดงคาดอก ผ้าพันแขน ดาบคู่', f3, m11, B_, 0xD9A47A), ('ทหารหญิง', 'เกราะเกล็ด สนับแขนขา หอก', f4, t13, B_, 0xC68E63),
      ('นางรำ', 'สไบเขียวทอง เกี้ยวทอง กำไลเต็มแขน', f5, t16, B_, 0xF0CBA8), ('หมอยาหญิง', 'เสื้อแขนยาว ผ้าพาดเขียว เปียข้าง', f6, old(h12), BR, 0xE9BE98), ('พรานหญิง', 'กั๊กหนัง ธนู กระบอกลูกธนู', f7, old(h10), BR, 0xC68E63), ('ขุนนางหญิง', 'เสื้อขาวขลิบทอง ผ้าพาดน้ำเงิน ผมลอน', f8, m10, (0x2A1A14, 0x7A4A30), 0xE9BE98)]
SH3 = [('ก. เหลี่ยมเท่าผู้ชาย', 'ใช้ตัวเดิม เสื้อผ้าเดิมใส่ได้ทันที', 'block'), ('ข. เหลี่ยมเพรียว', 'ไหล่แคบ เอวเล็ก แขนขาเรียวกว่า', 'slim'), ('ค. โค้งมน', 'ผิวมนกว่า เหลี่ยมน้อย', 'round')]
def one(a): i, b, kw = a; fn, hr, hc, sk = L8[i][2:]; fn = partial(fn, b=b); return draw(hr, fn, hc, skin=sk, **kw)[0]
def bgr(w, h, a, b): g = Image.linear_gradient('L').resize((w, h)); return Image.composite(Image.new('RGB', (w, h), b), Image.new('RGB', (w, h), a), g)
if __name__ == '__main__':
    from multiprocessing import Pool
    A = sys.argv[1:]; t = 't' in A; sel = [int(x)-1 for x in A if x.isdigit()] or list(range(8)); w, h = 640, 760; kw = dict(W=w, H=h, ss=1 if t else 2, el=7, aim=(0, -1.78, 0), dist=20, fov=7.6)
    J = [(i, 'slim', dict(kw, yaw=y)) for i in sel for y in (-24, 154)]; sh3 = not t or 'b' in A
    J += [(1, b, dict(kw, yaw=-24)) for _, _, b in SH3] if sh3 else []
    T0 = time.time()
    with Pool(12) as p: R = p.map(one, J, 1)
    print(round(time.time()-T0), 's')
    n = len(sel); C = min(4, n); S = Image.new('RGB', (C*(w+14)+14, 120+-(-n//C)*(h+126)), '#16191c'); d = ImageDraw.Draw(S); label(d, 24, 24, 'ตัวละครหญิง 8 ชุด', F(58), '#ffcf5a'); COL = (('#d9b98a', '#8f6a44'), ('#d9a9b0', '#7f5560'), ('#c98a74', '#5c3430'), ('#8fb0bd', '#3c5866'), ('#9cc0a4', '#486a54'), ('#b9c79a', '#5f7048'), ('#a9b183', '#4d5a36'), ('#9db2d4', '#46597c'))
    for j, i in enumerate(sel):
        nm, u = L8[i][:2]; x, y = 14+j % C*(w+14), 112+j//C*(h+126); bg = bgr(w, h, *COL[i]); bg.paste(R[2*j], (-64, 0), R[2*j]); S.paste(bg, (x, y)); b = R[2*j+1].crop((150, 40, 490, 745)); b = b.resize((160, 332), Image.LANCZOS); q = bgr(160, 332, COL[i][1], '#1c1a1a'); q.paste(b, (0, 0), b); mk = Image.new('L', q.size); ImageDraw.Draw(mk).rounded_rectangle((0, 0, 159, 331), 14, fill=255); S.paste(q, (x+w-168, y+8), mk); label(d, x+4, y+h+6, f'{i+1}. {nm}', F(38), '#ffcf5a'); label(d, x+4, y+h+60, u, F(28, 0), '#e6ecee')
    S.save(D+('/test.png' if t else '/female_8.png'))
    if sh3:
        S = Image.new('RGB', (3*(w+14)+14, 120+h+126), '#16191c'); d = ImageDraw.Draw(S); label(d, 24, 24, 'รูปร่างตัวละครหญิง 3 แบบ (ชุดเดียวกัน)', F(58), '#ffcf5a')
        for i, (nm, u, _) in enumerate(SH3): x = 14+i*(w+14); bg = bgr(w, h, '#c9b8a0', '#6d5c4c'); bg.paste(R[2*n+i], (0, 0), R[2*n+i]); S.paste(bg, (x, 112)); label(d, x+4, 112+h+6, nm, F(38), '#ffcf5a'); label(d, x+4, 112+h+60, u, F(28, 0), '#e6ecee')
        S.save(D+('/test_b.png' if t else '/female_body.png'))
