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
def d3(h):      # ปัดข้างปิดตา
    h.cap(lens(.50, -.05, -.38)); body(h, lens(-.1, -.3, -.52), lens(.0, -.14, -.26), lens(.2, .04, .04), vol=.12, w=.38, flick=.08, up=.03)
    bangs(h, [(58, 66, -.34), (44, 56, -.24), (28, 46, -.14), (10, 36, -.05), (-8, 24, .05), (-24, 8, .15), (-40, -8, .25)], .31, root=(-.22, -.12), vol=.13, sway=7, flick=.06); bangs(h, [(-60, -68, -.22), (-50, -58, .02), (-40, -52, .2)], .27, root=(-.24, -.08), vol=.1, flick=.06)
def s11(h):     # หางม้าสูงฟู
    h.cap(lens(.50, -.05, -.42), tone=1); to = (0, .74, .40); comb(h, to, 20); tail(h, [(0, .72, .40), (.02, 1.0, .64), (.05, .74, 1.0), (.16, .1, 1.12), (-.06, -.55, .96), (.02, -1.05, 1.02), (.26, -1.35, 1.24)], .27, wave=.05, w=.27)
    h.acc += [['e', .0+.09*math.cos(i*pi/4), .80+.10*math.sin(i*pi/4), .47-.06*math.sin(i*pi/4), .13, .13, .13, 'C8352B', 0, 0, 0] for i in range(8)]
    bangs(h, [(-50, -52, -.06), (-33, -36, .06), (-17, -17, .13), (-2, 0, .08), (13, 16, .14), (29, 33, .06), (46, 52, -.06)], .26, root=(0, .1), vol=.08, top=.12, hook=8)
    for q in (-1, 1): h.lock((0, .05), q*62, q*60, -.78, .15, vol=.08, top=.09, flick=.05, wave=.05, hook=q*14, seg=14, fork=1); h.lock((0, .1), q*56, q*66, -.15, .2, vol=.09, top=.1, flick=.05, hook=q*10)
    h.ahoge(.0, .06, .2, 1)
def d2(h):      # แสกกลางพริ้ว
    h.cap(lens(.50, -.05, -.42)); body(h, lens(-.2, -.36, -.62), lens(-.05, -.2, -.36), lens(.15, .0, -.04), vol=.13, w=.40, flick=.10, up=.03)
    for q in (-1, 1): bangs(h, [(q*64, q*72, -.36), (q*50, q*64, -.26), (q*34, q*56, -.14), (q*16, q*46, -.02), (q*1, q*36, .16)], .33, root=(0, -.16), vol=.14, sway=-q*6, flick=.10, hook=q*12)
REC = {11: s11, 102: d2, 1: s1, 3: s3, 7: s7, 10: s10, 101: d1, 103: d3}
def build(i):
    import soft; k = soft.modern(i) if i < 100 else soft.new(i-100); h = L(i*7+3); REC[i](h); return h.out(k['col'], k['name'], k.get('fade'))
if __name__ == '__main__':
    texture(os.path.join(_D, 'silk.png')); O = {}
    for i in [int(a) for a in sys.argv[2:]] or sorted(REC): O[i] = build(i); print(i, len(O[i]['f'])//3, end=' ')
    json.dump(O, open(sys.argv[1], 'w'))
