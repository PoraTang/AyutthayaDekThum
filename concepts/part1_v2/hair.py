"""ทรงผมผู้เล่นชุดใหม่ 12 ทรง (ภาพให้เลือก ยังไม่อยู่ในเกม) ปอยผมเป็นเมชก้อนใหญ่ปลายแหลม ขอบคม แยกปอยชัด   python hair.py out.json
หัวกว้าง 1.25 สูง 1.25 กลางหัว = 0,0,0 หน้าหันไป -Z ขวาของตัว = +X"""
import sys, json, math, random
import numpy as np
V = lambda *a: np.array(a, float); pi = math.pi
def surf(d, r=(.67, .66), c=(0, .02, .01), q=4.4):
    """ผิวหุ้มหัว (หัวเป็นทรงกระบอกมน): รอบตัวกลม แนวตั้งเหลี่ยมมน"""
    d = np.asarray(d, float); h = math.hypot(d[0], d[2]); m = ((h/r[0])**q+(abs(d[1])/r[1])**q)**(1/q); p = d/m; k = (h/m/r[0])**(q-1)/r[0]/(h+1e-9); n = V(d[0]*k, np.sign(d[1])*(abs(p[1])/r[1])**(q-1)/r[1], d[2]*k); return p+np.array(c), n/np.linalg.norm(n)
def cyl(a, y, l=0., R=.67, q=4.4):
    """จุดบนผิวหัวที่มุม a (0 หน้า + ขวาตัว) สูง y ห่างผิว l"""
    a = math.radians(a); u = min(.97, max(0, y-.02)/.66); r = R*(1-u**q)**(1/q); s_ = u**(q-1); n = V(math.sin(a)*(1-s_*.8), s_, -math.cos(a)*(1-s_*.8)); return V(math.sin(a)*r, y, -math.cos(a)*r+.01)+n/np.linalg.norm(n)*l, n
def spline(P, n):
    P = [np.asarray(p, float) for p in P]; P = [2*P[0]-P[1]]+P+[2*P[-1]-P[-2]]; o = []
    for i in range(n):
        u = i/(n-1)*(len(P)-3); j = min(int(u), len(P)-4); t = u-j; a, b, c, d = P[j:j+4]; o.append(.5*(2*b+(c-a)*t+(2*a-5*b+4*c-d)*t*t+(3*b-a-3*c+d)*t**3))
    return np.array(o)
class Hair:
    def __init__(s, seed=1): s.r = random.Random(seed); s.P, s.N, s.C, s.F, s.b, s.acc = [], [], [], [], 0, []
    def clump(s, P, nor, w, th=.3, root=.6, tip=1.25, tone=None, n=9, k=8, swell=.38):
        """ปอยหนึ่งก้อน: หน้าตัดเลนส์ โป่งกลาง ปลายแหลม"""
        P = spline(P, n) if len(P) != n else np.asarray(P); nor = np.asarray(nor, float); nor = np.array([nor[min(len(nor)-1, int(round(i/(n-1)*(len(nor)-1))))] for i in range(n)]) if nor.ndim > 1 else np.tile(nor, (n, 1))
        t = np.linspace(0, 1, n); g = np.gradient(P, axis=0); g /= np.linalg.norm(g, axis=1)[:, None]+1e-9; nor = nor-(nor*g).sum(1)[:, None]*g; nor /= np.linalg.norm(nor, axis=1)[:, None]+1e-9; sd = np.cross(g, nor)
        W = np.where(t < swell, root+(1-root)*np.sin(t/swell*pi/2), 1-np.maximum(0, (t-swell)/(1-swell))**(1.35*tip))*w/2; W = np.maximum(W, .004); tn = s.r.uniform(-.09, .09) if tone is None else tone
        A = np.linspace(0, 2*pi, k, endpoint=False); cx, cy = np.cos(A), np.sin(A); prof = np.sign(cy)*np.abs(cy)**1.15*np.where(cy > 0, 1, .55); H = np.maximum(W*2*th, .004)
        X = P[:, None]+sd[:, None]*(cx[None, :, None]*W[:, None, None])+nor[:, None]*(prof[None, :, None]*H[:, None, None])
        Nn = sd[:, None]*(cx[None, :, None]*th*1.6)+nor[:, None]*np.where(cy > 0, cy+.25, cy-.1)[None, :, None]; Nn = Nn/(np.linalg.norm(Nn, axis=-1, keepdims=True)+1e-9)
        shade = (.66+.4*t[:, None]+tn+.10*np.clip(prof, 0, 1)[None]-.16*np.abs(cx)[None]**4); b = s.b; s.P.append(X.reshape(-1, 3)); s.N.append(Nn.reshape(-1, 3)); s.C.append(shade.reshape(-1)); s.b += n*k
        for i in range(n-1):
            for j in range(k): a_, b_, c_, d_ = b+i*k+j, b+i*k+(j+1) % k, b+(i+1)*k+j, b+(i+1)*k+(j+1) % k; s.F += [(a_, c_, b_), (b_, c_, d_)]
        s.F += [(b, b+j+1, b+j) for j in range(1, k-1)]
    def cap(s, r=(.655, .648), c=(0, .02, .01), q=4.4, low=-.35, front=.3, side=0., tone=-.2, nu=28, nv=12):
        """หนังหัว: ก้อนมนคลุมหัว ขอบหน้าสูงกว่าขอบหลัง"""
        b = s.b; X, Nn = [], []
        for i in range(nv+1):
            for j in range(nu):
                a = 2*pi*j/nu; f = math.cos(a); e = front if f > .72 else side+(front-side)*max(0, (f-.45)/.27) if f > .45 else low+(side-low)*max(0, (f+.75)/1.2) if f > -.75 else low; e0 = math.asin(max(-1, min(1, e)))
                v = pi/2+(e0-pi/2)*i/nv; p, m = surf((math.cos(v)*math.sin(a), math.sin(v)+1e-6, -math.cos(v)*f), r, c, q); X.append(p); Nn.append(m)
        s.P.append(np.array(X)); s.N.append(np.array(Nn)); s.C.append(np.full(len(X), .74+tone)); s.b += len(X)
        for i in range(nv):
            for j in range(nu): a_, b_, c_, d_ = b+i*nu+j, b+i*nu+(j+1) % nu, b+(i+1)*nu+j, b+(i+1)*nu+(j+1) % nu; s.F += [(a_, b_, c_), (b_, d_, c_)]
    def flow(s, a, s0, s1, w, lift=(.02, .09, .05), out=0., sway=0., curl=0., src=(0, 0), n=9, **k):
        """ปอยไหลจากกระหม่อม: a = ทิศ (0 หน้า, + ขวาตัว), s0-s1 = ระยะจากกระหม่อม (1 = ขอบหัว เกินนั้นทิ้งตัวลง), out = บานออก, curl = ปลายงอนออก/เข้า"""
        P, Q = [], []
        for i in range(n):
            t = i/(n-1); u = s0+(s1-s0)*t; A = math.radians(a+sway*t*t); v = min(u, 1.12)*pi/2; d = V(math.sin(A)*math.sin(v)+src[0]*(1-min(u, 1)), math.cos(v)+1e-5, -math.cos(A)*math.sin(v)+src[1]*(1-min(u, 1))); p, m = surf(d)
            dn = max(0, u-1.12)*1.05; r = V(math.sin(A), 0, -math.cos(A)); l = np.interp(t, (0, .5, 1), lift); p = p+m*l+r*(out*dn**1.2+curl*max(0, t-.6)**2*2.2); p[1] -= dn; P.append(p); Q.append(m if dn == 0 else r)
        s.clump(np.array(P), np.array(Q), w, n=n, **k)
    def ring(s, A0, A1, n, s0, s1, w, jit=.25, **k):
        for i in range(n):
            f = (i+.5)/n; e = s1(f) if callable(s1) else s1; q = {x: (y(f) if callable(y) else y) for x, y in k.items()}; s.flow(A0+(A1-A0)*f+s.r.uniform(-1, 1)*jit*abs(A1-A0)/n, s0, e*(1+s.r.uniform(-.07, .07)), w*s.r.uniform(.9, 1.12), **q)
    def lay(s, pts, w, src=None, **k):
        """ปอยแนบหัวผ่านจุด (มุม, สูง, ห่างผิว) เริ่มจาก src บนกระหม่อมถ้าให้มา"""
        q = [cyl(*p) for p in pts]; P = [p for p, _ in q]; N_ = [n for _, n in q]
        if src: P, N_ = [V(src[0], .68, src[1])]+P, [V(0, 1, 0)]+N_
        s.clump(P, N_, w, **k)
    def bang(s, root, a, y, w, lift=.1, **k):
        """หน้าม้า: โคน x บนกระหม่อม → ปลายที่มุม a สูง y"""
        x0 = root; a0 = x0*75; s.lay([(a0+(a-a0)*.25, .6, .05+lift*.5), (a0+(a-a0)*.6, .6+(y-.6)*.42, lift), (a, y, .05)], w, src=(x0*.5, -.16), **k)
    def tail(s, P, r, n, w, prof=lambda t: (.45+.55*min(1, t/.25))*(1-.55*max(0, t-.5)/.5), wave=0, seg=11, **k):
        Q = spline(P, seg); g = np.gradient(Q, axis=0); g /= np.linalg.norm(g, axis=1)[:, None]; e = V(1, 0, 0); X = np.array([np.cross(e, q) for q in g]); X /= np.linalg.norm(X, axis=1)[:, None]; Y = np.cross(g, X)
        for i in range(n):
            a = 2*pi*i/n; L = s.r.uniform(.84, 1.0); C, N_ = [], []
            for j in range(seg): t = j/(seg-1)*L; u = t*(seg-1); q = min(int(u), seg-2); f = u-q; c = Q[q]*(1-f)+Q[q+1]*f; b = a+wave*t; d = X[q]*math.cos(b)+Y[q]*math.sin(b); C.append(c+d*r*prof(t)); N_.append(d)
            s.clump(np.array(C), np.array(N_), w*s.r.uniform(.9, 1.1), n=seg, **k)
    def bun(s, c, r, n=9, tilt=0):
        for i in range(n):
            a0 = 2*pi*i/n; C, N_ = [], []
            for j in range(9): t = j/8; e = -1.25+2.6*t; b = a0+t*2.0; d = V(math.cos(e)*math.sin(b), math.sin(e), math.cos(e)*math.cos(b)); C.append(V(*c)+d*r); N_.append(d)
            s.clump(np.array(C), np.array(N_), r*1.0, n=9, th=.2, root=.5, tip=1.6)
    def braid(s, P, r, n):
        Q = spline(P, n*2+1); g = np.gradient(Q, axis=0)
        for i in range(n*2):
            q = 1 if i % 2 else -1; t = i/(n*2); k = r*(1-.45*t); u = g[i]/np.linalg.norm(g[i]); sd = np.cross(u, V(0, 0, -1)); sd /= np.linalg.norm(sd)+1e-9; f = np.cross(sd, u); c = Q[i]; s.clump([c+sd*q*k*1.05-u*k*.7, c+sd*q*k*.75+f*k*.35+u*k*.1, c-sd*q*k*.1+f*k*.5+u*k*1.0, c-sd*q*k*.55+u*k*1.5], f, k*1.35, th=.4, root=.5, tip=1.5, swell=.5, tone=.05 if q > 0 else -.05)
        e = Q[-1]; u = g[-1]/np.linalg.norm(g[-1]); [s.clump([e, e+u*r*.8+V(x*.5, 0, 0)*r, e+u*r*2.2+V(x*.3, 0, 0)*r], (0, 0, -1), r*.8) for x in (-1, 0, 1)]
    def put(s, k, c, z, col, r=(0, 0, 0)): s.acc.append([k, *c, *z, col, *r])
    def mesh(s): return dict(p=np.round(np.concatenate(s.P), 4).ravel().tolist(), n=np.round(np.concatenate(s.N), 3).ravel().tolist(), c=np.round(np.concatenate(s.C), 3).tolist(), f=np.array(s.F).ravel().tolist(), acc=s.acc, tris=len(s.F))
GOLD, RED, IVO, PINK, YEL = 'E8B23A', 'B3261E', 'FBF6EA', 'E86A8E', 'F6D27A'
def loop(h, y, r, d, col, tilt=0, n=22, c=(0, 0, .02), k='e', half=None):
    for i in range(n):
        a = 2*pi*i/n
        if half and math.cos(a) < half: continue
        x, z = r*math.sin(a), -r*math.cos(a); h.put(k, (c[0]+x, y-math.tan(math.radians(tilt))*z, c[2]+z), (d*1.0, d, d), col if isinstance(col, str) else col[i % len(col)], (0, -math.degrees(a), 0))
def flower(h, x, y, z, k=1., col=IVO, mid=GOLD, face=(0, 0, 0)):
    from math import cos, sin
    ay, ax = math.radians(face[1]), math.radians(face[0])
    for i in range(5): a = 2*pi*i/5; p = V(cos(a)*.1*k, sin(a)*.1*k, 0); p = V(p[0]*cos(ay)+p[2]*sin(ay), p[1], -p[0]*sin(ay)+p[2]*cos(ay)); h.put('e', (x+p[0], y+p[1], z+p[2]), (.15*k, .15*k, .07*k), col, (0, math.degrees(ay), math.degrees(a)))
    h.put('e', (x-.03*sin(ay), y, z-.03*cos(ay)), (.09*k, .09*k, .08*k), mid)
# ---------------- 12 ทรง ----------------
SHV = dict(r=(.655, .648), c=(0, .01, 0), q=6)      # ผมไถ แนบหัวพอดี
def d1():      # นักรบหนุ่ม ซอยยุ่ง
    h = Hair(3); h.cap(front=.45, side=.05, low=-.45); h.ring(75, 285, 11, .5, lambda f: 1.42+.1*math.sin(f*9), .34, out=.25, curl=.3); h.ring(62, 298, 10, .3, 1.12, .36, lift=(.05, .13, .13), curl=.4); h.ring(38, 322, 9, .02, .8, .38, lift=(.04, .15, .2), curl=.55)
    for x, a, y, w in ((-.62, -66, -.12, .27), (-.42, -44, .16, .3), (-.2, -22, .1, .3), (.02, 2, .24, .28), (.2, 22, .12, .3), (.42, 46, .18, .3), (.62, 68, -.14, .27)): h.bang(x, a, y, w, lift=.13)
    h.clump([V(.02, .68, .05), V(.06, .84, .02), V(.17, .94, -.08), V(.33, .92, -.2)], (0, 1, 0), .2, th=.4); h.clump([V(-.05, .68, .1), V(-.12, .82, .12), V(-.26, .9, .1)], (0, 1, 0), .17, th=.4); return h
def d2():      # แสกกลางพริ้ว
    h = Hair(5); h.cap(front=.6, side=.0, low=-.6); h.ring(72, 288, 11, .45, 1.62, .37, out=.1, curl=-.25, tip=1.6); h.ring(66, 294, 9, .12, 1.2, .42, lift=(.04, .11, .09), tip=1.5)
    for q in (-1, 1):
        for i, (a, y, w) in enumerate(((33, .2, .25), (50, .02, .32), (68, -.2, .34), (84, -.34, .32))): h.lay([(q*(10+9*i), .62, .05), (q*(26+13*i), .5, .17), (q*(a+4), (y+.5)*.45, .13), (q*(a-3), y, .07)], w, src=(q*.03, -.24+.09*i), tip=1.5)
    return h
def d3():      # ปัดข้างปิดตา
    h = Hair(7); h.cap(front=.5, side=.05, low=-.5); h.ring(80, 280, 10, .5, 1.5, .37, out=.12, tip=1.4); h.ring(75, 285, 9, .2, 1.15, .4, lift=(.04, .13, .1), curl=.25)
    for i in range(6): h.lay([(44-14*i, .63, .08), (10-13*i, .5-.02*i, .17), (-18-11*i, .22-.05*i, .12), (-30-12*i, -.04-.055*i, .06)], .33, src=(.26-.03*i, -.2+.02*i))
    for i in range(3): h.lay([(50+16*i, .62, .06), (58+16*i, .42, .12), (62+16*i, .1, .1), (58+16*i, -.16-.06*i, .05)], .28, src=(.3, -.14+.06*i))
    return h
def d4():      # วูล์ฟคัต ท้ายทอยยาว
    h = Hair(9); h.cap(front=.45, side=.0, low=-.7); h.ring(110, 250, 9, .6, lambda f: 2.1+.1*math.sin(f*11), .32, out=.03, curl=.35); h.ring(76, 284, 11, .4, 1.4, .36, lift=(.03, .12, .1), out=.2, curl=.45); h.ring(44, 316, 9, .05, .95, .4, lift=(.04, .16, .2), curl=.5)
    for x, a, y, w in ((-.68, -72, -.34, .26), (-.5, -52, -.02, .3), (-.26, -28, .14, .3), (-.04, -5, .06, .27), (.16, 18, .2, .3), (.38, 40, .06, .3), (.55, 58, -.04, .28), (.7, 74, -.36, .26)): h.bang(x, a, y, w, lift=.13)
    return h
def swept(h, to, y0, n, w, low=-.42, front=.44, lift=.07):
    """หวีรวบทั้งหัวไปหาจุดเดียว"""
    for i in range(n):
        a = -180+360*(i+.5)/n; c = math.cos(math.radians(a)); y = front if c > .4 else front+(low-front)*min(1, (.4-c)/1.0); p0, n0 = cyl(a, y, .015); T_ = np.array(to, float); C, N_ = [], []
        for j in range(9): t = j/8; p = p0*(1-t)+T_*t; m, nn = surf(p-V(0, .02, .01) if np.linalg.norm(p) > .2 else V(0, 1, 0)); k = max(0, (t-.72)/.28); C.append((m+nn*(.02+lift*math.sin(pi*min(1, t*1.1))))*(1-k)+T_*k); N_.append(nn)
        h.clump(np.array(C), np.array(N_), w, root=.85, tip=2.4, swell=.3)
def d5():      # มวยครึ่งหัว ขุนศึก
    h = Hair(11); h.cap(front=.5, side=.05, low=-.75); h.ring(88, 272, 11, .35, 2.05, .37, lift=(.02, .05, .04), out=.0, curl=.15, tip=1.4); swept(h, (0, .74, .22), .5, 13, .34, low=.12, front=.46)
    h.bun((0, .93, .24), .24); loop(h, .73, .19, .08, GOLD, c=(0, 0, .24), n=14); h.put('b', (0, .93, .24), (.8, .055, .055), GOLD, (0, 20, 8)); h.put('e', (.375, .98, .11), (.12, .12, .12), RED); h.put('b', (0, .76, .02), (.2, .16, .05), GOLD, (-20, 0, 45)); h.put('e', (0, .77, -.02), (.08, .08, .06), RED)
    for q in (-1, 1): h.lay([(q*48, .5, .05), (q*56, .25, .06), (q*60, -.1, .05), (q*54, -.5, .06)], .19)
    return h
def d6():      # หางม้าสูง นักดาบ
    h = Hair(13); h.cap(front=.45, side=.0, low=-.45); swept(h, (0, .66, .5), .4, 17, .33)
    h.tail([(0, .66, .5), (0, .92, .76), (0, .62, 1.12), (0, -.2, 1.16), (0, -1.05, .98)], .19, 8, .3, wave=.5, th=.34); h.put('c', (0, .73, .57), (.38, .2, .38), RED, (52, 0, 0)); h.put('c', (0, .73, .57), (.41, .06, .41), GOLD, (52, 0, 0)); [h.put('b', (q*.2, .42, .78), (.12, .5, .04), RED, (18, 0, q*16)) for q in (-1, 1)]
    for x, a, y, w in ((-.6, -62, -.2, .2), (-.36, -38, .2, .26), (-.12, -14, .16, .26), (.12, 12, .24, .25), (.36, 36, .16, .26), (.6, 62, -.24, .2)): h.bang(x, a, y, w, lift=.1)
    return h
def d7():      # มหาดไทยใหม่ ไถข้าง
    h = Hair(15); h.cap(**SHV, front=.42, side=.12, low=-.3, tone=-.3)
    for r_, (z, n) in enumerate(((.34, 7), (.1, 7), (-.14, 6))):
        for i in range(n): x = (i-(n-1)/2)/((n-1)/2)*(.47-.03*abs(r_-1)); h.clump([V(x*.8, .58+.03*r_, z+.2), V(x*.98, .69+.03*r_, z), V(x*1.05, .72+.04*r_, z-.28), V(x*1.08, .6+.09*r_, z-.54)], [(x, .9, .4), (x*.4, 1, 0), (x*.4, 1, -.2), (x*.4, .7, -.8)], .27, root=.6, tip=1.4, th=.4)
    return h
def d8():      # ผมจุก มาลัย
    h = Hair(17)
    for i in range(14): a = 360*i/14; r = math.radians(a); h.clump([V(math.sin(r)*.43, .645, -math.cos(r)*.43), V(math.sin(r)*.3, .73, -math.cos(r)*.3), V(math.sin(r)*.12, .86, -math.cos(r)*.12)], (math.sin(r)*.3, 1, -math.cos(r)*.3), .2, root=.8, tip=2)
    h.bun((0, 1.07, 0), .27); loop(h, .84, .25, .12, (IVO, IVO, 'F1E6CE'), n=15, c=(0, 0, 0)); loop(h, .765, .29, .07, GOLD, n=22, c=(0, 0, 0)); flower(h, -.14, .85, -.27, .95, PINK, GOLD, (0, 25, 0)); [h.put('e', (-.3-.02*i, .74-.1*i, -.36-.05*i), (.09, .1, .09), (IVO, PINK)[i % 2]) for i in range(4)]; h.put('b', (0, 1.09, 0), (.88, .055, .055), GOLD, (0, 10, -8)); h.put('e', (-.44, 1.15, .07), (.12, .12, .12), GOLD); return h
def d9():      # ยาวตรง ปิ่นดอกไม้
    h = Hair(19); h.cap(front=.45, side=-.1, low=-.8); h.ring(72, 288, 14, .5, lambda f: 2.7-.25*abs(f-.5), .37, out=-.02, th=.24, tip=1.8); h.ring(66, 294, 11, .1, 1.6, .42, lift=(.03, .09, .06), th=.24)
    for q in (-1, 1): h.lay([(q*46, .58, .07), (q*60, .3, .1), (q*62, -.3, .06), (q*52, -1.0, .06)], .26, src=(q*.2, -.15), th=.24, tip=1.7)
    for i in range(7): x = (i-3)*.17; h.bang(x, (i-3)*14, .15-.012*(i-3)**2, .26, lift=.08, th=.24, tip=2.4)
    for a, y, k, c in ((-62, .44, 1.15, IVO), (-78, .3, .85, YEL), (-52, .24, .7, PINK)): p, _ = cyl(a, y, .13); flower(h, *p, k, c, GOLD, (0, -a, 0))
    h.put('b', (-.34, .74, -.02), (.8, .055, .055), GOLD, (0, 30, 16)); h.put('e', (-.69, .64, -.22), (.11, .11, .11), RED); p, _ = cyl(-66, .1, .12); [h.put('e', (p[0], .12-.12*i, p[2]), (.06, .1, .06), (GOLD, IVO)[i % 2]) for i in range(5)]; return h
def d10():      # เปียข้าง ดอกจำปา
    h = Hair(21); h.cap(front=.45, side=-.1, low=-.7); h.ring(80, 280, 12, .3, 1.42, .38, lift=(.03, .09, .02), th=.26, tip=2, curl=-.3)
    for i in range(5): h.lay([(40-16*i, .63, .07), (4-15*i, .52, .15), (-26-13*i, .24-.05*i, .11), (-44-12*i, -.06-.09*i, .05)], .33, src=(.22-.03*i, -.2+.03*i))
    for i in range(3): h.lay([(44+18*i, .62, .06), (58+16*i, .44, .1), (66+12*i, .05, .09), (62+8*i, -.42, .08)], .32, src=(.26, -.14+.08*i))
    h.braid([(.6, -.36, -.3), (.62, -.7, -.52), (.58, -1.1, -.64), (.54, -1.55, -.66)], .18, 6); h.put('c', (.54, -1.6, -.67), (.21, .1, .21), RED); h.put('c', (.605, -.42, -.35), (.32, .1, .32), GOLD, (28, 0, 0))
    for a, y, k, c in ((52, .42, 1.2, YEL), (72, .24, .9, IVO), (40, .2, .6, YEL)): p, _ = cyl(a, y, .15); flower(h, *p, k, c, 'E07A1E' if c == YEL else GOLD, (0, -a, 0))
    return h
def d11():      # บ๊อบหน้าม้า
    h = Hair(23); h.cap(front=.45, side=-.1, low=-.8); h.ring(52, 308, 15, .1, 1.72, .42, lift=(.04, .13, .13), curl=-.6, th=.24, tip=2.8); h.ring(60, 300, 9, .02, 1.3, .44, lift=(.05, .16, .15), th=.22, tip=2)
    for i in range(7): x = (i-3)*.18; h.bang(x, (i-3)*15.5, .1-.01*(i-3)**2, .27, lift=.1, th=.24, tip=3)
    p, _ = cyl(-58, .34, .17); h.put('b', p, (.3, .09, .07), RED, (0, 58, 18)); h.put('b', p-V(0, .13, 0), (.3, .07, .07), GOLD, (0, 58, 18)); return h
def d12():      # หยิกฟู ผ้าคาด
    h = Hair(25); h.cap(front=.4, side=0, low=-.5); r = h.r
    for i in range(120):
        a = i*2.39996; y = 1-(i+.5)/120*1.5; q = math.sqrt(max(0, 1-y*y)); d = V(math.sin(a)*q, y, -math.cos(a)*q); f = -d[2]/(q+1e-6)
        if y < (.5 if f > .5 else .0 if f > 0 else -.45): continue
        p, n = surf(d); t = np.cross(n, V(.2, 1, .1)); t /= np.linalg.norm(t)+1e-9; b = np.cross(n, t); s0 = r.uniform(0, 6); C = []
        for j in range(8): u = j/7; ang = s0+u*4.4; rr = .12*(1-.55*u); C.append(p+n*(.04+.13*u)+t*math.cos(ang)*rr+b*math.sin(ang)*rr)
        h.clump(np.array(C), n, .24, th=.45, tip=1.8, root=.75, n=8, k=6)
    h.put('c', (0, .36, .01), (1.42, .16, 1.42), RED, (3, 0, 0)); h.put('c', (0, .36, .01), (1.435, .045, 1.435), GOLD, (3, 0, 0)); h.put('b', (0, .4, -.71), (.18, .18, .08), GOLD, (0, 0, 45)); [h.put('b', (q*.13, .06, .84), (.14, .55, .05), RED, (-10, 0, q*14)) for q in (-1, 1)]; h.put('e', (0, .34, .78), (.2, .17, .14), RED); return h
ALL = [('ซอยยุ่งนักรบ', d1, '241B17'), ('แสกกลางพริ้ว', d2, '573524'), ('ปัดข้างปิดตา', d3, '8A8F9A'), ('วูล์ฟคัตท้ายยาว', d4, '241B17'), ('มวยครึ่งหัวขุนศึก', d5, '33211A'), ('หางม้านักดาบ', d6, '241B17'), ('มหาดไทยใหม่', d7, '241B17'), ('จุกมาลัย', d8, '241B17'), ('ยาวตรงปิ่นดอกไม้', d9, '241B17'), ('เปียข้างดอกจำปา', d10, '7D4E2D'), ('บ๊อบหน้าม้า', d11, 'A84A5E'), ('หยิกฟูผ้าคาด', d12, '33211A')]
if __name__ == '__main__': D = {str(i+1): dict(f().mesh(), col=c) for i, (_, f, c) in enumerate(ALL)}; print({k: v['tris'] for k, v in D.items()}); json.dump(D, open(sys.argv[1], 'w'))
