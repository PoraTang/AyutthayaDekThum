"""ชุดต่อบล็อกและตัววาดภาพ สำหรับเรือ ปืน บ้าน วัด เมือง (ภาพให้เลือก ยังไม่อยู่ในเกม)
รูปทรงที่ใช้มีใน Roblox ทั้งหมด: b=บล็อก c=ทรงกระบอกแกน Y e=ทรงรี w=ลิ่ม (สูงด้าน +Z)   1 หน่วย = 1 stud พื้น y=0 หน้าหันไป -Z"""
import numpy as np, math, os, sys, random
from contextlib import contextmanager
from PIL import Image, ImageDraw, ImageFont
V = lambda *a: np.array(a, float)
GOLD, RED, TEAK, WOOD, DARK, WHITE, BRICK, IRON, BRONZE, ROPE, CLAY, THATCH, WATER, GRASS, STONE, LEAF = 0xD9A233, 0x9C1F1B, 0x8A5230, 0x6B4326, 0x3A2415, 0xF1EBDC, 0xA8593C, 0x4C535B, 0x8A6A35, 0xB79D68, 0xB4532E, 0xB99A5B, 0x4FA9A6, 0x7FA653, 0xA9A294, 0x5C8F43
def rot(x=0, y=0, z=0):
    x, y, z = map(math.radians, (x, y, z)); c, s = math.cos, math.sin
    return np.array([[c(y), 0, s(y)], [0, 1, 0], [-s(y), 0, c(y)]])@np.array([[1, 0, 0], [0, c(x), -s(x)], [0, s(x), c(x)]])@np.array([[c(z), -s(z), 0], [s(z), c(z), 0], [0, 0, 1]])
def rgb(h, f=1): return np.clip(V(h >> 16 & 255, h >> 8 & 255, h & 255)*f, 0, 255)
def lerp(a, b, t): return tuple(V(*a)+(V(*b)-V(*a))*t)
class M(list):
    def __init__(s): s.F = [(np.eye(3), V(0, 0, 0), 1.)]
    @contextmanager
    def at(s, x=0, y=0, z=0, yaw=0, k=1., pitch=0, roll=0):
        R, t, q = s.F[-1]; s.F.append((R@rot(pitch, yaw, roll), R@V(x, y, z)*q+t, q*k)); yield s; s.F.pop()
    def p(s, k, c, size, col, r=(0, 0, 0), f=1):
        R, t, q = s.F[-1]; s.append((k, R@V(*c)*q+t, np.maximum(V(*size)*q, .01), R@(r if isinstance(r, np.ndarray) else rot(*r)), rgb(col, f)))
    def b(s, x, y, z, w, h, d, c, r=(0, 0, 0), f=1): s.p('b', (x, y+h/2, z), (w, h, d), c, r, f)        # y = ก้นบล็อก
    def bc(s, x, y, z, w, h, d, c, r=(0, 0, 0), f=1): s.p('b', (x, y, z), (w, h, d), c, r, f)
    def two(s, x, y, z, w, h, d, c, r=(0, 0, 0), f=1):
        for q in (-1, 1): s.b(q*x, y, z, w, h, d, c, (r[0], q*r[1], q*r[2]), f)
    def cy(s, x, y, z, d, h, c, f=1): s.p('c', (x, y+h/2, z), (d, h, d), c, (0, 0, 0), f)
    def ball(s, x, y, z, d, c, f=1, h=None): s.p('e', (x, y, z), (d, h or d, d), c, (0, 0, 0), f)
    def bar(s, a, b, w, h, c, f=1, over=0.):
        """บล็อกยาวจาก a ไป b กว้าง w สูง h"""
        a, b = V(*a), V(*b); z = b-a; L = np.linalg.norm(z); z = z/L; x = np.cross(V(0, 1, 0), z); n = np.linalg.norm(x); x = x/n if n > 1e-3 else V(1, 0, 0); s.p('b', (a+b)/2, (w, h, L+over), c, np.stack([x, np.cross(z, x), z], 1), f)
    def rod(s, a, b, d, c, f=1, over=0.):
        a, b = V(*a), V(*b); y = b-a; L = np.linalg.norm(y); y = y/L; x = np.cross(y, V(0, 0, 1)); n = np.linalg.norm(x); x = x/n if n > 1e-3 else V(1, 0, 0); s.p('c', (a+b)/2, (d, L+over, d), c, np.stack([x, y, np.cross(x, y)], 1), f)
    def path(s, P, W, c, f=(1, .93), rod=False, over=.1):
        for i, (a, b) in enumerate(zip(P, P[1:])): (s.rod(a, b, W[i], c, f[i % 2], over) if rod else s.bar(a, b, W[i], W[i], c, f[i % 2], over))
    # ---- หลังคา: สันยาวตามแกน Z ----
    def slab(s, a, b, z, L, t, c, f=1):
        a, b = V(*a), V(*b); d = b-a; s.p('b', (*((a+b)/2), z), (np.linalg.norm(d), t, L), c, (0, 0, math.degrees(math.atan2(d[1], d[0]))), f)
    def roof(s, x, y, z, W, L, h, c, trim=None, gab=None, t=.5, yaw=0, rows=3, inset=.8, ov=.25):
        with s.at(x, y, z, yaw):
            for q in (-1, 1):
                s.slab((0, h), (q*W/2, 0), 0, L, t, c, 1 if q > 0 else .97); n = V(q*h, W/2)/math.hypot(h, W/2)*(t/2+.04)
                for j in range(rows): a = V(q*W/2, -h)*((j+.8)/rows)+V(0, h); b = V(q*W/2, -h)*((j+.8)/rows-.09)+V(0, h); s.slab(a+n, b+n, 0, L, .14, c, .82)
                if gab is not None:
                    for e in (-1, 1): s.p('w', (q*W/4, h/2, e*(L/2-inset)), (.4, h, W/2), gab, (0, -90*q, 0))
                if trim is not None:
                    for e in (-1, 1): s.slab((0, h+.15), (q*(W/2+.2), -.1), e*(L/2-.05), .4+ov, t+.45, trim)
            s.b(0, h-.1, 0, .7, .55, L, trim if trim is not None else c, f=.95)
    def chofa(s, x, y, z, d, k, c):
        with s.at(x, y, z, 0, k): s.path([(0, 0, 0), (0, .9, d*.55), (0, 1.7, d*.35), (0, 2.8, d*.75)], (.55, .42, .28), c)
    def thai(s, y, W, L, h, c, trim=None, gab=TEAK, tip=True):
        """หลังคาเรือนไทย ชันแล้วมีชายคาแอ่น"""
        trim = DARK if trim is None else trim; s.roof(0, y, 0, W*.8, L, h, c, trim, gab, .45)
        for q in (-1, 1):
            s.slab((q*W*.35, y+h*.1), (q*W*.66, y-h*.13), 0, L+.4, .4, c, .94); s.slab((q*W*.5, y+.32), (q*W*.52, y+.29), 0, L+.4, .12, c, .78)
            for e in (-1, 1):
                s.slab((q*W*.36, y+h*.12), (q*W*.67, y-h*.11), e*(L/2+.1), .4, .75, trim)
                if tip: s.bar((q*W*.66, y-h*.11, e*(L/2+.1)), (q*(W*.66+.7), y-h*.11+.8, e*(L/2+.1)), .35, .4, trim)
        if tip:
            for e in (-1, 1): s.bar((0, y+h-.3, e*L/2), (0, y+h+1.7, e*(L/2+.3)), .4, .4, trim)
    def wat(s, y, W, L, h, c, edge, n=3, gab=GOLD, trim=GOLD, step=.17, k=1.):
        """หลังคาโบสถ์ซ้อนชั้น ช่อฟ้าใบระกา  c=กระเบื้อง edge=ขอบกระเบื้อง"""
        for i in range(n):
            Li = L*(1-step*i); yi = y+h*.17*i; s.roof(0, yi, 0, W*.62, Li, h, edge, trim, gab, .5, rows=0); s.roof(0, yi+.12, 0, W*.6, Li-1.8, h+.05, c, None, None, .5)
            for e in (-1, 1):
                s.chofa(0, yi+h+.3, e*Li/2, e, k*1.15, trim); s.b(0, yi+h*.22, e*(Li/2-.55), W*.09, h*.36, .25, RED); s.bc(0, yi+h*.42, e*(Li/2-.5), W*.07, W*.07, .3, trim, (0, 0, 45))
                for q in (-1, 1): s.bar((q*W*.31, yi, e*Li/2), (q*(W*.31+.9*k), yi+.9*k, e*Li/2), .4, .45, trim)
        for q in (-1, 1):
            for a, b, l in (((.27, .1), (.42, -.1), 0), ((.39, -.12), (.55, -.27), -.04)): L2 = L*(1+l); s.slab((q*W*a[0], y+h*a[1]), (q*W*b[0], y+h*b[1]), 0, L2, .5, edge); s.slab((q*W*(a[0]-.005), y+h*a[1]+.14), (q*W*(b[0]-.02), y+h*(b[1]+.025)+.1), 0, L2-1.8, .5, c); [s.slab((q*W*a[0], y+h*a[1]+.2), (q*W*(b[0]+.01), y+h*b[1]+.1), e*L2/2, .5, .7, trim) for e in (-1, 1)]
    def hip(s, y, W, L, h, c, n=6, f=.95, curve=1.):
        """หลังคาปั้นหยาแบบขั้นบันได"""
        for i in range(n): t = (i/n)**curve; s.b(0, y+h*i/n, 0, W*(1-t)+.4, h/n+.05, L-W*t+.4, c, f=1 if i % 2 else f)
    # ---- ของใช้ซ้ำ ----
    def man(s, x, z, y=0, yaw=0, c=0x8C2F2A, top=None, hat=None):
        with s.at(x, y, z, yaw):
            sk = 0xC68E63; s.two(.45, 0, 0, .75, 1, .85, sk, f=.95); s.b(0, .8, 0, 1.75, 1.3, .95, c); s.b(0, 2, 0, 1.7, 1.7, .9, top if top is not None else sk); s.two(1.2, 1.9, 0, .6, 1.8, .75, sk); s.b(0, 3.75, 0, 1.1, 1.1, 1.1, sk); s.b(0, 4.6, .05, 1.2, .5, 1.2, 0x1E1512)
            if hat is not None: s.cy(0, 4.9, 0, 2.6, .25, hat); s.cy(0, 5.1, 0, 1.6, .35, hat); s.cy(0, 5.4, 0, .7, .3, hat)
    def tree(s, x, z, k=1., y=0, c=LEAF, seed=0):
        r = random.Random(seed+int(x*7+z*13)); 
        with s.at(x, y, z, r.uniform(0, 90), k):
            s.b(0, 0, 0, 1.2, 6, 1.2, WOOD); s.bar((0, 4, 0), (2.2, 7, .6), .7, .7, WOOD)
            for a, h, b, w in ((0, 5.5, 0, 7), (2.4, 6.8, 1, 4.6), (-2.2, 7.4, -1.3, 4.8), (.3, 9.2, .2, 5)): s.b(a, h, b, w, w*.55, w, c, (0, r.uniform(0, 60), 0), r.uniform(.88, 1.1))
    def palm(s, x, z, k=1., y=0, seed=0):
        r = random.Random(seed+int(x*5+z*3)); a = r.uniform(-1, 1)
        with s.at(x, y, z, r.uniform(0, 360), k):
            s.path([(0, 0, 0), (.3*a, 4, 0), (a, 8, .3), (2*a, 11.5, .5)], (1, .85, .7), 0x8A6A48, rod=True)
            for i in range(8): t = math.radians(i*45+10); u, w = math.cos(t), math.sin(t); s.bar((2*a, 11.5, .5), (2*a+2.8*u, 12.2, .5+2.8*w), .9, .15, 0x5E9440, 1+.06*(i % 2)); s.bar((2*a+2.7*u, 12.2, .5+2.7*w), (2*a+4.8*u, 10.6, .5+4.8*w), .8, .15, 0x4E8236)
            for i in range(3): s.ball(2*a+.6*math.cos(i*2), 10.9, .5+.6*math.sin(i*2), .8, 0x7A8A36)
    def wall(s, a, b, h=6, t=2, c=BRICK, y=0, gap=2.2, cap=None):
        (x0, z0), (x1, z1) = a, b; L = math.hypot(x1-x0, z1-z0); s.bar((x0, y+h/2, z0), (x1, y+h/2, z1), t, h, c); s.bar((x0, y+h+.15, z0), (x1, y+h+.15, z1), t+.5, .3, cap or c, .9); n = max(1, int(L/gap)); ang = math.degrees(math.atan2(x1-x0, z1-z0))
        for i in range(n): q = (i+.5)/n; s.b(x0+(x1-x0)*q, y+h+.3, z0+(z1-z0)*q, t*.6, 1.1*gap/2.2, gap*.58, cap or c, (0, ang, 0), 1.05)
    def flag(s, x, y, z, h, c, c2=None, k=1.):
        s.rod((x, y, z), (x, y+h, z), .28*k, DARK); s.ball(x, y+h, z, .6*k, GOLD)
        for i in range(3): s.b(x+(.9+1.4*i)*k, y+h-2.8*k+.15*k*(i % 2), z+.12*(i % 2), 1.45*k, 2.2*k, .14, c if c2 is None or i != 1 else c2)
    def pot(s, x, z, k=1., y=0, c=0xA5603A): s.cy(x, y, z, 1.1*k, .4*k, c, .9); s.ball(x, y+1.05*k, z, 1.9*k, c); s.cy(x, y+1.75*k, z, 1.1*k, .4*k, c, 1.1)
    def land(s, W, D, c=GRASS, y=0, dirt=0x8A6A48): s.b(0, y-1, 0, W, 1, D, c); s.b(0, y-3.4, 0, W-.6, 2.4, D-.6, dirt)
    def sea(s, W, D, y=0, x=0, z=0, seed=1, n=None):
        s.b(x, y-1.2, z, W, 1.2, D, WATER); r = random.Random(seed)
        for _ in range(int(W*D/90) if n is None else n): w = r.uniform(1.5, 5); s.b(x+r.uniform(-W/2+3, W/2-3), y-.03, z+r.uniform(-D/2+1, D/2-1), w, .08, .3, 0xA7DAD2)

def raster(P, cen, f, r, u, gx, gy, normals=True):
    H, W = len(gy), len(gx); T = np.full((H, W), 1e9); I = np.full((H, W), -1); N = np.zeros((H, W, 3)) if normals else None; px = abs(gx[1]-gx[0])
    for i, (k, c, s, R, _) in enumerate(P):
        d0 = c-cen; h = s/2; Rh = R*h; a, b = d0@r, d0@u; ea, eb = np.abs(r@Rh).sum()+px, np.abs(u@Rh).sum()+px
        x0, x1 = np.searchsorted(gx, (a-ea, a+ea)); y0, y1 = H-np.searchsorted(-gy[::-1]*-1, (b+eb, b-eb)) if False else (np.searchsorted(-gy, -(b+eb)), np.searchsorted(-gy, -(b-eb)))
        if x1 <= x0 or y1 <= y0: continue
        X, Y = np.meshgrid(gx[x0:x1], gy[y0:y1]); o = ((cen-c)+X[..., None]*r+Y[..., None]*u)@R/h; d = f@R/h; d = np.where(np.abs(d) < 1e-9, 1e-9, d)
        with np.errstate(all='ignore'):
            if k in 'bw':
                p, q = (-1-o)/d, (1-o)/d; lo = np.minimum(p, q); hi = np.maximum(p, q).min(-1); t = lo.max(-1); w = lo.argmax(-1); nn = np.zeros(o.shape); np.put_along_axis(nn, w[..., None], (-np.sign(d))[w][..., None], -1)
                if k == 'w':
                    m = d[1]-d[2]; v = (o[..., 2]-o[..., 1])/(m if abs(m) > 1e-9 else 1e-9)       # y <= z
                    if m < 0: g = v > t; t = np.where(g, v, t); nn[g] = V(0, 1, -1)
                    else: hi = np.minimum(hi, v)
                ok = t <= hi
            else:
                m = V(1, 1, 1) if k == 'e' else V(1, 0, 1); A = (d*d*m).sum(); B = (o*d*m).sum(-1); C = (o*o*m).sum(-1)-1; q = B*B-A*C; ok = q >= 0; t = (-B-np.sqrt(np.maximum(q, 0)))/A; nn = (o+t[..., None]*d)*m
                if k == 'c': side = ok & (abs(o[..., 1]+t*d[1]) <= 1); t2 = (-np.sign(d[1])-o[..., 1])/d[1]; p = o+t2[..., None]*d; cap = (p[..., 0]**2+p[..., 2]**2 <= 1) & ~side; t = np.where(cap, t2, t); nn[cap] = V(0, -np.sign(d[1]), 0); ok = side | cap
        S = T[y0:y1, x0:x1]; g = ok & (t < S); S[g] = t[g]; I[y0:y1, x0:x1][g] = i
        if normals: v = nn[g]/h@R.T; N[y0:y1, x0:x1][g] = v/np.linalg.norm(v, axis=-1, keepdims=True)
    return T, N, I
def axes(f): r = np.cross(f, [0, 1, 0]); r /= np.linalg.norm(r); return r, np.cross(r, f)
def render(P, W, H, yaw=35, el=18, ss=2, pad=.95, ground=True):
    y, e = map(math.radians, (yaw, el)); f = V(-math.sin(y)*math.cos(e), -math.sin(e), math.cos(y)*math.cos(e)); r, u = axes(f)
    C = np.array([c+R@(s/2*V(a, b, d)) for _, c, s, R, _ in P for a in (-1, 1) for b in (-1, 1) for d in (-1, 1)]); a, b = C@r, C@u
    cen = r*(a.max()+a.min())/2+u*(b.max()+b.min())/2; sc = min(W/(np.ptp(a)), H/(np.ptp(b)))*pad; w, h = W*ss, H*ss; gx = (np.arange(w)+.5-w/2)/(sc*ss); gy = (h/2-np.arange(h)-.5)/(sc*ss)
    T, N, I = raster(P, cen, f, r, u, gx, gy); L = r*-.5+V(0, .85, 0)-f*.5; L /= np.linalg.norm(L)
    lr, lu = axes(-L); A, B = C@lr, C@lu; n = 1700; lx = np.linspace(A.min()-1, A.max()+1, n); ly = np.linspace(B.max()+1, B.min()-1, n); D = raster(P, V(0, 0, 0), -L, lr, lu, lx, ly, False)[0]; tx = max(lx[1]-lx[0], ly[0]-ly[1])
    def lit(p):
        z = -(p@L); i = (p@lr-lx[0])/(lx[1]-lx[0]); j = (ly[0]-p@lu)/(ly[0]-ly[1]); o = np.zeros(len(p))
        for di, dj in ((-1.2, -.5), (.5, -1.2), (1.2, .5), (-.5, 1.2), (0, 0)): o += D[np.clip(np.round(j+dj).astype(int), 0, n-1), np.clip(np.round(i+di).astype(int), 0, n-1)] > z-2.5*tx
        return o/5
    X, Y = np.meshgrid(gx, gy); O = cen+X[..., None]*r+Y[..., None]*u; k = np.linspace(1, 0, h)[:, None, None]; img = np.broadcast_to(rgb(0xD8C7A0)*(1-k)+rgb(0xF3EBD9)*k, (h, w, 3)).copy()
    if ground: y0 = min(C[:, 1].min(), 0); t = (y0-O[..., 1])/f[1]; pg = O+t[..., None]*f; g = I < 0; img[g] *= (.6+.4*lit(pg[g]))[:, None]
    g = I >= 0; nn = N[g]; p = O[g]+T[g][:, None]*f; col = np.array([q[4] for q in P])[I[g]]; dif = np.maximum(nn@L, 0)*(.15+.85*lit(p+nn*tx*1.5)); hv = L-f; hv /= np.linalg.norm(hv); sp = np.maximum(nn@hv, 0)**28*.1*dif; img[g] = col*(.36+.24*(.5+.5*nn[:, 1])+.66*dif)[:, None]*V(1.02, 1, .96)+255*sp[:, None]
    # เส้นขอบบาง ๆ ให้บล็อกแยกจากกันชัด
    dz = np.where(I >= 0, np.minimum(T, 1e4), 1e4); ed = np.zeros((h, w), bool); s_ = 6*tx+2.5/sc; ed[1:] |= abs(np.diff(dz, axis=0)) > s_; ed[:, 1:] |= abs(np.diff(dz, axis=1)) > s_; img[ed] *= .8
    return Image.fromarray(np.clip(img, 0, 255).astype(np.uint8)).resize((W, H), Image.LANCZOS)
def label(d, x, y, t, f, fill):
    """วาดไทยให้วรรณยุกต์ไม่ทับสระบนและหาง ป ฝ ฟ"""
    out = ''
    for i, ch in enumerate(t):
        p = t[i-1] if i else ''; up = p in 'ิีึืั' and p; tail = p in 'ปฝฟ' and p
        if ch in '่้๊๋' and (up or tail): d.text((x+d.textlength(out, f)-(f.size*.16 if tail else 0), y-(f.size*.2 if up else f.size*.04)), ch, font=f, fill=fill)
        else: out += ch
    d.text((x, y), out, font=f, fill=fill)
def _job(a):
    fn, kw, w, h, yaw, ss = a; m = fn(); kw = dict(kw); base = kw.pop('yaw', 35); return render(m, w, h, base if yaw is None else yaw, ss=ss, **kw), len(m)
def sheet(L, name, one, title):
    """L = [(ชื่อ, คำอธิบาย, ฟังก์ชัน, ค่ากล้อง)]   รันแบบ 'python x.py t 215' = ภาพทดสอบเล็กจากมุมอื่น"""
    from multiprocessing import Pool
    test = len(sys.argv) > 1; yaw = float(sys.argv[2]) if len(sys.argv) > 2 else None; w, h = 760, 620; F = lambda s, b=0: ImageFont.truetype(r'C:\Windows\Fonts\%s.ttf' % ('LeelaUIb' if b else 'LeelawUI'), s)
    with Pool(8) as p: out = p.map(_job, [(f, k, w, h, yaw, 1 if test else 2) for _, _, f, k in L], 1)
    S = Image.new('RGB', (w*4+50, (h+110)*-(-len(L)//4)+10), '#3a2415'); d = ImageDraw.Draw(S)
    for i, ((t, s, _, _), (im, c)) in enumerate(zip(L, out)):
        x, y = 10+i % 4*(w+10), 10+i//4*(h+110); S.paste(im, (x, y)); d.rectangle((x, y+h, x+w-1, y+h+99), fill='#f3ebd9'); label(d, x+20, y+h+8, f'{title} {i+1}. {t}', F(36, 1), '#3a2415'); label(d, x+20, y+h+56, s, F(26), '#6b513a'); print(name, i+1, c, 'parts')
        if not test: S.crop((x, y, x+w, y+h+100)).save(f'{one}_{i+1}.png')
    S.save('test_%s_%d.png' % (name, yaw or 0) if test else name+'.png')
