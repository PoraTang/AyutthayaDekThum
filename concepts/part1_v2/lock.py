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
        base = (.56, .76, .90, 1.0)[b]; root = 1-.34*np.exp(-(v/.13)**2); tip = 1+.10*sm((v-.55)/.45); d = base*root*tip*(1+.075*n[None])
        c = .335+.022*n[None]; g = (np.exp(-((v-c)/.052)**2)*.9+np.exp(-((v-c-.13)/.035)**2)*.22)*(.50+.38*np.clip(n[None]+.35, 0, 1.2))*(.06, .32, .5, .56)[b]
        a = np.where(d < 1, 1-d, (d-1)*.9); col = np.where(d < 1, 0, 1.); A = a+g*(1-a); C = (col*a*(1-g)+g)/np.maximum(A, 1e-6); out.append(np.dstack([C, C, C, A]))
    Image.fromarray((np.clip(np.hstack(out), 0, 1)*255).astype('uint8'), 'RGBA').save(path)
class L:
    def __init__(s, seed=1, seg=10): s.r = random.Random(seed); s.P, s.N, s.U, s.F, s.b, s.seg, s.acc = [], [], [], [], 0, seg, []
    def u(s, a, b): return s.r.uniform(a, b)
    def strand(s, C, w, tone=2, hump=.34, root=.45, peak=.5, seg=None, wrap=.70, N=None, soft=.5, taper=1.):
        """กวาดหน้าตัดรูปเลนส์ไปตามเส้นโค้ง C ขอบโอบตามหัว ปลายเรียว"""
        C = np.asarray(C, float); seg = seg or s.seg; d = np.r_[0, np.cumsum(np.linalg.norm(np.diff(C, axis=0), axis=1))]; f = CubicSpline(d/d[-1], C)
        D = f(np.linspace(0, 1, 90)); l = np.r_[0, np.cumsum(np.linalg.norm(np.diff(D, axis=0), axis=1))]; T = l[-1]; t = 1-(1-np.linspace(0, 1, seg+1))**1.12; P = f(np.interp(t*T, l, np.linspace(0, 1, 90)))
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
    def lock(s, root, a1, a2, y, w, vol=.10, top=.12, flick=.06, up=.0, sway=0., tone=2, fork=2, low=None, wave=0., y0=.70, hook=0., curl=0., **k):
        """ออกจาก root (x, z) ข้ามกระหม่อมที่มุม a1 ลงมาจบที่มุม a2 สูง y  ปลายสะบัดออก flick เชิดขึ้น up"""
        def path(da=0, dy=0, df=0, n=9):
            t = np.linspace(0, 1, n); yy = y+dy; Rm = .655+vol; h = .655+top; rx = math.hypot(*root)
            th = np.linspace(.04, pi/2, 30); R = np.r_[Rm*np.sin(th)**.9, np.full(60, Rm)-.05*sm(np.linspace(0, 1, 60)*3)]; H = np.r_[h-(h-.16)*(1-np.cos(th))**1.05, np.linspace(.16, -2.4, 61)[1:]]
            d = np.r_[0, np.cumsum(np.hypot(np.diff(R), np.diff(H)))]; e = np.interp(-yy, -H, d); r = np.interp(t*e, d, R); Y = np.interp(t*e, d, H)
            q = np.clip((t-.45)/.55, 0, 1); A = np.radians(a1+(a2+da-a1)*sm(t*.95+.05)+sway*np.sin(pi*t*1.6-.3)*t); r = r+(flick+df)*q**2.3*min(1, e/1.1)-curl*q**4; Y = Y+up*q**3; A = A+np.radians(hook)*(q**2.4-.42*np.sin(pi*np.clip(t*1.15-.15, 0, 1))*.8)
            fall = sm((.1-Y)/.7); r = r+wave*np.sin(2*pi*(Y*1.15+.1))*fall; A = A+wave*1.6*np.sin(2*pi*Y*1.15+1.4)*fall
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
        n, m = 40, 12; X, N, U, F = [], [], [], []
        for j in range(m+1):
            for i in range(n):
                a = 360*i/n; y0 = lo(a); q = j/m; ph = q*1.35; A = math.radians(a); y = top-(top-.38)*(1-math.cos(min(ph, 1)*pi/2)) if ph < 1 else .38+(min(y0, .38)-.38)*(ph-1)/.35; R = r*math.sin(min(ph, 1)*pi/2)**.42; X.append((R*math.sin(A), y, -R*math.cos(A))); N.append(unit(np.array([math.sin(A)*R, .4*(ph < 1), -math.cos(A)*R]))); U.append(((tone+.2+.6*abs(i/n-.5))/4, .16+.1*q))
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
def comb(h, to, n=16, y=lens(.44, .0, -.36), w=.27, tone=2, a0=0, a1=360):
    """ผมรวบ: ไล่จากแนวผมไปหาจุดมัด โป่งนิดๆ"""
    to = np.array(to, float)
    for i in range(n):
        a = a0+(a1-a0)*(i+.5)/n; A = math.radians(a); y0 = y(a); p0 = np.array([.655*math.sin(A), y0, -.655*math.cos(A)]); P = []
        for t in np.linspace(0, 1, 8):
            p = p0*(1-t)+to*t; r = math.hypot(p[0], p[2]); top = max(0, p[1]-.30)/.42; lim = .69*max(.05, 1-min(1, top)**2.4)**.45
            if p[1] < .62: p[[0, 2]] *= max(1, lim/max(r, .05))
            else: p[1] = max(p[1], .69)
            P.append(p+unit(np.array([p[0], max(0, p[1]-.2), p[2]]))*.05*math.sin(pi*t))
        h.strand(P, w, tone, root=.85, peak=.45, taper=.5, seg=9)
# ---------- โครงร่วม
def body(h, under, mid, crown, vol=.12, w=.37, flick=.10, up=.03, face=52, tw=0, n=(13, 12, 10), dy=.07, **k):
    """ชั้นล่างยาว ชั้นกลาง ชั้นกระหม่อม เปิดช่องหน้าไว้ให้หน้าม้า"""
    h.ring(face, 360-face, n[0]+3, under, w*1.05, tone=1, fork=1, vol=vol*.45, top=.07, flick=flick*.7, up=up, tw=tw, dy=dy, **k)
    h.ring(face-8, 368-face, n[1], mid, w*1.05, tone=2, vol=vol*.85, top=.13, flick=flick, up=up, tw=tw, dy=dy, **k)
    h.ring(face-14, 374-face, n[2], crown, w*1.1, tone=3, vol=vol*1.08, top=.19, flick=flick*1.1, up=up, tw=tw, dy=dy, **k)
def bangs(h, tips, w=.24, root=(0, -.02), vol=.09, top=.17, flick=.03, tone=3, **k):
    for a1, a2, y in tips: h.lock(root, a1, a2, y, w, vol=vol, top=top, flick=flick, tone=tone, **k)
def s1(h):      # ฟูแสกกลาง
    h.cap(lens(.50, -.05, -.38)); body(h, lens(-.1, -.26, -.50), lens(.05, -.12, -.24), lens(.2, .08, .06))
    for q in (-1, 1): bangs(h, [(q*62, q*74, -.20), (q*46, q*62, -.12), (q*30, q*50, -.02), (q*14, q*38, .10), (q*1, q*30, .24)], .30, root=(q*.0, -.16), vol=.12, sway=-q*7, flick=.07)
    h.ahoge(.0, .04, .22, 1); h.ahoge(-.02, .04, .16, -1)
def s3(h):      # ยุ่งฟูปอยเด้ง
    h.cap(lens(.50, -.05, -.38)); body(h, lens(-.1, -.24, -.46), lens(.05, -.08, -.2), lens(.2, .14, .12), vol=.15, flick=.17, up=.09, dy=.1)
    bangs(h, [(-52, -58, -.10), (-34, -42, .02), (-18, -14, .12), (0, -4, .04), (16, 24, .13), (34, 32, .02), (52, 58, -.08)], .25, vol=.11, flick=.08, up=.03, sway=6); bangs(h, [(-26, -28, .2), (8, 14, .2), (26, 40, .22)], .22, vol=.13, top=.2, flick=.07)
    h.ahoge(.0, .04, .24, 1); h.ahoge(-.02, .05, .2, -1)
def s7(h):      # ยาวสไลซ์ฟู
    h.cap(lens(.50, -.1, -.5)); h.ring(92, 268, 9, lens(0, -1.1, -1.45), .44, tone=1, fork=1, vol=.07, top=.07, flick=.06, wave=.04, seg=13, dy=.1); h.ring(98, 262, 8, lens(0, -1.2, -1.8), .42, tone=2, fork=1, vol=.12, top=.09, flick=.12, wave=.045, seg=14, dy=.1); body(h, lens(-.5, -.8, -1.25), lens(-.1, -.35, -.62), lens(.1, -.02, -.1), vol=.13, w=.38, flick=.12, up=.04, n=(8, 10, 9), wave=.03, seg=11)
    for q in (-1, 1): h.lock((0, 0), q*50, q*46, -1.25, .22, vol=.12, flick=.04, tone=2, wave=.05, seg=16)
    bangs(h, [(-50, -54, -.12), (-34, -36, .05), (-18, -18, .12), (-3, 0, .08), (12, 16, .13), (30, 34, .05), (48, 54, -.12)], .24, sway=4)
def s10(h):     # ลอนยาวแสกข้าง
    h.cap(lens(.50, -.1, -.5)); h.ring(90, 270, 9, lens(0, -1.1, -1.4), .46, tone=1, fork=1, vol=.07, top=.07, flick=.08, wave=.055, seg=13, dy=.1); h.ring(98, 262, 8, lens(0, -1.2, -1.75), .43, tone=2, fork=1, vol=.13, top=.09, flick=.14, wave=.06, seg=15, dy=.1); body(h, lens(-.9, -1.0, -1.35), lens(-.5, -.6, -.8), lens(-.1, -.1, -.15), vol=.14, w=.36, flick=.12, up=.04, n=(6, 9, 8), wave=.055, seg=12)
    bangs(h, [(70, 62, -.95), (52, 62, -.35), (34, 56, -.12), (14, 46, .02), (-8, 36, .14), (-30, 24, .24)], .31, root=(-.18, -.14), vol=.13, sway=6, wave=.04, flick=.07); bangs(h, [(-66, -62, -.95), (-58, -66, -.3), (-46, -58, .0), (-36, -50, .2)], .29, root=(-.2, -.12), vol=.12, sway=-6, wave=.04, flick=.07)
def d1(h):      # ซอยยุ่งนักรบ
    h.cap(lens(.50, -.05, -.38)); body(h, lens(-.1, -.28, -.52), lens(.0, -.1, -.22), lens(.18, .12, .1), vol=.13, w=.35, flick=.19, up=.08, tw=10, n=(15, 13, 11), dy=.1)
    bangs(h, [(-48, -40, -.14), (-32, -22, .0), (-16, -4, .06), (0, 14, -.04), (16, 32, .06), (34, 46, -.06), (52, 62, -.16)], .23, root=(-.08, 0), vol=.10, flick=.06, sway=8); bangs(h, [(-22, -12, .2), (4, 22, .19), (24, 42, .2)], .22, root=(-.08, 0), vol=.12, top=.2, flick=.06, sway=8); h.ahoge(-.03, .05, .2, 1)
def s11(h):     # หางม้าสูงฟู
    h.cap(lens(.50, -.05, -.42), tone=1); to = (0, .74, .40); comb(h, to, 20); tail(h, [(0, .72, .40), (.02, 1.0, .64), (.05, .74, 1.0), (.16, .1, 1.12), (-.06, -.55, .96), (.02, -1.05, 1.02), (.26, -1.35, 1.24)], .27, wave=.05, w=.27)
    h.acc += [['e', .0+.09*math.cos(i*pi/4), .80+.10*math.sin(i*pi/4), .47-.06*math.sin(i*pi/4), .13, .13, .13, 'C8352B', 0, 0, 0] for i in range(8)]
    bangs(h, [(-50, -52, -.06), (-33, -36, .06), (-17, -17, .13), (-2, 0, .08), (13, 16, .14), (29, 33, .06), (46, 52, -.06)], .26, root=(0, .1), vol=.08, top=.12, hook=8)
    for q in (-1, 1): h.lock((0, .05), q*62, q*60, -.78, .15, vol=.08, top=.09, flick=.05, wave=.05, hook=q*14, seg=14, fork=1); h.lock((0, .1), q*56, q*66, -.15, .2, vol=.09, top=.1, flick=.05, hook=q*10)
    h.ahoge(.0, .06, .2, 1)
def d2(h):      # แสกกลางพริ้ว
    h.cap(lens(.50, -.05, -.42)); body(h, lens(-.2, -.36, -.62), lens(-.05, -.2, -.36), lens(.15, .0, -.04), vol=.13, w=.40, flick=.10, up=.03)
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
def curtain(h, ys=(-.20, -.12, -.02, .10, .24), w=.30, vol=.12, flick=.07):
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
    h.cap(lens(.50, -.05, -.38)); body(h, lens(-.12, -.28, -.48), lens(.0, -.14, -.26), lens(.18, .04, .0), vol=.12, w=.40, flick=.05, up=.01, hook=7); curtain(h, (-.26, -.16, -.04, .08, .23), .34, .13, .10)
def s6(h):      # ทรงเห็ดหน้าม้า
    h.cap(lens(.50, -.05, -.38)); body(h, lens(-.02, -.2, -.36), lens(.05, -.08, -.18), lens(.14, .06, .02), vol=.14, w=.42, flick=.0, up=.0, dy=.03, hook=5, curl=.06); bangs(h, FL, .33, vol=.13, curl=.02, flick=.0, hook=4, fork=1); bangs(h, [(-26, -26, .16), (-8, -8, .19), (10, 10, .19), (28, 28, .16)], .33, vol=.15, top=.19, flick=.0, fork=1); h.ahoge(0, .04, .2, 1)
def s8(h):      # ยาวตรงหน้าม้า
    h.cap(lens(.50, -.1, -.5)); longh(h, -1.85, .012, .42, 2, -1.5); body(h, lens(-.5, -.8, -1.2), lens(-.15, -.45, -.75), lens(.05, -.05, -.12), vol=.10, w=.40, flick=.04, up=.0, n=(8, 10, 9), hook=4, dy=.05, seg=11); sides(h, -1.1, 52, .25, .015, .10); bangs(h, FL, .29, vol=.09, flick=.01, hook=3, fork=1); bangs(h, [(-24, -24, .17), (-6, -6, .18), (10, 10, .18), (27, 27, .17)], .28, vol=.105, top=.18, flick=.01, fork=1)
def twin(h, wave=.09):
    h.cap(lens(.50, -.05, -.42), tone=1)
    for q in (-1, 1):
        to = np.array([q*.60, .46, .12]); line = [(0, .67, -.42), (0, .69, -.24), (0, .70, -.06), (0, .69, .14), (0, .67, .34), (0, .60, .52), (0, .44, .64), (0, .26, .665), (0, .08, .665), (0, -.10, .665), (0, -.28, .665)]+[(q*.655*math.sin(b), -.30+.06*k, .655*math.cos(b)) for k, b in enumerate((.35, .7, 1.05))]
        for c in line:
            c = np.array(c); c[0] -= q*.06; P = []
            for t in np.linspace(0, 1, 9):
                x = c*(1-t)+to*t; r = math.hypot(x[0], x[2]); k = max(0., x[1]-.40)/.30; lim = .68*max(.02, 1-min(1, k)**2.6)**.4; m = math.sin(pi*t)
                if x[1] > .52 and r < .56: x[1] = max(x[1], .69-.35*max(0, r-.42))+.05*m
                else: x[[0, 2]] *= max(1, (lim+.05*m)/max(r, .05))
                P.append(x)
            h.strand(P, .25, 2, root=.9, peak=.4, taper=.45, seg=10)
        tail(h, [(q*.60, .46, .12), (q*.86, .66, .14), (q*1.06, .30, .12), (q*.98, -.35, .06), (q*1.10, -.90, .0), (q*1.0, -1.30, -.06)], .22, n=9, w=.26, inner=4, wave=wave, seg=14)
    bangs(h, FR, .26, root=(0, .05), vol=.09, top=.13, hook=6); sides(h, -.62, 57, .16, .05, .09)
def s9(h):      # ทวินเทลลอน
    twin(h); h.ahoge(0, .04, .2, 1)
    for q in (-1, 1): h.acc += [['e', q*(.66+.02*math.cos(i*pi/4)), .52+.13*math.sin(i*pi/4), .13-.13*math.cos(i*pi/4), .10, .11, .11, 'F1E6CE', 0, 0, 0] for i in range(8)]
def s12(h):     # บ๊อบปลายงอน
    h.cap(lens(.50, -.1, -.5)); body(h, lens(-.35, -.48, -.62), lens(-.1, -.24, -.36), lens(.12, .02, -.04), vol=.13, w=.38, flick=.24, up=.12, dy=.05, hook=7); bangs(h, FR, .27, vol=.10, flick=.06, up=.02, sway=5, hook=6); sides(h, -.45, 55, .26, .0, .12)
def s13(h): s2(h)
def s14(h): h.cap(lens(.50, -.05, -.38)); body(h, lens(-.1, -.26, -.50), lens(.05, -.12, -.24), lens(.2, .08, .06)); curtain(h); bun(h, (0, .98, .12), .23)
def s15(h):     # ยาวสไลซ์ มวยคู่
    s7(h)
    for q in (-1, 1): bun(h, (q*.40, .90, .12), .22, 6)
def s16(h): twin(h, .07)
def s17(h): s10(h)
def s18(h): s4(h)
def short(h, fade, under, mid, crown, **k):      # ข้างไถ บนยาว
    h.fade = fade; h.cap(lens(.50, .30, .22), tone=1); body(h, under, mid, crown, **{**dict(vol=.09, w=.30, flick=.10, up=.04, n=(13, 12, 11), dy=.05), **k})
def s19(h): short(h, (-.12, .2, -.5, -.1), lens(.12, .04, -.12), lens(.2, .14, .06), lens(.3, .26, .22), flick=.12); bangs(h, [(-52, -44, .02), (-34, -26, .12), (-17, -8, .04), (0, 10, .14), (17, 28, .04), (34, 44, .12), (52, 60, .0)], .26, vol=.10, flick=.07, sway=8, hook=6); bangs(h, [(-20, -10, .25), (8, 20, .24), (30, 42, .26)], .24, vol=.12, top=.2, flick=.07)
def s20(h): short(h, (-.25, .1, -.42, -.08), lens(.22, .16, .06), lens(.3, .22, .14), lens(.36, .3, .26), vol=.12, w=.34, flick=.09); curtain(h, (.04, .08, .14, .22, .33), .31, .15, .09)
def s21(h): short(h, (-.22, .14, -.62, -.4), lens(.16, .04, -.2), lens(.24, .14, .0), lens(.32, .26, .18), flick=.13); h.ring(122, 238, 8, -.72, .30, tone=2, fork=1, vol=.04, top=.06, flick=.12, up=.04, dy=.1); bangs(h, [(a, b, y+.12) for a, b, y in FR], .25, vol=.10, flick=.07, sway=5, hook=5)
def s22(h): short(h, (-.1, .22, -.3, .1), lens(.24, .16, .1), lens(.32, .26, .2), lens(.42, .38, .34), w=.27, flick=.12, up=.07, dy=.07, n=(15, 14, 13)); bangs(h, [(-46, -36, .20), (-30, -20, .28), (-14, -4, .21), (2, 12, .29), (18, 28, .21), (34, 44, .28), (50, 58, .18)], .25, vol=.11, flick=.09, up=.05, hook=8); bangs(h, [(-24, -12, .38), (0, 12, .37), (22, 34, .38)], .25, vol=.12, top=.2, flick=.09, up=.05)
def up(h, hgt, y1, n=6, w=.36, lean=.0):      # หน้าปัดเสยขึ้นไปหลัง ปลายแตกช่อ
    for j in range(4):
        for x in np.linspace(-.48, .48, n+1-(j % 2)):
            x += h.u(-.03, .03); z = -.61+.15*j; g = hgt*h.u(.86, 1.12)*(1-.10*j)*(1-.35*x*x/.23); l = h.u(.62, .95); lx = lean+h.u(-.05, .09)
            P = [(x*.94, .43+.09*j, z), (x*1.05, .62+g*.40, z-.09+.05*j), (x*1.10+lx*.3, .70+g*.95, z+.04), (x*1.10+lx*.7, .72+g*.98, z+.30*l+.08), (x*1.05+lx*1.3, .72+g*.45, z+.78*l)]; N = lambda P: unit(np.c_[P[:, 0]*.6, np.clip(P[:, 1]-.42, .03, 1)*2.2, np.minimum(P[:, 2]+.25, .3)])
            h.strand(P, w, 3 if j else 2, root=.6, peak=.42, seg=11, hump=.26, wrap=.8, N=N); Q = [np.array(c)+[(.10 if x < 0 else -.02)+.05*i, .015, .02*i] for i, c in enumerate(P)]; h.strand(Q, w*.5, 3, root=.4, seg=9, hump=.3, wrap=.8, N=N) if j % 2 == 0 else None
def s23(h): short(h, (-.02, .24, -.5, -.02), lens(.3, .14, -.05), lens(.34, .24, .1), lens(.44, .36, .28), vol=.08, flick=.08, face=74); up(h, .26, 0, lean=.10)
def s24(h): short(h, (.0, .3, -.12, .22), lens(.32, .26, .2), lens(.4, .34, .3), lens(.46, .44, .42), w=.27, flick=.11, up=.08, dy=.06, n=(15, 14, 13)); bangs(h, [(-48, -42, .30), (-32, -28, .37), (-16, -12, .31), (0, 4, .38), (16, 20, .31), (32, 36, .37), (48, 54, .30)], .25, vol=.11, flick=.11, up=.08, hook=6)
def s25(h): short(h, (-.12, .28, -.3, .16), lens(.36, .3, .2), lens(.42, .36, .3), lens(.48, .44, .4), vol=.05, w=.27, flick=.05, up=.03, dy=.04, n=(15, 14, 13)); bangs(h, [(-48, -44, .38), (-32, -29, .41), (-16, -14, .42), (0, 2, .43), (16, 18, .42), (32, 34, .41), (48, 52, .38)], .25, vol=.055, top=.13, flick=.05, up=.03, hook=5, fork=1)
def s26(h): s24(h)
def s27(h):     # ฟูแสกกลางปลายสะบัด
    h.cap(lens(.50, -.05, -.38)); body(h, lens(-.1, -.26, -.48), lens(.04, -.12, -.22), lens(.2, .1, .08), vol=.14, flick=.18, up=.10, dy=.09); curtain(h, (-.12, -.04, .04, .14, .26), .29, .14, .17); h.ahoge(0, .04, .24, 1); h.ahoge(-.02, .05, .2, -1)
def s28(h):     # ฟูซอยหน้าม้า
    h.cap(lens(.50, -.05, -.38)); body(h, lens(-.1, -.28, -.50), lens(.03, -.12, -.24), lens(.2, .1, .06), vol=.14, w=.33, flick=.13, up=.05, dy=.09); bangs(h, [(-52, -54, -.18), (-38, -39, -.02), (-25, -25, .08), (-12, -12, .0), (1, 2, .09), (14, 16, .0), (27, 29, .08), (40, 43, -.02), (54, 58, -.18)], .23, vol=.11, flick=.05, sway=5, hook=5); h.ahoge(0, .04, .24, 1); h.ahoge(-.02, .05, .2, -1)
def s29(h):     # ฟูปัดข้างหน้าม้วน
    h.cap(lens(.50, -.05, -.38)); body(h, lens(-.1, -.28, -.50), lens(.03, -.12, -.24), lens(.2, .08, .06), vol=.14, w=.35, flick=.14, up=.05, dy=.08); sweepb(h, -1, (-.26, -.16, -.06, .02, .1, .2), vol=.15, flick=.10); h.ahoge(0, .04, .22, 1)
def s30(h):     # ฟูกลมปอยหยิก
    h.cap(lens(.50, -.05, -.38)); body(h, lens(-.1, -.26, -.46), lens(.03, -.1, -.22), lens(.2, .1, .06), vol=.15, w=.32, flick=.12, up=.08, dy=.09, hook=24)
    for i, (a, y) in enumerate(((-54, -.12), (-36, .06), (-19, -.02), (-2, .08), (15, -.02), (32, .06), (52, -.12))): q = (-1, 1)[i % 2]; h.lock((0, -.02), a, a, y, .25, vol=.12, top=.17, flick=.08, up=.05, tone=3, hook=q*26, sway=-q*10)
    bangs(h, [(-26, -28, .22), (-6, -4, .24), (14, 18, .23), (32, 38, .22)], .25, vol=.14, top=.2, flick=.08, hook=-16); h.ahoge(0, .04, .24, 1); h.ahoge(-.02, .05, .2, -1)
def d3(h):      # ปัดข้างปิดตา
    h.cap(lens(.50, -.05, -.42)); body(h, lens(-.1, -.3, -.56), lens(.0, -.16, -.30), lens(.2, .04, .02), vol=.12, w=.38, flick=.07, up=.02, hook=8); sweepb(h, -1, flick=.05)
def d4(h):      # วูล์ฟคัตท้ายยาว
    h.cap(lens(.50, -.05, -.5)); h.ring(104, 256, 10, lens(0, -.9, -1.35), .35, tone=1, fork=1, vol=.05, top=.06, flick=.10, seg=13, dy=.12); body(h, lens(-.1, -.32, -.62), lens(.04, -.1, -.24), lens(.2, .14, .1), vol=.14, w=.34, flick=.20, up=.08, dy=.1); bangs(h, [(a, b, y-.03) for a, b, y in FR], .26, vol=.11, flick=.07, sway=7, hook=6); bangs(h, [(-24, -20, .2), (4, 10, .19), (28, 38, .21)], .24, vol=.13, top=.2, flick=.07)
def d5(h):      # มวยครึ่งหัวขุนศึก
    h.cap(lens(.47, .0, -.5)); h.ring(86, 274, 12, lens(0, -.95, -1.25), .38, tone=1, fork=1, vol=.05, top=.05, flick=.05, seg=12, wave=.02, dy=.08, hook=5); h.ring(98, 262, 9, lens(0, -.6, -.8), .38, tone=2, fork=1, vol=.09, top=.05, flick=.07, seg=11, wave=.02, hook=6); comb(h, (0, .72, .22), 18, y=lens(.47, .08, .06), w=.30, tone=3); bun(h, (0, .95, .24), .25, 10)
    for q in (-1, 1): h.lock((q*.1, -.1), q*50, q*58, -.62, .19, vol=.08, top=.07, flick=.05, tone=3, hook=q*8, seg=12, fork=1)
def d6(h):      # หางม้านักดาบ
    h.cap(lens(.50, -.02, -.42), tone=1); comb(h, (0, .72, .42), 20); tail(h, [(0, .70, .42), (.02, 1.0, .66), (.04, .76, 1.0), (.12, .1, 1.12), (-.05, -.5, .98), (.0, -.95, 1.0), (.18, -1.2, 1.14)], .25, wave=.04, w=.26); bangs(h, [(-52, -54, -.18), (-35, -37, .10), (-18, -18, .15), (-2, 0, .08), (14, 18, .16), (31, 36, .10), (50, 56, -.18)], .24, root=(0, .08), vol=.08, top=.12, flick=.05, sway=6, hook=6); sides(h, -.42, 63, .15, .03, .08, (0, .05))
def d7(h):      # มหาดไทยใหม่
    h.fade = (.02, .16, -.34, -.2); h.cap(lens(.47, .30, .22), tone=1); h.ring(40, 320, 17, lens(.40, .36, .30), .27, tone=1, fork=1, vol=.035, top=.08, flick=.03, up=.0, dy=.03, seg=8)
    for j in range(5):
        z = .48-.19*j
        for x in np.linspace(-.41, .41, 7-(j % 2)): x += h.u(-.03, .02); k = 1-.10*abs(j-2); h.strand([(x*.92, .62, z+.16), (x*k, .74, z+.02), (x*k+.04, .785+.012*j, z-.17), (x*k+.10, .76+.012*j, z-.34), (x*k+.15, .655-.012*j, z-.45)], .36, 3 if j else 2, root=.6, peak=.45, seg=10, wrap=.9, hump=.24, N=lambda P: unit(np.c_[P[:, 0]*.7, np.full(len(P), 1.), np.clip(P[:, 2]+.30, -1, 0)*1.5]))
def d8(h):      # จุกมาลัย
    for i in range(16): r = 2*pi*i/16; h.strand([(math.sin(r)*k, y, -math.cos(r)*k) for k, y in ((.44, .635), (.37, .70), (.24, .77), (.13, .88))], .20, 2, root=.9, peak=.4, taper=.4, seg=7, N=lambda P, r=r: np.tile([math.sin(r)*.5, .8, -math.cos(r)*.5], (len(P), 1)))
    bun(h, (0, 1.07, 0), .28, 11)
def d9(h):      # ยาวตรงปิ่นดอกไม้
    s8(h)
def d10(h):     # เปียข้างดอกจำปา
    h.cap(lens(.50, -.1, -.5)); body(h, lens(-.2, -.34, -.50), lens(-.05, -.2, -.30), lens(.12, .02, -.02), vol=.11, w=.40, flick=.01, up=.0, hook=-10, dy=.04); sweepb(h, -1, (-.36, -.24, -.12, -.02, .08, .18), vol=.12, flick=.05); h.lock((.1, -.05), 56, 60, -.42, .30, vol=.10, flick=.0, tone=2); h.lock((.1, .1), 82, 66, -.42, .32, vol=.08, flick=.02, tone=2)
    braid(h, [(.62, -.34, -.34), (.66, -.62, -.52), (.62, -1.0, -.66), (.58, -1.5, -.68)])
def d11(h):     # บ๊อบหน้าม้า
    h.cap(lens(.50, -.1, -.5)); body(h, lens(-.40, -.46, -.56), lens(-.12, -.22, -.30), lens(.1, .02, -.04), vol=.15, w=.43, flick=.0, up=.0, dy=.03, hook=5, curl=.09); bangs(h, FL, .31, vol=.11, flick=.0, curl=.01, hook=3, fork=1); bangs(h, [(-25, -25, .15), (-7, -7, .17), (10, 10, .17), (28, 28, .15)], .31, vol=.13, top=.19, flick=.0, fork=1); sides(h, -.46, 54, .30, .0, .13, hook=-5)
def d12(h):     # หยิกฟูผ้าคาด
    h.cap(lens(.46, .0, -.45), tone=0); M = 135
    for i in range(M):
        a = i*2.39996; y = 1-(i+.5)/M*1.55; q = math.sqrt(max(0, 1-y*y)); d = np.array([math.sin(a)*q, y, -math.cos(a)*q]); f = -d[2]/(q+1e-6)
        if y < (.42 if f > .5 else -.05 if f > 0 else -.5): continue
        p = d*np.array([.70, .72, .70])*(1+.08*h.u(-1, 1)); t = unit(np.cross(d, [.2, 1, .1])); b = np.cross(d, t); s0 = h.u(0, 6); u = np.linspace(0, 1, 9); an = s0+u*5.2*h.r.choice((-1, 1)); rr = .13*(1-.55*u); C = p+d*(.02+.09*u)[:, None]+t*(np.cos(an)*rr)[:, None]+b*(np.sin(an)*rr)[:, None]; h.strand(C, .215, h.r.choice((2, 3, 3)), root=.8, peak=.4, seg=8, wrap=.4, hump=.5, taper=.7, N=lambda P, d=d: np.tile(d, (len(P), 1)), soft=.25)
REC = {i: globals()['s%d' % i] for i in range(1, 31)}; REC.update({100+i: globals()['d%d' % i] for i in range(1, 13)})
KEEP = {13, 14, 15, 16, 17, 18, 26, 105, 106, 108, 109, 110, 111, 112}      # ทรงที่มีเครื่องประดับจากแบบเดิม
OUT = {13: 1.03, 16: 1.06, 17: 1.10, 26: .97, 109: 1.12, 110: 1.10, 111: 1.10}
def build(i):
    import soft; k = soft.modern(i) if i < 100 else soft.new(i-100); h = L(i*7+3); h.fade = None; REC[i](h); o = OUT.get(i, 1)
    if i in KEEP: h.acc += [[q[0], q[1]*(o if q[2] > -.35 else 1), q[2], q[3]*(o if q[2] > -.35 else 1), *([v*(o if abs(q[1])+abs(q[3]) < .1 and max(q[4], q[6]) > .9 else 1) for v in q[4:7]]), *q[7:]] for q in k['acc']]
    return h.out(k['col'], k['name'], h.fade)
if __name__ == '__main__':
    texture(os.path.join(_D, 'silk.png')); O = {}
    for i in [int(a) for a in sys.argv[2:]] or sorted(REC): O[i] = build(i); print(i, len(O[i]['f'])//3, end=' ')
    json.dump(O, open(sys.argv[1], 'w'))
