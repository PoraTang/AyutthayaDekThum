"""เส้นผมเนียนพริ้ว: ปอยบางโค้งนูน ซ้อนหลายชั้น ไหลเป็นคลื่นไปทางเดียวกัน ปลายแตกและสะบัด ใช้ทั้งผม 12 ทรงใหม่ (hair.py) และทันสมัย 30 ทรง (concepts/hair/modern.py)
python soft.py out.json [เลขทรง ...]   เลข 1-30 = ทันสมัย, 101-112 = ชุดใหม่    ลายเส้นผมใช้ร่วมกันทุกทรง: silk.png"""
import sys, os, json, math, random
import numpy as np
_D = os.path.dirname(os.path.abspath(__file__)); pi = math.pi
def unit(a): return a/(np.linalg.norm(a, axis=-1, keepdims=True)+1e-9)
def resample(P, N, n):      # แบ่งช่วงเท่ากันตามความยาว แล้วลบมุมด้วยเส้นโค้ง
    d = np.r_[0, np.cumsum(np.linalg.norm(np.diff(P, axis=0), axis=1))]; L = d[-1]; keep = np.r_[True, np.diff(d) > 1e-6]; P, N, d = P[keep], N[keep], d[keep]; s = np.linspace(0, L, n)
    if len(P) >= 4:
        from scipy.interpolate import PchipInterpolator as I
        return I(d, P)(s), unit(I(d, N)(s)), L
    return np.stack([np.interp(s, d, P[:, i]) for i in range(3)], 1), unit(np.stack([np.interp(s, d, N[:, i]) for i in range(3)], 1)), L
def headr(y): u = np.clip((np.abs(y)-.02)/.655, 0, 1); return .64*(1-u**5)**.2
class Silk:
    """ที่เก็บเส้นผมหนึ่งทรง"""
    def __init__(s, seed=1, flow=1., phase=0.): s.r = random.Random(seed); s.P, s.N, s.U, s.F, s.b, s.flow, s.phase = [], [], [], [], 0, flow, phase
    def add(s, X, N, U, F): s.P.append(X); s.N.append(N); s.U.append(U); s.F.append(np.asarray(F)+s.b); s.b += len(X)
    def ribbon(s, P, N, w, tone, hump=.26, m=4, root=.5, tip=1., swell=.36):
        n = len(P); t = np.linspace(0, 1, n); g = unit(np.gradient(P, axis=0)); N = unit(N-(N*g).sum(1)[:, None]*g); sd = np.cross(g, N); q = np.clip((t-swell)/(1-swell), 0, 1); W = w/2*(root+(1-root)*np.sin(np.minimum(1, t/swell)*pi/2))*np.maximum(.012, (1-q**(2.5*tip)))**.8
        u = np.linspace(-1, 1, m); X = P[:, None]+sd[:, None]*(u[None, :, None]*W[:, None, None])+N[:, None]*((1-u**2)[None, :, None]*(W*2*hump)[:, None, None]); Nr = unit(N[:, None]+sd[:, None]*(u[None, :, None]*.75)); H = unit(X-np.array([0, -.05, .05])); H = np.where((X[..., 1:2] < -.3), unit(X*np.array([1, .15, 1])), H); Nn = unit(Nr*.45+H*.55)
        j = s.r.random()*.1; U = np.stack([np.clip(.04+.80*tone+j+u[None]*.03*np.ones((n, 1)), .005, .995), np.repeat(t[:, None], m, 1)*.98+.01], -1); a = np.arange(n-1)[:, None]*m+np.arange(m-1)[None]; a = a.ravel(); s.add(X.reshape(-1, 3), Nn.reshape(-1, 3), U.reshape(-1, 2), np.concatenate([np.stack([a, a+1, a+m], 1), np.stack([a+1, a+m+1, a+m], 1)]))
    def lock(s, P, N, w, still=False, tip=1., root=.5, hump=.26, split=2, n=None, k=1.):
        """หนึ่งปอย = เส้นหลัก + เส้นเล็กแตกปลาย ไหลตามสนามคลื่นร่วมกันทั้งหัว"""
        P, N = np.asarray(P, float), np.asarray(N, float); N = np.tile(N, (len(P), 1)) if N.ndim == 1 else N; L0 = np.linalg.norm(np.diff(P, axis=0), axis=1).sum(); n = n or int(np.clip(6+L0*3.2, 7, 12)); P, N, L = resample(P, N, n); t = np.linspace(0, 1, n); g = unit(np.gradient(P, axis=0)); N = unit(N-(N*g).sum(1)[:, None]*g); sd = np.cross(g, N); c = P[n//2]; A = math.atan2(c[0], -c[2]+1e-9); lift = np.hypot(c[0], c[2])-.62 if c[1] < .45 else c[1]-.62; tone = float(np.clip(.25+lift*3.2+s.r.uniform(-.16, .16), 0, 1))
        r = s.r; parts = [(0, 1., 1., 0)]+[((-1, 1)[i % 2]*r.uniform(.24, .34), r.uniform(.5, .62), r.uniform(.86, .98), 1) for i in range(split)]
        for ox, kw, kl, sub in parts:
            Q = P.copy(); amp = 0 if still else s.flow*k*min(L, 1.7)
            if sub: e = np.linspace(0, min(1, kl), n)*(n-1); i0 = np.minimum(e.astype(int), n-2); f = (e-i0)[:, None]; Q = P[i0]*(1-f)+P[i0+1]*f; Q = Q+(P[-1]-P[-2])*(max(0, kl-1)*(n-1)*t**4)[:, None]
            ph = 1.7*math.sin(2*A+s.phase)+1.1*math.sin(A*1.0+.6)+r.uniform(-.12, .12); sw = .8*math.sin(1.0*A+s.phase*1.3+.4)+.3*math.sin(2.0*A+2)+(r.uniform(-.2, .2) if sub else 0); fl = -.45+.45*math.sin(2.0*A+1.1+s.phase)+(r.uniform(-.2, .2) if sub else 0)
            wv = amp*(.10*np.sin(ph+t*4.4)*np.minimum(1, t*1.6)*t+.20*sw*t**1.9); Q = Q+sd*(wv+ox*w*(.8+.35*t**2))[:, None]+N*(amp*(.17*fl*np.maximum(0, t-.5)**2*2.2)+(.012 if sub else 0)+.012*r.random())[:, None]
            h = np.hypot(Q[:, 0], Q[:, 2]-.01); R = headr(Q[:, 1])+.02; near = (Q[:, 1] > -.6) & (h < R) & (Q[:, 1] < .5) & (h > .3); Q[near] *= np.stack([R[near]/h[near], np.ones(near.sum()), R[near]/h[near]], 1); s.ribbon(Q, N, w*kw, np.clip(tone+(.08 if sub else 0), 0, 1), hump, 4 if not sub else 3, root if not sub else .3, tip*(1 if not sub else .8))
    def shell(s, X, N, F): s.add(np.asarray(X, float), np.asarray(N, float), np.tile([[.02, .02]], (len(X), 1)), F)
    def mesh(s): return dict(p=np.round(np.concatenate(s.P), 4).ravel().tolist(), n=np.round(np.concatenate(s.N), 3).ravel().tolist(), uv=np.round(np.concatenate(s.U), 4).ravel().tolist(), f=np.concatenate(s.F).ravel().tolist(), tris=sum(map(len, s.F)))
def silk_png(path):
    """ลายโปร่งทับสีผม: โคนเข้ม ปลายสว่าง เส้นละเอียด แถบเงา ซ้าย = ชั้นใน ขวา = ชั้นนอก"""
    from PIL import Image
    W, H = 1024, 256; r = np.random.default_rng(4); x = np.linspace(0, 1, W)[None]; v = np.linspace(0, 1, H)[:, None]
    def noise(n): a = r.random(n+3); return np.interp(np.linspace(0, n, W), np.arange(n+3), a)[None]
    st = .5*noise(420)+.3*noise(190)+.2*noise(60); st = (st-st.mean())/st.std()*.5; wob = (noise(120)-.5)*.10
    L = -.30+.28*x+.30*(v-.35)*(.5+.5*x)-.22*np.clip(1-v/.22, 0, 1)**1.4+.055*st*(.5+.5*v)+.22*np.exp(-((v-.36-wob)/.085)**2)*(.25+.75*x)*(.6+.5*np.clip(st, -1, 1)); a = np.clip(np.abs(L), 0, .72); c = np.where(L > 0, 255., 0.); im = np.dstack([c*np.ones_like(a), np.where(L > 0, 244., 0.)*np.ones_like(a), np.where(L > 0, 228., 4.)*np.ones_like(a), a*255]); Image.fromarray(im.astype(np.uint8), 'RGBA').save(path)
# ---------------- ผมชุดใหม่ 12 ทรง ----------------
def new(i):
    import importlib.util as U; sp = U.spec_from_file_location('hair_v2', os.path.join(_D, 'hair.py')); HR = U.module_from_spec(sp); sp.loader.exec_module(HR)
    class Soft(HR.Hair):
        def __init__(s, seed=1): super().__init__(seed); s.k = Silk(seed, FLOW.get(100+i, 1.), seed*.7); s.still = False
        def clump(s, P, nor, w, th=.3, root=.6, tip=1.25, tone=None, n=9, k=8, swell=.38):
            P = HR.spline(P, 10) if len(P) < 6 else np.asarray(P, float); N = np.asarray(nor, float); N = np.array([N[min(len(N)-1, int(round(q/(len(P)-1)*(len(N)-1))))] for q in range(len(P))]) if N.ndim > 1 else N; s.k.lock(P, N, w*1.2, s.still, max(.8, tip*.75), root*.9, th*.95, 0 if s.still else 1)
        def cap(s, *a, **k): b = s.b; s.b = 0; super().cap(*a, **k); F, s.F = s.F, []; s.b = b; s.k.shell(s.P.pop(), s.N.pop(), F)
        def held(s, f, *a, **k): o, s.still = s.still, True; f(*a, **k); s.still = o
        def bun(s, *a, **k): s.held(super().bun, *a, **k)
        def braid(s, *a, **k): s.held(super().braid, *a, **k)
        def mesh(s): return dict(s.k.mesh(), acc=s.acc)
    old, HR.Hair = HR.Hair, Soft
    try: o = HR.ALL[i-1][1](); return dict(o.mesh(), col=HR.ALL[i-1][2], name=HR.ALL[i-1][0])
    finally: HR.Hair = old
FLOW = {}
# ---------------- ผมทันสมัย 30 ทรง ----------------
def modern(i):
    sys.path.insert(0, os.path.join(_D, '..', 'hair')); sys.modules.pop('hair', None); import hair as OH; import modern as M; sys.modules.pop('hair', None)
    from scipy.spatial.transform import Rotation as Ro
    n, fn, cl, hc = M.LM[i-1]; K_ = Silk(i, FLOW.get(i, 1.), i*.9)
    class Hs(M.Hr):
        still = False
        def strand(o, P, w, nor, tone=None, th=.32, tip=.75, root=.35, m=12, soft=.6): cnt[0] += 1; K_.lock(np.asarray(P, float), np.asarray(nor, float), w*1.12, o.still, 1.0, max(root, .4), th*.8, 0 if o.still or cnt[0] % 3 else 1, k=.55 if SHORT(i) else 1.)
        def fall(o, n, a0, a1, s0, s1, l0=.05, l1=.1, w=.3, flick=0, j=.12, **k): super().fall(max(2, round(n*.72)) if n > 3 else n, a0, a1, s0, s1, l0, l1, w*1.28 if n > 3 else w*1.1, flick*.35, j*.35, **k)
        def bun(o, *a): o.still = True; super().bun(*a); o.still = False
        def pulled(o, *a, **k): o.still = True; super().pulled(*a, **k); o.still = False
    cnt = [0]; o = Hs(3); k = M.K(); o.fade = None; fn(o, k); acc = []; E = [q for q in k if q[4] == 'cap']
    for c in [(q[2][0]/2, q[2][1]/2, q[2][2]/2, *q[1], q[5]) for q in E]+[(.604, .32, .57, 0, .295, .045, 3.5) if o.fade else (.635, .55, .60, 0, .11, .13, 3.0)]: X, Nn, F = dome(c, M.surf); K_.shell(X, Nn, F)
    for q in k:
        if q[4] == 'cap': continue
        R = np.asarray(q[3], float) if q[3] is not None else np.eye(3); e = Ro.from_matrix(R.reshape(3, 3)).as_euler('XYZ', degrees=True); acc.append(['b' if q[0] == 'b' else 'c' if q[0] == 'c' else 'e', *map(float, q[1]), *map(float, q[2]), '%06X' % q[4], *map(float, e)])
    return dict(K_.mesh(), acc=acc, col='%06X' % TINT(hc), fade=o.fade, name=n)
def TINT(hc): a, b = [[h >> 16 & 255, h >> 8 & 255, h & 255] for h in hc]; q = [int(x*.45+y*.55) for x, y in zip(a, b)]; return (q[0] << 16)+(q[1] << 8)+q[2]
SHORT = lambda i: 19 <= i <= 26
def dome(c, surf, nu=26, nv=10):
    X, N, F = [], [], []
    for j in range(nv):
        for i in range(nu+1): e, a = -.35+(pi/2+.35)*j/(nv-1), i*2*pi/nu; p, n = surf(c, (math.cos(e)*math.sin(a)+1e-9, math.sin(e), -math.cos(e)*math.cos(a))); X.append(p); N.append(n)
    for j in range(nv-1):
        for i in range(nu): q = j*(nu+1)+i; F += [(q, q+1, q+nu+1), (q+1, q+nu+2, q+nu+1)]
    return X, N, F
def make(i): return modern(i) if i < 100 else new(i-100)
if __name__ == '__main__':
    silk_png(os.path.join(_D, 'silk.png')); ids = [int(x) for x in sys.argv[2:]] or list(range(1, 31))+list(range(101, 113)); D = {i: make(i) for i in ids}; print({i: D[i]['tris'] for i in ids}); json.dump(D, open(sys.argv[1], 'w'))
