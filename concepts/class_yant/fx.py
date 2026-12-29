"""เอฟเฟกต์และตัวละครร่วม สำหรับภาพอาชีพ ยันต์ และพิธีลงยันต์ (ภาพเท่านั้น)"""
import os, sys
_D = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, os.path.join(_D, '..', 'war_gate'))
import war
from war import *
from body import *
import yantart as YA
VI, CR, WH, LG, BL = 0xB45CFF, 0xFF3A34, 0xFFF0A8, 0xFFD24A, 0x62C8FF
def disc(m, c, r=11, c2=None, seed=1):
    m.cy(0, -1, 0, 2*r, 1, c); m.cy(0, -1.5, 0, 2*r+.6, .5, c, .7); q = random.Random(seed)
    for _ in range(16): a, d = q.uniform(0, 6.28), r*.88*math.sqrt(q.random()); m.b(d*math.cos(a), -.02, d*math.sin(a), q.uniform(.8, 2.2), .05, q.uniform(.5, 1.3), c2 or c, (0, q.uniform(0, 90), 0), q.uniform(.86, 1.12))
def orb(m, x, y, z, d, c, f=1.2): m.ball(x, y, z, d, c, f); m.ball(x, y, z-.02, d*.55, 0xFFFFFF, 1.0) if d > 1.2 else None
def circ(m, x, y, z, r, c, w=.18, n=22, a0=0, a1=360, pitch=0, roll=0, yaw=0, gap=.9):
    with m.at(x, y, z, yaw, 1, pitch, roll):
        for i in range(n): a = math.radians(a0+(a1-a0)*(i+.5)/n); m.bc(r*math.cos(a), 0, r*math.sin(a), w, w, 2*math.pi*r*abs(a1-a0)/360/n*gap, c, (0, -math.degrees(a), 0), 1.2)
def slash(m, x, y, z, r, c, yaw=0, pitch=0, roll=0, a0=0, a1=200, w=.9, n=14):
    """รอยฟันโค้ง หนากลาง ปลายแหลม"""
    with m.at(x, y, z, yaw, 1, pitch, roll):
        for i in range(n): t = (i+.5)/n; a = math.radians(a0+(a1-a0)*t); k = math.sin(math.pi*t)**.7; m.bc(r*math.cos(a), 0, r*math.sin(a), w*k+.08, .1, 2*math.pi*r*abs(a1-a0)/360/n*1.08, c, (0, -math.degrees(a), 0), 1.2); m.bc((r+w*k*.42)*math.cos(a), .02, (r+w*k*.42)*math.sin(a), .12, .13, 2*math.pi*r*abs(a1-a0)/360/n*1.1, WH, (0, -math.degrees(a), 0), 1.2)
def dome(m, x, z, r, c, y=0, n=8, h=1.):
    for i in range(n):
        P = [(x+r*math.cos(t)*math.cos(i*math.pi*2/n), y+h*r*math.sin(t), z+r*math.cos(t)*math.sin(i*math.pi*2/n)) for t in np.linspace(0, math.pi/2, 6)]; [m.bar(a, b, .13, .13, c, 1.2, .05) for a, b in zip(P, P[1:])]
    for t in (.02, .5, .95): circ(m, x, y+h*r*math.sin(t), z, r*math.cos(t), c, .14, 20)
def burst(m, x, y, z, r, c, n=12, seed=0, r0=.5, w=.22):
    q = random.Random(seed)
    for i in range(n): d = V(q.uniform(-1, 1), q.uniform(-.7, 1), q.uniform(-1, 1)); d /= np.linalg.norm(d); p = V(x, y, z); limb(m, p+d*r0, p+d*r*q.uniform(.6, 1), w, w, c, 1.2)
def motes(m, x, y, z, w, h, c, n=16, seed=0, s=.24): q = random.Random(seed); [m.bc(x+q.uniform(-w, w), y+q.uniform(0, h), z+q.uniform(-w, w), s, s, s, c, (q.uniform(0, 90), q.uniform(0, 90), 0), 1.2) for _ in range(n)]
def beam(m, x, z, r, h, c, n=9, y=0): [m.b(x+r*math.cos(i*6.283/n), y, z+r*math.sin(i*6.283/n), .22, h*(1-.12*(i % 3)), .22, c, f=1.2) for i in range(n)]
def bolt(m, a, b, c, n=6, j=.5, w=.18, seed=0):
    q = random.Random(seed); P = [V(*a)+(V(*b)-V(*a))*i/n+(V(*[q.uniform(-j, j) for _ in 'xyz']) if 0 < i < n else 0) for i in range(n+1)]; [limb(m, u, v, w, w, c, 1.2, .08) for u, v in zip(P, P[1:])]
def bird(m, x, y, z, k=1., c=0x1A1620, yaw=0, flap=20, eye=None):
    with m.at(x, y, z, yaw, k):
        m.bc(0, 0, 0, .5, .45, 1.2, c); m.bc(0, .2, -.75, .42, .42, .42, c, f=1.2); m.bc(0, .14, -1.08, .14, .12, .34, 0xC9A03A); m.bc(0, -.02, .85, .6, .08, .7, c); [m.bc(q*.75, .1+math.sin(math.radians(flap))*.4, 0, 1.2, .1, .8, c, (0, 0, q*flap), 1.1) or m.bc(q*1.7, .2+math.sin(math.radians(flap))*1.0, .15, 1.0, .08, .6, c, (0, -q*16, q*(flap+8))) for q in (-1, 1)]
        if eye: m.two(.2, .26, -.9, .1, .1, .1, eye, f=1.2)
def flat(m, Y_, x, y, z, k, c, w=1., prog=1., axis='floor', step=5, f=1.2, d=.07):
    """ลายยันต์จริงเป็นบล็อกเส้นบาง  axis floor=นอนบนพื้น back=ตั้งหันไป -Z"""
    tot = sum(len(p) for p, _, _ in Y_); lim = tot*prog; seen = 0; tip = None
    for P, wd, _ in Y_:
        L = P[:max(0, int(lim-seen))] if lim-seen < len(P) else P; seen += len(P)
        if len(L) < 2: continue
        Q = L[::step]+([L[-1]] if (len(L)-1) % step else []); tr = (lambda p: (x-p[0]*k, y, z-p[1]*k)) if axis == 'floor' else (lambda p: (x-p[0]*k, y-p[1]*k, z)); tip = tr(L[-1])
        for a, b in zip(Q, Q[1:]):
            if math.hypot(a[0]-b[0], a[1]-b[1]) > .5: limb(m, tr(a), tr(b), max(.03, wd*w*k), d, c, f, wd*w*k*.6)
    return tip
# ---- ตัวละคร ----
G_ = GOLD
def body_(sk, bot, top, R, L, plate_=None, w=1.05, fr=(.75, -.35), fl=(-.75, .45), boot=None, hat=None, sashc=RED, face='angry', hair='crew', beard=None, sl=1):
    m = M(); H = fig(m, sk, bot, top, sl, R, L, fr, fl, w, boot=boot, hr=(1, -.5, .4), hl=(-1, -.5, .4))
    if plate_: plate(m, *plate_, w)
    sash(m, sashc, GOLD, w); head(m, sk, hair, face=face, beard=beard, hat=hat); return m, H
def tank(R=(1.7, 2.3, -.9), L=(-1.0, 2.7, -1.5), pr=(-14, 0), sh=(0, 0), weapon=spear):
    m, H = body_(SK2, ('chong', 0x7A1F1C, GOLD), 0x7A1F1C, R, L, (0x8A5A34, GOLD), 1.14, boot=0x4A2C1A, hat=warhat(0xB23428, GOLD), beard='thick'); arms(m, H, GOLD)
    with hold(m, H['R'], *pr): weapon(m)
    x, y, z = H['L']
    with m.at(x, y-.1, z-.25, sh[0], 1, sh[1]):
        m.bc(0, 0, 0, 2.3, 3.4, .24, 0x9C2A22); m.bc(0, 0, -.06, 1.9, 3.0, .24, 0x7A1F1C); [m.bc(q*1.12, 0, -.04, .16, 3.5, .3, GOLD) or m.bc(0, q*1.7, -.04, 2.4, .16, .3, GOLD) for q in (-1, 1)]; m.bc(0, 0, -.2, 1.1, 1.1, .16, GOLD, (0, 0, 45)); m.bc(0, 0, -.26, .7, .7, .16, 0x9C2A22, (0, 0, 45)); m.ball(0, 0, -.36, .44, GOLD)
    return m
def blade(R=(1.9, 2.6, -.9), L=(-1.9, 2.6, -.9), pr=(-40, -20), pl=(-40, 20), glow=None):
    m, H = body_(SK, ('chong', 0x24405F, GOLD), 0x24405F, R, L, None, 1., fr=(.85, -.7), fl=(-.85, .7), boot=0x2A2420, hat=band(0xB23428, GOLD), hair='tail', sashc=0xB23428); vest(m, 0x1C2C44, GOLD); arms(m, H, LTH, (.3, .95))
    for s, p in (('R', pr), ('L', pl)):
        with hold(m, H[s], *p): sword(m, 2.9, b=glow or STEEL)
    m.path([(.3, 4.7, .7), (.6, 4.6, 1.7), (.5, 4.3, 2.6)], (.24, .18), 0xB23428); return m
def gunner(R=(.8, 2.55, -1.1), L=(-.6, 3.1, -1.45), roll=52, pit=0, both=True):
    m, H = body_(SK2, ('chong', 0x3A4A30, 0xB08E55), 0x4A6040, R, L, None, 1.02, boot=0x4A2C1A, hat=wide(0x5A3A22, 0xB23428, WHITE), sashc=0x8A5A34); strap(m, LTH, 1); [m.cy(-.62+.42*i, 3.35-.38*i, -.68, .2, .4, 0xB08E55) for i in range(4)]; m.b(1.2, 1.3, .1, .4, .8, .7, LTH)
    a, b = V(*H['R']), V(*H['L']); u = b-a; u /= np.linalg.norm(u); yv = u; xv = np.cross(yv, V(0, 0, 1)); xv /= np.linalg.norm(xv); m.F.append((m.F[-1][0]@np.stack([xv, yv, np.cross(xv, yv)], 1), m.F[-1][0]@a*m.F[-1][2]+m.F[-1][1], m.F[-1][2])); gun(m); m.F.pop(); return m
def mage(R=(1.8, 2.7, -.9), L=(-1.5, 3.4, -1.1), dark=0, st=True, pr=(0, 0)):
    c, t, g = (0x241C2E, 0x5A2A6E, VI) if dark else (0xF1E6CE, 0xD9A233, LG); m, H = body_(SK if not dark else SK2, ('robe', c, t), c, R, L, None, 1., hat=band(t, GOLD), hair='juk' if not dark else 'long', face='calm' if not dark else 'angry', sashc=t, sl=2); coat(m, 0x3A2A48 if dark else 0xFBF6EA, t, 1.02, .7); beads(m, 0x7A4A2A if not dark else 0xE9E0C8, .66, 11, .19, 3.8, .95, GOLD)
    if st:
        with hold(m, H['R'], *pr): m.cy(0, -2.5, 0, .24, 5.0, WOOD); m.cy(0, 2.2, 0, .44, .3, GOLD); circ(m, 0, 3.2, 0, .7, GOLD, .16, 12, pitch=90); orb(m, 0, 3.2, 0, .8, g)
    x, y, z = H['L']; orb(m, x, y+.6, z-.2, .7, g); return m
def hero(dark=0, R=(1.5, 3.4, -1.2), L=(-1.5, 3.4, -1.2), fr=(.75, -.3), fl=(-.75, .4), face='angry', chest=True):
    """คนร่ายยันต์ ไม่ใส่เสื้อ เห็นรอยสักเรืองแสง"""
    m = M(); c = CR if dark else LG; H = fig(m, SK2 if dark else SK, ('chong', 0x2A2230 if dark else 0xB23428, 0x7A2A8A if dark else GOLD), None, 0, R, L, fr, fl, hr=(1, -.5, .4), hl=(-1, -.5, .4)); sash(m, 0x6A1F2A if dark else 0xF1E6CE, GOLD); head(m, SK2 if dark else SK, 'crew' if not dark else 'tail', face=face, hat=band(0x7A1F1C if dark else 0xF1E6CE, GOLD), eye=0xFF4A3A if dark else 0x15100E); arms(m, H, 0x7A2A8A if dark else GOLD, (.7, .95))
    if chest: m.bc(0, 3.2, -.56, .62, .62, .06, c, (0, 0, 45), 1.2); m.bc(0, 3.2, -.58, .34, .34, .07, SK2 if dark else SK, (0, 0, 45)); [m.bc(q*.62, 3.45-.2*i, -.56, .36-.08*i, .06, .06, c, (0, 0, q*12), 1.2) for q in (-1, 1) for i in range(3)]
    return m
def add(m, m2, x, z, yaw=0, k=1., y=0, skip=0): put(m, lambda: m2, x, z, k, yaw, y, skip)
def lie(m, m2, x, z, yaw, k=1., tilt=78, y=.6):
    with m.at(x, y, z, yaw, k, tilt):
        R, t, q = m.F[-1]; [m.append((kk, R@c*q+t, s*q, R@r, col)) for kk, c, s, r, col in m2]
def shot(P, W, H, yaw=-24, el=15, T=(.72, .7, .84), ss=2, pad=.97): return tint(render(P, W, H, yaw, el, ss, pad), P, T, W, H, yaw, el)
def tint(im, P, T, W, H, yaw, el, pad=.97):
    """เหมือนของ war.py แต่หาส่วนเรืองแสงในครั้งเดียว เร็วกว่า"""
    import k3; w, h = W//2, H//2; y, e = map(math.radians, (yaw, el)); f = V(-math.sin(y)*math.cos(e), -math.sin(e), math.cos(y)*math.cos(e)); r, u = k3.axes(f); C = np.array([c+R@(s/2*V(a, b, d)) for _, c, s, R, _ in P for a in (-1, 1) for b in (-1, 1) for d in (-1, 1)]); a, b = C@r, C@u; cen = r*(a.max()+a.min())/2+u*(b.max()+b.min())/2; sc = min(w/np.ptp(a), h/np.ptp(b))*pad
    I = k3.raster(P, cen, f, r, u, (np.arange(w)+.5-w/2)/sc, (h/2-np.arange(h)-.5)/sc, False)[2]; L_ = np.array([q[4][1] % 1 == .5 for q in P]+[False]); g = Image.fromarray((L_[I]*255).astype(np.uint8)).resize((W, H), Image.BILINEAR); g = np.asarray(g)[..., None]/255.; a = np.asarray(im).astype(float); glow = Image.fromarray(np.clip(a*g, 0, 255).astype(np.uint8))
    b = sum(np.asarray(glow.filter(ImageFilter.GaussianBlur(W*s))).astype(float)*k for s, k in ((.005, .45), (.018, .7), (.05, .8))); return Image.fromarray(np.clip(a*V(*T)*(1-g)+a*1.12*g+b, 0, 255).astype(np.uint8))
def shot(P, W, H, yaw=-24, el=15, T=(.72, .7, .84), ss=2, pad=1.3):
    if pad > 1.1:        # ซูมจนพื้นล้นขอบได้ แต่ห้ามตัดหัวตัวละคร
        import k3; y, e = map(math.radians, (yaw, el)); r, u = k3.axes(V(-math.sin(y)*math.cos(e), -math.sin(e), math.cos(y)*math.cos(e))); C = np.array([c+R@(s/2*V(a, b, d)) for _, c, s, R, _ in P for a in (-1, 1) for b in (-1, 1) for d in (-1, 1)]); a, b = W/np.ptp(C@r), H/np.ptp(C@u); pad = min(pad*a, .98*b)/min(a, b)
    return tint(render(P, W, H, yaw, el, ss, pad), P, T, W, H, yaw, el, pad)
