"""ลงผิวละเอียดบนแผ่นคลี่: ขน เกล็ด หนัง ทอง ลูกตา เงาซอก   python paint.py <โฟลเดอร์ npz> [ชื่อ...] -> <ชื่อ>.skin.png"""
import sys, os, numpy as np
from PIL import Image
from scipy.spatial import cKDTree
from scipy.ndimage import distance_transform_edt
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import shapes as S; from kit3d import *
def hsh(i): i = (i[..., 0]*73856093) ^ (i[..., 1]*19349663) ^ (i[..., 2]*83492791); i = (i ^ (i >> 13))*1274126177 & 0x7fffffff; return ((i ^ (i >> 16)) & 0xffff)/65535.
def noise(p):
    i = np.floor(p).astype(np.int64); f = p-i; f = f*f*(3-2*f); r = 0
    for a in (0, 1):
        for b in (0, 1):
            for c in (0, 1): r = r+hsh(i+np.array([a, b, c]))*(f[..., 0] if a else 1-f[..., 0])*(f[..., 1] if b else 1-f[..., 1])*(f[..., 2] if c else 1-f[..., 2])
    return r*2-1
def fbm(p, o=4): return sum(noise(p*2**k+k*7.3)*.5**k for k in range(o))/1.6
def lic(p, T, w, L, n=13): return np.clip(sum(noise((p+T*s)/w) for s in np.linspace(-L/2, L/2, n))/n*3.2, -1, 1)   # เส้นขนยาว L หนา w ไปทาง T
def tang(T, N): T = T-N*(T*N).sum(-1, keepdims=True); return T/np.maximum(np.linalg.norm(T, axis=-1, keepdims=True), 1e-6)
sm = lambda a, b, x: (lambda t: t*t*(3-2*t))(np.clip((x-a)/(b-a), 0, 1))
L3 = lambda c, h, t: c+(hexc(h)-c)*np.asarray(t)[..., None]
def cells(p, tri, size, sq=(1, 1, 1), seed=3):   # เกล็ดแบบเซลล์บนผิว: คืนระยะถึงร่อง (0 = ร่อง) และเลขประจำเกล็ด
    V, F = tri; a, b, c = V[F[:, 0]], V[F[:, 1]], V[F[:, 2]]; ar = np.linalg.norm(np.cross(b-a, c-a), axis=1)/2; r = np.random.default_rng(seed); n = int(ar.sum()/size**2*5); k = r.choice(len(F), n, p=ar/ar.sum()); u, v = r.random(n), r.random(n); w = u+v > 1; u[w], v[w] = 1-u[w], 1-v[w]; q = a[k]+(b-a)[k]*u[:, None]+(c-a)[k]*v[:, None]; sq = np.array(sq); keep = []; t = cKDTree(q*sq); dead = np.zeros(n, bool)
    for i in range(n):
        if not dead[i]: keep.append(i); dead[t.query_ball_point(q[i]*sq, size*.82)] = True
    t = cKDTree(q[keep]*sq); d, i = t.query(p*sq, 2); return np.clip((d[:, 1]-d[:, 0])/size, 0, 1), r.random(len(keep))[i[:, 0]], (p*sq-t.data[i[:, 0]])/size
Z = np.array([0, 0, 1.]); Y = np.array([0, 1., 0])
def flow(n, p, N):   # ทิศขนลู่
    if n == 'tiger_body': f = np.clip((-2.2-p[:, 2])/.8, 0, 1)[:, None]; h = p-A(0, 3.75, -4.7); return tang((1-f)*(Z-Y*.35)+f*h/np.linalg.norm(h, axis=1, keepdims=True), N)
    if n in ('tiger_leg', 'tiger_hind'): return tang(-Y+Z*.25+p*0, N)
    return tang(Z-Y*.25+p*0, N)
def stripes(n, p, d, wide=1.):   # ระยะถึงเส้นลายที่ใกล้สุด
    P, W, C = [], [], []
    for q, w, c, prof in d.lines:
        q = curve(q, 8); L = np.r_[0, np.cumsum(np.linalg.norm(np.diff(q, axis=0), axis=1))]; t = np.linspace(0, 1, max(8, int(L[-1]/.015))); P.append(np.stack([np.interp(t*L[-1], L, q[:, k]) for k in range(3)], 1)); W.append(w*(np.sin(np.pi*np.clip(t, .02, .98))**.6 if prof else np.ones(len(t)))); C.append(np.tile(c, (len(t), 1)))
    P, W, C = np.concatenate(P), np.concatenate(W), np.concatenate(C); D, i = cKDTree(P).query(p, 6); k = (D/np.maximum(W[i], .01)).argmin(1); r = np.arange(len(p)); return D[r, k]-W[i[r, k]]/2*wide, C[i[r, k]]
def gold(p, N, c, ao, s=1.): h = fbm(p*5/s); c = c*(1+.16*h[:, None]); c = L3(c, 'fff0b0', .42*sm(.25, .7, fbm(p*9/s+4))*sm(.55, .95, ao)); return L3(c, '5a2c08', .75*(1-sm(.25, .8, ao)))
def enamel(p, c, ao): c = c*(1+.05*fbm(p*14)[:, None]); return L3(c, 'b98a4a', .7*(1-sm(.3, .85, ao)))
def paint(D, n):
    z = np.load(f'{D}/{n}.npz'); V, F, C, UV, AO, nb = z['V'], z['F'], z['C'], z['UV'], z['AO'], int(z['nb']); M = len(AO); q = getattr(S, n)(); b, d = q['b'], q['d'] or Geo()
    a, b_, c_ = V[F[:, 0]], V[F[:, 1]], V[F[:, 2]]; fn = np.cross(b_-a, c_-a); vn = np.zeros(V.shape); [np.add.at(vn, F[:, k], fn) for k in range(3)]; vn /= np.maximum(np.linalg.norm(vn, axis=1, keepdims=True), 1e-9)
    T = -np.ones((M, M), int); W = np.zeros((M, M, 3)); X = UV*M; X[..., 1] = M-X[..., 1]      # ระบายสามเหลี่ยมลงแผ่น
    for grow in (.75, 0):
        for i, t in enumerate(X):
            lo, hi = np.maximum(np.floor(t.min(0)-1).astype(int), 0), np.minimum(np.ceil(t.max(0)+1).astype(int), M); 
            if (hi <= lo).any(): continue
            x, y = np.meshgrid(np.arange(lo[0], hi[0])+.5, np.arange(lo[1], hi[1])+.5); e = (t[1, 0]-t[0, 0])*(t[2, 1]-t[0, 1])-(t[2, 0]-t[0, 0])*(t[1, 1]-t[0, 1])
            if abs(e) < 1e-9: continue
            v = ((x-t[0, 0])*(t[2, 1]-t[0, 1])-(t[2, 0]-t[0, 0])*(y-t[0, 1]))/e; w = ((t[1, 0]-t[0, 0])*(y-t[0, 1])-(x-t[0, 0])*(t[1, 1]-t[0, 1]))/e; u = 1-v-w; h = grow*max(np.linalg.norm(t[k]-t[k-1]) for k in range(3))/abs(e); ok = (u >= -h) & (v >= -h) & (w >= -h)
            if grow: ok &= T[lo[1]:hi[1], lo[0]:hi[0]] < 0
            if ok.any(): B = np.clip(np.stack([u, v, w], -1), 0, 1); B /= B.sum(-1, keepdims=True); T[lo[1]:hi[1], lo[0]:hi[0]][ok] = i; W[lo[1]:hi[1], lo[0]:hi[0]][ok] = B[ok]
    on = T >= 0; t = T[on]; w = W[on][:, :, None]; g = lambda Q: (Q[F[t]]*w).sum(1); p, N, c = g(V), g(vn), g(C); N /= np.maximum(np.linalg.norm(N, axis=1, keepdims=True), 1e-6); ao = np.clip(AO[on], 0, 1); body = F[t][:, 0] < nb; f = flow(n, p, N); lum = c.min(1); k = n.split('_')[0]; tri = (V, F)
    if k in ('tiger',):
        fine, clump = lic(p, f, .022, .34), lic(p+3, f, .07, .6); j = (p+f*(.075*fine+.08*clump)[:, None])
        if b: cb = b.eval(j[body], 1)[1]; cb = q['paint'](j[body], cb) if q['paint'] else cb; c[body] = cb
        fur = body | (c[:, 0]-c[:, 2] > .12) | (lum < .2); saddle = sm(3.0, 4.2, p[:, 1]) if n == 'tiger_body' else sm(-1.6, .4, p[:, 1])
        orange = np.clip((c[:, 0]-c[:, 2]-.2)/.35, 0, 1); c = L3(c, 'c25c12', orange*saddle*.55); c = L3(c, 'f2a552', orange*(1-saddle)*.35); c = L3(c, 'e9d3ac', (1-orange)*(lum > .6)*body*.35*sm(-.2, .6, clump)); s = (.2*fine+.13*clump)*fur; c = c*(1+s[:, None]); c = L3(c, 'ffdca0', orange*.35*sm(.35, .9, fine)*fur)
        D_, lc = stripes(n, j, d, .86); m = (1-sm(-.018, .018, D_))*body; c = c*(1-m[:, None])+(lc*(1+.5*fine[:, None])+.05*np.clip(fine, 0, 1)[:, None])*m[:, None]
        teeth = ~body & (np.abs(c-hexc('fff6dc')).max(1) < .3) & (p[:, 1] < 3.35) & (p[:, 2] < -3.4) & (np.abs(p[:, 0]) < .5); c[teeth] = enamel(p[teeth], np.tile(hexc('fff6dc'), (teeth.sum(), 1)), ao[teeth]) if n == 'tiger_body' else c[teeth]; dk = .62
    elif k == 'buff':
        e, r, _ = cells(p, tri, .13); e = np.where(body, e, 1); r = np.where(body, r, .5); wr = fbm(p*A(3, 3, 7)); hair = lic(p, f, .03, .3); c = c*(1+.3*wr[:, None]+.12*hair[:, None])*(.72+.28*sm(0, .22, e))[:, None]*(.93+.14*r)[:, None]; horn = ~body & (p[:, 1] > 5.9) & (np.abs(p[:, 0]) > .75) & (p[:, 2] < -4.5); ring = ~body & (p[:, 2] < -6.9) & (c[:, 1] > .5)
        c = L3(c, 'c4502a', .38*sm(.1, .75, N[:, 1])*sm(-.4, .6, wr)*~horn*(lum > .02)); c[horn] *= (.82+.25*lic(p[horn], tang(A(1, .3, -.5)+0*p[horn], N[horn]), .03, .5))[:, None]; c[ring] = gold(p[ring], N[ring], np.tile(hexc('f0b43a'), (ring.sum(), 1)), ao[ring]); ht = np.clip((np.abs(p[:, 0])-1.0)/2.2, 0, 1); c[horn] = L3(c, 'f0d090', .5*ht)[horn]
        if d.lines: D_, lc = stripes(n, p+.03*fbm(p*9)[:, None], d, 1.2); c = L3(c, '0c0404', .85*(1-sm(-.03, .05, D_))*body); c = L3(c, 'a8442a', .4*(1-sm(.0, .06, np.abs(D_-.08)))*body)
        c = L3(c, 'ff6a1c', .42*sm(.05, .95, -N[:, 1])*body); c = L3(c, 'e0906a', .22*sm(.55, .98, N[:, 1])*sm(-.2, .6, wr)*body); dk = .7
    elif k == 'croc':
        jaw = p[:, 2] < -.9 if n != 'croc_body' else p[:, 2] < -9; e, r, o = cells(p, tri, .2 if n in ('croc_up', 'croc_low', 'croc_leg') else .32, (1, 1, 1.25)); mouth = c[:, 0] > c[:, 1]*1.35; tooth = ~body & (lum > .55); sk = ~mouth & ~tooth; crack = sm(.02, .2, e); c2 = c*(1+.34*fbm(p*1.3+2)[:, None])*(.8+.36*r)[:, None]; c2 = L3(c2, '2a2a20', .55*sm(.15, .55, fbm(p*.8+9))); c2 = L3(c2, 'd8cda6', .3*sm(.35, .9, e)*sm(0, .8, N[:, 1]+.4)); c2 = c2*(.34+.66*crack)[:, None]*(1+.07*fbm(p*22)[:, None])
        c = np.where(sk[:, None], c2, c); wet = c*(1+.2*fbm(p*A(5, 5, 2))[:, None]); wet = L3(wet, 'ffc8c0', .4*sm(.35, .8, fbm(p*8))); c = np.where(mouth[:, None], wet, c); c[tooth] = enamel(p[tooth], c[tooth], ao[tooth]); dk = .8
    elif k == 'naga':
        au = (c[:, 0] > .6) & (c[:, 2] < .5) & (c[:, 1] > .38); tooth = lum > .75; red = (c[:, 0] > c[:, 1]*2); e, r, o = cells(p, tri, .24, (1, 1, 1)); green = ~au & ~tooth & ~red
        rib = lic(p, tang(Z+0*p, N), .035, .5); c2 = c*(1+.26*rib[:, None])*(.88+.24*r)[:, None]; c2 = L3(c2, '9fe0b0', .35*sm(.2, .8, rib)*sm(0, .8, N[:, 1]+.3)); c2 = np.where((body & green)[:, None], c2*(.45+.55*sm(.02, .22, e))[:, None], c2); c2 = L3(c2, '04251c', .8*(1-sm(.3, .85, ao)))
        rd = c*(1+.18*fbm(p*4)[:, None])*(.55+.45*sm(.02, .16, e))[:, None]; rd = L3(rd, 'ff7a4a', .3*sm(.3, .9, e)*sm(.0, .8, N[:, 1])); c = np.where(green[:, None], c2, np.where(red[:, None], rd, c)); c[au] = gold(p[au], N[au], c[au], ao[au]); c[tooth] = enamel(p[tooth], c[tooth], ao[tooth]); dk = .7
    elif k in ('crow', 'sali', 'wing'):
        big = k == 'wing'; ft = tang((A(0, -1, 0) if big else Z)+0*p, N); bar = lic(p, tang(ft+.75*np.cross(N, ft), N), .02 if not big else .05, .16 if not big else .4); c = c*(1+.24*bar[:, None])*(1+.12*fbm(p*(3 if big else 9))[:, None]); w2 = c.max(1)
        if body.any():
            e, r, o = cells(p, tri, .085, (1, 1, .6)); head = (p[:, 2] < -.72); c = np.where((body & ~head)[:, None], c*(.8+.2*sm(.0, .3, e))[:, None]*(.88+.24*r)[:, None], c)
        c = L3(c, '6a78ff' if k == 'crow' else 'fff0c8', (.3 if k == 'crow' else .16)*sm(.2, .8, N[:, 1])*sm(-.2, .7, bar)); au = (p[:, 2] < -.33+fbm(p*2)*.05) if big else np.zeros(len(p), bool); dk = .78
    elif k == 'cent':
        s1 = lic(p, tang(A(1, 0, 0)+0*p, N), .04, .5); c = c*(1+.14*s1[:, None])*(1+.22*fbm(p*3)[:, None]); c = L3(c, 'ffb060', .5*sm(.55, .95, N[:, 1])*sm(-.1, .6, fbm(p*2.2+5))); c = L3(c, '2a0604', .5*sm(.1, .6, fbm(p*4+1))); dk = .85
    elif k == 'prai':
        hair = c[:, 1] > c[:, 0]*1.45; h = lic(p, tang(Z+0*p, N), .03, 1.0); s1 = fbm(p*3.2); vein = 1-sm(.0, .07, np.abs(fbm(p*2.6+11))); c = np.where((hair & ~body)[:, None], c*(1+.55*h[:, None]), c*(1+.12*fbm(p*12)[:, None])); c = L3(c, '3a8068', .5*vein*body); c = L3(c, '6a9a80', .4*sm(.1, .6, s1)*body)
        if d.lines: D_, lc = stripes(n, p, d); c = L3(c, '1e4a3a', .8*(1-sm(-.02, .03, D_))*body)
        dk = .85
    elif k == 'petal': v = lic(p, tang(-Z+0*p, N), .012, .5); c = c*(1+.1*v[:, None]); c = L3(c, 'e0588e', .3*sm(.3, .9, v)*sm(.2, 1, -p[:, 2])); dk = .3
    else:   # กระบอง เสา
        au = (c[:, 0] > .6) & (c[:, 1] > .4) & (c[:, 2] < .6); c[au] = gold(p[au], N[au], c[au], ao[au], 2 if n == 'club' else 1); g2 = lic(p, tang(Y+0*p, N), .06, 1.2); c[~au] *= (1+.2*g2+.12*fbm(p*2))[~au][:, None]; dk = .85
    c = np.clip(c, 0, 1); c = c*(1-dk*(1-sm(.05, .8, ao))**1.2)[:, None]
    for ec, r, z_, iris, slit, rim in d.eyes:   # ลูกตา
        v = (p-ec)/r; m = (np.linalg.norm(v, axis=1) < 1.12) & ~body & (np.linalg.norm(v, axis=1) > .85)
        if not m.any(): continue
        v = v[m]/np.linalg.norm(v[m], axis=1, keepdims=True); a = np.arccos(np.clip(v@z_, -1, 1)); x_ = np.cross(Y, z_); x_ /= np.linalg.norm(x_); y_ = np.cross(z_, x_); u, w_ = v@x_, v@y_; ang = np.arctan2(w_, u); ray = noise(np.stack([np.cos(ang)*7, np.sin(ang)*7, a*3], 1)); I = 1.22
        e = np.tile(hexc('a88a62'), (len(v), 1)); ir = iris*(1+.3*ray[:, None])*(1.25-.55*a/I)[:, None]; ir = L3(ir, 'fff2a0', .45*(1-sm(.3, .62, a))); e = np.where((a < I)[:, None], ir, e); e = np.where((np.abs(a-I) < .12)[:, None], rim, e); pu = (np.hypot(u/.13, w_/.72) < 1) if slit else a < .4; e[pu & (v@z_ > 0)] = hexc('060304'); e = L3(e, 'ffffff', 1-sm(.13, .2, np.hypot(u*np.sign(z_[0] or 1)+.24, w_-.3)+(v@z_ < 0)*9)); e = L3(e, '1a0c08', .8*sm(.22, .62, w_)); c[m] = np.clip(e, 0, 1)
    im = np.zeros((M, M, 3)); im[on] = c; i = distance_transform_edt(~on, return_distances=False, return_indices=True); im = im[tuple(i)]; Image.fromarray((np.clip(im, 0, 1)*255+.5).astype('uint8')).save(f'{D}/{n}.skin.png'); return n, M, round(on.mean(), 2)
if __name__ == '__main__':
    from concurrent.futures import ProcessPoolExecutor; D = sys.argv[1]; L = sys.argv[2:] or S.ALL
    with ProcessPoolExecutor(8) as ex:
        for r in ex.map(paint, [D]*len(L), L): print(*r, flush=True)
