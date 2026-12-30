"""ผมรุ่น 3: ช่อผมโค้งมน ปลายเรียว แตกช่อ ซ้อนชั้นโปร่ง ประกายเงาเป็นวง   python lock.py out.json [เลขทรง ...]
หัวเป็นทรงกระบอกรัศมี .625 สูง 1.25  หน้า = -z  มุม 0 = หน้า, 90 = +x, 180 = หลัง"""
import sys, os, json, math, random
import numpy as np
from scipy.interpolate import CubicSpline
_D = os.path.dirname(os.path.abspath(__file__)); pi = math.pi
unit = lambda a: a/(np.linalg.norm(a, axis=-1, keepdims=True)+1e-9)
sm = lambda x: (lambda q: q*q*(3-2*q))(np.clip(x, 0, 1))
back = lambda a: float(sm((1-math.cos(math.radians(a)))/2))      # 0 หน้า 1 หลัง
def lens(f, s, b):      # ความยาวตามมุม หน้า/ข้าง/หลัง
    def g(a):
        c = math.cos(math.radians(a)); return s+(f-s)*float(sm(c)) if c > 0 else s+(b-s)*float(sm(-c))
    return g
def texture(path):      # 4 แถบเข้มไปอ่อน (ชั้นล่างไปชั้นบน) แนวตั้ง โคน > ประกาย > ปลาย  ทับบนสีผมใดก็ได้
    from PIL import Image
    r = np.random.default_rng(5); W = H = 1024; B = W//4; v = np.linspace(0, 1, H)[:, None]; out = []
    for b in range(4):
        n = sum(k*np.interp(np.linspace(0, m, B), np.arange(m+1), np.r_[(q := r.uniform(-1, 1, m)), q[:1]]) for m, k in ((7, .35), (22, .4), (70, .32)))
        base = (.60, .80, .93, 1.02)[b]; root = 1-.34*np.exp(-(v/.13)**2); tip = 1+.10*sm((v-.55)/.45); d = base*root*tip*(1+.105*n[None])
        c = .33+.034*n[None]; g = (np.exp(-((v-c)/.052)**2)*.9+np.exp(-((v-c-.13)/.035)**2)*.22)*(.42+.55*np.clip(n[None]+.35, 0, 1.2))*(.05, .34, .60, .70)[b]
        a = np.where(d < 1, 1-d, (d-1)*.9); col = np.where(d < 1, 0, 1.); A = a+g*(1-a); C = (col*a*(1-g)+g)/np.maximum(A, 1e-6); out.append(np.dstack([C, C, C, A]))
    Image.fromarray((np.clip(np.hstack(out), 0, 1)*255).astype('uint8'), 'RGBA').save(path)
class L:
    def __init__(s, seed=1, seg=10): s.r = random.Random(seed); s.P, s.N, s.U, s.F, s.b, s.seg, s.acc = [], [], [], [], 0, seg, []
    def u(s, a, b): return s.r.uniform(a, b)
    def strand(s, C, w, tone=2, hump=.34, root=.45, peak=.5, seg=None, wrap=.70, N=None, soft=.5, taper=1.):
        """กวาดหน้าตัดรูปเลนส์ไปตามเส้นโค้ง C ขอบโอบตามหัว ปลายเรียว"""
        C = np.asarray(C, float); seg = seg or s.seg; d = np.r_[0, np.cumsum(np.linalg.norm(np.diff(C, axis=0), axis=1))]; f = CubicSpline(d/d[-1], C)
        D = f(np.linspace(0, 1, 90)); lo = D[:, 1] < -.5
        if lo.any():
            q = 1 if D[lo, 2].mean() > 0 else -1; k = sm((-.32-D[:, 1])/.30); z = np.maximum(D[:, 2]*q, .54+.10*np.clip(D[:, 2]*q/.5, 0, 1)); D[:, 2] = D[:, 2]*(1-k)+q*z*k; f = CubicSpline(np.linspace(0, 1, 90), D)
        l = np.r_[0, np.cumsum(np.linalg.norm(np.diff(D, axis=0), axis=1))]; T = l[-1]; t = 1-(1-np.linspace(0, 1, seg+1))**1.12; P = f(np.interp(t*T, l, np.linspace(0, 1, 90)))
        g = unit(np.gradient(P, axis=0)); R = unit(np.c_[P[:, 0], np.clip(P[:, 1]-.05, 0, 1)*1.05, P[:, 2]]) if N is None else N(P); O = unit(R-(R*g).sum(1)[:, None]*g); S = np.cross(g, O)
        q = np.clip((t-peak)/(1-peak), 0, 1); W = w/2*np.where(t < peak, root+(1-root)*np.sin(np.minimum(1, t/peak)*pi/2), np.maximum(.015, np.cos(q*pi/2)**(.8*taper)))
        x = np.array([-1, -.62, 0, .62, 1, 0]); h = np.array([0, .66, 1, .66, 0, -.25]); m = len(x)
        bend = np.where(x == 0, 0, x*x); X = P[:, None]+S[:, None]*(W[:, None]*x)[..., None]+O[:, None]*((W[:, None]*hump*h)-(W[:, None]**2*bend)/(2*wrap))[..., None]
        k = np.array([-1.0, -.62, 0, .62, 1.0, 0]); n = unit(O[:, None]*np.array([.75, .9, 1, .9, .75, -1])[None, :, None]+S[:, None]*(k*.72)[None, :, None]); n = np.where((np.arange(m) < 5)[None, :, None], unit(n*(1-soft)+R[:, None]*soft), n)
        sL = t*T; v = np.where(sL < 1., sL*.5, .5+.5*(sL-1)/max(T-1, .5)) if T > 1 else sL*.5+.12*sm(t)*t; u0 = s.u(.04, .50); U = np.stack([(tone+np.clip(u0+(x*.5+.5)*min(.45, .22+w*.7), .02, .98))[None]/4+0*t[:, None], np.repeat(v[:, None], m, 1).clip(.01, .99)], -1); U[:, 5, 0] = (.3+.0)/4
        F = []
        for i in range(seg):
            for j in range(m):
                a = i*m+j; b = i*m+(j+1) % m; F += [a, b, a+m, b, b+m, a+m]
        X = X.reshape(-1, 3); s.P.append(X); s.N.append(n.reshape(-1, 3)); s.U.append(U.reshape(-1, 2)); s.F.append(np.array(F)+s.b); s.b += len(X)
    def lock(s, root, a1, a2, y, w, vol=.10, top=.12, flick=.06, up=.0, sway=0., tone=2, fork=2, low=None, wave=0., y0=.70, hook=0., curl=0., fp=2.6, coil=None, **k):
        """ออกจาก root (x, z) ข้ามกระหม่อมที่มุม a1 ลงมาจบที่มุม a2 สูง y  ปลายสะบัดออก flick เชิดขึ้น up"""
        cp = s.u(0, 6)
        def path(da=0, dy=0, df=0, n=9 if not coil else 30):
            t = np.linspace(0, 1, n); yy = y+dy; Rm = .655+vol; h = .655+top; rx = math.hypot(*root)
            th = np.linspace(.04, pi/2, 30); R = np.r_[Rm*np.sin(th)**.9, np.full(60, Rm)-.05*sm(np.linspace(0, 1, 60)*3)]; H = np.r_[h-(h-.16)*(1-np.cos(th))**1.05, np.linspace(.16, -2.4, 61)[1:]]
            d = np.r_[0, np.cumsum(np.hypot(np.diff(R), np.diff(H)))]; e = np.interp(-yy, -H, d); r = np.interp(t*e, d, R); Y = np.interp(t*e, d, H)
            q = np.clip((t-.45)/.55, 0, 1); A = np.radians(a1+(a2+da-a1)*sm(t*.95+.05)+sway*np.sin(pi*t*1.6-.3)*t); r = r+(flick+df)*q**fp*min(1, e/1.1)-curl*q**4; Y = Y+up*q**3; A = A+np.radians(hook)*(q**2.4-.42*np.sin(pi*np.clip(t*1.15-.15, 0, 1))*.8)
            fall = sm((.1-Y)/.7); r = r+wave*np.sin(2*pi*(Y*1.15+.1))*fall; A = A+wave*1.6*np.sin(2*pi*Y*1.15+1.4)*fall
            if coil: c = 2*pi*coil[1]*t*e+cp; k_ = coil[0]*sm((t-.18)*4); r = r+k_*np.cos(c); A = A+k_*np.sin(c)/.7
            P = np.stack([r*np.sin(A), Y, -r*np.cos(A)], 1); m = (1-np.clip(t/.40, 0, 1))**1.6; P[:, 0] += root[0]*m; P[:, 2] += root[1]*m; P[0, 1] = min(P[0, 1], y0); return P
        s.strand(path(), w, tone, **k); sg = s.r.choice((-1, 1))
        for i in range(fork):
            q = sg if i == 0 else -sg; s.strand(path(q*math.degrees(w*s.u(.42, .62)), s.u(.05, .15)*(1+max(0, -y)), s.u(-.02, .02)), w*s.u(.55, .7), max(0, tone-(i == 1)*1), **{**k, 'seg': max(8, (k.get('seg') or s.seg)-2), 'root': .3})
    def ring(s, a0, a1, n, y, w, root=(0, .05), jit=.35, tw=0, dy=.06, clump=.38, hook=11, **k):
        """แถวช่อผมรอบหัว จากมุม a0 ถึง a1  y = ฟังก์ชันของมุม  ปลายช่อข้างเคียงรวมกันเป็นกลุ่ม"""
        st = (a1-a0)/n; ph = s.u(0, 6); G = lambda v, a: v(a) if callable(v) else v
        for i in s.r.sample(range(n), n):
            a = a0+(i+.5)*st+s.u(-jit, jit)*st; c = clump*st*(1 if i % 2 == 0 else -1); s.lock(root, a+tw*.2, a+c+tw+s.u(-.25, .25)*st, G(y, a)+s.u(-dy, dy)-(i % 2)*dy*.6, w*s.u(.88, 1.18), sway=s.u(-3, 3), hook=hook*(.8+.35*math.sin(a*.052+ph))+s.u(-3, 3), **{q: G(v, a) for q, v in k.items()})
    def cap(s, lo, r=.652, top=.668, tone=1):      # หนังศีรษะด้านในสีเข้ม กันเห็นหัวล้าน
        n, m = 40, 14; X, N, U, F = [], [], [], []; o = .016      # แนบตามรูปหัวจริง
        pr = np.array([(0, .625+o), (.36, .625+o), (.46, .612+o), (.555+o, .572+o*1.3), (.612+o*1.4, .51+o), (.625+o, .44), (.625+o, -.70)]); d = np.r_[0, np.cumsum(np.linalg.norm(np.diff(pr, axis=0), axis=1))]
        for j in range(m+1):
            for i in range(n):
                a = 360*i/n; y0 = min(lo(a), .60); e = np.interp(-y0, -pr[1:, 1], d[1:]); q = j/m; u = q*e; R, y = np.interp(u, d, pr[:, 0]), np.interp(u, d, pr[:, 1]); R -= .013*max(0, (q-.8)/.2); A = math.radians(a); X.append((R*math.sin(A), y, -R*math.cos(A))); k = float(sm((u-.3)/.45)); N.append(unit(np.array([math.sin(A)*k, 1-k+.05, -math.cos(A)*k]))); U.append(((tone+.2+.6*abs(i/n-.5))/4, .10+.1*q))
        for j in range(m):
            for i in range(n): a = j*n+i; b = j*n+(i+1) % n; F += [a, b, a+n, b, b+n, a+n]
        s.P.append(np.array(X)); s.N.append(np.array(N)); s.U.append(np.array(U)); s.F.append(np.array(F)+s.b); s.b += len(X)
    def ahoge(s, x=0, z=.02, h=.2, q=1): s.strand([(x, .70, z), (x+q*.03, .80+h*.35, z-.01), (x+q*.13, .80+h*.75, z-.04), (x+q*.27, .80+h*.62, z-.07)], .062, 3, root=.7, peak=.3, seg=9, N=lambda P: np.tile([0, .5, -.86], (len(P), 1)))
    def out(s, col, name, fade=None):
        P = np.concatenate(s.P); N = np.concatenate(s.N); U = np.concatenate(s.U); F = np.concatenate(s.F); return dict(p=[round(float(v), 4) for v in P.ravel()], n=[round(float(v), 3) for v in N.ravel()], uv=[round(float(v), 4) for v in U.ravel()], f=F.tolist(), col=col, name=name, acc=s.acc, fade=fade)
def tail(h, C, R, n=13, w=.30, tone=3, wave=.0, inner=6, seg=15, tie=None, spread=1.):
    """หางผม: ช่อเรียงรอบแกน C พองกลาง ปลายรวบแตกช่อ"""
    C = np.asarray(C, float); f = CubicSpline(np.linspace(0, 1, len(C)), C); t = np.linspace(0, 1, 11); A = f(t); T = unit(np.gradient(A, axis=0)); X = np.cross(T, [0, 0, 1.]) if abs(T[5][2]) < .8 else np.cross(T, [1., 0, 0]); X = unit(X); Y = np.cross(T, X)
    def near(P): D = ((P[:, None]-f(np.linspace(0, 1, 60))[None])**2).sum(-1).argmin(1); return unit(P-f(np.linspace(0, 1, 60))[D])
    ph0 = h.u(0, 6)
    for j, (m, k, tn) in enumerate(((inner, .62, max(0, tone-1)), (n, 1., tone))):
        for i in range(m):
            q = 2*pi*(i+h.u(-.2, .2))/m+j*.4; L_ = h.u(.80, 1.0) if j else h.u(.92, 1.06); g = np.minimum(t*L_, 1.); rr = R*k*(.32+.68*np.sin(np.minimum(1, g/.38)*pi/2))*(1-.72*np.clip((g-.42)/.58, 0, 1)**1.3*spread); a = q+1.1*g*g+.25*np.sin(g*5+q*2)*g
            P = np.stack([np.interp(g, t, A[:, c])+rr*(np.cos(a)*np.interp(g, t, X[:, c])+np.sin(a)*np.interp(g, t, Y[:, c])) for c in range(3)], 1)+(wave*np.sin(g*9+ph0)*g)[:, None]*np.interp(g, t, X[:, 0])[:, None]*np.array([1, 0, 0]); P[:, 1] -= max(0, L_-1)*.3
            h.strand(P, w*h.u(.85, 1.15), tn, seg=seg, N=near, wrap=max(R, .2), root=.5, peak=.45, soft=.4)
    if tie: h.acc += tie
def hull(p, off=0.):
    p = np.array(p, float); r = math.hypot(p[0], p[2]); y = max(p[1], 0); k = (((r/.655)**5+(y/.69)**5)**.2)+1e-6; q = np.array([p[0]/k, p[1]/k if p[1] > 0 else p[1], p[2]/k]); r = math.hypot(q[0], q[2])+1e-6; g = np.array([q[0]/r*(r/.655)**4, (max(q[1], 0)/.69)**4+1e-6, q[2]/r*(r/.655)**4]); return q+unit(g)*off, unit(g)
def pull(h, p0, to, w=.27, tone=2, lift=.05, mid=None, seg=10, taper=.45, wrap=.6, end=1., root=.42):
    """ช่อผมแนบหัวจาก p0 ไปหาจุดมัด to"""
    p0, to = np.array(p0, float), np.array(to, float); m = (p0+to)/2 if mid is None else np.array(mid, float); P = []
    for t in np.linspace(0, end, 11):
        x = (1-t)**2*p0+2*t*(1-t)*m+t*t*to; q, _ = hull(x, .03+lift*math.sin(pi*t)); z = float(sm((t-.72)/.28)); P.append(q*(1-z)+to*z)
    h.strand(P, w*1.1, tone, root=root, peak=.36, taper=taper, seg=seg, wrap=wrap, N=lambda P: np.array([hull(c)[1] for c in P]))
def comb(h, to, n=18, y=lens(.47, .0, -.38), w=.29, tone=2, a0=0, a1=360, lift=.05):
    n = int(n*1.3); w = w*.84
    for i in range(n):
        a = a0+(a1-a0)*(i+.5)/n; A = math.radians(a); p0 = np.array([.66*math.sin(A), y(a)-(.05 if math.cos(A) < .5 else .0)+h.u(-.05, .03)*(math.cos(A) < .5), -.66*math.cos(A)]); to_ = np.array(to, float); m = (p0+to_)/2; m[1] = max(m[1], min(.75, (p0[1]+to_[1])/2+.25)) if to_[1] > .3 else m[1]; m = m if np.hypot(m[0], m[2]) > .12 or to_[1] > .6 else np.array([p0[0]*1.2, .7, 0]); pull(h, p0, to, w, tone if i % 2 else max(1, tone-1)+1, lift*h.u(.7, 1.25), m)
def slickb(h, y0=lens(.49, .22, .22), end=-.30, n=13, w=.31, lift=.05, hgt=.0, tone=3, spread=62, top=1.):
    """เสยหลัง: จากแนวหน้าผาก ข้ามหัว ไปท้ายทอย"""
    n = int(n*1.3); w = w*.84
    for L_, (m, e, tn, l) in enumerate(((n-2, end, tone-1, lift*.4), (n, end+.18, tone, lift))):
        for i in range(m):
            u = -1+2*(i+.5)/m+h.u(-.04, .04); v = abs(u); q = 1 if u > 0 else -1; A = math.radians(u*82); B = math.radians(q*(180-spread*v)); p0 = np.array([.66*math.sin(A), y0(u*82), -.66*math.cos(A)]); p1 = np.array([.66*math.sin(B), e+h.u(-.06, .06)-.05*v, -.66*math.cos(B)]); mid = np.array([u*1.0, 1.35*(1-v**1.6)+.25, .05]); P = []
            for t in np.linspace(0, 1, 11): x = (1-t)**2*p0+2*t*(1-t)*mid+t*t*p1; P.append(hull(x, .025+l*math.sin(pi*min(1, t*1.15))**.8+hgt*(1-v**2)*math.exp(-((t-.24)/.20)**2)+.05*max(0, t-.8)/.2)[0])
            h.strand(P, w*h.u(.9, 1.12), tn, root=.7, peak=.42, seg=12, taper=.9, N=lambda P: np.array([hull(c)[1] for c in P]))
def short_side(h, a0, a1, n, y0, y1, w=.24, tone=1, out=.05, dy=.05):
    for i in range(n): a = a0+(a1-a0)*(i+.5)/n+h.u(-4, 4); c = [hull((math.sin(math.radians(a+g)), y0+(y1(a) if callable(y1) else y1)*t-y0*t+h.u(0, dy)*(t == 1), -math.cos(math.radians(a+g))), .015+o)[0] for t, g, o in ((0, 0, 0), (.35, 2, .035), (.7, 5, .04), (1, 9, out))]; h.strand(c, min(w, .55*np.linalg.norm(c[-1]-c[0])), tone, root=.7, seg=8, N=lambda P: np.array([hull(c)[1] for c in P]))
def over(h, to, side=-.30, n=13, w=.29, a0=-55, a1=120):
    """ช่อผมข้ามกระหม่อมไปหาจุดมัดข้าง"""
    q = 1 if to[0] > 0 else -1
    for i in range(n): b = math.radians(a0+(a1-a0)*i/(n-1)); c = (q*side, .70*math.cos(b), .70*math.sin(b)) if b < 1.75 else (q*side, .0-(b-1.75)*.6, .64); pull(h, c, to, w, 3 if i % 2 else 2, .06)
GOLD, RED, IVO, YEL, PINK = 'E8B23A', 'C8352B', 'F6EEDC', 'FFC83A', 'E3719B'
def put(h, k, p, s, c, r=(0, 0, 0)): h.acc.append([k, *[float(v) for v in p], *s, c, *r])
def beads(h, c, r, s, cols, n, a0=0, a1=360, tilt=0.):
    cols = [cols] if isinstance(cols, str) else cols
    for i in range(n): a = math.radians(a0+(a1-a0)*i/n); put(h, 'e', (c[0]+r*math.sin(a), c[1]+tilt*math.cos(a), c[2]-r*math.cos(a)), (s, s, s), cols[i % len(cols)])
def flower(h, a, y, off, s, c, mid=GOLD, n=5):
    A = math.radians(a); d = np.array([math.sin(A), 0, -math.cos(A)]); R_ = np.array([math.cos(A), 0, math.sin(A)]); o = hull(np.array([d[0], y, d[2]]))[0]+d*off
    for i in range(n): b = 2*pi*i/n+.3; put(h, 'e', o+(R_*math.cos(b)+np.array([0, 1, 0])*math.sin(b))*.085*s, (.125*s, .125*s, .055*s), c, (0, -a, 0))
    put(h, 'e', o+d*.03, (.075*s,)*3, mid); return o
# ---------- โครงร่วม
def body(h, under, mid, crown, vol=.12, gap=0, w=.37, flick=.10, up=.03, face=52, tw=0, n=(13, 12, 10), dy=.07, **k):
    """ชั้นล่างยาว ชั้นกลาง ชั้นกระหม่อม เปิดช่องหน้าไว้ให้หน้าม้า"""
    h.ring(face, 360-face, n[0]+3, under, w*1.05, tone=1, fork=1, vol=vol*.38, top=.06, flick=flick*.7, up=up, tw=tw, dy=dy, **k)
    h.ring(face-8+gap, 368-face-gap, n[1], mid, w*1.05, tone=2, vol=vol*.80, top=.12, flick=flick, up=up, tw=tw, dy=dy, **k)
    h.ring(face-14+gap*1.8, 374-face-gap*1.8, n[2], crown, w*1.1, tone=3, vol=vol*1.08, top=.19, flick=flick*1.1, up=up, tw=tw, dy=dy, **k)
def bangs(h, tips, w=.24, root=(0, -.02), vol=.09, top=.17, flick=.03, tone=3, **k):
    for a1, a2, y in tips: h.lock(root, a1, a2, y, w, vol=vol, top=top, flick=flick, tone=tone, **k)
def s1(h):      # ฟูแสกกลาง
    h.cap(lens(.62, -.05, -.38)); body(h, lens(-.1, -.26, -.50), lens(.05, -.12, -.24), lens(.2, .08, .06), gap=14)
    for q in (-1, 1): bangs(h, [(q*62, q*74, -.20), (q*46, q*62, -.12), (q*30, q*50, -.02), (q*14, q*38, .10), (q*1, q*30, .24)], .30, root=(q*.0, -.16), vol=.12, sway=-q*7, flick=.07)
    h.ahoge(.0, .04, .22, 1); h.ahoge(-.02, .04, .16, -1)
def s3(h):      # ยุ่งฟูปอยเด้ง
    h.cap(lens(.50, -.05, -.38)); body(h, lens(-.1, -.24, -.46), lens(.05, -.08, -.2), lens(.2, .14, .12), vol=.15, flick=.13, up=.06, dy=.1)
    bangs(h, [(-52, -58, -.10), (-34, -42, .02), (-18, -14, .12), (0, -4, .04), (16, 24, .13), (34, 32, .02), (52, 58, -.08)], .25, vol=.11, flick=.08, up=.03, sway=6); bangs(h, [(-26, -28, .2), (8, 14, .2), (26, 40, .22)], .22, vol=.13, top=.2, flick=.07)
    h.ahoge(.0, .04, .24, 1); h.ahoge(-.02, .05, .2, -1)
def s7(h):      # ยาวสไลซ์ฟู
    h.cap(lens(.50, -.1, -.5)); h.ring(92, 268, 9, lens(0, -1.1, -1.45), .44, tone=1, fork=1, vol=.07, top=.07, flick=.06, wave=.04, seg=13, dy=.1); h.ring(98, 262, 8, lens(0, -1.2, -1.8), .42, tone=2, fork=1, vol=.12, top=.09, flick=.12, wave=.045, seg=14, dy=.1); body(h, lens(-.5, -.8, -1.25), lens(-.1, -.35, -.62), lens(.1, -.02, -.1), vol=.13, w=.38, flick=.12, up=.04, n=(8, 10, 9), wave=.03, seg=11)
    for q in (-1, 1): h.lock((0, 0), q*50, q*46, -1.25, .22, vol=.12, flick=.04, tone=2, wave=.05, seg=16)
    bangs(h, [(-50, -54, -.12), (-34, -36, .05), (-18, -18, .12), (-3, 0, .08), (12, 16, .13), (30, 34, .05), (48, 54, -.12)], .24, sway=4)
def s10(h):     # ลอนยาวแสกข้าง
    h.cap(lens(.62, -.1, -.5)); h.ring(90, 270, 9, lens(0, -1.1, -1.4), .46, tone=1, fork=1, vol=.07, top=.07, flick=.08, wave=.055, seg=13, dy=.1); h.ring(98, 262, 8, lens(0, -1.2, -1.75), .43, tone=2, fork=1, vol=.13, top=.09, flick=.14, wave=.06, seg=15, dy=.1); body(h, lens(-.9, -1.0, -1.35), lens(-.5, -.6, -.8), lens(-.1, -.1, -.15), gap=14, vol=.14, w=.36, flick=.12, up=.04, n=(6, 9, 8), wave=.055, seg=12)
    bangs(h, [(60, 47, -.95), (52, 62, -.35), (34, 56, -.12), (14, 46, .02), (-8, 36, .14), (-30, 24, .24)], .31, root=(-.18, -.14), vol=.15, sway=6, wave=.04, flick=.07); bangs(h, [(-60, -47, -.95), (-58, -66, -.3), (-46, -58, .0), (-36, -50, .2)], .29, root=(-.2, -.12), vol=.15, sway=-6, wave=.04, flick=.07)
def d1(h):      # ซอยยุ่งนักรบ
    h.cap(lens(.50, -.05, -.38)); body(h, lens(-.1, -.28, -.52), lens(.0, -.1, -.22), lens(.18, .12, .1), vol=.13, w=.34, flick=.14, up=.05, tw=10, n=(15, 13, 11), dy=.1)
    bangs(h, [(-48, -40, -.14), (-32, -22, .0), (-16, -4, .06), (0, 14, -.04), (16, 32, .06), (34, 46, -.06), (52, 62, -.16)], .23, root=(-.08, 0), vol=.10, flick=.06, sway=8); bangs(h, [(-22, -12, .2), (4, 22, .19), (24, 42, .2)], .22, root=(-.08, 0), vol=.12, top=.2, flick=.06, sway=8); h.ahoge(-.03, .05, .2, 1)
def s11(h):     # หางม้าสูงฟู
    h.cap(lens(.50, -.05, -.42), tone=1); to = (0, .74, .40); comb(h, to, 20); tail(h, [(0, .72, .40), (.02, 1.0, .64), (.05, .74, 1.0), (.16, .1, 1.12), (-.06, -.55, .96), (.02, -1.05, 1.02), (.26, -1.35, 1.24)], .27, wave=.05, w=.27)
    h.acc += [['e', .0+.09*math.cos(i*pi/4), .80+.10*math.sin(i*pi/4), .47-.06*math.sin(i*pi/4), .13, .13, .13, 'C8352B', 0, 0, 0] for i in range(8)]
    bangs(h, [(-50, -52, -.06), (-33, -36, .06), (-17, -17, .13), (-2, 0, .08), (13, 16, .14), (29, 33, .06), (46, 52, -.06)], .26, root=(0, .1), vol=.08, top=.12, hook=8)
    for q in (-1, 1): h.lock((0, .05), q*62, q*60, -.78, .15, vol=.08, top=.09, flick=.05, wave=.05, hook=q*14, seg=14, fork=1); h.lock((0, .1), q*56, q*66, -.15, .2, vol=.09, top=.1, flick=.05, hook=q*10)
    h.ahoge(.0, .06, .2, 1)
def d2(h):      # แสกกลางพริ้ว
    h.cap(lens(.62, -.05, -.42)); body(h, lens(-.2, -.36, -.62), lens(-.05, -.2, -.36), lens(.15, .0, -.04), gap=14, vol=.13, w=.40, flick=.10, up=.03)
    for q in (-1, 1): bangs(h, [(q*64, q*72, -.36), (q*50, q*64, -.26), (q*34, q*56, -.14), (q*16, q*46, -.02), (q*1, q*36, .16)], .33, root=(0, -.16), vol=.14, sway=-q*6, flick=.10, hook=q*12)
def bun(h, C, R, n=9, tone=3, tilt=0.):
    """มวย: ช่อผมพันเป็นเกลียวรอบก้อน"""
    C = np.array(C, float); N = lambda P: unit(P-C)
    for i in range(n):
        a = 2*pi*i/n; t = np.linspace(.12, .97, 8); e = -pi/2+pi*t; b = a+1.7*t; P = np.stack([np.cos(e)*np.sin(b), .92*np.sin(e), -np.cos(e)*np.cos(b)], 1)*R*(1+.05*(i % 2)); h.strand(P+C, R*1.15, tone, root=.35, peak=.5, seg=9, N=N, wrap=R, hump=.42, taper=.6, soft=.45)
def braid(h, C, R=.135, w=.27, turns=2.6, tone=3):
    """เปียสามเส้น"""
    f = CubicSpline(np.linspace(0, 1, len(C)), np.asarray(C, float)); t = np.linspace(0, 1, 34); Q = f(t); T = unit(np.gradient(Q, axis=0)); X = unit(np.cross(T, [0, 0, 1.])); Y = np.cross(T, X); g = f(np.linspace(0, 1, 80)); N = lambda P: unit(P-g[((P[:, None]-g[None])**2).sum(-1).argmin(1)])
    for k in range(3): th = 2*pi*(turns*t+k/3); s = (1-.35*t)[:, None]; h.strand(Q+(X*(R*np.sin(th))[:, None]+Y*(R*.55*np.sin(2*th))[:, None])*s, w, tone, root=.8, peak=.3, seg=30, N=N, wrap=.14, taper=.35, hump=.5)
    for i in range(5): a = 2*pi*i/5; e = Q[-1]; h.strand([e, e+[.05*math.cos(a), -.09, .05*math.sin(a)], e+[.04*math.cos(a), -.2, .04*math.sin(a)], e+[.01*math.cos(a), -.32, .01*math.sin(a)]], .11, tone, seg=7, N=lambda P, a=a: np.tile([math.cos(a), 0, math.sin(a)], (len(P), 1)))
FR = [(-52, -54, -.10), (-34, -36, .04), (-18, -18, .12), (-3, 0, .07), (12, 16, .13), (30, 34, .04), (48, 54, -.10)]      # หน้าม้าซอย
FL = [(-52, -54, -.02), (-35, -36, .07), (-18, -18, .11), (0, 0, .12), (18, 18, .11), (35, 36, .07), (52, 54, -.02)]      # หน้าม้าตรง
def longh(h, y=-1.75, wave=.04, w=.43, tone=2, y1=-1.35):
    h.ring(92, 268, 9, lens(0, -1.0, y1), w+.02, tone=max(1, tone-1), fork=1, vol=.07, top=.07, flick=.06, wave=wave*.9, seg=13, dy=.1); h.ring(98, 262, 8, lens(0, -1.1, y), w, tone=tone, fork=1, vol=.12, top=.09, flick=.11, wave=wave, seg=14, dy=.1)
def sides(h, y, a=50, w=.21, wave=.05, vol=.12, root=(0, 0), hook=0):
    for q in (-1, 1): h.lock(root, q*a, q*(a-3), y, w, vol=vol, flick=.05, tone=2, wave=wave, hook=q*hook, seg=15)
def curtain(h, ys=(-.20, -.12, -.02, .10, .24), w=.30, vol=.15, flick=.07):
    A = ((62, 74), (46, 62), (30, 50), (14, 38), (1, 30))
    for q in (-1, 1): bangs(h, [(q*a, q*b, y) for (a, b), y in zip(A, ys)], w, root=(0, -.16), vol=vol, sway=-q*7, flick=flick)
def sweepb(h, q=1, ys=(-.42, -.30, -.18, -.08, .03, .14), root=.26, w=.33, vol=.13, flick=.06, far=1.):
    """ปัดข้าง: ออกจากรอยแสกฝั่งหนึ่ง พาดหน้าผากไปอีกฝั่ง ปิดตา"""
    A = ((52, 62), (36, 50), (20, 38), (4, 26), (-12, 12), (-28, -4)); bangs(h, [(q*a, q*b*far, y) for (a, b), y in zip(A, ys)], w, root=(-q*root, -.14), vol=vol, sway=q*7, flick=flick)
    bangs(h, [(-q*62, -q*68, -.24), (-q*52, -q*58, -.02), (-q*42, -q*52, .18)], .28, root=(-q*root, -.10), vol=vol*.8, flick=flick)
def s2(h):      # วูล์ฟคัต
    h.cap(lens(.50, -.05, -.45)); h.ring(100, 260, 9, lens(0, -.9, -1.2), .36, tone=1, fork=1, vol=.05, top=.06, flick=.09, seg=12, dy=.1); body(h, lens(-.1, -.34, -.55), lens(.05, -.12, -.25), lens(.2, .1, .06), vol=.13, w=.34, flick=.15, up=.06); bangs(h, FR, .25, flick=.06, sway=6, hook=5)
def s4(h):      # ซอยสั้นฟู
    h.cap(lens(.50, .0, -.32)); body(h, lens(.05, -.12, -.33), lens(.15, .03, -.08), lens(.28, .2, .16), vol=.11, w=.32, flick=.13, up=.06); bangs(h, [(a, b, y+.12) for a, b, y in FR], .25, vol=.10, flick=.07, up=.02, sway=5); bangs(h, [(-24, -26, .27), (6, 12, .26), (28, 40, .28)], .23, vol=.12, top=.19, flick=.07); h.ahoge(0, .04, .2, 1)
def s5(h):      # แสกม่านเกาหลี
    h.cap(lens(.62, -.05, -.38)); body(h, lens(-.12, -.28, -.48), lens(.0, -.14, -.26), lens(.18, .04, .0), gap=14, vol=.12, w=.40, flick=.05, up=.01, hook=7); curtain(h, (-.26, -.16, -.04, .08, .23), .34, .155, .10)
def s6(h):      # ทรงเห็ดหน้าม้า
    h.cap(lens(.50, -.05, -.38)); body(h, lens(-.02, -.2, -.36), lens(.05, -.08, -.18), lens(.14, .06, .02), vol=.14, w=.42, flick=.0, up=.0, dy=.03, hook=5, curl=.06); bangs(h, FL, .33, vol=.13, curl=.02, flick=.0, hook=4, fork=1); bangs(h, [(-26, -26, .16), (-8, -8, .19), (10, 10, .19), (28, 28, .16)], .33, vol=.15, top=.19, flick=.0, fork=1); h.ahoge(0, .04, .2, 1)
def s8(h):      # ยาวตรงหน้าม้า
    h.cap(lens(.50, -.1, -.5)); longh(h, -1.85, .012, .42, 2, -1.5); body(h, lens(-.5, -.8, -1.2), lens(-.15, -.45, -.75), lens(.05, -.05, -.12), vol=.10, w=.40, flick=.04, up=.0, n=(8, 10, 9), hook=4, dy=.05, seg=11); sides(h, -1.1, 52, .25, .015, .10); bangs(h, FL, .29, vol=.09, flick=.01, hook=3, fork=1); bangs(h, [(-24, -24, .17), (-6, -6, .18), (10, 10, .18), (27, 27, .17)], .28, vol=.105, top=.18, flick=.01, fork=1)
def twin(h, wave=.09):
    h.cap(lens(.50, -.05, -.42), tone=1)
    for q in (-1, 1):
        to = (q*.60, .46, .12)
        for i in range(17): b = math.radians(-62+i*14.6); c = np.array([-q*.04, .72*math.cos(b), .72*math.sin(b)]) if b < 1.75 else np.array([-q*.03+q*.0, -.05-(b-1.75)*.28, .66]); pull(h, c, to, .27, 3 if i % 2 else 2, .015 if i < 4 else .05)
        for a_, y_ in ((q*22, .47), (q*45, .33), (q*66, .10), (q*112, -.22), (q*135, -.36), (q*158, -.42)): pull(h, (.66*math.sin(math.radians(a_)), y_, -.66*math.cos(math.radians(a_))), to, .27, 2, .035)
        tail(h, [(q*.60, .46, .12), (q*.86, .66, .14), (q*1.06, .30, .12), (q*.98, -.35, .06), (q*1.10, -.90, .0), (q*1.0, -1.30, -.06)], .22, n=9, w=.26, inner=4, wave=wave, seg=14)
    bangs(h, FR, .27, root=(0, .02), vol=.12, top=.17, hook=6); bangs(h, [(-26, -26, .22), (-4, -4, .22), (18, 20, .22)], .27, root=(0, .02), vol=.13, top=.18); sides(h, -.62, 57, .16, .05, .09)
def s9(h):      # ทวินเทลลอน
    twin(h); h.ahoge(0, .04, .2, 1)
    for q in (-1, 1): h.acc += [['e', q*(.66+.02*math.cos(i*pi/4)), .52+.13*math.sin(i*pi/4), .13-.13*math.cos(i*pi/4), .10, .11, .11, 'F1E6CE', 0, 0, 0] for i in range(8)]
def s12(h):     # บ๊อบปลายงอน
    h.cap(lens(.50, -.1, -.5)); body(h, lens(-.35, -.48, -.62), lens(-.1, -.24, -.36), lens(.12, .02, -.04), vol=.13, w=.36, flick=.20, up=.07, dy=.05, hook=7, fp=5.); bangs(h, FR, .27, vol=.10, flick=.06, up=.02, sway=5, hook=6); sides(h, -.45, 55, .26, .0, .12)
def s13(h): s2(h); redband(h, .30, .77)
def s14(h): h.cap(lens(.62, -.05, -.38)); body(h, lens(-.1, -.26, -.50), lens(.05, -.12, -.24), lens(.2, .08, .06), gap=14); curtain(h); bun(h, (0, .98, .12), .23)
def s15(h):     # ยาวสไลซ์ มวยคู่
    s7(h)
    for q in (-1, 1): bun(h, (q*.40, .90, .12), .22, 6)
def s16(h): twin(h, .07)
def s17(h): s10(h)
def s18(h): s4(h)
def short(h, fade, under, mid, crown, **k):      # ข้างไถ บนยาว
    h.fade = fade; h.cap(lens(.47, .32, .24), tone=1); body(h, under, mid, crown, **{**dict(vol=.09, w=.30, flick=.10, up=.04, n=(13, 12, 11), dy=.05), **k})
def s19(h): short(h, (-.12, .2, -.5, -.1), lens(.12, .04, -.12), lens(.2, .14, .06), lens(.3, .26, .22), flick=.12); bangs(h, [(-52, -44, .02), (-34, -26, .12), (-17, -8, .04), (0, 10, .14), (17, 28, .04), (34, 44, .12), (52, 60, .0)], .26, vol=.10, flick=.07, sway=8, hook=6); bangs(h, [(-20, -10, .25), (8, 20, .24), (30, 42, .26)], .24, vol=.12, top=.2, flick=.07)
def s20(h): h.fade = (-.25, .1, -.42, -.08); h.cap(lens(.60, .30, .22), tone=1); body(h, lens(.22, .16, .06), lens(.3, .22, .14), lens(.36, .3, .26), gap=14, vol=.10, w=.33, flick=.08, up=.03, n=(13, 12, 11), dy=.05); curtain(h, (.06, .10, .16, .24, .34), .31, .15, .09)
def s21(h): short(h, (-.22, .14, -.62, -.4), lens(.16, .04, -.2), lens(.24, .14, .0), lens(.32, .26, .18), flick=.13); h.ring(122, 238, 8, -.72, .30, tone=2, fork=1, vol=.04, top=.06, flick=.12, up=.04, dy=.1); bangs(h, [(a, b, y+.12) for a, b, y in FR], .25, vol=.10, flick=.07, sway=5, hook=5)
def s22(h): short(h, (-.1, .22, -.3, .1), lens(.24, .16, .1), lens(.32, .26, .2), lens(.42, .38, .34), w=.28, flick=.08, up=.03, dy=.07, n=(15, 14, 13)); bangs(h, [(-46, -36, .20), (-30, -20, .28), (-14, -4, .21), (2, 12, .29), (18, 28, .21), (34, 44, .28), (50, 58, .18)], .25, vol=.11, flick=.09, up=.05, hook=8); bangs(h, [(-24, -12, .38), (0, 12, .37), (22, 34, .38)], .25, vol=.12, top=.2, flick=.09, up=.05)
def up(h, hgt, y1=0, n=8, w=.25, lean=.0, back=.70, fmax=108):
    """เสยตั้งไปหลัง ไล่แนบกะโหลก ปลายแตกช่อ"""
    n = n+3; w = w*.92
    for x in np.linspace(-.46, .46, 7):      # ชั้นรอง กันเห็นทะลุ
        v = abs(x)/.5; h.strand([hull((x, .70*math.cos(math.radians(f)), .70*math.sin(math.radians(f))), .01+.70*hgt*(1-.40*v*v)*math.exp(-((f+22)/34)**2)*min(1, .3+k*.35))[0] for k, f in enumerate(range(-56, 60, 14))], .30, 1, root=.8, peak=.4, taper=.5, N=lambda P: np.array([hull(c)[1] for c in P]))
    for j in range(6):
        for x in np.linspace(-.50, .50, n-(j % 2)):
            x += h.u(-.035, .035); v = min(1, abs(x)/.5); f0 = -56+17*j; f1 = min(fmax+h.u(-9, 6), f0+back*h.u(100, 135)); g = hgt*h.u(.80, 1.2)*(1-.40*v*v); lx = lean+h.u(-.05, .09); P = []
            for t in np.linspace(0, 1, 9): f = math.radians(f0+(f1-f0)*t); P.append(hull((x*(1+.06*math.sin(pi*t))+lx*t, .70*math.cos(f), .70*math.sin(f)), .02+g*math.exp(-((math.degrees(f)+22)/34)**2)*min(1, .25+t*3.2)+.035*math.sin(pi*t)+.05*max(0, t-.75)*4*(j < 4))[0]-np.array([0, 0, .10*g/.3*math.sin(pi*min(1, t*2))*(j < 2)]))
            h.strand(P, w*h.u(.85, 1.2), 3 if (j+int(x*20)) % 3 else 2, root=.50, peak=.45, seg=11, hump=.40, wrap=.8, N=lambda P: np.array([hull(c)[1] for c in P]))
def s23(h): short(h, (-.02, .24, -.5, -.02), lens(.3, .14, -.05), lens(.34, .24, .1), lens(.44, .36, .28), vol=.08, flick=.08, face=74); up(h, .25, 0, lean=.12)
def s24(h): short(h, (.0, .3, -.12, .22), lens(.32, .26, .2), lens(.4, .34, .3), lens(.46, .44, .42), w=.27, flick=.07, up=.03, dy=.06, n=(15, 14, 13)); bangs(h, [(-48, -42, .30), (-32, -28, .37), (-16, -12, .31), (0, 4, .38), (16, 20, .31), (32, 36, .37), (48, 54, .30)], .25, vol=.11, flick=.11, up=.08, hook=6)
def s25(h): short(h, (-.12, .28, -.3, .16), lens(.36, .3, .2), lens(.42, .36, .3), lens(.48, .44, .4), vol=.05, w=.27, flick=.05, up=.03, dy=.04, n=(15, 14, 13)); bangs(h, [(-48, -44, .38), (-32, -29, .41), (-16, -14, .42), (0, 2, .43), (16, 18, .42), (32, 34, .41), (48, 52, .38)], .25, vol=.055, top=.13, flick=.05, up=.03, hook=5, fork=1)
def s26(h): s24(h); redband(h, .27, .70)
def s27(h):     # ฟูแสกกลางปลายสะบัด
    h.cap(lens(.62, -.05, -.38)); body(h, lens(-.1, -.26, -.48), lens(.04, -.12, -.22), lens(.2, .1, .08), gap=14, vol=.14, flick=.18, up=.10, dy=.09); curtain(h, (-.12, -.04, .04, .14, .26), .29, .16, .15); h.ahoge(0, .04, .24, 1); h.ahoge(-.02, .05, .2, -1)
def s28(h):     # ฟูซอยหน้าม้า
    h.cap(lens(.50, -.05, -.38)); body(h, lens(-.1, -.28, -.50), lens(.03, -.12, -.24), lens(.2, .1, .06), vol=.14, w=.33, flick=.13, up=.05, dy=.09); bangs(h, [(-52, -54, -.18), (-38, -39, -.02), (-25, -25, .08), (-12, -12, .0), (1, 2, .09), (14, 16, .0), (27, 29, .08), (40, 43, -.02), (54, 58, -.18)], .23, vol=.11, flick=.05, sway=5, hook=5); h.ahoge(0, .04, .24, 1); h.ahoge(-.02, .05, .2, -1)
def s29(h):     # ฟูปัดข้างหน้าม้วน
    h.cap(lens(.50, -.05, -.38)); body(h, lens(-.1, -.28, -.50), lens(.03, -.12, -.24), lens(.2, .08, .06), vol=.14, w=.35, flick=.14, up=.05, dy=.08); sweepb(h, -1, (-.26, -.16, -.06, .02, .1, .2), vol=.15, flick=.10); h.ahoge(0, .04, .22, 1)
def curls(h, under, mid, crown, front, w=.17, amp=.055, turns=2.4, vol=.14, n=(18, 17, 13)):
    k = dict(coil=(amp, turns), fork=0, seg=15, hump=.5, taper=.7, hook=0, clump=.1, dy=.07); h.ring(48, 312, n[0], under, w, tone=1, vol=vol*.5, top=.07, **k); h.ring(38, 322, n[1], mid, w*1.05, tone=2, vol=vol*.9, top=.14, **k); h.ring(0, 360, n[2], crown, w*1.1, tone=3, vol=vol*1.15, top=.20, **k)
    k.pop('clump'); k.pop('dy')
    for i, y in enumerate(front): a = -50+100*i/(len(front)-1); h.lock((0, -.02), a, a, y+h.u(-.03, .03), w, vol=vol*.85, top=.17, tone=3, **k)
def s30(h):     # ฟูกลมปอยหยิก
    h.cap(lens(.50, -.05, -.38)); body(h, lens(-.1, -.24, -.42), lens(.03, -.1, -.22), lens(.2, .1, .06), vol=.14, w=.33, flick=.09, up=.03, dy=.07); bangs(h, [(-26, -26, .22), (0, 2, .24), (28, 30, .22)], .28, vol=.12, top=.19, flick=.05)
    for a, y in ((-54, -.10), (-39, .04), (-25, -.02), (-12, .08), (2, .0), (15, .08), (28, -.02), (42, .04), (56, -.10), (-70, -.16), (72, -.16)): h.lock((0, -.02), a, a, y, .17, vol=.13, top=.17, tone=3, coil=(.05, 1.9), fork=0, seg=14, hump=.45, taper=.7)
    h.ahoge(0, .04, .24, 1); h.ahoge(-.02, .05, .2, -1)
def d3(h):      # ปัดข้างปิดตา
    h.cap(lens(.50, -.05, -.42)); body(h, lens(-.1, -.3, -.56), lens(.0, -.16, -.30), lens(.2, .04, .02), vol=.12, w=.38, flick=.07, up=.02, hook=8); sweepb(h, -1, flick=.05)
def d4(h):      # วูล์ฟคัตท้ายยาว
    h.cap(lens(.50, -.05, -.5)); h.ring(104, 256, 10, lens(0, -.9, -1.35), .35, tone=1, fork=1, vol=.05, top=.06, flick=.10, seg=13, dy=.12); body(h, lens(-.1, -.32, -.62), lens(.04, -.1, -.24), lens(.2, .14, .1), vol=.14, w=.34, flick=.15, up=.05, dy=.1); bangs(h, [(a, b, y-.03) for a, b, y in FR], .26, vol=.11, flick=.07, sway=7, hook=6); bangs(h, [(-24, -20, .2), (4, 10, .19), (28, 38, .21)], .24, vol=.13, top=.2, flick=.07)
def d5(h):      # มวยครึ่งหัวขุนศึก
    h.cap(lens(.47, .0, -.5)); h.ring(86, 274, 12, lens(0, -.95, -1.25), .38, tone=1, fork=1, vol=.05, top=.05, flick=.05, seg=12, wave=.02, dy=.08, hook=5); h.ring(98, 262, 9, lens(0, -.6, -.8), .38, tone=2, fork=1, vol=.09, top=.05, flick=.07, seg=11, wave=.02, hook=6); comb(h, (0, .72, .22), 18, y=lens(.47, .08, .06), w=.30, tone=3); bun(h, (0, .95, .24), .25, 10)
    for q in (-1, 1): h.lock((q*.1, -.1), q*50, q*58, -.62, .19, vol=.08, top=.07, flick=.05, tone=3, hook=q*8, seg=12, fork=1)
def d6(h):      # หางม้านักดาบ
    h.cap(lens(.50, -.02, -.42), tone=1); comb(h, (0, .72, .42), 20); tail(h, [(0, .70, .42), (.02, 1.0, .66), (.04, .76, 1.0), (.12, .1, 1.12), (-.05, -.5, .98), (.0, -.95, 1.0), (.18, -1.2, 1.14)], .25, wave=.04, w=.26); bangs(h, [(-52, -54, -.18), (-35, -37, .10), (-18, -18, .15), (-2, 0, .08), (14, 18, .16), (31, 36, .10), (50, 56, -.18)], .24, root=(0, .08), vol=.08, top=.12, flick=.05, sway=6, hook=6); sides(h, -.42, 63, .15, .03, .08, (0, .05))
def d7(h):      # มหาดไทยใหม่
    h.fade = (.0, .30, -.32, -.02); h.cap(lens(.50, .30, .20), tone=1); short_side(h, 62, 298, 24, .60, lens(.3, .26, .14), .22, 2, .03); up(h, .13, lean=.08, w=.26, back=.78, fmax=78)
def d8(h):      # จุกมาลัย
    for i in range(16): r = 2*pi*i/16; h.strand([(math.sin(r)*k, y, -math.cos(r)*k) for k, y in ((.37, .622), (.30, .67), (.20, .76), (.13, .88))], .20, 2, root=.9, peak=.4, taper=.4, seg=7, N=lambda P, r=r: np.tile([math.sin(r)*.5, .8, -math.cos(r)*.5], (len(P), 1)))
    bun(h, (0, 1.07, 0), .28, 11)
def d9(h):      # ยาวตรงปิ่นดอกไม้
    s8(h)
def d10(h):     # เปียข้างดอกจำปา
    h.cap(lens(.50, -.1, -.5)); body(h, lens(-.2, -.34, -.50), lens(-.05, -.2, -.30), lens(.12, .02, -.02), vol=.11, w=.40, flick=.01, up=.0, hook=-10, dy=.04); sweepb(h, -1, (-.36, -.24, -.12, -.02, .08, .18), vol=.12, flick=.05); h.lock((.1, -.05), 56, 60, -.42, .30, vol=.10, flick=.0, tone=2); h.lock((.1, .1), 82, 66, -.42, .32, vol=.08, flick=.02, tone=2)
    braid(h, [(.62, -.34, -.34), (.66, -.62, -.52), (.62, -1.0, -.66), (.58, -1.5, -.68)])
def d11(h):     # บ๊อบหน้าม้า
    h.cap(lens(.50, -.1, -.5)); body(h, lens(-.40, -.46, -.56), lens(-.12, -.22, -.30), lens(.1, .02, -.04), vol=.15, w=.43, flick=.0, up=.0, dy=.03, hook=5, curl=.09); bangs(h, FL, .31, vol=.11, flick=.0, curl=.01, hook=3, fork=1); bangs(h, [(-25, -25, .15), (-7, -7, .17), (10, 10, .17), (28, 28, .15)], .31, vol=.13, top=.19, flick=.0, fork=1); sides(h, -.46, 54, .30, .0, .13, hook=-5)
def d12(h):     # หยิกฟูผ้าคาด
    h.cap(lens(.50, -.05, -.42), tone=1); curls(h, lens(.1, -.22, -.40), lens(.25, .0, -.10), lens(.40, .28, .22), (.24, .15, .22, .14, .22, .15, .24), vol=.17, w=.18, amp=.06)
# ---------- ผมเก่าในเกม 21 ทรง (201-) และทรงโบราณ 12 ทรง (231-)
def o1(h): h.cap(lens(.49, .05, -.38)); slickb(h, lens(.49, .12, .12), -.34, 15, .30, .07, .05)                                   # เสยหลัง
def o2(h):      # แสกข้าง
    h.cap(lens(.56, .0, -.36)); body(h, lens(.05, -.12, -.36), lens(.16, .02, -.12), lens(.26, .16, .12), vol=.10, w=.34, flick=.05, up=.01, dy=.04); sweepb(h, -1, (-.06, .06, .16, .24, .31, .38), vol=.15, flick=.07, w=.31)
def o3(h):      # แสกกลาง
    h.cap(lens(.62, .0, -.36)); body(h, lens(.0, -.14, -.38), lens(.12, .0, -.14), lens(.25, .14, .1), gap=14, vol=.10, w=.35, flick=.05, up=.01, dy=.04); curtain(h, (-.06, .02, .10, .20, .32), .31, .14, .05)
def o4(h): h.fade = (-.22, .16, -.42, -.10); h.cap(lens(.47, .30, .20), tone=1); short_side(h, 62, 298, 22, .50, lens(.2, .10, -.06), .24, 2, .03); slickb(h, lens(.49, .40, .40), .10, 13, .27, .05, .05, spread=80)      # รองทรงสั้น
def o5(h):      # มหาดไทย
    h.fade = (.10, .30, -.10, .12); h.cap(lens(.49, .30, .16), tone=1); slickb(h, lens(.50, .44, .44), .24, 15, .27, .07, .06, spread=88)
def fan(h, C, r=.42, y=.635, n=15, w=.20):
    C = np.array(C, float)
    for i in range(n): b = 2*pi*i/n; o = np.array([math.sin(b), 0, -math.cos(b)]); h.strand([np.array([C[0]*g, y, C[2]*g])+o*r_ for r_, y, g in ((.365, .622, .5), (.29, .665, .8), (.19, .75, 1), (.12, C[1]-.1, 1))], w, 2, root=.9, peak=.4, taper=.4, seg=7, N=lambda P, o=o: np.tile(unit(o*.5+np.array([0, .8, 0])), (len(P), 1)))
def pin(h, C, l=.62, c=GOLD, tilt=10, ry=12): a = math.radians(tilt); b = math.radians(ry); d = np.array([math.cos(a)*math.cos(b), math.sin(a), -math.cos(a)*math.sin(b)]); put(h, 'b', C, (l, .05, .05), c, (0, ry, tilt)); [put(h, 'e', np.array(C)+d*l/2*q, (.12,)*3, c) for q in (-1, 1)]
def o6(h): fan(h, (0, .98, .04)); bun(h, (0, 1.0, .04), .25, 10); beads(h, (0, .80, .04), .19, .085, GOLD, 16); pin(h, (0, 1.0, .04), .80)            # ผมจุก
def o7(h):      # ผมแกละ
    h.cap(lens(.60, .30, .24), tone=1); h.fade = (.10, .34, .0, .24)
    for q in (-1, 1):
        for i in range(11): b = math.radians(-58+i*20); pull(h, (q*-.03, .70*math.cos(b), .70*math.sin(b)) if b < 1.7 else (q*.1, .10, .66), (q*.60, .44, .0), .25, 3 if i % 2 else 2, .04)
        for a, y in ((30, .46), (55, .34), (75, .22), (105, .20), (130, .16), (152, .12)): pull(h, (q*.66*math.sin(math.radians(a)), y, -.66*math.cos(math.radians(a))), (q*.60, .44, .0), .22, 2, .03)
        bun(h, (q*.80, .46, .0), .23, 9); [put(h, 'e', (q*(.62+.02*math.sin(b)), .45+.15*math.sin(b), .15*math.cos(b)), (.09, .10, .10), RED) for b in np.arange(0, 6.2, .7)]
def o8(h): h.cap(lens(.50, .0, -.38), tone=1); comb(h, (0, .74, .06), 21, w=.27, tone=3); bun(h, (0, .97, .06), .27, 11); beads(h, (0, .76, .06), .22, .09, RED, 16); [h.lock((0, 0), q*58, q*62, -.18, .13, vol=.06, top=.05, flick=.05, fork=0, hook=q*12) for q in (-1, 1)]      # มวยผม
def o9(h): h.cap(lens(.50, .0, -.38), tone=1); comb(h, (0, -.10, .70), 21, w=.27, tone=3); slickb(h, lens(.49, .2, .2), .05, 11, .29, .05, .04, spread=30); bun(h, (0, -.10, .86), .27, 11); pin(h, (0, -.06, .90), 1.0, tilt=14, ry=0)      # มวยต่ำ
def o10(h):     # หางม้า
    h.cap(lens(.50, .0, -.38), tone=1); comb(h, (0, .40, .68), 21, w=.27, tone=3); tail(h, [(0, .40, .66), (0, .52, .90), (.02, .25, 1.12), (.08, -.35, 1.08), (-.04, -.80, .96), (.12, -1.05, 1.10)], .20, 10, .24, inner=5, seg=13); [put(h, 'e', (.15*math.cos(b), .41+.14*math.sin(b), .74), (.10,)*3, RED) for b in np.arange(0, 6.2, .7)]
    bangs(h, [(-46, -56, .02), (-30, -42, .16), (30, 42, .16), (46, 56, .02)], .20, root=(0, -.05), vol=.07, top=.09, flick=.05, fork=1)
def o11(h):     # ยาวประบ่า
    h.cap(lens(.62, -.1, -.5)); body(h, lens(-.60, -.72, -.88), lens(-.3, -.42, -.55), lens(.05, -.06, -.12), gap=14, vol=.12, w=.38, flick=.06, up=.02, n=(12, 12, 10), dy=.05, wave=.015, seg=11); curtain(h, (-.55, -.30, -.10, .08, .26), .31, .15, .06)
def o12(h):     # ลอนยาว
    h.cap(lens(.62, -.1, -.5)); k = dict(coil=(.06, 1.7), fork=0, hump=.42, taper=.6, hook=0, clump=.15); h.ring(70, 290, 14, lens(-.9, -1.1, -1.45), .24, tone=1, vol=.08, top=.07, seg=20, **k); h.ring(66, 294, 13, lens(-.6, -.8, -1.05), .25, tone=2, vol=.14, top=.12, seg=18, **k); body(h, lens(-.1, -.2, -.3), lens(.05, -.05, -.15), lens(.2, .1, .02), gap=14, vol=.14, w=.36, flick=.08, n=(1, 11, 10)); curtain(h, (-.24, -.10, .02, .14, .28), .31, .16, .09); [h.lock((0, 0), q*50, q*42, -.95, .22, vol=.17, coil=(.06, 1.8), fork=0, seg=18, tone=3) for q in (-1, 1)]
def o13(h):     # มัดครึ่งหัว
    h.cap(lens(.50, -.05, -.5)); longh(h, -1.35, .02, .40, 2, -1.1); h.ring(82, 278, 11, lens(0, -.6, -.75), .36, tone=2, fork=1, vol=.08, top=.05, flick=.06, hook=6, seg=11); comb(h, (0, .60, .50), 17, y=lens(.48, .12, .10), w=.28, tone=3); bun(h, (0, .76, .58), .22, 9); beads(h, (0, .64, .50), .19, .08, GOLD, 14)
    for q in (-1, 1): h.lock((q*.1, -.1), q*52, q*58, -.45, .16, vol=.07, top=.06, flick=.05, tone=3, hook=q*10, fork=1)
def o14(h):     # เปียยาว
    h.cap(lens(.50, .0, -.38), tone=1); comb(h, (0, -.18, .68), 21, w=.27, tone=3); slickb(h, lens(.49, .2, .2), .0, 11, .29, .05, .04, spread=30); braid(h, [(0, -.14, .72), (0, -.45, .84), (0, -1.0, .86), (0, -1.7, .82)], .13, .26, 3.0); put(h, 'c', (0, -1.72, .82), (.20, .12, .20), RED); put(h, 'c', (0, -.20, .76), (.32, .10, .32), RED, (-24, 0, 0))
def o15(h):     # ผมยุ่ง
    h.cap(lens(.50, .0, -.36)); body(h, lens(.02, -.14, -.36), lens(.14, .04, -.08), lens(.28, .22, .18), vol=.14, w=.30, flick=.13, up=.07, dy=.12, n=(14, 14, 12), hook=16); bangs(h, [(-50, -42, .06), (-33, -44, .18), (-17, -6, .10), (0, -10, .22), (16, 28, .10), (32, 24, .20), (50, 60, .05)], .25, vol=.12, flick=.10, up=.05, hook=8); [h.lock((0, 0), a, a+14, .52, .20, vol=.10, top=.26, flick=.05, up=.05, fork=1) for a in range(0, 360, 60)]
def o16(h): h.cap(lens(.50, -.05, -.40), tone=1); curls(h, lens(.1, -.20, -.36), lens(.25, .0, -.10), lens(.40, .30, .24), (.28, .20, .27, .19, .27, .20, .28), vol=.20, w=.185, amp=.065, turns=2.2)      # ผมหยิก
def spike(h, p, d, l, w, tone=3, bend=0., tp=1.1): p, d = np.array(p, float), unit(np.array(d, float)); q = hull(p)[0]; h.strand([q-d*.04, q+d*l*.35, q+d*l*.72+np.array([0, .02, bend*.4]), q+d*l+np.array([0, .03, bend])], w, tone, root=.95 if tp < 1.5 else .66, peak=.22 if tp < 1.5 else .10, taper=tp, seg=9, hump=.5, wrap=2., N=lambda P, d=d: np.tile(unit(np.array([d[0]*.6, .25, -1. if p[2] < .15 else 1.])), (len(P), 1)))
def o17(h):     # ตั้งแหลม
    h.cap(lens(.36, .0, -.36)); short_side(h, 56, 304, 22, .42, lens(.05, -.10, -.42), .25, 2, .06); short_side(h, 48, 312, 20, .60, lens(.24, .14, -.08), .27, 3, .12)
    for e, n, l, w in ((70, 30, .30, .22), (50, 20, .44, .23), (33, 15, .52, .24), (16, 9, .56, .24), (2, 4, .56, .24)):
        E = math.radians(e)
        for i in range(n):
            a = 2*pi*(i+.5*(e in (50, 16)))/n+h.u(-.10, .10); d = np.array([math.sin(E)*math.sin(a), math.cos(E), -math.sin(E)*math.cos(a)]); f = max(0, math.cos(a))
            spike(h, d*.7, (d[0]*.85+h.u(-.10, .10), .62+.55*d[1]+.45*f, d[2]*(.85-.55*f)+.10), l*h.u(.75, 1.18), w*h.u(.85, 1.15), 3 if i % 3 else 2, .13, 1.9)
def o18(h): h.fade = (.08, .28, -.12, .10); h.cap(lens(.49, .30, .20), tone=1); up(h, .18, lean=.05, w=.26, back=.85, fmax=80)      # ไถข้าง
def o19(h):     # หงอนไก่
    h.fade = (.06, .40, -.20, .10); h.cap(lens(.50, .36, .28), tone=1)
    for x in (-.16, -.05, .06, .17): h.strand([hull((x*(1+g), y, .66))[0]+np.array([0, 0, o]) for y, o, g in ((.42, .0, 0), (.2, .05, .1), (-.02, .05, .1), (-.22+abs(x)*.6, .04, -.1))], .22, 2, root=.7)
    for i in range(11):
        b = math.radians(-60+i*13); d = np.array([0, math.cos(b), math.sin(b)])
        for x in (-.09, .0, .09): spike(h, (x, .70*d[1]+.02, .70*d[2]), (x*1.0+h.u(-.05, .05), d[1]+.25-.25*(i > 7), d[2]+.30), (.48-.013*abs(i-4)**1.6)*h.u(.88, 1.1)*(1 if x == 0 else .85), .22, 3 if x == 0 else 2, .13, 1.7)
def o20(h):     # ทรงกะลา
    h.fade = (-.24, .02, -.40, -.12); h.cap(lens(.47, .16, .10), tone=1); body(h, lens(.10, .06, .02), lens(.12, .09, .06), lens(.20, .18, .16), vol=.13, w=.40, flick=.0, up=.0, dy=.015, hook=3, curl=.04, n=(16, 13, 10)); bangs(h, [(a, a, .12+.0006*abs(a)) for a in range(-54, 55, 18)], .33, vol=.12, flick=.0, curl=.01, fork=1); bangs(h, [(-27, -27, .20), (-9, -9, .21), (9, 9, .21), (27, 27, .20)], .33, vol=.14, top=.19, flick=.0, fork=1)
def o23(h): short_side(h, 70, 290, 24, .18, lens(0, -.20, -.40), .26, 1, .04); short_side(h, 72, 288, 22, .32, lens(0, -.08, -.24), .25, 2, .06); short_side(h, 78, 282, 18, .38, lens(0, .08, -.02), .23, 3, .08)      # หัวล้านกลาง
def a1(h):      # ผมปีก
    h.fade = (-.16, .16, -.36, -.08); h.cap(lens(.62, .28, .18), tone=1); body(h, lens(.24, .20, .12), lens(.3, .26, .20), lens(.38, .34, .3), gap=14, vol=.10, w=.32, flick=.08, up=.03, dy=.04); curtain(h, (.16, .18, .22, .29, .38), .30, .15, .22)
def a2(h): h.fade = (.10, .30, -.10, .12); h.cap(lens(.50, .30, .20), tone=1); up(h, .34, lean=.0, w=.26, back=.80, fmax=78)      # มหาดไทยยอดสูง
def redband(h, y=.27, r=.735):
    for i in range(84): a = 2*pi*i/84; put(h, 'e', (r*math.sin(a), y+.03*math.cos(a), -r*math.cos(a)), (.13, .13, .13), RED)
    put(h, 'b', (0, y+.03, -r-.05), (.17, .17, .07), GOLD, (0, 0, 45)); put(h, 'e', (0, y+.03, -r-.09), (.08, .08, .05), RED); put(h, 'e', (0, y-.03, r+.05), (.18, .16, .13), RED)
    for q in (-1, 1): put(h, 'e', (q*.12, y-.33, r+.08), (.12, .62, .05), RED, (-8, 0, q*14))
def a3(h):      # นักรบคาดผ้าแดง
    h.cap(lens(.50, .0, -.40)); slickb(h, lens(.49, .2, .2), -.12, 14, .30, .08, .08); h.ring(82, 278, 13, lens(0, -.26, -.62), .32, tone=1, fork=1, vol=.04, top=.04, flick=.09, hook=7, dy=.08); bangs(h, [(-40, -54, .0), (-24, -40, .14), (26, 42, .12), (42, 58, -.04)], .20, root=(0, -.1), vol=.13, top=.13, flick=.06, fork=1, hook=0); redband(h, .28, .75)
def a4(h):      # มวยฤๅษี
    h.cap(lens(.50, .0, -.38), tone=1); comb(h, (0, .74, .05), 21, w=.27, tone=3)
    for y, r, n in ((.86, .27, 10), (1.09, .21, 9), (1.28, .155, 8), (1.42, .10, 7)): bun(h, (0, y, .05), r, n)
    h.strand([(0, 1.44, .05), (.02, 1.54, .05), (0, 1.62, .06), (.03, 1.70, .08)], .11, 3, seg=7, N=lambda P: np.tile([0, 0, -1.], (len(P), 1))); beads(h, (0, .74, .05), .27, .085, GOLD, 20); pin(h, (0, 1.0, .05), 1.0, tilt=-6)
    for q in (-1, 1): h.lock((0, 0), q*60, q*60, -.35, .15, vol=.06, top=.05, flick=.05, hook=q*12, fork=1)
def a5(h):      # หน้าม้าปัดข้าง
    h.cap(lens(.50, .0, -.38)); body(h, lens(.0, -.16, -.40), lens(.12, .0, -.14), lens(.26, .16, .10), vol=.13, w=.34, flick=.09, up=.03, dy=.06); sweepb(h, -1, (-.10, .0, .08, .14, .20, .28), vol=.15, flick=.09, w=.30)
def a6(h):      # ขุนศึกผมยาว
    h.cap(lens(.50, -.05, -.5)); longh(h, -1.70, .03, .42, 2, -1.35); h.ring(82, 278, 11, lens(0, -.8, -1.0), .37, tone=2, fork=1, vol=.09, top=.05, flick=.07, wave=.03, seg=12); comb(h, (0, .66, .46), 17, y=lens(.48, .12, .10), w=.28, tone=3); tail(h, [(0, .66, .46), (0, .98, .60), (.02, .84, .92), (.05, .30, 1.06), (.0, -.20, 1.0), (.12, -.50, 1.12)], .19, 9, .22, inner=4, seg=12); [put(h, 'e', (.16*math.cos(b), .74+.10*math.sin(b), .50-.09*math.sin(b)), (.10,)*3, GOLD) for b in np.arange(0, 6.2, .6)]
    for q in (-1, 1): h.lock((q*.05, -.12), q*46, q*58, -.70, .22, vol=.10, top=.09, flick=.05, tone=3, wave=.04, hook=q*8, seg=13)
def a7(h):      # โซงโขดง
    h.cap(lens(.50, .0, -.38), tone=1); comb(h, (0, .74, .08), 21, w=.27, tone=3, lift=.08); bun(h, (0, 1.02, .08), .28, 11); bun(h, (0, 1.30, .10), .15, 8); beads(h, (0, .82, .08), .28, .11, [IVO, IVO, 'F1E6CE'], 17); beads(h, (0, .74, .08), .31, .075, GOLD, 24); pin(h, (0, 1.06, .06), .85, tilt=12)
    for k in range(4): put(h, 'e', (-.43, .98-.09*k, -.05), (.07, .09, .07), (GOLD, IVO)[k % 2])
    [put(h, 'e', (-.43+.10*math.cos(b), 1.13+.10*math.sin(b), -.07), (.12, .12, .06), YEL) for b in np.arange(0, 6.2, 1.257)]; put(h, 'e', (-.43, 1.13, -.10), (.08,)*3, 'E07A1E')
    for q in (-1, 1): h.lock((0, 0), q*58, q*62, -.28, .14, vol=.06, top=.05, flick=.05, hook=q*12, fork=1)
def a8(h):      # ปีกประบ่า
    h.cap(lens(.62, -.1, -.5)); body(h, lens(-.55, -.70, -.86), lens(-.2, -.36, -.5), lens(.12, .04, .0), gap=14, vol=.12, w=.38, flick=.12, up=.03, n=(12, 12, 10), dy=.05, fp=4., seg=11); curtain(h, (.02, .08, .14, .24, .35), .31, .16, .20); [h.lock((0, 0), q*62, q*58, -.62, .22, vol=.10, flick=.08, tone=2) for q in (-1, 1)]; flower(h, -66, .20, .24, 1.25, PINK); flower(h, -72, .00, .22, .85, IVO)
def a9(h):      # มวยข้างจำปา
    h.cap(lens(.50, .0, -.38), tone=1); T = (-.56, -.12, .36); comb(h, T, 21, w=.27, tone=3); over(h, T); [pull(h, (.64*math.cos(.2), y, .14-.3*(y > .2)), T, .29, 3 if i % 2 else 2, .05, mid=(.1, y*.6, 1.5)) for i, y in enumerate((.50, .40, .28, .15, .02, -.11, -.23, -.33))]; sweepb(h, 1, (.02, .12, .20, .26, .32, .38), vol=.12, flick=.0, w=.30); bun(h, (-.74, -.14, .42), .25, 11); [flower(h, a, y, o, k, YEL, 'E07A1E') for a, y, o, k in ((-72, .22, .14, 1.05), (-86, .06, .20, 1.0), (-98, .16, .16, .8))]
def a10(h):     # เปียคู่
    h.cap(lens(.62, .0, -.40)); curtain(h, (-.24, -.12, .0, .12, .27), .31, .13, .0)
    for q in (-1, 1):
        T = (q*.60, -.28, -.20)
        for i in range(18): b = math.radians(-44+i*13); pull(h, (q*-.05, .70*math.cos(b), .70*math.sin(b)) if b < 1.7 else (q*.02, .10-(b-1.7)*.4, .66), T, .28, 3 if i % 2 else 2, .05)
        for a, y in ((62, .1), (84, -.05), (110, -.25), (134, -.36), (156, -.40)): pull(h, (q*.66*math.sin(math.radians(a)), y, -.66*math.cos(math.radians(a))), T, .26, 2, .03)
        braid(h, [(q*.62, -.30, -.28), (q*.66, -.60, -.52), (q*.62, -1.0, -.66), (q*.58, -1.45, -.68)], .12, .24, 2.6); put(h, 'c', (q*.58, -1.47, -.68), (.20, .11, .20), RED); put(h, 'c', (q*.63, -.36, -.33), (.29, .10, .29), RED, (28, 0, 0))
def a11(h):     # เปียมงกุฎ
    h.cap(lens(.50, .0, -.38), tone=1); comb(h, (0, .70, .20), 21, w=.27, tone=3, lift=.03); t = np.linspace(0, 2*pi, 25); C = np.stack([.66*np.sin(t), .47+.07*np.cos(t), -.66*np.cos(t)], 1); f = CubicSpline(np.linspace(0, 1, 25), C); g = f(np.linspace(0, 1, 160)); T = unit(np.gradient(g, axis=0)); O = unit(np.c_[g[:, 0], np.full(160, .35), g[:, 2]]); S = np.cross(T, O); u = np.linspace(0, 1, 160)
    for k in range(3):
        for m in range(4): sl = slice(m*40, min(160, m*40+44)); th = 2*pi*(9*u[sl]+k/3); h.strand(g[sl]+S[sl]*(.10*np.sin(th))[:, None]+O[sl]*(.05*np.sin(2*th)+.05)[:, None], .20, 3, root=.9, peak=.5, taper=.25, seg=22, wrap=.14, hump=.5, N=lambda P, o=O[sl]: np.stack([np.interp(np.linspace(0, 1, len(P)), np.linspace(0, 1, len(o)), o[:, c]) for c in range(3)], 1))
    for i in range(9): a = math.radians(-80+20*i); put(h, 'e', (.80*math.sin(a), .53, -.80*math.cos(a)), (.10,)*3, GOLD)
    for q in (-1, 1): h.lock((0, 0), q*58, q*62, -.30, .14, vol=.06, top=.05, flick=.05, hook=q*12, fork=1)
def a12(h):     # เปียข้างรัดทอง
    h.cap(lens(.50, .0, -.40)); T = (.60, -.28, -.16); comb(h, T, 15, w=.28, tone=2, a0=30, a1=225); over(h, T, a0=-32); [pull(h, (-.66*math.cos(.25), y, .16-.3*(y > .2)), T, .29, 3 if i % 2 else 2, .05, mid=(-.1, y*.5, 1.5)) for i, y in enumerate((.42, .28, .12, -.04, -.18, -.30))]; sweepb(h, -1, (.0, .08, .16, .22, .29, .36), vol=.13, flick=.02, w=.31); braid(h, [(.62, -.30, -.26), (.67, -.60, -.52), (.62, -1.05, -.66), (.56, -1.65, -.68)], .135, .27, 2.8)
    for y, z, r in ((-.36, -.32, 28), (-.95, -.65, 8), (-1.67, -.68, 0)): put(h, 'c', (.62 if y > -1 else .56, y, z), (.31 if y > -1 else .2, .09, .31 if y > -1 else .2), GOLD, (r, 0, 0))
    flower(h, 74, .28, .16, 1.0, YEL, 'E07A1E')
REC = {i: globals()['s%d' % i] for i in range(1, 31)}; REC.update({100+i: globals()['d%d' % i] for i in range(1, 13)})
KEEP = {14, 15, 16, 17, 18, 105, 106, 108, 109, 110, 111, 112}      # ทรงที่มีเครื่องประดับจากแบบเดิม
OUT = {112: 1.10, 13: 1.03, 16: 1.06, 17: 1.10, 26: .97, 109: 1.12, 110: 1.10, 111: 1.10}
ON = dict(zip(range(1, 24), 'เสยหลัง แสกข้าง แสกกลาง รองทรงสั้น ทรงมหาดไทย ผมจุก ผมแกละ มวยผม มวยต่ำ หางม้า ยาวประบ่า ลอนยาว มัดครึ่งหัว เปียยาว ผมยุ่ง ผมหยิก ตั้งแหลม ไถข้าง หงอนไก่ ทรงกะลา - - หัวล้านกลาง'.split())); AN = dict(zip(range(1, 13), 'ผมปีก มหาดไทยยอดสูง นักรบคาดผ้าแดง มวยฤๅษี หน้าม้าปัดข้าง ขุนศึกผมยาว โซงโขดง ปีกประบ่า มวยข้างจำปา เปียคู่ เปียมงกุฎ เปียข้างรัดทอง'.split()))
REC.update({200+i: globals()['o%d' % i] for i in ON if ON[i] != '-'}); REC.update({230+i: globals()['a%d' % i] for i in AN})
def crown18(h):      # รัดเกล้าทอง กลีบบัวเรียง
    r = .84; beads(h, (0, .30, 0), r, .085, GOLD, 52, tilt=.03)
    for i, a in enumerate((-40, -27, -13.5, 0, 13.5, 27, 40)): b = math.radians(a); k = 1-.10*abs(i-3); put(h, 'e', ((r+.02)*math.sin(b), .33+.15*k, -(r+.02)*math.cos(b)), (.15, .34*k, .06), GOLD, (0, -a, 0)); put(h, 'e', ((r+.05)*math.sin(b), .33+.12*k, -(r+.05)*math.cos(b)), (.07, .12*k, .05), RED if i % 2 else IVO, (0, -a, 0))
COL = {1: 'D9AE74', 2: '9C8A62', 3: 'E0B67E', 4: '23212A', 5: '6B3F28', 6: 'E08A3C', 7: 'DDB27A', 8: '211F28', 9: 'E58FA8', 10: 'C99860', 11: '7A4329', 12: 'C3C7D2', 14: '5A3A26', 15: '4A2F22', 16: '23212A', 17: '7A4329', 18: 'C9CCD6', 20: '5A3A26', 22: '5A3A26', 24: '5A3A26', 102: '6B3F28', 103: 'AEB3C0', 105: '432B20', 110: '94592F', 111: 'C9566F', 112: '46302A'}
def build(i):
    h = L(i*7+3); h.fade = None; REC[i](h)
    if i > 200: return h.out(COL.get(i, ('3A2720', '4A2F22', '23212A')[i % 3]), ON[i-200] if i < 230 else AN[i-230], h.fade)
    import soft; k = soft.modern(i) if i < 100 else soft.new(i-100); o = OUT.get(i, 1)
    if i == 18: crown18(h)
    elif i in KEEP: h.acc += [[q[0], q[1]*(o if q[2] > -.35 else 1), q[2], q[3]*(o if q[2] > -.35 else 1), *([v*(o if abs(q[1])+abs(q[3]) < .1 and max(q[4], q[6]) > .9 else 1) for v in q[4:7]]), *q[7:]] for q in k['acc']]
    return h.out(COL.get(i, '23212A'), k['name'], h.fade)
if __name__ == '__main__':
    texture(os.path.join(_D, 'silk.png')); O = {}
    for i in [int(a) for a in sys.argv[2:]] or sorted(REC): O[i] = build(i); print(i, len(O[i]['f'])//3, end=' ')
    json.dump(O, open(sys.argv[1], 'w'))
