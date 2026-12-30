"""ทรงผมพริ้ว ปั้นใหม่ตั้งแต่โครง: ปอยใหญ่มน ไหลจากขวัญ โค้งไปทางเดียวกัน ปลายม้วน   python flow.py out.json [เลข ...]   1-30 ทันสมัย 101-112 ชุดใหม่ (เลขเดียวกับ soft.py)"""
from soft import *
from soft import _D
import soft, importlib.util as U
_s = U.spec_from_file_location('hair_v2', os.path.join(_D, 'hair.py')); HR = U.module_from_spec(_s); _s.loader.exec_module(HR); V = HR.V; cyl = HR.cyl; surf = HR.surf
sm = lambda x: np.clip(x, 0, 1)**2*(3-2*np.clip(x, 0, 1))
def shape(P):      # กระหม่อมกลม และผมยาวพาดนอกตัว ไม่จมไหล่
    P = np.array(P, float); h = np.hypot(P[:, 0], P[:, 2]); P[:, 1] += .20*np.maximum(0, 1-(h/.80)**2)*sm((P[:, 1]-.25)/.35)
    b = sm((-.25-P[:, 1])/.40); z = P[:, 2]; P[:, 2] = np.where(z >= .0, z+(np.maximum(z, .60+.10*np.clip(z, 0, 1))-z)*b, z+(np.minimum(z, -.60+.10*np.clip(z, -1, 0))-z)*b); return P
class Flow:
    def __init__(s, seed=1, **cap): s.k = Silk(seed, 0); s.r = random.Random(seed); s.acc = []; s.fade = None; cap is not None and s.cap(**{**dict(front=.42, side=.0, low=-.5), **cap})
    def cap(s, **k): h = HR.Hair(1); h.cap(**{**dict(r=(.648, .645), c=(0, .008, 0), q=6), **k}); s.k.shell(shape(h.P[0]*np.array([1.01, 1, 1.01])), h.N[0], h.F); s.k.U[-1][:] = (.45, .42)
    def raw(s, P, N, w, tone=None, sub=1, tip=1., root=.55, hump=.30, n=11, m=5, swell=.42):
        P, N = np.asarray(P, float), np.asarray(N, float); N = np.tile(N, (len(P), 1)) if N.ndim == 1 else N; P = shape(P); P, N, L = resample(P, N, n); c = P[n//2]; lift = np.hypot(c[0], c[2])-.62 if c[1] < .45 else c[1]-.62; tn = float(np.clip(.3+lift*2.4+s.r.uniform(-.10, .10), 0, 1)) if tone is None else tone
        s.k.ribbon(P, N, w, tn, hump, m, root, tip, swell)
        if sub:      # ปลายแยกเป็นปอยเล็กโค้งขนานกัน
            t = np.linspace(0, 1, n); g = unit(np.gradient(P, axis=0)); sd = np.cross(g, unit(N-(N*g).sum(1)[:, None]*g)); q = s.r.choice((-1, 1)); i = max(2, n//3); d = q*w*(.20+.42*np.maximum(0, t-.35)**1.2); k_ = s.r.uniform(.88, .97); e = t[i:]*k_*(n-1)+(1-k_)*(n-1)*0; j = np.minimum(e.astype(int), n-2); f = (e-j)[:, None]; Q = P+sd*d[:, None]+N*.012; Q = Q[j]*(1-f)+Q[j+1]*f; s.k.ribbon(Q, N[i:], w*.42, min(1, tn+.12), hump, 3, .35, tip, .4)
    def mass(s, a0, a1, n, L, w, vol=.10, curl=0., up=0., sweep=0., wave=0., wl=5., s0=.12, alt=.11, src=(0, 0), out=0., lift0=.0, turn=0., nn=None, jit=.25, **k):
        """ชั้นผม n ปอย มุม a0..a1: L = ความสูงปลาย, curl = ปลายงอนออก (ลบ = งุ้มเข้า), up = ปลายช้อนขึ้น, sweep = ปัดปลายไปหลัง, turn = หมุนวนทางเดียวกัน, wave = ลอน"""
        G = lambda x, *q: x(*q) if callable(x) else x
        st = (a1-a0)/n; grp = []
        while sum(grp) < n: grp.append(s.r.choice((2, 3, 3, 4)))
        own = [(g, sum(grp[:g])+(k_-1)/2) for g, k_ in enumerate(grp) for _ in range(k_)]; gl = [s.r.uniform(-1, 1) for _ in grp]; gs = [s.r.uniform(.65, 1.25) for _ in grp]
        for i in range(n):
            f = (i+.5)/n; g_, mid = own[i]; a = a0+(a1-a0)*f+s.r.uniform(-jit, jit)*abs(st)*.5; conv = (mid-i)*st*.62; A = math.radians(a); y1 = G(L, a)+alt*(.9*gl[g_]+.45*abs(i-mid))+s.r.uniform(-.015, .015); cu, uu, ss, vv, oo = (G(x, a) for x in (curl, up, sweep, vol, out)); rear = sm((bk(a)-.40)*2.2); cu, uu = cu*(1-(.85 if cu > 0 and s0 < .3 else .35 if cu > 0 else 0)*rear), uu*(1-(.95 if s0 < .3 else .5)*rear); S = 1.02+max(0, -y1)*.95 if y1 < 0 else math.atan2(.66, y1)/(pi/2); m = nn or int(np.clip(9+(S-1)*2.2, 9, 15)); P, N = [], []; lj = s.r.uniform(-.012, .012)
            for q in range(m):
                t = q/(m-1); u = s0+(S-s0)*t; b = A+math.radians(1.7*ss*gs[g_]*(math.tanh(2.6*math.sin(A))*(1-sm((bk(a)-.45)*2.4))+.35*sm((bk(a)-.45)*2.4)*math.sin(a*.05+1))*(t**2.4-.28*math.sin(pi*t))+conv*t**1.6+turn*t**1.5+wave*60*math.sin(t*wl+a*.045)*min(1, t*1.5)*.35); v = min(u, 1.02)*pi/2; r1 = 1-min(1, u); p, nn_ = surf((math.sin(b)*math.sin(v)+src[0]*r1, math.cos(v)+1e-4, -math.cos(b)*math.sin(v)+src[1]*r1)); y = p[1]
                dn = max(0, u-1.02)/.95; r = V(math.sin(b), 0, -math.cos(b)); lf = lift0+lj+vv*math.sin(pi*min(1, t*1.02)**.8)*(1 if u < 1 else 1)+.03*t; e = max(0, (t-.62)/.38); lf += cu*e**1.7*.42+oo*dn+wave*.35*math.cos(t*wl+a*.045)*min(1, t*1.5)
                p = p+nn_*max(.012, lf) if dn == 0 else p+r*max(.012 if y1 > -.6 or p[1]-dn > -.6 else -.05, lf); p = p-V(0, dn, 0)+V(0, uu*e**2*.4, 0); P.append(p); N.append(unit(nn_+V(0, .0, 0)) if dn == 0 else r)
            N = np.array(N); s.raw(P, N, w*s.r.uniform(.92, 1.08), n=m, **k)
    def bang(s, L, w=.3, lift=.13, y0=.63, src=(0, -.12), curl=.0, sw=None, **k):
        """หน้าม้า [(มุมโคน, มุมกลาง, มุมปลาย, สูงปลาย)] โค้งเหมือนตัว S แนบหน้าผาก"""
        for q in L:
            ar, am, at, y = q[:4]; W = q[4] if len(q) > 4 else w; T = np.linspace(0, 1, 6); P = [V(src[0]+math.sin(math.radians(ar))*.12, .68, src[1])]; N = [V(0, 1, 0)]
            for t in T: a = (1-t)**2*ar+2*t*(1-t)*am+t*t*at; a += 9*math.sin(2*pi*t)*(sw if sw is not None else 1 if at >= ar else -1); yy = y0+(y-y0)*t**1.25; p, nn_ = cyl(a, yy, .05+lift*math.sin(pi*min(1, .28+t*.72))**1.0+curl*max(0, t-.6)**2+.012*s.r.random()); P.append(p); N.append(nn_)
            s.raw(HR.spline(P, 13), HR.spline(N, 13), W, n=11, **k)
    def comb(s, to, n, w=.34, low=-.42, front=.45, lift=.06, still=True):      # หวีรวบไปจุดเดียว
        for i in range(n):
            a = -180+360*(i+.5)/n; c = math.cos(math.radians(a)); y = front if c > .4 else front+(low-front)*min(1, (.4-c)/1.0); p0, n0 = cyl(a, y, .012); T_ = np.array(to, float); C, N = [], []
            for j in range(9): t = j/8; p = p0*(1-t)+T_*t; m, nn_ = surf(p-V(0, .02, .01)); k = max(0, (t-.72)/.28); C.append((m+nn_*(.02+lift*math.sin(pi*min(1, t*1.1))))*(1-k)+T_*k); N.append(nn_)
            s.raw(C, N, w, sub=0, root=.85, tip=1.6, swell=.3)
    def tail(s, P, r, n, w, wave=0., curl=.0, twist=.5, seg=15, wl=6., spread=1.):      # ช่อผม พองกลาง ปลายม้วนรวมกัน
        Q = HR.spline(P, seg); g = unit(np.gradient(Q, axis=0)); X = unit(np.array([np.cross(V(1, 0, .01), q) for q in g])); Y = np.cross(g, X)
        for ring_, (rr, m) in enumerate(((1., n), (.5, max(3, n//2)))):
            for i in range(m):
                a = 2*pi*(i+.5*ring_)/m; C, N = [], []; Lk = 1-.12*(i % 3)/2-.05*ring_
                for j in range(seg):
                    t = j/(seg-1)*Lk; u = t*(seg-1); q = min(int(u), seg-2); f = u-q; c = Q[q]*(1-f)+Q[q+1]*f; b = a+twist*t*2; d = X[q]*math.cos(b)+Y[q]*math.sin(b); R = r*rr*(.42+.58*math.sin(pi*min(1, t*1.15+.12)**.75)*spread)*(1-.35*t); C.append(c+d*R+X[q]*wave*math.sin(t*wl+a*.4)*min(1, t*2)*r+d*curl*max(0, t-.75)**2*4*r); N.append(d)
                s.raw(C, N, w*s.r.uniform(.92, 1.08), sub=1 if ring_ == 0 else 0, n=seg, swell=.45, root=.5)
    def bun(s, c, r, n=9): h = HR.Hair(2); o = []; h.clump = lambda P, N, w, **k: o.append((P, N, w)); h.bun(c, r, n); [s.raw(P, N, w*1.1, sub=0, tone=.6, tip=1.6, root=.5) for P, N, w in o]
    def braid(s, P, r, n): h = HR.Hair(2); o = []; h.clump = lambda P, N, w, **k: o.append((HR.spline(P, 9), np.tile(N, (9, 1)), w)); h.braid(P, r, n); [s.raw(P_, N, w, sub=0, tone=.6, tip=1.2, hump=.4, n=8) for P_, N, w in o]
    def lay(s, pts, w, src=None, **k):
        q = [cyl(*p) for p in pts]; P = [p for p, _ in q]; N = [n for _, n in q]
        if src: P, N = [V(src[0], .68, src[1])]+P, [V(0, 1, 0)]+N
        s.raw(HR.spline(P, 13), HR.spline(N, 13), w, **k)
    def ahoge(s, k=2, h=.26): 
        for i in range(k): d = (1, -1, .6)[i]; H = h*(1-.25*i); s.raw(HR.spline([(0, .68, .06), (d*.03, .70+H*.7, .05), (d*.13, .72+H, .0), (d*.27, .70+H*.86, -.05), (d*.33, .70+H*.55, -.07)], 11), HR.spline([(-d, .2, -.3), (-d*.8, .6, -.3), (-d*.1, 1, -.3), (d*.6, .8, -.3), (d, .4, -.3)], 11), .11, sub=0, tone=.8, hump=.45)
    def crop(s, n, dirf, L, w, lift=.05, lim=(.4, .15, -.1), curl=.05, top=.0, hold=.12):      # ผมสั้น ปอยเรียงซ้อนไปทางเดียวกัน ไล่จากล่างขึ้นบน
        S = []; i = 0
        while len(S) < n and i < n*9:
            i += 1; a = (i*.618034) % 1*2*pi; y = 1-((i*.7548777) % 1)*1.3; rr = math.sqrt(max(0, 1-y*y)) if y > 0 else 1; p, _ = surf((math.sin(a)*rr, y, -math.cos(a)*rr)); c = -math.cos(a); l = lim[0] if c < -.45 else lim[1] if c < .35 else lim[2]
            if p[1] > l: S.append((p[1], p, l))
        for y, p, l in sorted(S, key=lambda q: q[0]):
            ln = L*s.r.uniform(.9, 1.1)*min(1, .55+(y-l)*1.4); C, N = [], []
            for j in range(9): t = j/8; m, nn_ = surf(p-V(0, .02, .01)); C.append(m+nn_*(.015+lift*math.sin(pi*(.1+.75*t))+curl*t**2+top*max(0, y-.3)*math.sin(pi*(.15+.7*t)))); N.append(nn_); g = V(*dirf(m)); g = unit(g-nn_*(g@nn_)); p = m+(g+np.cross(nn_, g)*hold*math.sin(t*3+p[0]*4))*ln/8
            s.raw(C, N, w*s.r.uniform(.92, 1.1), sub=0, n=8, m=4, root=.5, tip=1.0, swell=.45)
    def out(s, col, name): return dict(s.k.mesh(), acc=s.acc, col=col, fade=s.fade, name=name)
bk = lambda a: .5-.5*math.cos(math.radians(a))      # 0 หน้า 1 หลัง
def lens(front, side, back): return lambda a: (front+(side-front)*sm(bk(a)*2) if bk(a) < .5 else side+(back-side)*sm(bk(a)*2-1))
def fluffy(h, L=(-.05, -.26, -.36), vol=.16, curl=.45, sweep=16, w=.36, up=.3, n=17):      # ฐานผมฟูสามชั้น
    h.mass(66, 294, n, lens(*L), w, vol*.55, -.1, 0, sweep*.6, s0=.4); h.mass(52, 308, n, lens(L[0]+.12, L[1]+.20, L[2]+.26), w*1.05, vol*.9, curl*.8, up*.6, sweep, s0=.2); h.mass(40, 320, n-3, lens(.3, .22, .12), w*1.15, vol*1.05, curl*.45, up*.3, sweep*.9, s0=.05)
def part(h, y=(.32, .16, .0, -.14, -.28), w=.32, lift=.13, x=0., src=0.):      # แสกแล้วม้วนออกข้าง
    for q in (-1, 1):
        h.bang([(q*(3+10*i), q*(20+18*i), q*(34+20*i), .40-.06*i) for i in range(4)], .36, .015, src=(src+q*.02, -.05), tone=.45, sub=0); n = len(y)
        for i in reversed(range(n)): h.bang([(q*(3+8*i), q*(25+17*i), q*(27+15*i)+x, y[i]+(.0 if q < 0 else .03))], w, lift*(.45+.55*min(1, i/2)), src=(src+q*.02, -.2), curl=.45, sw=q*min(1, i/3))
def fringe(h, Y, w=.30, lift=.14, drift=10, curl=.15): n = len(Y); h.bang([((i-(n-1)/2)*98/n, (i-(n-1)/2)*108/n-drift*.8, (i-(n-1)/2)*112/n+drift, y) for i, y in enumerate(Y)], w, lift, curl=curl, sw=min(1, drift/10))
def longh(h, L=-1.75, w=.38, vol=.10, curl=.25, wave=0., n=16, sweep=8, out=0., up=.1): h.mass(74, 286, n, lens(L+.45, L+.2, L), w, vol*.5, curl*.6, up, sweep*.5, wave*.8, s0=.45, out=out); h.mass(62, 298, n, lens(L+.7, L+.5, L+.35), w*1.05, vol, curl, up, sweep, wave, s0=.2, out=out); h.mass(50, 310, n-4, lens(-.25, -.3, -.4), w*1.1, vol*1.3, curl*1.3, up, sweep*1.3, wave*.6, s0=.05)
def locks(h, y=-.95, w=.24, wave=0., a=(56, 70), curl=.25): [h.lay([(q*(a_-26), .62, .07), (q*(a_-6), .38, .15), (q*(a_+2), .0, .10), (q*(a_-5+wave*40), y*.45, .09), (q*(a_+3-wave*30), y*.8, .10), (q*(a_-9), y+.14*i, .10+curl*.3)], w, src=(q*.08, -.12)) for q in (-1, 1) for i, a_ in enumerate(a)]
F7 = (.02, .16, .24, .14, .22, .12, -.02)
def r1(h): fluffy(h); part(h); h.ahoge()
def r2(h): h.mass(100, 260, 11, lens(-1.0, -1.0, -1.25), .34, .04, .5, .25, 14, s0=.7, out=.06); fluffy(h, (-.1, -.36, -.45), .17, .6, 18); fringe(h, (-.16, .08, .18, .10, .2, .06, -.2)); 
def r3(h): fluffy(h, (-.02, -.22, -.32), .20, .75, 22, .34, .55, 18); fringe(h, (-.02, .20, .10, .24, .12, .22, -.04), drift=16, curl=.35, lift=.18); h.ahoge(3)
def r4(h): fluffy(h, (.05, -.12, -.25), .16, .5, 14, .32, .4, 17); fringe(h, (.12, .24, .18, .28, .2, .26, .1), .28); h.ahoge(1)
def r5(h): fluffy(h, (-.1, -.3, -.42), .15, -.25, 10, .40, 0, 15); part(h, (.34, .2, .04, -.12, -.24), .38, .15, src=-.03); 
def r6(h): h.mass(50, 310, 17, lens(-.05, -.2, -.35), .38, .10, -.35, 0, 0, s0=.3); h.mass(40, 320, 16, lens(.1, .0, -.1), .42, .17, -.35, 0, 0, s0=.05); fringe(h, (.02, .10, .13, .14, .13, .10, .02), .32, .15, 0, -.1); h.ahoge(1)
def r7(h): longh(h, -1.7, curl=.5, sweep=16, up=.3, wave=.12); locks(h, -1.15, .25, .12); fringe(h, (-.06, .14, .2, .16, .2, .1, -.1)); h.ahoge(2)
def r8(h): longh(h, -1.85, .40, .08, .05, 0, 16, 3); locks(h, -1.0, .24, 0, (58, 74), 0); fringe(h, (.02, .12, .14, .15, .14, .12, .02), .29, .11, 3, 0)
def twin(h, y=-1.2): 
    h.comb((.5, .5, .18), 1) if 0 else None; h.mass(60, 300, 17, lens(-.12, -.2, -.35), .38, .08, -.2, 0, 0, s0=.05); fringe(h, (-.1, .12, .2, .15, .2, .1, -.12))
    for q in (-1, 1): h.tail([(q*.56, .5, .12), (q*.92, .66, .12), (q*1.12, .25, .08), (q*1.04, -.35, .0), (q*1.14, y+.25, -.1), (q*1.36, y, -.16)], .24, 7, .32, .5, .6); h.acc.append(['c', q*.66, .56, .12, .16, .32, .32, 'E8B23A', 0, 0, 90]); 
def r9(h): twin(h); h.ahoge(1)
def r10(h): longh(h, -1.7, .40, .13, .3, .42, 15, 8, .05); locks(h, -1.15, .28, .30); part(h, (.36, .18, .0, -.16, -.3), .36, .14, src=-.08)
def pony(h, y=-1.35, wave=.35): h.comb((0, .62, .5), 17); h.tail([(0, .62, .5), (0, .98, .82), (0, .72, 1.2), (.03, -.1, 1.22), (0, y+.35, 1.02), (.12, y, 1.2)], .25, 8, .36, wave, .5)
def r11(h): pony(h); fringe(h, (-.08, .16, .22, .15, .22, .1, -.12)); locks(h, -.75, .16, .1, (58,)); [h.put('e', (math.sin(a)*.17, .70+math.cos(a)*.13, .60-math.cos(a)*.10), (.12,)*3, 'C23A34') for a in np.arange(0, 6.2, .57)]; h.ahoge(1)
def r12(h): h.mass(58, 302, 17, lens(-.4, -.5, -.62), .38, .08, .85, .5, 6, s0=.35); h.mass(46, 314, 15, lens(-.05, -.12, -.25), .42, .15, .6, .3, 8, s0=.05); fringe(h, (-.18, .06, .16, .14, .18, .1, -.1), drift=16)
def r19(h): h.fade = (-.12, .2, -.5, -.1); h.mass(60, 300, 17, lens(.12, .02, -.12), .28, .07, .1, 0, 12, s0=.3); h.mass(40, 320, 16, lens(.24, .2, .14), .33, .15, .4, .25, 18, s0=.05); fringe(h, (.10, .2, .12, .22, .12, .2, .08), .28, .15, 14)
def r20(h): h.fade = (-.25, .1, -.42, -.08); h.mass(70, 290, 13, lens(.3, .25, .15), .34, .10, .1, 0, 10, s0=.05); part(h, (.36, .22, .12, .08), .36, .20)
def r21(h): h.fade = (-.22, .14, -.62, -.4); h.mass(125, 235, 9, -.75, .30, .04, .5, .3, 16, s0=.6); h.mass(60, 300, 15, lens(.2, .1, -.1), .32, .12, .35, .2, 16, s0=.1); fringe(h, (.16, .26, .2, .28, .2, .26, .14), .28, .14, 12)
fw = lambda p: (p[0]*.9, -.45 if p[1] < .42 else 0, -1) if p[2] < .3 else (p[0]*.8, -.9, .5)
def r22(h): h.fade = (-.1, .22, -.3, .1); h.mass(62, 298, 15, lens(.2, .2, .08), .30, .07, .15, 0, 14, s0=.3); h.mass(48, 312, 14, lens(.36, .34, .3), .34, .13, .3, .15, 18, s0=.05); fringe(h, (.26, .34, .28, .36, .3, .34, .26), .28, .17, 16, .5)
def r23(h): h.fade = (-.02, .24, -.5, -.02); h.mass(75, 285, 13, lens(.2, .12, -.1), .34, .10, .2, .1, 14, s0=.05); [h.raw(HR.spline([(x, .46+.02*j, -.60+.12*j), (x*1.08, .72+.03*j, -.72+.14*j), (x*1.14+.04, .93-.03*j, -.52+.16*j), (x*1.16+.10, .92-.02*j, -.16+.16*j), (x*1.12+.16, .76, .16+.14*j)], 13), HR.spline([(x*.2, .2, -1), (x*.3, .5, -.9), (x*.3, 1, -.3), (x*.3, 1, .2), (x*.3, .9, .5)], 13), .33, hump=.34) for j in range(2) for x in np.linspace(-.46, .46, 6-j)]
def r24(h): h.fade = (.0, .3, -.12, .22); h.mass(62, 298, 16, lens(.3, .3, .24), .27, .06, .2, .1, 14, s0=.25); h.mass(48, 312, 15, lens(.42, .42, .42), .30, .10, .35, .2, 18, s0=.05); fringe(h, (.38, .44, .36, .46, .38, .44, .38), .26, .15, 18, .7)
def r25(h): h.fade = (-.12, .28, -.3, .16); h.mass(60, 300, 17, lens(.34, .3, .2), .27, .025, 0, 0, 8, s0=.05, alt=.04); fringe(h, (.38, .42, .43, .44, .43, .42, .38), .26, .05, 6, .1)
def r27(h): fluffy(h, (-.05, -.28, -.45), .19, .7, 20, .35, .5); part(h, (.24, .10, -.02, .02), .32, .20); h.ahoge(3)
def r28(h): fluffy(h, (-.02, -.3, -.46), .18, .45, 18, .33, .3, 18); fringe(h, (-.06, .06, .16, .08, .2, .10, .16, .04, -.08), .26, .17, 14, .25); h.ahoge(2)
def r29(h): fluffy(h, (-.05, -.32, -.5), .19, .55, 18); h.bang([(34-12*i, 6-16*i, -26-13*i, (.34, .22, .10, .0, -.1, -.2)[i]) for i in range(6)], .36, .20, src=(.14, -.2), curl=.35); h.bang([(38+12*i, 52+10*i, 60+13*i, (.26, .06, -.14)[i]) for i in range(3)], .32, .16, src=(.16, -.16), curl=.3); h.ahoge(1)
def r30(h): fluffy(h, (-.05, -.3, -.48), .19, .8, 24, .33, .6, 18); [h.bang([(x, x-16*q, x+22*q, y)], .26, .20, curl=.45) for x, y, q in ((-52, -.02, 1), (-34, .14, -1), (-16, .06, 1), (2, .16, -1), (20, .06, 1), (38, .14, -1), (56, -.02, 1))]; h.ahoge(2)
def fl(h, *a): HR.flower(h, *a)
Flow.put = lambda s, k, c, z, col, r=(0, 0, 0): s.acc.append([k, *map(float, c), *map(float, z), col, *map(float, r)])
def n1(h): fluffy(h, (-.05, -.30, -.40), .18, .85, 24, .35, .55, 17); fringe(h, (-.16, .10, .2, .08, .22, .06, -.18), .31, .17, 16, .35); h.ahoge(2, .22)
def n2(h): h.mass(66, 294, 15, lens(-.35, -.5, -.58), .40, .07, -.2, 0, 8, s0=.35); h.mass(58, 302, 13, lens(-.05, -.15, -.2), .44, .15, .3, .1, 14, s0=.05); part(h, (.28, .1, -.08, -.24, -.4), .38, .15, src=0)
def n3(h): h.mass(70, 290, 15, lens(-.2, -.4, -.55), .38, .07, .2, .1, 12, s0=.35); h.mass(60, 300, 13, lens(.05, -.05, -.18), .42, .16, .45, .3, 18, s0=.05); h.bang([(40-13*i, 12-17*i, -20-13*i, (.18, .06, -.05, -.16, -.27, -.38)[i]) for i in range(6)], .40, .19, src=(.18, -.2), curl=.25); h.bang([(42+14*i, 56+12*i, 62+14*i, (.22, -.02, -.24)[i]) for i in range(3)], .34, .15, src=(.2, -.14), curl=.3)
def n4(h): h.mass(106, 254, 11, -1.15, .34, .04, .6, .35, 18, s0=.6, out=.05); fluffy(h, (-.12, -.36, -.42), .18, .9, 26, .35, .55, 17); fringe(h, (-.24, .04, .16, .06, .2, .04, -.26), .31, .17, 16, .35)
def n5(h): h.mass(78, 282, 15, lens(-.9, -1.1, -1.35), .38, .05, .3, .2, 12, .10, s0=.4); h.comb((0, .70, .2), 13, .36, .1, .46, .08); h.bun((0, .93, .22), .25); HR.loop(h, .73, .19, .08, HR.GOLD, c=(0, 0, .22), n=14); h.put('b', (0, .93, .22), (.8, .055, .055), HR.GOLD, (0, 20, 8)); h.put('e', (.375, .98, .09), (.12,)*3, HR.RED); locks(h, -.7, .19, .12, (54,))
def n6(h): pony(h, -1.25, .3); h.put('c', (0, .70, .57), (.40, .2, .40), HR.RED, (52, 0, 0)); h.put('c', (0, .70, .57), (.43, .06, .43), HR.GOLD, (52, 0, 0)); fringe(h, (-.14, .16, .22, .14, .22, .12, -.18), .28, .14, 14, .25); locks(h, -.5, .15, .1, (60,))
def n9(h): longh(h, -1.85, .40, .08, .2, .08, 16, 8, 0, .15); locks(h, -1.05, .25, .08, (58,)); fringe(h, (.02, .12, .15, .16, .15, .12, .0), .29, .12, 6, .05)
def n10(h): h.mass(80, 280, 13, lens(-.3, -.4, -.48), .40, .06, -.35, 0, -10, s0=.3, turn=24); h.mass(70, 290, 11, lens(-.1, -.15, -.2), .42, .13, -.3, 0, 0, s0=.05, turn=30); h.bang([(36-13*i, 8-16*i, -26-13*i, (.26, .14, .02, -.12, -.28)[i]) for i in range(5)], .38, .17, src=(.16, -.2), curl=.2); h.bang([(40+16*i, 58+10*i, 62+6*i, (.1, -.2, -.42)[i]) for i in range(3)], .34, .14, src=(.18, -.14)); h.braid([(.6, -.36, -.3), (.64, -.7, -.52), (.56, -1.1, -.66), (.56, -1.55, -.64)], .18, 6)
def n11(h): h.mass(52, 308, 17, lens(-.45, -.52, -.58), .42, .10, -.55, 0, 0, s0=.3); h.mass(44, 316, 15, lens(-.1, -.15, -.2), .46, .18, -.4, 0, 0, s0=.05); fringe(h, (-.06, .06, .10, .11, .10, .06, -.06), .32, .14, 4, -.05)
REC = {1: r1, 2: r2, 3: r3, 4: r4, 5: r5, 6: r6, 7: r7, 8: r8, 9: r9, 10: r10, 11: r11, 12: r12, 13: r2, 14: r1, 15: r7, 16: r9, 17: r10, 18: r4, 19: r19, 20: r20, 21: r21, 22: r22, 23: r23, 24: r24, 25: r25, 26: r24, 27: r27, 28: r28, 29: r29, 30: r30, 101: n1, 102: n2, 103: n3, 104: n4, 105: n5, 106: n6, 109: n9, 110: n10, 111: n11}
def build(i):
    if i not in REC:      # มหาดไทย จุก หยิก ใช้ก้อนเดิม แต่ใช้ลายเดียวกัน
        m = HR.ALL[i-101][1]().mesh(); c = m.pop('c'); return dict(m, uv=[x for v in c for x in (.72, min(.95, max(.05, (v-.62)*1.5+.2)))], col=HR.ALL[i-101][2], name=HR.ALL[i-101][0], fade=None)
    old = soft.modern(i) if i < 100 else None; h = Flow(i, **(dict(front=.45, side=.3, low=.15) if i in range(19, 27) else {})); 
    if i in (11, 6, 106, 105, 9, 16): h.cap(front=.45, side=0, low=-.5)
    REC[i](h)
    if i > 100: base = HR.ALL[i-101][1](); keep = {9: base.acc, 10: base.acc, 11: base.acc}.get(i-100, []); keep = [[q[0], q[1]*g, q[2]+.03, q[3]*g, *q[4:]] for q in keep for g in (1.24 if q[2] > -.2 and q[0] == 'e' else 1.,)]; return dict(h.out(HR.ALL[i-101][2], HR.ALL[i-101][0]), acc=h.acc+keep)
    return dict(h.out(old['col'], old['name']), acc=h.acc+(old['acc'] if i in (13, 14, 15, 16, 17, 18, 26) else []))
if __name__ == '__main__':
    silk_png(os.path.join(_D, 'silk.png')); ids = [int(x) for x in sys.argv[2:]] or list(range(1, 31))+list(range(101, 113)); D = {i: build(i) for i in ids}; print({i: D[i]['tris'] for i in ids}); json.dump(D, open(sys.argv[1], 'w'))
