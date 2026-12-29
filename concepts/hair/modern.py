"""ทรงผมทันสมัย เส้นซอยปลายแหลมเป็นเมช (ออกแบบเอง ไม่ได้คัดลอกของใคร)   python modern.py [t] [เลขทรง...]"""
from hair import *
LITE = 'full' not in sys.argv
class Hr:
    """ปอยผม = แถบโค้งนูน ปลายสอบแหลม"""
    def __init__(o, seed=1): o.r = random.Random(seed); o.V, o.N, o.G, o.A, o.F, o.n = [], [], [], [], [], 0
    def strand(o, P, w, nor, tone=None, th=.32, tip=.75, root=.35, m=12, soft=.6):
        """P = จุดกลางเส้น (n,3) nor = ทิศออกจากหัวแต่ละจุด"""
        P = np.asarray(P, float); n = len(P); t = np.linspace(0, 1, n); g = np.gradient(P, axis=0); g /= np.linalg.norm(g, axis=1, keepdims=True)+1e-9; nor = np.asarray(nor, float); nor = nor-(nor*g).sum(1)[:, None]*g; nor /= np.linalg.norm(nor, axis=1, keepdims=True)+1e-9; sd = np.cross(g, nor)
        q_ = np.clip((t-.38)/.62, 0, 1); W = w*(root+(1-root)*np.sin(np.minimum(1, t/.35)*pi/2))*np.clip(1-q_**2.1, 0, 1)**.85; U = np.array([-1, -.55, 0, .55, 1.]); b = sum(len(v) for v in o.V)
        X = P[:, None]+sd[:, None]*(U[None, :, None]*W[:, None, None]/2)+nor[:, None]*((1-U**2)[None, :, None]*W[:, None, None]*th); Nn = nor[:, None]+sd[:, None]*(U[None, :, None]*.8); Nn /= np.linalg.norm(Nn, axis=-1, keepdims=True)
        if soft: vn = X-V(0, .02, .05); vn[..., 1] = np.maximum(vn[..., 1], -.05); vn /= np.linalg.norm(vn, axis=-1, keepdims=True); Nn = Nn*(1-soft)+vn*soft; Nn /= np.linalg.norm(Nn, axis=-1, keepdims=True)
        c5 = 5
        if LITE: ix = np.unique(np.round(np.linspace(0, n-1, 5 if n < 10 else 7)).astype(int)); X, Nn, g, t, U = X[ix][:, ::2], Nn[ix][:, ::2], g[ix], t[ix], U[::2]; n, c5 = len(ix), 3
        tn = .25+.5*o.r.random() if tone is None else tone; A = np.stack([np.broadcast_to(t[:, None], (n, c5)), np.broadcast_to(U*w*9+o.n*1.7, (n, c5)), np.full((n, c5), tn)], -1); o.V.append(X.reshape(-1, 3)); o.N.append(Nn.reshape(-1, 3)); o.G.append(np.repeat(g, c5, 0)); o.A.append(A.reshape(-1, 3)); i, j = np.meshgrid(np.arange(n-1), np.arange(c5-1), indexing='ij'); q = (b+i*c5+j).ravel(); o.F.append(np.concatenate([np.stack([q, q+1, q+c5], 1), np.stack([q+1, q+c5+1, q+c5], 1)])); o.n += 1
    def path(o, a, s0, s1, l0, l1, flick=0, sway=0, wave=0, ph=0, out=0, n=13, tuck=0):
        """เส้นไหลจากกระหม่อม a = ทิศ (องศา 0 หน้า บวก = ขวาของภาพ)  s = ระยะตามหัว  l = ความฟู"""
        P, Q = [], []
        for i in range(n):
            t = i/(n-1); s = mix(s0, s1, t); A = -rad(a+sway*t*t); ph_ = min(s/.74, pi/2); d = (sin(ph_)*sin(A), cos(ph_)+1e-4, -sin(ph_)*cos(A)); p, m = surf((.64, .60, .66, 0, .06, .05, 2.7), d); dn = max(0, s-.74*pi/2); lf = l0+(l1-l0)*t+flick*t**4
            r = V(sin(A), 0, -cos(A)); p = p+m*lf+r*(out*dn-tuck*max(0, t-.6)*.5); p[1] += flick*t**5*.5-dn; w = wave*sin(ph+s*5.2)*min(1, s/1.2); p = p+V(cos(A), 0, sin(A))*w+r*abs(w)*.4
            if p[1] < -.3 and abs(p[2]) < .74: q = min(1, (-.3-p[1])/.42); p[2] = mix(p[2], (.74+lf*.5)*(-1 if cos(A) > .02 else 1), q*q*(3-2*q))
            P.append(p); Q.append(m if dn == 0 else r)
        return P, Q
    def fall(o, n, a0, a1, s0, s1, l0=.05, l1=.1, w=.3, flick=0, j=.12, sway=0, part=None, **k):
        for i in range(n):
            f = (i+.5)/n; a = mix(a0, a1, f)+o.r.uniform(-1, 1)*j*abs(a1-a0)/n*2.2; e = (s1(f) if callable(s1) else s1)*o.r.uniform(1-j, 1+j*.6); sw = sway*(1 if a >= (part or 0) else -1) if part is not None else sway; P, Q = o.path(a, s0*o.r.uniform(.6, 1.2), e, l0, l1*o.r.uniform(.75, 1.25), flick*o.r.uniform(.5, 1.1)*.8, sw*o.r.uniform(.6, 1.4)+o.r.uniform(-9, 9)*j*3.5, ph=o.r.uniform(-.5, .5)+k.get('ph', 0), **{x: y for x, y in k.items() if x != 'ph'}); o.strand(P, w*1.12*o.r.uniform(.88, 1.12), Q)
    def bang(o, L, w=.26, part=0, l0=.1, l1=.12, crown=.25):
        """หน้าม้า: L = [(x เริ่ม, x จบ, y จบ[, ปัดปลาย])]"""
        for q in L:
            x0, x1, y1 = q[:3]; fx = q[3] if len(q) > 3 else 0; A, B_, E = V(x0*.12, .62, .10), V(mix(x0, x1, .6)*1.0, .60, -.62), V(x1+fx*.8, y1-.05, -.62 if abs(x1) < .5 else -.5); C, Q = [], []; u = o.r.uniform(-.02, .02)
            for i in range(14): t = i/13; d = A*(1-t)**2+B_*2*t*(1-t)+E*t*t; p, m = surf((.63, .62, .65, 0, .05, .04, 2.6), d); C.append(p+m*(l0*(.55+.6*sin(pi*min(1, t*.85)))+u+(l1-.06)*t*.6)); Q.append(m)
            o.strand(C, w*1.15*o.r.uniform(.9, 1.12), Q)
    def ahoge(o, k=1, s=1): 
        for i in range(k): d = s*(1 if i % 2 == 0 else -1); h = .34-.07*i; C = curve([(0, .7, .08), (d*.04, .84+h*.5, .04), (d*.2, .84+h, -.02), (d*(.44-.04*i), .8+h*.62, -.06)], 11); o.strand(C, .1, [V(-d*.3, 1, -.4)]*11, .9)
    def tail(o, P, n, r, w, wave=0, tipr=.3, seg=16):
        """ผมรวบเป็นช่อไปตามเส้น"""
        Q = curve(P, seg)
        for i in range(n):
            a = i/n*2*pi; rr = r*(1 if i % 3 else .55); e = o.r.uniform(.78, 1.0); C = []; ph = o.r.uniform(0, 1.2)
            for j in range(seg): t = j/(seg-1); u = t*e*(seg-1); q = int(min(u, seg-2)); c = Q[q]+(Q[q+1]-Q[q])*(u-q); k = rr*(.35+.65*min(1, t/.3))*(1-(1-tipr)*max(0, t-.45)/.55)+.05*t**4; C.append(c+V(sin(a)*k+wave*sin(t*9+ph), 0, cos(a)*k+wave*.6*cos(t*9+ph)))
            o.strand(C, w*o.r.uniform(.85, 1.15), [V(sin(a), .05, cos(a))]*seg, soft=0)
    def bun(o, c, r, n=14):
        for i in range(n):
            a = i*2*pi/n; C, Q = [], []
            for j in range(10): t = j/9; e = mix(-1.2, 1.35, t); b = a+t*2.2; d = V(cos(e)*sin(b), sin(e), cos(e)*cos(b)); C.append(V(*c)+d*r*(1+.05*(i % 2))); Q.append(d)
            o.strand(C, r*.8, Q, tip=.4, root=.6, th=.22, soft=0)
    def pulled(o, n, to, a0=-180, a1=180, l=.03):
        """รวบผมจากแนวไรผมไปยังจุด to"""
        for i in range(n):
            a = mix(a0, a1, (i+.5)/n); A = rad(a); y = .42 if abs(a) < 50 else .1 if abs(a) < 95 else -.32; p0, _ = surf((.63, .6, .65, 0, .06, .05, 3.4), (-sin(A)*1, (y-.06)/.62, -cos(A))); C, Q = [], []
            for j in range(10): t = j/9; p = p0*(1-t)+V(*to)*t; d = p-V(0, .06, .05); q, m = surf((.64, .6, .66, 0, .06, .05, 2.9), d); C.append(q+m*(l+.03*sin(pi*t))); Q.append(m)
            o.strand(C, .3*o.r.uniform(.85, 1.15), Q, tip=.3, root=.8, th=.2)
    def coat(o, n, dirf, L, w=.18, lift=(.03, .07, .06), ymin=(.42, .2, .05), j=.25, c=(.615, .60, .625, 0, .02, .02, 3.0), top=.05, cut=.6):
        """ปอยแนบผิวหัว ไหลตามทิศ dirf ปลายเผยอเล็กน้อย ซ้อนกันเหมือนเกล็ด"""
        i = m = 0; Sd = []
        while m < n and i < n*8:
            i += 1; a = (i*.618034) % 1*2*pi; y = 1-((i*.7548777) % 1)*1.25; rr = math.sqrt(max(0, 1-y*y)) if y > 0 else 1; p, _ = surf(c, (sin(a)*rr, y, -cos(a)*rr)); lim = ymin[0] if p[2] < -.35 else ymin[1] if p[2] < .25 else ymin[2]
            if p[1] > lim: m += 1; Sd.append((p, min(1, (p[1]-lim)/.4)))
        for p, q in Sd:
            y0 = p[1]; ln = (L(p) if callable(L) else L)*o.r.uniform(.88, 1.12)*mix(cut, 1, q); C, Q = [], []; th = o.r.uniform(-j, j)
            for h in range(9):
                t = h/8; e, nn = surf(c, p-V(c[3], c[4], c[5])); C.append(e+nn*(mix(lift[0], lift[2], t)+lift[1]*sin(pi*t*.8)+top*max(0, y0)/.6)); Q.append(nn); g = V(*dirf(e)); g = g-nn*(g@nn); g /= np.linalg.norm(g)+1e-9; g = g*cos(th)+np.cross(nn, g)*sin(th); p = e+g*ln/8
            o.strand(C, w*o.r.uniform(.88, 1.14), Q, None, .28, root=.45)
    def tuft(o, n, L, flow, w=.12, up=.8, j=.35, ymin=.36, side=.2, back=.05, curl=.5, seed=0, taper=1.):
        """ปอยสั้นขึ้นจากหนังศีรษะ flow(p) = ทิศที่ผมล้มไป"""
        i = 0; m = 0
        while m < n and i < n*6:
            i += 1; f = (i*.618034) % 1; a = f*2*pi; e = o.r.random()**.75*1.25; d = (sin(e)*sin(a), cos(e), -sin(e)*cos(a)); p, nn = surf((.61, .6, .625, 0, .03, .02, 3.0), d); lim = ymin if p[2] < -.3 else side if p[2] < .25 else back
            if p[1] < lim: continue
            m += 1; q = min(1, (p[1]-lim)/.35); ln = L(p) if callable(L) else L; ln *= o.r.uniform(.75, 1.25)*(mix(1-.55*taper, 1, q)); fl = V(*flow(p)); g = nn*up+fl+V(*(o.r.uniform(-j, j) for _ in range(3))); g /= np.linalg.norm(g); P = [p-nn*.03+g*ln*t+(fl*curl-nn*curl*.35)*ln*t*t*.9 for t in np.linspace(0, 1, 7)]; o.strand(P, w*o.r.uniform(.8, 1.25), [nn+g*.2]*7, None, .3, .8, .7)
    def done(o): return tuple(np.concatenate(x) for x in (o.V, o.N, o.G, o.A, o.F))
    def tris(o): return sum(len(f) for f in o.F)
def base(o, back=1.55, low=1.3, w=.36, n=1.): [o.fall(5, s*36, s*84, .1, low*.98, .05, .09, .27, .04, .05) for s in (1, -1)]; o.fall(int(16*n), 62, 298, .1, lambda f: mix(low, back, sin(pi*f)), .02, .03, w, j=.06)       # ชั้นในปิดหนังศีรษะ
def fluffy(o, sc=1., back=1.75, flick=.16, layers=3, w=.27, l=.1, nape=0):
    base(o, back, 1.25)
    for q in range(layers): e = mix(back, .85, (q+.4)/layers)*sc; o.fall(21-q*2, 56-q*9, 304+q*9, .05, lambda f: e*(.86+.2*sin(pi*f)), l*.5+q*.04, l+q*.035, w*1.08, flick, .09, sway=0)
    if nape: o.fall(11, 118, 242, .7, nape, .03, .06, .2, .1, .1)
def m1(o, k): fluffy(o, 1, 1.72, .15); [o.bang([(s*.02, s*.2, .36, s*.1), (s*.04, s*.4, .24, s*.12), (s*.06, s*.58, .08, s*.12), (s*.1, s*.7, -.1, s*.12), (s*.12, s*.72, .22, s*.2)], .27, l0=.17) for s in (1, -1)]; o.ahoge(2)
def m2(o, k): fluffy(o, .95, 1.75, .2, l=.12, nape=2.25); o.bang([(-.3, -.6, .1, -.12), (-.2, -.36, .2, -.04), (-.1, -.12, .16, .02), (.02, .1, .22, .05), (.12, .32, .14, .05), (.25, .54, .16, .12), (.35, .7, -.08, .1), (-.35, -.72, -.1, -.08)], .24, l0=.16)
def m3(o, k):
    fluffy(o, 1.02, 1.7, .19, 4, .23, .13); o.bang([(-.4, -.5, .16, -.2), (.1, -.28, .2, -.12), (-.25, -.02, .14, .1), (.25, .16, .23, -.08), (.1, .4, .13, .1), (.4, .6, .12, .2), (-.1, .22, .3, .12), (-.45, -.7, -.02, -.2), (.45, .72, -.06, .2)], .22, l0=.2); o.ahoge(3)
def m4(o, k):
    base(o, 1.45, 1.05); [o.fall(18-q*2, 48-q*6, 312+q*6, .08, 1.36-q*.25, .05+q*.045, .09+q*.05, .25, .15, .1) for q in range(4)]; o.bang([(-.36, -.56, .28, -.1), (-.24, -.36, .22, -.06), (-.1, -.14, .28, .04), (.05, .08, .22, .05), (.2, .3, .28, .07), (.36, .54, .22, .1)], .25, l0=.17); o.ahoge(2)
def m5(o, k):
    fluffy(o, .92, 1.6, .02, 3, .32, .1); [o.bang([(s*.04-.08, s*.3-.06, .4, s*.02), (s*.05-.08, s*.46, .22, -s*.08), (s*.08-.08, s*.62, .02, -s*.1), (s*.1-.08, s*.7, -.12, -s*.04)], .34, l0=.2, l1=.16) for s in (1, -1)]; o.ahoge(1, -1)
def m6(o, k): base(o, 1.6, 1.4); [o.fall(24-q*3, 50, 310, .05, 1.62-q*.3, .07+q*.045, .13+q*.03, .27, .0, .05, tuck=.18) for q in range(3)]; o.bang([(x*.8, x*1.02, .2+.03*(i % 2), 0) for i, x in enumerate(np.linspace(-.66, .66, 11))], .23, l0=.18, l1=.17); o.ahoge(1)
def longb(o, L, wave=0, w=.3, out=.04, fl=.1, n=1.): base(o, L*.96, 1.5, .4); [o.fall(int((17-q*3)*n), 74+q*4, 286-q*4, .06, lambda f: (L-q*.55)*(.93+.1*sin(pi*f)), .05+q*.045, .1+q*.05, w, fl, .1, wave=wave, out=out, ph=q) for q in range(3)]
def sides(o, y, w=.22, wave=0, s1=None, a=(50, 64, 80)): [o.fall(1, s*(q-1), s*(q+1), .08, y-i*.28, .1, .13, w, .08, .06, wave=wave, ph=i) for s in (1, -1) for i, q in enumerate(a)]
def m7(o, k): longb(o, 3.1, .02, .26); o.fall(12, 85, 275, .1, 1.65, .13, .2, .25, .2, .12); sides(o, 2.75, .23, .03); o.bang([(-.3, -.5, .06, -.12), (-.2, -.3, .2, -.05), (-.08, -.1, .16, .03), (.04, .1, .22, 0), (.16, .3, .18, .06), (.3, .52, .04, .12)], .22, l0=.13); o.ahoge(2)
def m8(o, k): longb(o, 3.0, 0, .32, .0, .0); [o.fall(2, s*56, s*72, .08, 1.62, .1, .1, .27, 0, .02) for s in (1, -1)]; [o.fall(2, s*74, s*92, .08, 2.8, .06, .08, .27, 0, .02) for s in (1, -1)]; o.bang([(x*.8, x, .19, 0) for x in np.linspace(-.58, .58, 9)], .2, l0=.12, l1=.12)
def m9(o, k):
    longb(o, 1.75, .03, .28); sides(o, 1.7, .2, .03, a=(52, 66)); o.bang([(-.3, -.55, .0, -.1), (-.2, -.32, .2, -.04), (-.08, -.1, .15, .02), (.05, .12, .2, 0), (.18, .32, .18, .05), (.3, .55, .0, .1)], .22, l0=.13); o.ahoge(1)
    for s in (1, -1): o.tail([(s*.55, .56, .12), (s*.86, .66, .1), (s*1.06, .3, .06), (s*1.02, -.4, -.02), (s*1.08, -1.15, -.1), (s*1.22, -1.6, -.12)], 13, .2, .23, .05, .35); k.ring((s*.64, .6, .12), .13, .1, 0xF4F1EA, 0, 12)
def m10(o, k): longb(o, 3.0, .11, .32, .05, .06); sides(o, 2.8, .3, .1, a=(48, 62, 78)); o.bang([(-.3, -.5, .36, -.14), (-.3, -.62, .12, -.12), (-.26, .1, .42, .1), (-.24, .34, .28, .14), (-.2, .56, .06, .12), (-.2, .68, -.14, .06)], .32, l0=.2, l1=.15)
def m11(o, k):
    base(o, 1.25, 1.05); o.pulled(22, (0, .62, .52)); o.tail([(0, .6, .5), (0, .96, .82), (0, .8, 1.2), (.04, .1, 1.3), (0, -.8, 1.15), (.1, -1.5, 1.12)], 20, .28, .3, .06, .3); k.ring((0, .68, .6), .19, .12, 0xC23A34, 45, 14)
    o.bang([(-.3, -.56, .02, -.1), (-.2, -.36, .22, -.05), (-.06, -.14, .17, 0), (.06, .1, .23, .03), (.2, .34, .18, .06), (.3, .58, .0, .1)], .22, l0=.12); sides(o, 1.75, .17, .04, a=(60,)); o.ahoge(2)
def m12(o, k): base(o, 1.65, 1.55); [o.fall(20-q*3, 60, 300, .06, 1.9-q*.33, .06+q*.04, .1+q*.04, .28, .2 if q == 0 else .1, .08) for q in range(3)]; o.bang([(-.42, -.62, -.08, -.02), (-.34, -.4, .2, .06), (-.3, -.14, .26, .1), (-.28, .12, .24, .12), (-.26, .36, .18, .12), (-.2, .6, -.04, .06)], .26, l0=.15)
def t13(o, k):
    m2(o, k); c = (.9, .1, .95, 0, .3, .03, 2.5); P = [surf(c, (sin(i*pi/28), 0, -cos(i*pi/28)))[0] for i in range(57)]; [lock(k, a, b, V(a[0], 0, a[2]), .17, .07, RED, 2.6) for a, b in zip(P, P[1:])]; k.E(0, .3, .96, .28, .24, .2, t=RED); [lock(k, V(s*.05, .26, 1.0), V(s*.36, -.75, 1.16), V(0, 0, 1), .19, .05, RED, 1.2) for s in (-1, 1)]; k.E(0, .3, -.95, .2, .2, .08, (0, 0, 45), GOLD, 'b')
def t14(o, k): m1(o, k); o.bun((0, 1.0, .34), .27); k.ring((0, .82, .32), .23, .1, GOLD, 12, 16); k.E(0, 1.03, .34, 1.05, .06, .06, (0, 18, -12), GOLD, 'b'); [k.E(q*.53*cos(rad(18)), 1.03-q*.11, .34-q*.53*sin(rad(18)), .13, .13, .13, t=GOLD) for q in (-1, 1)]
def t15(o, k):
    m7(o, k)
    for s in (1, -1): c = V(s*.5, .93, .16); o.bun(c, .27); [k.E(*(c+V(.29*sin(a), -.17, .29*cos(a))), .12, .12, .12, t=0xFFF6E6 if i % 4 else 0xF2B632) for i in range(16) for a in (i*pi/8,)]; [k.E(s*.8, .6-i*.12, -.02, .08, .1, .08, t=0xFFF6E6 if i < 3 else 0xE0405A) for i in range(4)]
def t16(o, k):
    m9(o, k); P = [surf((.88, .86, .92, 0, .1, .04, 2.5), (sin(a), .8, -cos(a)*.75))[0] for a in (rad(q) for q in range(-78, 79, 12))]; [k.E(*p, .13, .13, .13, t=GOLD) for p in P]; p = P[len(P)//2]; k.E(p[0], p[1]+.1, p[2]-.02, .2, .26, .1, (0, 0, 45), GOLD, 'b'); k.E(p[0], p[1]+.08, p[2]-.09, .12, .12, .08, t=0xC8283C)
    for s in (1, -1): [lock(k, V(s*.66, .6, .02), V(s*(.66+dx), .6+dy, -.1), V(0, .1, -1), .2, .07, 0xC8283C, 1.2) for dx, dy in ((.3, .2), (.26, -.3), (-.02, .32), (.06, -.42))]
def t17(o, k): m10(o, k); [flower(k, -.84, .34-i*.2, -.42+i*.13, r, 0xFFC83A if i != 1 else 0xFFF3DC, 0xE88A1E, 6, (-1, .2, -.8)) for i, r in enumerate((.18, .22, .17))]; [k.E(-.9, -.24-i*.11, -.12, .07, .1, .07, t=GOLD) for i in range(4)]
def t18(o, k):
    m4(o, k); P = [surf((.9, .66, .97, 0, .1, .04, 2.5), (sin(a), .5, -cos(a)))[0] for a in (rad(q) for q in range(-100, 101, 10))]; [lock(k, a, b, V(a[0], .1, a[2]), .13, .07, GOLD, 1.4) for a, b in zip(P, P[1:])]; [k.E(P[i][0], P[i][1]+.1+.05*(3-abs(i-10)), P[i][2], .13, .26, .09, (0, 0, 45), GOLD, 'b') for i in (8, 9, 10, 11, 12)]; k.E(P[10][0], P[10][1], P[10][2]-.06, .15, .15, .08, t=0xC8283C)
fwd = lambda p: (0, -.1, -.8); crown = lambda p: (p[0]*.7, -.1-.5*max(0, .5-p[1]), (p[2]-.12)*.75)
def wisp(o, L): [o.strand(curve(q, 10), .075, [V(0, .3, -1)]*10, .6) for q in L]
rad_ = lambda p, z=.16: (p[0], -.55 if p[1] < .45 else 0, p[2]-z)      # ไหลออกจากขวัญ
frw = lambda p: (p[0]*1.1, -.5 if p[1] < .42 else 0, -1) if p[2] < .2 else (p[0]*.8, -.8, .6)      # หวีมาข้างหน้า
down = lambda p: (0, -1, .1)
hull = lambda k, h=.05, z=.03: k.S((.625, .30+h, .60, 0, .32, .05+z, 2.9), 'cap')
def c1_(o, k):      # Messy fringe
    o.fade = (-.12, .2, -.5, -.1); hull(k); o.coat(26, down, .3, .17, (.0, .02, .02), (9, .0, -.35), .1); o.coat(95, rad_, .52, .2, (.03, .09, .07), (.45, .2, .0), .3, top=.08); o.bang([(-.44, -.58, .26, -.04), (-.32, -.44, .18, .06), (-.2, -.28, .25, .05), (-.08, -.12, .17, .06), (.05, .06, .25, .06), (.18, .24, .2, .06), (.32, .42, .28, .06), (.46, .58, .22, .02)], .2, l0=.15, l1=.1)
def c2_(o, k):      # Taper fade + long top
    o.fade = (-.25, .1, -.42, -.08); hull(k, .04); o.coat(46, down, .3, .17, (.0, .02, .02), (9, .05, -.2), .12); o.coat(34, rad_, .5, .2, (.04, .08, .04), (.6, .4, .2), .15)
    for s in (1, -1):
        for q in range(2):
            for i in range(9-q):
                z = -.5+(i+q*.5)*.12; u = o.r.uniform(-.025, .025); lf = .06*q; fr = max(0, 1-i/3); e = .5 if s > 0 else .36
                o.strand(curve([(-.16+s*.0, .6+lf*.5, z+.05), (-.16+s*.17, .77+lf+u, z-.05*fr), (-.16+s*(e*.9), .8+lf*.8+u, z-.12*fr), (s*(.60+lf*.3), .60+u, z-.11*fr), (s*(.665+lf*.3), .36+u*2+.03*(i % 2), z-.03*fr)], 14), .235, [V(s*(.05+h*.09), 1-h*.045, -.35*fr) for h in range(14)], None, .24, root=.55)
    wisp(o, [[(.2, .72, -.56), (.36, .56, -.73), (.4, .36, -.71), (.33, .2, -.68)], [(-.3, .7, -.56), (-.46, .52, -.72), (-.48, .32, -.69), (-.42, .18, -.66)]])
def c3_(o, k):      # Short mullet
    o.fade = (-.22, .14, -.62, -.4); hull(k); o.coat(70, lambda p: (p[0]*.3, -1, .4), .36, .17, (.02, .05, .07), (9, .22, -.48), .12, cut=.9); o.coat(120, frw, .34, .16, (.02, .07, .09), (.42, .2, .1), .28, top=.06)
def c4_(o, k):      # Ivy texture
    o.fade = (-.1, .22, -.3, .1); hull(k); o.coat(140, lambda p: (p[0]*1.6, -.5 if p[1] < .42 else 0, -.8 if p[2] < .1 else .7), .32, .16, (.02, .08, .08), (.44, .2, .12), .5, top=.07); wisp(o, [[(-.34, .58, -.62), (-.44, .48, -.71), (-.44, .32, -.69), (-.38, .2, -.66)], [(.34, .58, -.62), (.45, .48, -.71), (.47, .32, -.69), (.42, .18, -.66)]])
def c5_(o, k):      # Blowout
    o.fade = (-.02, .24, -.5, -.02); hull(k, .06); o.coat(50, down, .3, .17, (.0, .03, .03), (9, .2, -.3), .1); o.coat(80, lambda p: rad_(p, -.3), .42, .2, (.04, .09, .09), (.5, .24, .1), .2, top=.1)
    for q in range(3):
        for i in range(10-q): x = -.5+(i+q*.5)*.111+o.r.uniform(-.02, .02); T = .86-.35*x*x-q*.02+o.r.uniform(-.03, .03); e = o.r.uniform(-.12, .1); f_ = x*.35+o.r.uniform(-.06, .06); o.strand(curve([(x, .47+q*.09, -.585+q*.13), (x*1.04+f_*.2, .66+q*.05, -.655+q*.16), (x*1.08+f_*.6, T, -.5+q*.2), (x*1.1+f_, T+.03, -.2+q*.22+e), (x*1.1+f_*1.3, T-.04, .06+q*.22+e)], 13), .2, [V(x*.7, .35+h*.09, -.9+h*.09) for h in range(13)], None, .22, root=.6)
def c6_(o, k): o.fade = (.0, .3, -.12, .22); hull(k); o.coat(190, frw, .25, .135, (.02, .07, .12), (.43, .26, .2), .38, top=.07, cut=.7)       # Warrior cut
def c7_(o, k): o.fade = (-.12, .28, -.3, .16); hull(k, .015); o.coat(210, frw, .2, .12, (.015, .025, .03), (.42, .22, .1), .16, top=.02, cut=.8)       # Crew cut
def c8_(o, k): c6_(o, k); c = (.76, .1, .80, 0, .27, .0, 3.0); P = [surf(c, (sin(i*pi/28), 0, -cos(i*pi/28)))[0] for i in range(57)]; [lock(k, a, b, V(a[0], 0, a[2]), .17, .09, RED, 2.6) for a, b in zip(P, P[1:])]; k.E(0, .27, .8, .26, .22, .18, t=RED); [lock(k, V(s*.05, .24, .8), V(s*.34, -.62, 1.0), V(0, 0, 1), .18, .05, RED, 1.2) for s in (-1, 1)]; k.E(0, .27, -.84, .18, .18, .08, (0, 0, 45), GOLD, 'b')
def c9_(o, k): fluffy(o, 1.04, 1.72, .15, 4, .2, .12); [o.bang([(s*.02, s*.16, .3, -s*.1), (s*.03, s*.3, .22, -s*.12), (s*.05, s*.46, .1, -s*.06), (s*.08, s*.62, .0, s*.14), (s*.1, s*.74, .14, s*.24), (s*.1, s*.76, .34, s*.3)], .22, l0=.24) for s in (1, -1)]; o.ahoge(3)
def c10_(o, k): o.r = random.Random(11); fluffy(o, 1.02, 1.68, .13, 4, .19, .12); o.bang([(-.5, -.72, .1, -.24), (-.35, -.52, .06, -.1), (-.22, -.36, .2, .08), (-.12, -.2, .1, -.05), (0, .02, .22, .06), (.1, .16, .12, -.08), (.2, .34, .2, .1), (.34, .52, .06, .1), (.5, .72, .12, .22)], .19, l0=.2); o.ahoge(3, -1)
def c11_(o, k):
    fluffy(o, 1.04, 1.7, .14, 4, .23, .13); o.bang([(-.14, -.34, .36, -.16), (-.16, -.54, .22, -.18), (-.18, -.7, .06, -.16), (-.06, .3, .46, .16), (-.04, .5, .32, .2), (-.02, .68, .14, .2), (0, .74, -.04, .14)], .28, l0=.25)
    [o.strand(curve([(-.1, .74, -.5), (s*.2-.08, .62, -.76), (s*.34-.08, .42, -.83), (s*.4-.08, .24, -.8), (s*.34-.08, .12, -.76)], 14), .17, [V(s*.2, .35, -1)]*14) for s in (1, -1)]; o.ahoge(1)
def c12_(o, k):
    fluffy(o, 1.04, 1.68, .08, 4, .22, .13); o.bang([(-.4, -.66, .04, -.06), (-.3, -.46, .14, .1), (-.18, -.26, .08, .1), (-.06, -.04, .18, -.1), (.08, .16, .1, -.1), (.2, .34, .18, .1), (.32, .52, .06, -.1), (.42, .7, .02, .06)], .23, l0=.22)
    [o.strand(curve([(x, .8, -.5), (x*1.4+.06*s, .56, -.8), (x*1.4-.05*s, .36, -.84), (x*1.4+.06*s, .18, -.82), (x*1.4, .06, -.78)], 14), .15, [V(x*.3, .3, -1)]*14) for x, s in ((-.27, 1), (-.02, -1), (.27, 1))]; o.ahoge(3)
B1, B2, ASH, BRN, OR, PK, BK, DK, SV = (0x8A6248, 0xE0B690), (0x7E5C44, 0xD2A884), (0x4E4436, 0xA39272), (0x33201A, 0x80543A), (0x9A4E24, 0xF0A468), (0x9E5C68, 0xF2B8B8), (0x131214, 0x3E3C40), (0x1D1512, 0x54402F), (0x6E7486, 0xD6DCE8)
LM = [('ฟูแสกกลาง', m1, 'v', B1), ('วูล์ฟคัต', m2, 'dark', ASH), ('ยุ่งฟูปอยเด้ง', m3, 'v', B1), ('ซอยสั้นฟู', m4, 'dark', BK), ('แสกม่านเกาหลี', m5, 'v', BRN), ('ทรงเห็ดหน้าม้า', m6, 'v', OR), ('ยาวสไลซ์ฟู', m7, 'pink', B1), ('ยาวตรงหน้าม้า', m8, 'green', BK), ('ทวินเทลลอน', m9, 'pink', PK), ('ลอนยาวแสกข้าง', m10, 'green', B2), ('หางม้าสูงฟู', m11, 'green', BRN), ('บ๊อบปลายงอน', m12, 'pink', SV),
      ('วูล์ฟคัต ผ้าแดง', t13, 'dark', BK), ('ฟูแสกกลาง ปิ่นทอง', t14, 'v', DK), ('ยาวสไลซ์ มวยคู่มาลัย', t15, 'pink', DK), ('ทวินเทล เกี้ยวทอง', t16, 'pink', BK), ('ลอนยาว ทัดจำปา', t17, 'green', BRN), ('ซอยสั้น รัดเกล้าทอง', t18, 'dark', SV)]
LM += [(n, f, c, h) for n, f, c, h in (('Messy Fringe', c1_, 'v', BK), ('Taper Fade ยาวบน', c2_, 'dark', DK), ('มัลเล็ตสั้น', c3_, 'v', BK), ('Ivy Texture', c4_, 'dark', DK), ('Blowout', c5_, 'v', BK), ('Warrior Cut', c6_, 'dark', DK), ('Crew Cut', c7_, 'v', BK), ('Warrior ผ้าประเจียด', c8_, 'dark', BK), ('ฟูแสกกลางปลายสะบัด', c9_, 'v', BK), ('ฟูซอยหน้าม้า', c10_, 'dark', BK), ('ฟูปัดข้างหน้าม้วน', c11_, 'v', BK), ('ฟูกลมปอยหยิก', c12_, 'dark', BK))]
def rast(Vx, F_, eye, R, fl, W, H, T=None):
    """วาดสามเหลี่ยม คืนระยะ เลขสามเหลี่ยม และน้ำหนักมุม"""
    v = Vx-eye; z = v@R[2]; x = v@R[0]/z*fl+W/2; y = H/2-v@R[1]/z*fl; T = np.full((H, W), 1e9, np.float32) if T is None else T.copy(); I = np.full((H, W), -1, np.int32); B = np.zeros((H, W, 2), np.float32); X, Y, Z = x[F_], y[F_], z[F_]
    D_ = (Y[:, 1]-Y[:, 2])*(X[:, 0]-X[:, 2])+(X[:, 2]-X[:, 1])*(Y[:, 0]-Y[:, 2]); x0 = np.clip(np.ceil(X.min(1)-.5), 0, W).astype(int); x1 = np.clip(np.floor(X.max(1)-.5)+1, 0, W).astype(int); y0 = np.clip(np.ceil(Y.min(1)-.5), 0, H).astype(int); y1 = np.clip(np.floor(Y.max(1)-.5)+1, 0, H).astype(int); gx = np.arange(W)+.5; gy = (np.arange(H)+.5)[:, None]
    for i in np.nonzero((np.abs(D_) > 1e-6) & (x1 > x0) & (y1 > y0))[0]:
        a, b, c, d = x0[i], x1[i], y0[i], y1[i]; X_, Y_, Z_ = X[i], Y[i], Z[i]; px = gx[a:b]-X_[2]; py = gy[c:d]-Y_[2]; u = ((Y_[1]-Y_[2])*px+(X_[2]-X_[1])*py)/D_[i]; w = ((Y_[2]-Y_[0])*px+(X_[0]-X_[2])*py)/D_[i]; q = Z_[2]+u*(Z_[0]-Z_[2])+w*(Z_[1]-Z_[2]); t = T[c:d, a:b]; g = (u >= -1e-4) & (w >= -1e-4) & (u+w <= 1.0001) & (q < t)
        if g.any(): t[g] = q[g]; I[c:d, a:b][g] = i; s = B[c:d, a:b]; s[g, 0] = u[g]; s[g, 1] = w[g]
    return T, I, B
def shot(fn, cl, hc, yaw=-24, W=480, H=560, ss=2, el=6, aim=(0, -.1, 0), dist=13, fov=4.3, seed=3):
    o = Hr(seed); k = K(); o.fade = None; fn(o, k); k.S((.604, .32, .57, 0, .295, .045, 3.5) if o.fade else (.622, .55, .585, 0, .11, .155, 3.2), 'cap'); bust(k, cl); X, Nn, Gt, A, F_ = o.done(); W *= ss; H *= ss; y, e = rad(yaw), rad(el); f = V(-sin(y)*cos(e), -sin(e), cos(y)*cos(e)); aim = V(*aim); eye = aim-f*dist; R = cam(eye, aim); fl = H*dist/fov
    T, N, I = gbuf(k, eye, R, fl, W, H); T, J, B = rast(X, F_, eye, R, fl, W, H, T); hr = J >= 0; c1, c2 = (rgb(c)/255 for c in hc); c1, c2 = c1**2.2, c2**2.2; sk = rgb(SKIN); col = {'skin': sk, 'face': sk, 'cap': rgb(hc[0])*.95}; C = ((np.array([col[q[4]] if q[4] in col else rgb(q[4]) for q in k])/255)**2.2)[I]; isg = np.array([q[4] == GOLD for q in k])[I] & (I >= 0) & ~hr
    d = dirs(R, fl, W, H); vd = -d/np.linalg.norm(d, axis=-1, keepdims=True); p = eye+d*np.minimum(T, 99)[..., None]; g = (I >= 0) | hr; b = B[hr]; w3 = np.stack([b[:, 0], b[:, 1], 1-b.sum(1)], 1)[..., None]; tri = F_[J[hr]]; at = lambda M_: (M_[tri]*w3).sum(1); n = at(Nn); n /= np.linalg.norm(n, axis=1, keepdims=True); n = np.where(((n*vd[hr]).sum(1) < 0)[:, None], -n, n); N[hr] = n; tg = np.zeros((H, W, 3)); tg[hr] = at(Gt); a = at(A); t, u, tn = a.T
    stre = .5+.5*np.sin(u*5.1+tn*20)*np.sin(u*2.3+1); m = np.clip(.04+.66*t**1.2+.20*(tn-.5)+.10*(stre-.5), 0, 1)[:, None]; C[hr] = (c1*(1-m)+c2*m)*(.93+.12*tn[:, None])
    fc = np.array([z[4] == 'face' for z in k])[I] & (I >= 0) & ~hr & (p[..., 2] < -.3); q = p[..., 0], p[..., 1]; eyes = sum((((q[0]-s*.17)/.052)**2+((q[1]-.1)/.115)**2 < 1) for s in (-1, 1)) > 0; rr = np.hypot(q[0], (q[1]+.02)*1.05); C[fc & (eyes | ((np.abs(rr-.29) < .022) & (q[1] < -.16)))] = .008
    if o.fade:
        hd = np.array([z[4] == 'face' for z in k])[I] & (I >= 0) & ~hr; ls, hs, lb, hb = o.fade; bk = np.clip((p[..., 2]-.05)/.45, 0, 1); lo, hi_ = ls+(lb-ls)*bk, hs+(hb-hs)*bk; al = np.clip((p[..., 1]-lo)/(hi_-lo), 0, 1); al = al*al*(3-2*al); fr = np.clip((p[..., 2]+.30+.10*np.clip((p[..., 1]-.05)/.3, 0, 1)*-1)/.035, 0, 1); top_ = np.clip((p[..., 1]-.475)/.04, 0, 1); al = np.maximum(al*fr, top_); nz = np.random.default_rng(1).random((H, W)); al = np.clip(al*(.86+.28*nz), 0, .96)*hd; C = C*(1-al[..., None])+(c1*.8)*al[..., None]
    L_ = R[0]*-.5+V(0, .85, 0)-R[2]*.6; L_ /= np.linalg.norm(L_); le = aim+V(0, -.2, 0)+L_*30; lr = cam(le, le-L_*30); n_ = 800; lf = n_*30/6.4; S_ = gbuf(k, le, lr, lf, n_, n_)[0]; S_ = rast(X, F_, le, lr, lf, n_, n_, S_)[0]; v = p+N*.035-le; z = v@lr[2]; x_, y_ = v@lr[0]/z*lf+n_/2, n_/2-v@lr[1]/z*lf; sh = 0
    for i in range(12): w = 4*math.sqrt((i+.5)/12); sh = sh+(S_[np.clip(y_+w*sin(i*2.4), 0, n_-1).astype(int), np.clip(x_+w*cos(i*2.4), 0, n_-1).astype(int)] > z-.035)
    sh = sh/12; ao = np.zeros((H, W))
    for i in range(16): w = fl/dist*.3*math.sqrt((i+1)/16); jj = np.clip(np.arange(H)[:, None]+int(w*sin(i*2.4)), 0, H-1); ii = np.clip(np.arange(W)[None]+int(w*cos(i*2.4)), 0, W-1); v = p[jj, ii]-p; l2 = (v*v).sum(-1)+1e-4; ao += np.clip((v*N).sum(-1)/np.sqrt(l2)-.1, 0, 1)*(l2 < .4)*g[jj, ii]
    ao = np.clip(1-gaussian_filter(ao, ss)/16*2.0, .3, 1); lv = np.clip(N@L_, 0, 1); sh = np.where(hr, .42+.58*sh, sh); ao = np.where(hr, .35+.65*ao, ao); lv = np.where(hr, .22+.78*lv, lv)*sh; hv = L_+vd; hv /= np.linalg.norm(hv, axis=-1, keepdims=True); sp = np.clip((N*hv).sum(-1), 0, 1); th = (tg*hv).sum(-1); ks = np.clip(1-th*th, 0, 1)**40*hr; rim = (1-np.clip((N*vd).sum(-1), 0, 1))**3*np.clip(.4+N@R[0], 0, 1)
    o_ = C*(V(1, .94, .85)*1.05*lv[..., None]+V(.68, .72, .84)*(.46+.26*N[..., 1:2])*ao[..., None]+V(.5, .42, .34)*.14*ao[..., None]); hl = (c2*.6+.12); o_ += (ks*(.25+.75*sh)*.30*ao)[..., None]*hl+(sp**30*.5*isg*sh)[..., None]*V(1, .9, .6)+(rim*ao*.12)[..., None]*V(1, .88, .7); o_ = np.clip(o_, 0, None); o_ = (o_*(2.51*o_+.03))/(o_*(2.43*o_+.59)+.14); im = Image.fromarray(np.dstack([np.clip(o_, 0, 1)**(1/2.2)*255, g*255]).astype(np.uint8), 'RGBA'); return im.resize((W//ss, H//ss), Image.LANCZOS), o.tris()
def mjob(a): return shot(*a[0], **a[1])
def sheet(sel, R, name, title, n0=0, cols=6, w=480, h=560, q=2):
    S = Image.new('RGB', (cols*(w+12)+12, 110+-(-len(sel)//cols)*(h+76)), '#16191c'); d = ImageDraw.Draw(S); label(d, 24, 22, title, F(54), '#ffcf5a')
    for j, i in enumerate(sel):
        x, y = 12+j % cols*(w+12), 110+j//cols*(h+76); bg = Image.new('RGB', (w, h), '#3a3e42'); im, c = R[j*q]; bg.paste(im, (0, 0), im)
        for v in range(1, q): b = R[j*q+v][0]; bx = Image.new('RGB', b.size, '#292c30'); bx.paste(b, (0, 0), b); bx = bx.resize((132, 154), Image.LANCZOS); m = Image.new('L', bx.size); ImageDraw.Draw(m).rounded_rectangle((0, 0, 131, 153), 12, fill=255); bg.paste(bx, (6 if v == 1 else w-138, 6), m)
        m = Image.new('L', (w, h)); ImageDraw.Draw(m).rounded_rectangle((0, 0, w-1, h-1), 22, fill=255); S.paste(bg, (x, y), m); label(d, x+10, y+h+8, f'{i+n0+1}. {LM[i][0]}', F(33), '#ffffff'); print(i+n0+1, LM[i][0], c, 'สามเหลี่ยม')
    S.save(name)
GR = dict(a=(range(12), 'modern_options.png', 'ทรงผมทันสมัย 12 ทรง'), b=(range(12, 18), 'modern_thai.png', 'ทันสมัยผสมไทย 6 ทรง'), c=(range(18, 30), 'mens_cuts.png', 'ทรงผู้ชายตามรูป 12 ทรง'))
if __name__ == '__main__':
    from multiprocessing import Pool
    t = 't' in sys.argv; g = [x for x in sys.argv[1:] if x in GR][0]; sel, f, ti = GR[g]; sel = list(sel); ss = 1 if t else 2; Y = (-24, 82, -205) if g == 'c' else (-24, -205); cam_ = dict(aim=(0, .12, 0), fov=3.3) if g == 'c' else {}
    J = [((LM[i][1], LM[i][2], LM[i][3]), dict(yaw=y, ss=ss if y == -24 else 1, W=480 if y == -24 else 264, H=560 if y == -24 else 308, **(cam_ if y == -24 else dict(cam_, fov=2.8 if g == 'c' else 4.0)))) for i in sel for y in Y]
    with Pool(8) as p: R = p.map(mjob, J, 1)
    sheet(sel, R, os.environ.get('OUT', D)+'/'+f, ti, 12, q=len(Y))
