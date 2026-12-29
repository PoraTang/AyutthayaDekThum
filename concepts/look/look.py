"""แบบภาพในเกม: ฉากเดียวกัน เปลี่ยนแสง ฟ้า พื้น หญ้า น้ำ   python look.py [t] [ชื่อแบบ...]"""
from scene import *
from scipy.ndimage import zoom
lin = lambda c: (rgb(c)/255)**2.2
RN = np.random.default_rng(5); NZ = [gaussian_filter(RN.random((512, 512)), s, mode='wrap') for s in (1.2,)]; NZ = [(n-n.mean())/n.std() for n in NZ]
def noise(x, y): return map_coordinates(NZ[0], [np.asarray(y, np.float32) % 512, np.asarray(x, np.float32) % 512], order=1, mode='wrap')*.32
def fbm(x, y, o=5): return sum(noise(x*2**i+37*i, y*2**i+91*i)*.55**i for i in range(o))
def sm(a, b, x): t = np.clip((x-a)/(b-a), 0, 1); return t*t*(3-2*t)
# sun=(มุมทิศ, มุมสูง) ทิศ 0 = หน้ากล้อง  บวก = ขวา   เลขสีเป็น 0xRRGGBB
BASE = dict(sun=(-128, 48), sc=0xFFF0D2, si=3.0, sky=(0x3F86C4, 0x86BCE0, 0xDDE6DE), amb=0xA9C2DC, ai=.85, bounce=0x8C7A4E, fog=0xD5DFDC, fd=.0026, fs=0xFFE2B0, cl=.5, cc=0xFFFFFF, cs=0xA9B8CB, cb=.0, g1=0x4F7A2C, g2=0x7E9A3C, tip=0xB4BE5E, dirt=0xA88458, dirt2=0x8B6A44, sand=0xCDB487, water=0x2E6E66, wr=.55, gl=1.0, sat=1.0, exp=.82, lamp=0, stars=0, warm=(1, 1, 1), wet=0, flowers=0, disc=1., bl=.35, wash=0)
ST = {
 'gold': dict(sun=(-52, 26), sc=0xFFCB82, si=3.5, sky=(0x4E8DB8, 0xA9C4BE, 0xFBE0AC), amb=0xA9B4C4, ai=.78, bounce=0xA07A48, fog=0xEFD6B0, fd=.0019, fs=0xFFD08A, cl=.46, cc=0xFFF0D2, cs=0xC9AE9C, g1=0x33702E, g2=0x558A38, tip=0xB4C45C, dirt=0xB58A58, dirt2=0x94683E, sand=0xDDBF8A, water=0x2C8468, wr=.44, sat=1.04, bl=.5, flowers=.4),
 'rain': dict(sun=(-120, 50), sc=0xFFF6E2, si=2.7, sky=(0x2F78B4, 0x7DB6DC, 0xE4EFF0), amb=0xA4C6E0, ai=.95, bounce=0x5E7A44, fog=0xD6E8E8, fd=.0017, fs=0xF4F4E4, cl=.62, cc=0xFFFFFF, cs=0x8FA4BA, cb=.12, g1=0x2F7030, g2=0x4E9238, tip=0x9CCB58, dirt=0x7E5F42, dirt2=0x5E4530, sand=0xB79C72, water=0x2C6C62, sat=1.08, wet=1, flowers=1, gl=1.15),
 'paint': dict(sun=(-40, 34), sc=0xFFE2B8, si=3.2, sky=(0x2C6FC0, 0x5FB4DC, 0xFFDCC4), amb=0xB4C4F0, ai=1.0, bounce=0x9C8A5A, fog=0xC4DCEC, fd=.0019, fs=0xFFE0C8, cl=.60, cc=0xFFFAF0, cs=0xA8A6D8, cb=.06, g1=0x35884A, g2=0x5CA84A, tip=0xB8D868, dirt=0xD2A06C, dirt2=0xB88250, sand=0xF0D6A0, water=0x2A8E98, sat=1.2, exp=.86, flowers=1.6, gl=.85, bl=.55, wash=1),
 'dawn': dict(sun=(24, 11), sc=0xFFC08C, si=2.2, sky=(0x7FA0C4, 0xD9C2C0, 0xFFD2A0), amb=0xB4BAD6, ai=.78, bounce=0x8E7A62, fog=0xF6D8C0, fd=.0040, fs=0xFFD6A4, cl=.40, cc=0xFFE4D0, cs=0xC7A9AE, g1=0x47692F, g2=0x708A3E, tip=0xCFC47A, dirt=0xB08A60, dirt2=0x8E6A46, sand=0xDCC094, water=0x5C8880, sat=.98, bl=.6, flowers=.4, exp=.86),
 'dusk': dict(sun=(17, 6), sc=0xFF9A5A, si=2.5, sky=(0x43507E, 0xC9788A, 0xFFB060), amb=0x9C8CB4, ai=.72, bounce=0x8A5A44, fog=0xE89A7C, fd=.0024, fs=0xFFB468, cl=.55, cc=0xFFB48A, cs=0x8A5C7C, g1=0x486428, g2=0x6E7C36, tip=0xD0A850, dirt=0xA87650, dirt2=0x845638, sand=0xD6A878, water=0x5A5E68, wr=.7, sat=1.08, lamp=.8, bl=.7, flowers=.3, exp=.9),
 'night': dict(sun=(-34, 40), sc=0x9DB8F0, si=.62, sky=(0x0B1430, 0x1C2C56, 0x3E5480), amb=0x5870AC, ai=.40, bounce=0x2A3050, fog=0x32466E, fd=.0024, fs=0x7C96CC, cl=.44, cc=0x5A6C9C, cs=0x222E54, g1=0x3E6240, g2=0x587A4C, tip=0x9CB480, dirt=0x94806E, dirt2=0x786454, sand=0xB4A68E, water=0x1C3450, wr=.7, sat=1.05, lamp=1, stars=1, bl=.9, disc=.5, flowers=.3, exp=1.15)}
def sundir(s): a, e = map(math.radians, s['sun']); return V(-math.sin(a)*math.cos(e), math.sin(e), math.cos(a)*math.cos(e))
def sky(d, s, L):
    y = np.clip(d[..., 1], 0, 1)[..., None]; z, m, h = map(lin, s['sky']); c = h+(m-h)*sm(0, .20, y); c = c+(z-c)*sm(.10, .62, y); mu = np.clip(d@L, 0, 1)[..., None]; sc = lin(s['sc'])
    c = c+lin(s['fs'])*(mu**7*.20+mu**60*.25)*(s['si']/3)
    if s['stars']:
        r = np.random.default_rng(3); H, W = d.shape[:2]; g = np.zeros((H, W)); n = 420; j = r.integers(0, int(H*.62), n); g[j, r.integers(0, W, n)] = r.random(n)**3*1.2; c = c+(gaussian_filter(g, .55*W/1280)*3.4*sm(.05, .3, d[..., 1]))[..., None]*V(.9, .95, 1)
    D = np.maximum(d[..., 1], .02)+.10; u, v = d[..., 0]/D, d[..., 2]/D; k = 9; warp = fbm(u*k*.6+50, v*k*.6, 3)*1.5
    n = fbm(u*k*.62+warp+11, v*k*.62+warp*.6, 6)+s['cb']; n2 = fbm(u*k*.62+warp+11-L[0]*1.3, v*k*.62+warp*.6-L[2]*1.3, 4)+s['cb']; cov = 1-s['cl']; a = sm(cov-.28, cov+.30, n+.28)*sm(.0, .10, d[..., 1]); lit = np.clip(.62+(n-n2)*.9-np.maximum(n, 0)*.25, 0, 1)
    a = a[..., None]; cc = lin(s['cs'])*(1-lit[..., None])+lin(s['cc'])*lit[..., None]*(1.0 if not s['stars'] else .9); cc = cc+lin(s['fs'])*(mu**10*.35); fa = sm(.02, .22, y); c = c*(1-a*.92*fa)+cc*a*.92*fa
    if s['disc']: ds = d@L; q = math.cos(math.radians(1.5 if not s['stars'] else 1.9)); c = c+sm(q, q+.0002, ds)[..., None]*(sc*6*s['disc'] if not s['stars'] else V(1.5, 1.5, 1.35))
    return c
def fog(c, t, d, s, L):
    f = 1-np.exp(-np.maximum(t-26, 0)*s['fd']*np.exp(-np.maximum(EYE[1]+d[..., 1]*t, 0)*.012)); mu = np.clip(d@L, 0, 1)[..., None]; F_ = lin(s['fog'])*(1-mu**5*.6)+lin(s['fs'])*mu**5*.6*(1.25 if s['si'] > 1 else 1); return c*(1-f[..., None])+F_*f[..., None]
class Shadow:
    def __init__(o, P, L, n):
        o.L = L; r, u = k3.axes(-L); o.r, o.u = r, u; Q = [q for q in P if q[1][2] < 170 and abs(q[1][0]) < 170]; o.g = []
        for lim, m in (((-34, 34, -46, 26), n), ((-160, 160, -46, 165), n)):
            C = np.array([V(x, y, z) for x in lim[:2] for z in lim[2:] for y in (-2, 26)]); a, b = C@r, C@u; lx = np.linspace(a.min(), a.max(), m); ly = np.linspace(b.max(), b.min(), m); D_ = k3.raster(Q, V(0, 0, 0), -L, r, u, lx, ly, False)[0]; o.g.append((lx, ly, D_, lim))
    def __call__(o, p):
        out = np.ones(len(p), np.float32)
        for (lx, ly, D_, lim) in o.g[::-1]:
            g = (p[:, 0] > lim[0]) & (p[:, 0] < lim[1]) & (p[:, 2] > lim[2]) & (p[:, 2] < lim[3]); q = p[g]; n = len(lx); tx = max(lx[1]-lx[0], ly[0]-ly[1]); i = (q@o.r-lx[0])/(lx[1]-lx[0]); j = (ly[0]-q@o.u)/(ly[0]-ly[1]); z = -(q@o.L); s = np.zeros(len(q), np.float32); w = max(1.2, .10/tx)
            for a in range(9): e = a*2.4; ra = w*math.sqrt((a+.5)/9)*1.6; s += D_[np.clip(np.round(j+ra*math.sin(e)).astype(int), 0, n-1), np.clip(np.round(i+ra*math.cos(e)).astype(int), 0, n-1)] > z-2.2*tx-.05
            out[g] = s/9
        return out
def ground(x, z, s, fd):
    """สีพื้นตามตำแหน่ง  คืนสี ความเปียก ความเป็นหญ้า"""
    n = fbm(x*.9, z*.9, 4)*fd; b = fbm(x*.11+7, z*.11, 3); near = z < 40; sh = np.where(near, shore(x)-z, z-far(x)); gr = lin(s['g1'])+(lin(s['g2'])-lin(s['g1']))*sm(-.6, .7, b+.35*n)[..., None]; gr = gr*(1+.28*n)[..., None]
    dt = lin(s['dirt2'])+(lin(s['dirt'])-lin(s['dirt2']))*sm(-.7, .6, b*.7+n*.8)[..., None]; pd = np.abs(x-pathx(z)); pw = np.where(near, sm(3.9+n*.9, 2.6+n*.9, pd), sm(5, 3.6, np.abs(x))*.9); c = gr*(1-pw[..., None])+dt*pw[..., None]
    sd = sm(3.4+n*.9, 1.5+n*.9, sh); c = c*(1-sd[..., None])+lin(s['sand'])*(1+.12*n)[..., None]*sd[..., None]; damp = sm(.9, .0, sh); c = c*(1-.45*damp[..., None]); rut = sm(.75, .2, np.abs(pd-1.35)); wet = s['wet']*pw*sm(.02, .42, fbm(x*.33+3, z*.24, 3)+rut*.16) if s['wet'] else np.zeros_like(x)
    return c, wet, (1-pw)*(1-sd)
def shade(P, G, eye, Rm, fl, W, H, s, L, Sh, mirror=None, ss=1):
    T, N, I = G; d = dirs(Rm, fl, W, H); dl = np.linalg.norm(d, axis=-1); dn = d/dl[..., None]; col = np.array([lin(0)]*1); PC = (np.array([q[4] for q in P])/255)**2.2; T = T.copy(); N = N.copy(); kind = np.where(I >= 0, 1, 0)
    # พื้นดินและผิวน้ำ
    with np.errstate(all='ignore'): tg = np.where(d[..., 1] < 0, (0-eye[1])/d[..., 1], 1e9); tw = np.where(d[..., 1] < 0, (WY-eye[1])/d[..., 1], 1e9)
    gx, gz = eye[0]+d[..., 0]*tg, eye[2]+d[..., 2]*tg; land = (gz < shore(gx)) | (gz > far(gx)); wx, wz = eye[0]+d[..., 0]*tw, eye[2]+d[..., 2]*tw
    ok = (tg < 900) & land & (tg < T); T[ok] = tg[ok]; kind[ok] = 2; N[ok] = V(0, 1, 0); wa = (tw < 900) & ~ok & (tw < T) & (mirror is not None); T[wa] = tw[wa]; kind[wa] = 3; N[wa] = V(0, 1, 0)
    # ขอบตลิ่ง
    pos = eye+d*np.minimum(T, 2000)[..., None]; g = (kind == 1) | (kind == 2); p = pos[g]; n = N[g]; c = np.ones((H, W, 3)); wet = np.zeros((H, W)); a = kind == 1; c[a] = PC[I[a]]
    foot = np.clip(1/(T*.03+1), .12, 1); a = kind == 2; cg, w_, gg = ground(gx[a], gz[a], s, foot[a]*1.5); c[a] = cg; wet[a] = w_
    if kind.max() and mirror is not None:       # เนื้อวัสดุบาง ๆ บนบล็อก
        a = kind == 1; q = pos[a]; c[a] *= (1+.10*np.clip(1-T[a]/160, 0, 1)*fbm(q[:, 0]*1.7+q[:, 2]*1.3, q[:, 1]*3.1, 3))[:, None]
    ao = np.ones((H, W))
    if mirror is not None:
        o = np.zeros((H, W)); r = np.random.default_rng(1); 
        for k in range(14):
            e = k*2.4; R_ = (2.2 if k % 2 else 5)*fl/np.maximum(T, 6)*math.sqrt((k+1)/14)/2.2; jj = np.clip((np.arange(H)[:, None]+R_*math.sin(e)).astype(int), 0, H-1); ii = np.clip((np.arange(W)[None]+R_*math.cos(e)).astype(int), 0, W-1); v = pos[jj, ii]-pos; l2 = (v*v).sum(-1)+1e-3; o += np.clip((v*N).sum(-1)/np.sqrt(l2)-.12, 0, 1)/(1+l2*.18)
        ao = np.clip(1-gaussian_filter(o, .8*W/1280)/14*2.6, .25, 1)
    sh = np.zeros((H, W)); sh[g] = Sh(p+n*.12); ndl = np.clip(N@L, 0, 1); S_ = lin(s['sc'])*s['si']; up = (.5+.5*N[..., 1])[..., None]; A_ = lin(s['bounce'])*(1-up)*.9+lin(s['amb'])*up; lv = ndl*sh
    if s['wash']: lv = sm(.06, .42, lv)*.92
    c0 = c*(1-.42*wet[..., None]); out = c0*(S_*lv[..., None]*.36+A_*s['ai']*ao[..., None])
    # แสงโคม
    em = np.zeros((H, W)); lampc = lin(0xFFB050)
    if s['lamp']:
        for q in LAMPS: v = q-pos; l2 = (v*v).sum(-1); out += (c0*lampc*(s['lamp']*np.clip((v*N).sum(-1)/np.sqrt(l2)*.7+.3, 0, 1)*(7 if q[2] < 30 else 3.2)/(1+l2*.16))[..., None])*g[..., None]
    a = (kind == 1) & np.isin(I, LI); out[a] = lin(0xFFC46A)*(s['lamp']*3.2+.55)+0; em[a] = s['lamp']; a = (kind == 1) & np.isin(I, WI) & (s['lamp'] > 0); out[a] = lin(0xFFA040)*s['lamp']*1.3; em[a] = s['lamp']
    hv = L-dn; hv /= np.linalg.norm(hv, axis=-1, keepdims=True); sp = np.clip((N*hv).sum(-1), 0, 1); out += (S_*((sp**40*.10*(kind == 1)+sp**120*.7*wet)*lv)[..., None]); SK = sky(dn, s, L)
    if wet.any(): rf = dn*V(1, -1, 1); rs = sky(rf, s, L); fr = (.10+.75*(1-np.clip(-dn[..., 1], 0, 1))**3)[..., None]*wet[..., None]; out = out*(1-fr)+rs*fr
    out = np.where((kind == 0)[..., None], SK, out); td = T*dl; out = np.where((kind > 0)[..., None], fog(out, np.minimum(td, 900), dn, s, L), out)
    if mirror is not None:      # น้ำ
        a = kind == 3; x, z = wx[a], wz[a]; k = np.clip(30/T[a], .12, 1); rx = fbm(x*.55, z*1.5, 4)*k; rz = fbm(x*.5+40, z*1.9+9, 4)*k; j, i = np.nonzero(a); amp = fl*.030/ (1+T[a]*.006); mm = mirror; hh, ww = mm.shape[:2]; f = hh/H
        rf = np.stack([map_coordinates(mm[..., q], [np.clip((H-1-j+(rz*amp*1.5))*f, 0, hh-1), np.clip((i+rx*amp)*f, 0, ww-1)], order=1, mode='nearest') for q in range(3)], -1); cs = np.clip(-dn[a][:, 1], 0, 1); fr = (.16+.84*(1-cs)**3.2)*s['wr']/.55*.86; fr = np.clip(fr, 0, .92)[:, None]; dp = np.minimum(np.abs(shore(x)-z), np.abs(z-far(x))); w = lin(s['water'])*(.35+.75*np.clip(L[1], .15, 1)*s['si']/3+.12)[..., None] if False else lin(s['water'])*(.40+.6*min(1, s['si']/3)); w = w+(lin(s['sand'])*.45*min(1, s['si']/3)-w)*(np.exp(-dp*.55)*.65)[:, None]; sw = Sh(np.stack([x, np.full_like(x, WY), z], -1)); w = w*(.6+.4*sw)[:, None]
        nn = np.stack([rx*.20, np.ones_like(rx), rz*.20], -1); nn /= np.linalg.norm(nn, axis=-1, keepdims=True); h_ = L-dn[a]; h_ /= np.linalg.norm(h_, axis=-1, keepdims=True); gl = np.clip((nn*h_).sum(-1), 0, 1)**240*1.6*sw; foam = sm(.55, .1, dp+.35*rx)*.30; o_ = w*(1-fr)+rf*fr+S_*gl[:, None]; o_ = o_*(1-foam[:, None])+(S_*.3+lin(s['amb'])*.5)*foam[:, None]; out[a] = fog(o_, np.minimum(T[a]*dl[a], 900), dn[a], s, L)
    return out, T, kind, em
def blades(s, eye, Rm, fl, W, H, Sh, L, n=95000):
    """หญ้าเป็นเส้น วาดไกลไปใกล้"""
    r = np.random.default_rng(8); z = -41+r.random(n)**1.35*62; x = eye[0]+(r.random(n)*2-1)*(z-eye[2]+3)*W/fl*.56; b = fbm(x*.11+7, z*.11, 3); cl = fbm(x*.5, z*.5, 2); pd = np.abs(x-pathx(z)); keep = (shore(x)-z > 2.6+r.random(n)*1.6) & (pd > 3.0+r.random(n)*1.7) & (cl+r.random(n)*1.1 > .05); x, z, b, cl = (q[keep] for q in (x, z, b, cl)); n = len(x)
    h = (.55+.75*r.random(n)+.55*np.clip(cl, 0, 1))*s['gl']*np.clip((np.abs(x-pathx(z))-2.2)/4, .35, 1); le = (r.random(n)-.5)*.8+.22; lz = (r.random(n)-.5)*.5; wd = .045+.05*r.random(n); o = np.argsort(-z); hero = np.hypot(x+.4, z+16) > 1.4
    def pr(X, Y, Z): v = np.stack([X, Y, Z], -1)-eye; d = v@Rm[2]; return v@Rm[0]/d*fl+W/2, H/2-v@Rm[1]/d*fl, d
    a = pr(x, 0*x, z); m = pr(x+le*h*.35, h*.62, z+lz*h*.3); t = pr(x+le*h, h, z+lz*h); D_ = Image.new('F', (W, H), 1e9); K = Image.new('F', (W, H), 0); Q = Image.new('I', (W, H), 0); dd, dk, dq = map(ImageDraw.Draw, (D_, K, Q)); px = np.maximum(wd*fl/a[2], .55)
    for i in o:
        if not hero[i] or a[2][i] < 2: continue
        w = px[i]; A = [(a[0][i]-w, a[1][i]), (a[0][i]+w, a[1][i]), (m[0][i]+w*.8, m[1][i]), (m[0][i]-w*.8, m[1][i])]; B = [(m[0][i]-w*.8, m[1][i]), (m[0][i]+w*.8, m[1][i]), (t[0][i], t[1][i])]
        for g, v in ((A, .42), (B, 1.)): dd.polygon(g, fill=float(a[2][i])); dk.polygon(g, fill=v); dq.polygon(g, fill=int(i))
    D_, K, Q = map(np.asarray, (D_, K, Q)); sh = Sh(np.stack([x, h*.5, z], -1)); g = lin(s['g1'])+(lin(s['g2'])-lin(s['g1']))*sm(-.6, .7, b)[:, None]; v = (.78+.44*r.random(n))[:, None]; base = g*v; tip = g*.62+lin(s['tip'])*.38*v
    if s['flowers']: fl_ = r.random(n) < .0045*s['flowers']; pal = np.array([lin(q) for q in (0xFFF4E0, 0xF2B632, 0xE98AA6, 0xE8543C)]); fc = pal[r.integers(0, 4, n)]
    back = .5+.9*np.clip(-(L@Rm[2])*-1, 0, 1); S_ = lin(s['sc'])*s['si']*.36*(.55+.45*L[1])*back; A_ = lin(s['amb'])*s['ai']; kk = K[..., None]; ci = base[Q]*(1-kk)*.72+tip[Q]*kk; out = ci*(S_*sh[Q][..., None]*(.35+.85*kk)+A_*(.38+.62*kk))
    if s['lamp']:
        P_ = np.stack([x, h, z], -1); lm = sum(7*s['lamp']/(1+((q-P_)**2).sum(-1)*.16) for q in LAMPS if q[2] < 30); out += ci*lin(0xFFB050)*lm[Q][..., None]*.8
    fx_ = [(t[0][i], t[1][i], max(1.2, .15*fl/a[2][i]), fc[i], a[2][i], sh[i]) for i in np.nonzero(fl_ & hero)[0]] if s['flowers'] else []; return D_, out, fx_
def tone(c, s):
    c = np.maximum(c*s['exp'], 0); l = (c@V(.21, .72, .07))[..., None]; c = np.maximum(l+(c-l)*s['sat'], 0); c = (c*(2.51*c+.03))/(c*(2.43*c+.59)+.14); return np.clip(c, 0, 1)**(1/2.2)
LAMPS, LI, WI = [], [], []
def frame(name, W=1600, H=900, n=95000, Pi=None):
    s = {**BASE, **ST.get(name, {})}; P = build(); L = sundir(s); LAMPS.clear(); LI.clear(); WI.clear()
    for i, q in enumerate(P):
        k = tuple(q[4].astype(int)); 
        if k == (0xFF, 0xC4, 0x6A): LI.append(i); LAMPS.append(q[1])
        elif k == (0x3A, 0x24, 0x15) and q[0] == 'b' and q[1][2] > 60 and q[1][1] < 12 and sorted(q[2])[0] < .4 and sorted(q[2])[1] > .9: WI.append(i)
    LAMPS.extend(V(x, 5, 70) for x in (-90, -64, -50, 54, 66, 92)); LAMPS.append(V(0, 5, 79)); Sh = Shadow(P, L, 1500 if W > 1000 else 900); Rm = cam(); fl = W*.80; G = praster(P, EYE, Rm, fl, W, H)
    em = EYE*V(1, -1, 1)+V(0, 2*WY, 0); Rq = tuple(q*V(1, -1, 1) for q in Rm); Rq = (Rq[0], -Rq[1], Rq[2]); w2, h2 = W//2, H//2; Pm = [q for q in P if q[1][1]+max(q[2])/2 > WY and q[1][2] > 6]; Gm = praster(Pm, em, Rq, fl/2, w2, h2)
    global EYE_; idx = (LI[:], WI[:]); mp = {id(q): i for i, q in enumerate(P)}; r = {mp[id(q)]: j for j, q in enumerate(Pm)}; LI[:] = [r[i] for i in idx[0] if i in r]; WI[:] = [r[i] for i in idx[1] if i in r]
    mir = shade(Pm, Gm, em, Rq, fl/2, w2, h2, s, L, Sh)[0]; LI[:], WI[:] = idx; mir = np.minimum(mir, 6)
    img, T, kind, E = shade(P, G, EYE, Rm, fl, W, H, s, L, Sh, mir); D_, bc, fw = blades(s, EYE, Rm, fl, W, H, Sh, L, n); g = D_ < T-.02; img[g] = bc[g]
    for x, y, w, c, dz, sh_ in fw:
        i, j = int(x), int(y)
        if 0 <= i < W and 0 <= j < H and dz < T[j, i]: k = int(max(1, w)); yy, xx = np.ogrid[max(0, j-k):min(H, j+k+1), max(0, i-k):min(W, i+k+1)]; q = (yy-y)**2+(xx-x)**2 <= w*w; img[max(0, j-k):min(H, j+k+1), max(0, i-k):min(W, i+k+1)][q] = c*(lin(s['sc'])*s['si']*.30*(.3+.7*sh_)+lin(s['amb'])*s['ai']*.8)
    r = np.random.default_rng(4)
    if name == 'night':       # โคมลอยและหิ่งห้อย
        for _ in range(26): x, y, k = r.uniform(.03, .97)*W, r.uniform(.05, .42)*H, r.uniform(2.2, 6)*W/1600; yy, xx = np.ogrid[:H, :W]; q = (np.abs(xx-x) < k*.8) & (np.abs(yy-y) < k*1.1) & (T > 60); img[q] = lin(0xFF9A3A)*3.4
        for _ in range(70): x, y, k = r.random()*W, r.uniform(.5, .97)*H, r.uniform(.8, 2.0)*W/1600; yy, xx = np.ogrid[max(0, int(y-6)):min(H, int(y+7)), max(0, int(x-6)):min(W, int(x+7))]; img[max(0, int(y-6)):min(H, int(y+7)), max(0, int(x-6)):min(W, int(x+7))][(yy-y)**2+(xx-x)**2 < k*k] = lin(0xD8FF78)*2.4
    hi = np.maximum(img*s['exp']-.95, 0); b = sum(np.stack([gaussian_filter(np.minimum(hi[..., q], 5), W*k) for q in range(3)], -1)*a for k, a in ((.004, .5), (.014, .4), (.045, .5))); img = img+b*s['bl']
    if s['sun'][1] < 30 and s['si'] > 1:       # ลำแสงแดดอ่อน ๆ
        v = np.array([L@Rm[0], L@Rm[1], L@Rm[2]])
        if v[2] > .1:
            cx, cy = W/2+v[0]/v[2]*fl, H/2-v[1]/v[2]*fl; k = 4; m = (np.where(kind == 0, 1., 0)*np.clip((img@V(.3, .5, .2)), 0, 1.6))[::k, ::k]; o = np.zeros_like(m); hh, ww = m.shape; J, I_ = np.mgrid[:hh, :ww].astype(np.float32)
            for q in range(36): f = 1-q/36*.8; o += map_coordinates(m, [cy/k+(J-cy/k)*f, cx/k+(I_-cx/k)*f], order=1, mode='constant')*.955**q
            o = zoom(gaussian_filter(o/36, 1.5), k, order=1)[:H, :W]; img = img+lin(s['fs'])*(o*.30)[..., None]
    out = tone(img, s); y, x = np.mgrid[-1:1:H*1j, -1:1:W*1j]; out *= (1-.16*np.clip(x*x*.6+y*y*.5-.25, 0, 1))[..., None]
    if s['wash']: im = Image.fromarray((out*255).astype(np.uint8)).filter(ImageFilter.MedianFilter(3)); return im
    return Image.fromarray((out*255).astype(np.uint8))
def job(a): im = frame(a[0], *a[1]); im = im.resize(a[2], Image.LANCZOS); im.save(a[3]); return a[0]
if __name__ == '__main__':
    from multiprocessing import Pool
    t = 't' in sys.argv; Nm = [n for n in ST if n in sys.argv] or list(ST); O = os.environ.get('OUT', '.'); A = [(n, (960, 540, 45000) if t else (1920, 1080, 150000), (960, 540) if t else (1600, 900), f'{O}/look_{n}.png') for n in Nm]
    with Pool(6) as p: print(p.map(job, A, 1))
