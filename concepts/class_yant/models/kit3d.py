"""ชุดปั้นโมเดล: ผิวจากสูตรระยะ (หลอมรวมกันนุ่มๆ) + ท่อ/แผ่นขนนก/เปลว/ทรงกลึง   แกนแบบ Roblox: x ขวา y ขึ้น หน้าไปทาง -z"""
import numpy as np
A = lambda *p: np.array(p, float)
def hexc(h): return A(*[int(h[i:i+2], 16) for i in (0, 2, 4)])/255
def mix(a, b, t): return a+(b-a)*t
def rot(ax, d):
    c, s = np.cos(np.radians(d)), np.sin(np.radians(d)); return {'x': A([1, 0, 0], [0, c, -s], [0, s, c]), 'y': A([c, 0, s], [0, 1, 0], [-s, 0, c]), 'z': A([c, -s, 0], [s, c, 0], [0, 0, 1])}[ax]
class Body:
    """รายการชิ้น: ell / cap เติมเนื้อ  sub เจาะ   m=1 ทำสองข้าง"""
    def __init__(s, k=.25): s.L = []; s.k = k
    def _add(s, f, c, k, sub, m, cen):
        s.L.append((f, hexc(c), s.k if k is None else k, sub))
        if m: s.L.append((lambda p, f=f: f(p*A(-1, 1, 1)), hexc(c), s.k if k is None else k, sub))
    def ell(s, c, r, col, k=None, sub=0, m=0, R=None):
        c, r = A(*c), A(*r)
        def f(p):
            q = p-c
            if R is not None: q = q@R
            a = np.linalg.norm(q/r, axis=-1); b = np.linalg.norm(q/(r*r), axis=-1); return a*(a-1)/np.maximum(b, 1e-6)
        s._add(f, col, k, sub, m, c)
    def cap(s, a, b, ra, rb, col, k=None, sub=0, m=0, sy=1.):
        a, b = A(*a), A(*b); d = b-a; L2 = d@d
        def f(p):
            t = np.clip((p-a)@d/L2, 0, 1); q = p-a-t[..., None]*d
            if sy != 1: q = q/A(1, sy, 1)
            return (np.linalg.norm(q, axis=-1)-(ra+(rb-ra)*t))*min(1, sy)
        s._add(f, col, k, sub, m, a)
    def eval(s, p, col=0):
        d = np.full(p.shape[:-1], 1e3); C = np.zeros(p.shape) if col else None; near = np.full(p.shape[:-1], 1e3)
        for f, c, k, sub in s.L:
            e = f(p)
            if sub:
                if col: w = -e > d-.04; C[w] = c
                h = np.clip(.5-.5*(d+e)/k, 0, 1); d = d*(1-h)-e*h+k*h*(1-h)
            else:
                if col: t = np.clip(.5+.5*(near-e)/max(k*.5, .02), 0, 1); C = C*(1-t[..., None])+c*t[..., None]; near = np.minimum(near, e)
                h = np.clip(.5+.5*(d-e)/k, 0, 1); d = d*(1-h)+e*h-k*h*(1-h)
        return (d, C) if col else d
    def grad(s, p, e=.02): g = np.stack([s.eval(p+A(*v)*e)-s.eval(p-A(*v)*e) for v in np.eye(3)], -1); return g/np.maximum(np.linalg.norm(g, axis=-1, keepdims=True), 1e-6)
    def snap(s, p, off=0, n=6):
        p = np.array(p, float)
        for _ in range(n): p = p-s.grad(p)*(s.eval(p)-off)[..., None]*.9
        return p
    def mesh(s, lo, hi, h):
        """surface nets"""
        lo, hi = A(*lo), A(*hi); n = np.ceil((hi-lo)/h).astype(int)+1; ax = [lo[i]+np.arange(n[i])*h for i in range(3)]; P = np.stack(np.meshgrid(*ax, indexing='ij'), -1); D = s.eval(P); I = D < 0
        c = np.zeros(n-1, int); cn = [(i, j, k) for i in (0, 1) for j in (0, 1) for k in (0, 1)]
        g = lambda M, o: M[o[0]:n[0]-1+o[0], o[1]:n[1]-1+o[1], o[2]:n[2]-1+o[2]]
        for o in cn: c += g(I, o)
        act = (c > 0) & (c < 8); idx = -np.ones(act.shape, int); idx[act] = np.arange(act.sum()); pos = np.zeros((act.sum(), 3)); cnt = np.zeros(act.sum())
        for a in cn:
            for x in range(3):
                if a[x]: continue
                b = list(a); b[x] = 1; da, db = g(D, a)[act], g(D, b)[act]; w = (da < 0) != (db < 0); t = np.where(w, da/np.where(w, da-db, 1), 0); q = np.tile(A(*a), (len(da), 1)); q[:, x] = t; pos[w] += q[w]; cnt[w] += 1
        V = lo+(np.argwhere(act)+pos/cnt[:, None])*h; F = []
        for x in range(3):
            y, z = (x+1) % 3, (x+2) % 3; sl = [slice(None)]*3; s2 = [slice(None)]*3; sl[x] = slice(0, -1); s2[x] = slice(1, None); a, b = I[tuple(sl)], I[tuple(s2)]
            for flip, M in ((0, a & ~b), (1, ~a & b)):
                e = np.argwhere(M); e = e[(e[:, y] > 0) & (e[:, z] > 0) & (e[:, y] < n[y]-1) & (e[:, z] < n[z]-1)]
                if not len(e): continue
                def cc(dy, dz): q = e.copy(); q[:, y] -= dy; q[:, z] -= dz; return idx[q[:, 0], q[:, 1], q[:, 2]]
                Q = np.stack([cc(1, 1), cc(0, 1), cc(0, 0), cc(1, 0)], 1); Q = Q[:, ::-1] if flip else Q; F += [Q[:, [0, 1, 2]], Q[:, [0, 2, 3]]]
        return V, np.concatenate(F)
class Geo:
    def __init__(s, flat=0): s.V, s.F, s.C, s.n = [], [], [], 0; s.flat, s.lines, s.eyes = flat, [], []   # flat = วาดแถบลายลงผิวแทนการติดชิ้น
    def add(s, V, F, C): V = np.asarray(V, float); s.V.append(V); s.F.append(np.asarray(F, int)+s.n); C = np.asarray(C, float); s.C.append(np.tile(C, (len(V), 1)) if C.ndim == 1 else C); s.n += len(V)
    def get(s): return np.concatenate(s.V), np.concatenate(s.F), np.clip(np.concatenate(s.C), 0, 1)
    def tube(s, P, r, col, n=7, flat=None, up=None, m=0):
        """ท่อตามเส้น  r = รัศมีต่อจุด  flat = (กว้าง, หนา) ทำเป็นแผ่น  up = ทิศหนา"""
        P = np.array(P, float); K = len(P); r = np.broadcast_to(np.array(r, float), (K,)); col = [hexc(c) if isinstance(c, str) else c for c in (col if isinstance(col, (list, tuple)) else [col]*K)]
        if len(col) != K: col = [mix(col[int(t)], col[min(int(t)+1, len(col)-1)], t % 1) for t in np.linspace(0, len(col)-1.0001, K)]
        T = np.gradient(P, axis=0); T /= np.maximum(np.linalg.norm(T, axis=1, keepdims=True), 1e-9); u = np.array(up if up is not None else ((0, 1, 0) if abs(T[0][1]) < .9 else (0, 0, 1)), float); V, C = [], []; w, h = flat or (1, 1)
        for i in range(K):
            a = np.cross(T[i], u); a /= max(np.linalg.norm(a), 1e-9); b = np.cross(a, T[i])
            for j in range(n): q = 2*np.pi*j/n; V.append(P[i]+a*np.cos(q)*r[i]*w+b*np.sin(q)*r[i]*h); C.append(col[i])
        V += [P[0], P[-1]]; C += [col[0], col[-1]]; F = []
        for i in range(K-1):
            for j in range(n): a, b, c, d = i*n+j, i*n+(j+1) % n, (i+1)*n+(j+1) % n, (i+1)*n+j; F += [(a, b, c), (a, c, d)]
        for j in range(n): F += [(K*n, (j+1) % n, j), (K*n+1, (K-1)*n+j, (K-1)*n+(j+1) % n)]
        s.add(V, F, C)
        if m: V = np.array(V)*A(-1, 1, 1); s.add(V, np.array(F)[:, ::-1], C)
    def strip(s, b, P, w, col, th=.05, m=0, sink=.03, prof=1):
        """แถบลายแนบผิว b ตามเส้น P ปลายเรียว"""
        if s.flat and th < .1: c = hexc(col) if isinstance(col, str) else col; Q = b.snap(np.array(P, float), 0, 10); s.lines += [(Q*A(q, 1, 1), w, c, prof) for q in ((1, -1) if m else (1,))]; return
        P = b.snap(np.array(P, float), 0, 10); N = b.grad(P); K = len(P); T = np.gradient(P, axis=0); T /= np.maximum(np.linalg.norm(T, axis=1, keepdims=True), 1e-9); t = np.linspace(0, 1, K); W = w*(np.sin(np.pi*np.clip(t, .02, .98))**.55 if prof else np.ones(K)); c = hexc(col) if isinstance(col, str) else col; V, F = [], []
        for i in range(K): a = np.cross(T[i], N[i]); V += [P[i]-a*W[i]/2-N[i]*sink*.4, P[i]+N[i]*th*min(1, W[i]/w*1.5), P[i]+a*W[i]/2-N[i]*sink*.4, P[i]-N[i]*sink*2]
        for i in range(K-1):
            for j in range(4): a, b_, c_, d = i*4+j, i*4+(j+1) % 4, (i+1)*4+(j+1) % 4, (i+1)*4+j; F += [(a, b_, c_), (a, c_, d)]
        e = (K-1)*4; F += [(0, 2, 1), (0, 3, 2), (e, e+1, e+2), (e, e+2, e+3)]; s.add(V, F, c)
        if m: s.add(np.array(V)*A(-1, 1, 1), np.array(F)[:, ::-1], c)
    def cone(s, a, b, r, col, n=6, m=0, bend=(0, 0, 0)): a, b = A(*a), A(*b); s.tube([a, mix(a, b, .5)+A(*bend), b], [r, r*.62, .01], col, n, m=m)
    def leaf(s, a, b, w, col, th=.12, up=(0, 1, 0), bend=(0, 0, 0), n=4, K=7, tip=1., m=0, prof=None):
        """ขนนก / เปลว / กลีบ: แผ่นนูนกลางปลายแหลม"""
        a, b = A(*a), A(*b); t = np.linspace(0, 1, K); P = [mix(a, b, x)+A(*bend)*np.sin(np.pi*x) for x in t]; r = prof(t) if prof else np.sin(np.pi*np.clip(t*.86+.1, 0, 1))**.8*(1-t**6*tip); s.tube(P, np.maximum(r, .02)*w/2, col, n, (1, th/w*2), up, m)
    def flame(s, a, d, L, w, col, up=(1, 0, 0), curl=.25, m=0):
        """กระหนกเปลวตัวเอส"""
        a, d = A(*a), A(*d); d = d/np.linalg.norm(d); sd = np.cross(d, A(*up)); t = np.linspace(0, 1, 8); P = [a+d*L*x+sd*np.sin(x*np.pi*1.7)*curl*L*(.4+.6*x) for x in t]; s.tube(P, np.array([.5, .85, 1, .92, .72, .48, .24, .02])*w/2, col, 6, (1, .35), up, m)
    def eye(s, c, r, gaze, iris, slit=0, m=0, rim='120a08'):
        """ลูกตา: ม่านตา รูม่านตา ประกายตา วาดตอนลงผิว"""
        s.ball(c, r, iris, m, 14, 9); z = np.array(gaze, float); z /= np.linalg.norm(z); s.eyes += [(A(*c)*A(q, 1, 1), np.broadcast_to(np.array(r, float), (3,)), z*A(q, 1, 1), hexc(iris), slit, hexc(rim)) for q in ((1, -1) if m else (1,))]
    def lathe(s, prof, col, n=10, sq=1): 
        P = [(0, y, 0) for y, r in prof]; K = len(prof); V, C, F = [], [], []; col = [hexc(c) if isinstance(c, str) else c for c in col]
        for (y, r), c in zip(prof, col):
            for j in range(n): q = 2*np.pi*(j+.5)/n; V.append((np.cos(q)*r, y, np.sin(q)*r)); C.append(c)
        V += [P[0], P[-1]]; C += [col[0], col[-1]]
        for i in range(K-1):
            for j in range(n): a, b, c, d = i*n+j, i*n+(j+1) % n, (i+1)*n+(j+1) % n, (i+1)*n+j; F += [(a, c, b), (a, d, c)]
        for j in range(n): F += [(K*n, j, (j+1) % n), (K*n+1, (K-1)*n+(j+1) % n, (K-1)*n+j)]
        s.add(V, F, C)
    def ball(s, c, r, col, m=0, n=8, k=5):
        r = np.broadcast_to(np.array(r, float), (3,)); a = np.linspace(0, np.pi, k+2)[1:-1]; V = [(np.sin(x)*np.cos(2*np.pi*j/n), np.cos(x), np.sin(x)*np.sin(2*np.pi*j/n)) for x in a for j in range(n)]+[(0, 1, 0), (0, -1, 0)]; F = []
        for i in range(k-1):
            for j in range(n): p, q, u, v = i*n+j, i*n+(j+1) % n, (i+1)*n+(j+1) % n, (i+1)*n+j; F += [(p, q, u), (p, u, v)]
        for j in range(n): F += [(k*n, (j+1) % n, j), (k*n+1, (k-1)*n+j, (k-1)*n+(j+1) % n)]
        V = np.array(V)*r; s.add(V+A(*c), F, hexc(col))
        if m: s.add((V+A(*c))*A(-1, 1, 1), np.array(F)[:, ::-1], hexc(col))
def curve(P, n=6):
    P = [A(*p) for p in P]; Q = [2*P[0]-P[1]]+P+[2*P[-1]-P[-2]]; o = []
    for a, b, c, d in zip(Q, Q[1:], Q[2:], Q[3:]):
        for i in range(n): t = i/n; o.append(.5*(2*b+(c-a)*t+(2*a-5*b+4*c-d)*t*t+(3*b-a-3*c+d)*t**3))
    return np.array(o+[P[-1]])
def orient(V, F):   # ให้หน้าหันออกนอก
    a, b, c = V[F[:, 0]], V[F[:, 1]], V[F[:, 2]]; return F if np.einsum('ij,ij->i', a, np.cross(b, c)).sum() > 0 else F[:, ::-1]
