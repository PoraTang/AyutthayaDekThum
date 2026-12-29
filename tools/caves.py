"""Caves and boss grounds: rock shape (3-D field used by world.chunks), ores, crystals, props. Uses its own random numbers."""
import math, random, numpy as np
from scipy.ndimage import gaussian_filter, map_coordinates
from rbx import *
GOLD = 0xD9A62E
def _tile(seed, shape, s):
    n = gaussian_filter(np.random.RandomState(seed).randn(*shape), s, mode='wrap'); return np.clip(n / n.std(), -1.7, 1.7)
N3 = _tile(31, (48, 48, 48), 1.4); N2 = _tile(32, (96, 96), 1.4)
def _at(N, *q): q = np.stack(np.broadcast_arrays(*q)) % N.shape[0]; return map_coordinates(N, q, order=1, mode='grid-wrap') if q.ndim > 1 else map_coordinates(N, q[:, None], order=1, mode='grid-wrap')[0]
def noise(x, y, z): return _at(N3, x, y, z)
def noise2(x, z): return _at(N2, x, z)
def caps(p, a, b, r):
    a, b = np.array(a, float), np.array(b, float); ab = b - a; t = np.clip(((p - a) @ ab) / (ab @ ab), 0, 1); return np.linalg.norm(p - a - t[..., None] * ab, axis=-1) - r
def ells(p, c, r): q = (p - np.array(c, float)) / np.array(r, float); return (np.linalg.norm(q, axis=-1) - 1) * min(r)

class Cave:
    def __init__(s, key, centre, out, mats): s.key, s.c, s.mats = key, centre, mats; l = math.hypot(*out); s.u = (out[0]/l, out[1]/l); s.rooms, s.tuns, s.shafts, s.pools, s.cones = [], [], [], [], []
    def P(s, f, k, y=None): x, z = s.c[0] + s.u[0]*f - s.u[1]*k, s.c[1] + s.u[1]*f + s.u[0]*k; return (x, z) if y is None else (x, y, z)
    def axis(s, x, z):
        """Distance from the middle line of the walkways."""
        p = np.stack(np.broadcast_arrays(x, 0.0, z), -1); return np.minimum.reduce([caps(p, (a[0], 0, a[2]), (b[0], 0, b[2]), 0) for a, b, r in s.tuns])
    def pool(s, x, z):
        d = np.full(np.broadcast(x, z).shape, 1e3)
        for cx, cz, rx, rz, isle in s.pools:
            q = (np.hypot((x - cx)/rx, (z - cz)/rz) - 1) * min(rx, rz) + 2.2*noise2(x/7, z/7)
            if isle: q = np.maximum(q, isle - np.hypot(x - cx, z - cz) + noise2(x/6, z/6))
            d = np.minimum(d, q)
        return d
    def floor(s, x, z):
        f = np.clip(1.0 + 1.1*noise2(x/9, z/9), 0, 2.6) * np.clip((s.axis(x, z) - 6)/7, 0, 1) * np.clip((s.pool(x, z) - 3)/6, 0, 1)
        for c, r in s.rooms[-1:] if s.key == 'naga' else []: f = f * np.clip((np.hypot(x - c[0], z - c[2]) - 54)/10, .15, 1)   # flat boss ground
        return f
    def field(s, p):
        """> 0 rock, < 0 air (studs). The costly detail is only worked out near open space."""
        shape = p.shape[:-1]; p = p.reshape(-1, 3); d = np.minimum.reduce([ells(p, c, r) for c, r in s.rooms] + [caps(p, *t) for t in s.tuns]); sh = np.minimum.reduce([caps(p, *t) for t in s.shafts])
        m = np.minimum(d, sh) < 9
        if m.any(): d[m] = s._detail(p[m], d[m], sh[m])
        return d.reshape(shape)
    def _detail(s, p, d, sh):
        x, y, z = p[:, 0], p[:, 1], p[:, 2]
        d = d + 2.4*noise(x/13, y/13, z/13) + 1.5*noise(x/5 + 9, y/17, z/5); d = np.minimum(d, sh + 1.2*noise(x/6, y/9, z/6)); lump = .8*noise(x/4, y/6, z/4)
        for cx, ty, cz, h, R, up in s.cones:                         # stone icicles: up = grows from the ground
            q = np.nonzero((np.abs(x - cx) < R*1.5 + 9) & (np.abs(z - cz) < R*1.5 + 9))[0]
            if not len(q): continue
            rad = np.hypot(x[q] - cx, z[q] - cz) + lump[q]; v = (ty - y[q]) if up else (y[q] - ty); d[q] = np.maximum(d[q], np.where(v > 0, (R*np.clip(v/h, 0, 1.5) - rad)*.93, -np.hypot(rad, v)))
        return np.maximum(d, s.floor(x, z) - y)
    def near(s, x, z): return math.hypot(x - s.c[0], z - s.c[1]) < 480

LOP = Cave('lop', (152, -2220), (0, 1), (3, 8)); BANG = Cave('bang', (-1628, 1600), (.76, -.65), (11, 8)); NAGA = Cave('naga', (1130, 1560), (-.25, -.97), (3, 13))
CAVES = (LOP, BANG, NAGA)
lx, lz = LOP.c
LOP.rooms = [((lx, 8, lz + 70), (82, 46, 62)), ((lx - 125, 6, lz - 20), (52, 34, 48)), ((lx + 120, 6, lz - 15), (52, 34, 48)), ((lx, 6, lz - 95), (60, 40, 50))]
LOP.tuns = [((lx, 6, lz + 350), (lx, 6, lz + 90), 17), ((lx, 5, lz + 60), (lx - 125, 5, lz - 20), 14), ((lx, 5, lz + 60), (lx + 120, 5, lz - 15), 14), ((lx, 5, lz + 40), (lx, 5, lz - 95), 14)]
Q = BANG.P
BANG.rooms = [(Q(75, 0, 8), (72, 44, 72)), (Q(-10, 115, 6), (52, 34, 52)), (Q(-95, 0, 8), (76, 52, 76)), (Q(-10, -115, 6), (50, 34, 50))]
BANG.tuns = [(Q(360, 0, 6), Q(80, 0, 6), 17), (Q(75, 0, 5), Q(-10, 115, 5), 14), (Q(75, 0, 5), Q(-95, 0, 5), 15), (Q(-95, 0, 5), Q(-10, -115, 5), 14)]
Q = NAGA.P
NAGA.rooms = [(Q(130, 0, 8), (64, 44, 56)), (Q(35, 98, 7), (58, 40, 52)), (Q(20, -98, 7), (68, 42, 62)), (Q(-112, 0, 9), (94, 62, 92))]
NAGA.tuns = [(Q(350, 0, 6), Q(135, 0, 6), 17), (Q(130, 0, 6), Q(35, 98, 6), 14), (Q(130, 0, 6), Q(25, -70, 6), 14), (Q(35, 98, 6), Q(-95, 20, 6), 15), (Q(-5, -78, 6), Q(-95, -20, 6), 15)]
def shaft(c, room, off, r, up=190):
    p, _ = c.rooms[room]; a = off; c.shafts.append(((p[0], 26, p[2]), (p[0] + math.cos(a)*95, up, p[2] + math.sin(a)*95), r))
shaft(LOP, 0, 2.2, 8); shaft(BANG, 2, -.6, 8); shaft(NAGA, 2, .8, 9)
x, z = NAGA.P(12, -112); NAGA.pools.append((x, z, 44, 36, 9)); x, z = LOP.rooms[3][0][0] + 22, LOP.rooms[3][0][2] - 14; LOP.pools.append((x, z, 19, 14, 0)); x, z = BANG.rooms[1][0][0] + 16, BANG.rooms[1][0][2] + 14; BANG.pools.append((x, z, 17, 15, 0))
R = random.Random(77)
def _cones(c):
    out = []
    for ri, (o, r) in enumerate(c.rooms):
        boss = c is NAGA and ri == 3; n = 0
        for _ in range(500):
            if n >= (20 if r[0] > 70 else 13): break
            a, f = R.uniform(0, 6.283), math.sqrt(R.uniform(.02, .72)); x, z = o[0] + math.cos(a)*r[0]*f, o[2] + math.sin(a)*r[2]*f; top = o[1] + r[1]*math.sqrt(1 - f*f)
            if any(math.hypot(x - q[0], z - q[2]) < q[4] + 9 for q in out): continue
            ax, pl = float(c.axis(x, z)), float(c.pool(x, z)); free = ax > 13 and pl > 7 and not (boss and f < .76); h = R.uniform(.28, .55)*top; big = R.uniform(4.2, 7.5)
            if free and n % 3 == 0: t = R.uniform(.34, .5)*top; out += [(x, top*.62, z, top*.5, big, False), (x, t, z, t, big*1.15, True)]; n += 1; continue     # a pair that almost meets
            if free and n % 3 == 1 and top > 30: out += [(x, top*.36, z, top*.6, big, False), (x, top*.58, z, top*.6, big*1.1, True)]; n += 1; continue           # joined pillar
            if top - h < 16: continue
            out.append((x, top - h, z, h, big*.9, False)); n += 1
    return out
for c in CAVES: c.cones = _cones(c)
def cave_near(x, z): return next((c for c in CAVES if c.near(x, z)), None)

# ================= things inside =================
def seg(b, a, c, d, col, mat='SmoothPlastic', d2=None, **k):
    """Round bar between two points (local frame)."""
    v = [c[i] - a[i] for i in range(3)]; L = math.sqrt(sum(q*q for q in v)); return b.part(*[(a[i] + c[i])/2 for i in range(3)], L, d, d2 or d, col, mat, r=(0, math.degrees(math.atan2(-v[2], v[0])), math.degrees(math.asin(v[1]/L))), shape=2 if d2 is None else None, **k)
def crystal(b, x, y, z, h, w, col, tilt, yaw, glow=True, name='P', solid=True):
    """Six-sided looking prism with a pointed end."""
    t, w2 = math.radians(tilt), math.radians(yaw); d = (math.sin(t)*math.sin(w2), math.cos(t), math.sin(t)*math.cos(w2)); q = b.at(x, y, z); q.R = mm(q.R, rot(tilt, yaw, 0))
    q.box(0, -1, 0, w, h + 1, w*.72, col, 'Glass' if glow else 'SmoothPlastic', name=name, solid=solid, tr=.18 if glow and name == 'P' else 0.0)
    q.box(0, -1, 0, w*.72, h + 1, w, shade(col, 1.1), 'Glass' if glow else 'SmoothPlastic', name=name, solid=False, tr=.18 if glow and name == 'P' else 0.0); q.pyramid(0, h, 0, w*.86, w*.86, w*1.15, shade(col, 1.18), 'Neon' if glow else 'SmoothPlastic', name=name, solid=False)
    if glow: q.box(0, 0, 0, w*.3, h*.92, w*.3, shade(col, 1.25), 'Neon', solid=False, shadow=False, name=name)
def cluster(b, s, col, n=5, light=30):
    b.part(0, .2*s, 0, 4.4*s, 2.2*s, 3.8*s, 0x3E3A40, 'Slate', r=(R.uniform(-10, 10), R.uniform(0, 90), 8)); q = None
    for i in range(n): a = i*360/max(n - 1, 1) + R.uniform(-20, 20); crystal(b, math.sin(math.radians(a))*1.1*s*(i > 0), .6*s, math.cos(math.radians(a))*1.1*s*(i > 0), (R.uniform(2.6, 5) if i else R.uniform(6, 8.4))*s, (R.uniform(.7, 1.1) if i else 1.5)*s, col, R.uniform(22, 52) if i else R.uniform(0, 10), a)
    if light: q = b.part(0, 4*s, 0, .4, .4, .4, col, tr=1.0, solid=False); b.light(q, col, light, .8, tag='AlwaysLight')
def shrooms(b, col, n=5, light=0):
    for i in range(n):
        a, f, h = R.uniform(0, 6.3), R.uniform(.3, 2.6), R.uniform(.9, 3.2); x, z, w = math.cos(a)*f, math.sin(a)*f, h*R.uniform(.6, .9)
        b.cyl(x, -.4, z, .22 + h*.06, h + .4, 0xD8E6DC, solid=False, shadow=False); b.cyl(x, h - .12, z, w, .22, shade(col, .8), 'Neon', solid=False, shadow=False); b.cyl(x, h + .08, z, w*.72, .2, col, 'Neon', solid=False, shadow=False); b.cyl(x, h + .26, z, w*.36, .16, shade(col, 1.1), 'Neon', solid=False, shadow=False)
    if light: q = b.part(0, 2.6, 0, .4, .4, .4, col, tr=1.0, solid=False); b.light(q, col, light, .55, tag='AlwaysLight')
def drips(b, h, col, n=5):
    """Thin stone icicles under the ceiling, b at the ceiling."""
    for i in range(n):
        x, z, l, w = R.uniform(-4, 4), R.uniform(-4, 4), R.uniform(.35, 1)*h, R.uniform(.9, 1.8)
        for j in range(3): b.cyl(x, 1.5 - l*(j + 1)/3, z, w*(1 - j*.31), l/3 + .1, shade(col, .82 + .1*j), 'Limestone', solid=False, shadow=False)
def torch(b, y=0, fire=0xFF9A3C, br=1.0, rng=46, h=7.0):
    b.box(0, y - 1, 0, .5, h + .6, .5, 0x4A2E1A, 'Wood'); b.cyl(0, y + h - .5, 0, 1.3, .9, 0x3A3532, 'CorrodedMetal'); t = b.ball(0, y + h + .8, 0, 1.1, fire, 'Neon', solid=False, shadow=False); Inst('Fire', 'Fire', t, size=3.2, heat=5.0, **({} if fire == 0xFF9A3C else dict(Color=C3(fire), SecondaryColor=C3(shade(fire, .6))))); b.light(t, 0xFFC890 if fire == 0xFF9A3C else fire, rng, br*.7, tag='AlwaysLight')
def frame(b, w=11.5, h=14.2, lantern=True):
    for k in (-1, 1): b.box(k*w, -1, 0, 1.5, h + 1, 1.5, 0x5A3A22, 'Wood'); b.part(k*(w - 2.3), h - 2.2, 0, .9, 5.6, .9, 0x4E321D, 'Wood', r=(0, 0, k*-45), solid=False)
    b.box(0, h, 0, w*2 + 3.4, 1.6, 1.7, 0x5A3A22, 'Wood'); b.box(0, h + 1.6, 0, w*2 + 1, .4, 4.4, 0x6B4629, 'WoodPlanks', solid=False)
    if lantern: b.box(w - 1.3, h - 4.2, 0, .12, 3, .12, 0x2B2622, solid=False); t = b.box(w - 1.3, h - 6, 0, 1.1, 1.7, 1.1, 0xFFC36B, 'Neon', solid=False); b.box(w - 1.3, h - 4.3, 0, 1.5, .3, 1.5, 0x3A3532, 'Metal', solid=False); b.light(t, 0xFFC890, 34, .5, tag='AlwaysLight')
def rails(b, L):
    """Mine track along +Z."""
    for k in (-1, 1): b.box(k*2, .28, L/2, .3, .4, L, 0x6E6660, 'CorrodedMetal', solid=False, shadow=False)
    for i in range(int(L/4.5)): b.box(R.uniform(-.2, .2), 0, i*4.5 + 2, 6.2, .3, 1.1, shade(0x5A3A22, R.uniform(.85, 1.1)), 'Wood', solid=False, shadow=False, r=(0, R.uniform(-3, 3), 0))
def cart(b, col, mat):
    for k in (-1, 1):
        b.part(k*2.1, 3, 0, .35, 3.4, 6.4, 0x5C5650, 'CorrodedMetal', r=(0, 0, k*-9)); b.part(0, 3, k*3.2, 4.6, 3.4, .35, 0x5C5650, 'CorrodedMetal', r=(k*9, 0, 0)); b.box(k*2.35, 4.4, 0, .4, .4, 7, 0x3F3A37, 'Metal', solid=False)
        for q in (-1, 1): b.part(k*2, .95, q*2, .4, 1.7, 1.7, 0x3F3A37, 'Metal', shape=2)
    b.box(0, 1.3, 0, 3.6, .4, 5.6, 0x4A443F, 'CorrodedMetal')
    for i in range(11): b.part(R.uniform(-1.4, 1.4), 4.1 + R.uniform(-.2, .7), R.uniform(-2.3, 2.3), 1.6, 1.3, 1.5, col if i % 3 == 0 else 0x5F584F, mat if i % 3 == 0 else 'Slate', r=(i*37, i*51, i*23), solid=False)
def naga(b, s=1.0, col=0x2F6B52, trim=GOLD, eye=0xFF4A2A, stone=False):
    """Seven-headed naga rising from a coil, faces -Z."""
    m = 'Slate' if stone else 'SmoothPlastic'; tm = 'Sandstone' if stone else 'Foil'; pt = [(5.5, 1.2, 5), (0, 1.2, 8), (-5.5, 1.2, 5), (-5, 1.3, 0), (0, 1.6, -2.4), (4, 2.6, .4), (2.6, 4.4, 3.4), (-.6, 6.4, 3.8), (-1.4, 9, 2.4), (-.4, 11.6, .8), (0, 14, 0)]; w = [1.6, 2.1, 2.5, 2.7, 2.8, 2.8, 2.7, 2.6, 2.5, 2.4, 2.3]
    pt = [tuple(v*s for v in q) for q in pt]
    for i, (a, c) in enumerate(zip(pt, pt[1:])):
        d = (w[i] + w[i+1])/2*s; seg(b, a, c, d, shade(col, 1 - .1*(i % 2)), m); b.ball(*c, d*1.02, shade(col, .92), m)
        if i > 4: e = [(a[j] + c[j])/2 for j in range(3)]; b.part(e[0], e[1], e[2] - d*.38, d*.62, d*.62, d*.4, trim, tm, r=(-14, 0, 0), solid=False)
    b.part(0, 15.4*s, .5*s, .9*s, 8.4*s, 8.4*s, shade(col, .86), m, r=(0, 90, 0), shape=2); b.part(0, 15.4*s, .1*s, .7*s, 6.6*s, 6.6*s, trim, tm, r=(0, 90, 0), shape=2, solid=False)
    for i in range(7):
        a = math.radians((i - 3)*27); r = (4.3 if i % 2 else 4.7)*s; h = B(b.o, *b.world(math.sin(a)*r, 15.2*s + math.cos(a)*r*.86, -.6*s), R=mm(b.R, rot(0, 0, -math.degrees(a)*.72))); k = s*(1.15 if i == 3 else .92)
        h.part(0, 0, .1*k, 1.7*k, 1.8*k, 2*k, col, m); h.part(0, -.15*k, -1.5*k, 1.35*k, .75*k, 1.7*k, shade(col, 1.12), m, solid=False); h.part(0, -.85*k, -1.1*k, 1.1*k, .3*k, 1.6*k, shade(col, .7), m, r=(-16, 0, 0), solid=False); h.part(0, -.6*k, -1.5*k, .8*k, .14*k, 1.2*k, 0x8E1F1A, solid=False)
        for q in (-1, 1): h.ball(q*.72*k, .35*k, -.8*k, .5*k, eye, 'Neon', solid=False, shadow=False); h.part(q*.45*k, -.62*k, -2.1*k, .14*k, .6*k, .14*k, 0xF2EBD8, solid=False)
        h.pyramid(0, .8*k, .2*k, 1.5*k, 1.3*k, 2.6*k, trim, tm, solid=False)
def pillar(b, h, c=0x8D7B68, broken=False):
    b.box(0, -1, 0, 9, 2.6, 9, shade(c, .8), 'Sandstone'); b.box(0, 1.6, 0, 7.4, 1.2, 7.4, c, 'Sandstone')
    for i in range(int(h/6)): b.box(R.uniform(-.12, .12), 2.8 + i*6, 0, 5.4, 6, 5.4, shade(c, R.uniform(.86, 1.05)), 'Sandstone', r=(0, R.uniform(-2, 2), 0)); b.box(0, 2.8 + i*6 + 5.5, 0, 5.8, .5, 5.8, shade(c, .74), 'Sandstone', solid=False)
    y = 2.8 + int(h/6)*6
    if broken: b.part(.6, y + .9, 0, 5, 3, 5, shade(c, .8), 'Sandstone', r=(14, 20, 18)); b.part(6.5, 1.4, 5, 5, 8, 5, shade(c, .85), 'Sandstone', r=(80, 35, 0)); return
    b.box(0, y, 0, 8, 1.6, 8, c, 'Sandstone'); b.box(0, y + 1.6, 0, 9.4, 1.2, 9.4, shade(c, .8), 'Sandstone')
# rock look and vein look of each ore: (rock colour, vein colour, material, shape)
ORE = dict(copper=(0x5F584F, 0xD07A3C, 'Metal', 'lump'), coal=(0x3B3937, 0x141416, 'SmoothPlastic', 'lump'), tin=(0x6A665E, 0xDCE3E8, 'Foil', 'lump'), iron=(0x5A4B42, 0xA0592F, 'CorrodedMetal', 'lump'), lead=(0x55555A, 0x7F8797, 'Metal', 'lump'),
           silver=(0x5C5B60, 0xF1F5FA, 'Foil', 'lump'), gold=(0x5A4F44, 0xFFC93C, 'Foil', 'lump'), quartz=(0x6B6470, 0xF4E9F7, 'Glass', 'gem'), ruby=(0x4B3F42, 0xE0263C, 'Glass', 'gem'), emerald=(0x46504A, 0x1FBF6B, 'Glass', 'gem'), topaz=(0x57503F, 0xFFB020, 'Glass', 'gem'),
           namphi=(0x3A4048, 0x5D86C8, 'Metal', 'plate'), leklai=(0x2A2A30, 0x0C0D14, 'Foil', 'drop'), star=(0x2F3040, 0x9FE8FF, 'Neon', 'star'))
def ore(F, i, kind, x, y, z):
    rc, c, m, form = ORE[kind]; o = Inst('Model', 'Ore_%d' % i, F).tag('Ore').attr(Ore=kind); b = B(o, x, y, z, R.uniform(0, 360)); r = b.part(0, 1.5, 0, 6, 4.4, 5.2, rc, 'Slate', r=(8, 0, 6), name='Rock'); o.set('PrimaryPart', Raw('<Ref name="@">%s</Ref>' % r.id))
    b.part(2.3, .7, 1.4, 3.6, 3, 3.8, shade(rc, .86), 'Slate', r=(12, 40, -10)); b.part(-2.2, .6, -1.4, 3.8, 2.6, 3.4, shade(rc, 1.12), 'Slate', r=(-10, 25, 12)); b.part(-.4, 3.4, .5, 3.4, 2.2, 3, shade(rc, 1.06), 'Slate', r=(18, 33, -14), solid=False)
    v = dict(name='Vein', solid=False)
    if form == 'lump':
        for j in range(10): a = j*2.4; f = 2.2 + (j % 3)*.35; b.part(math.cos(a)*f, .7 + (j*.37 % 1)*3.4, math.sin(a)*f, R.uniform(.7, 1.6), R.uniform(.6, 1.3), R.uniform(.7, 1.5), shade(c, R.uniform(.85, 1.12)), m, r=(j*31, j*47, j*17), **v)
    elif form == 'gem':
        for j in range(5): a = j*72 + 20; f = 0 if j == 0 else 1.7; crystal(b, math.sin(math.radians(a))*f, 2.6 if j else 3.6, math.cos(math.radians(a))*f, R.uniform(1.4, 2.4) if j else 3.2, .75 if j else 1.1, c, R.uniform(28, 55) if j else 6, a, name='Vein', solid=False)
    elif form == 'plate':
        for j in range(8): b.part(math.cos(j*.8)*1.9, 2.2 + (j % 3)*.9, math.sin(j*.8)*1.7, 2.2, .35, 1.5, shade(c, .8 + .1*(j % 4)), m, r=(20 + j*21, j*45, j*13), **v)
        b.part(0, 4.7, 0, .7, .7, .7, 0x9CC4FF, 'Neon', r=(45, 45, 0), shadow=False, **v)
    elif form == 'drop':
        for j in range(7): a = j*.9; b.ball(math.cos(a)*1.7*(j > 0), 4.6 - j*.38, math.sin(a)*1.6*(j > 0), 1.9 - j*.16, c, m, **v)
        for j in range(3): b.ball(math.cos(j*2.1)*.7, 5 - j*.2, math.sin(j*2.1)*.7, .28, 0xB46CFF, 'Neon', shadow=False, **v)
    else:
        b.ball(0, 4.3, 0, 2.4, c, m, shadow=False, **v)
        for j in range(8): a = j*45; crystal(b, 0, 4, 0, 1.6 + (j % 2)*.8, .35, c, 60 + (j % 3)*22, a, name='Vein', solid=False)
    if form != 'lump': b.light(r, c if kind != 'leklai' else 0xB46CFF, 16, .8, tag='AlwaysLight')

# what each room holds: guaranteed kinds first, the player goes deeper for the better ones
LOOT = dict(lop=[['copper']*4 + ['coal']*2, ['iron']*4 + ['coal']*2, ['copper']*2 + ['iron']*2 + ['coal']*2, ['silver']*3 + ['quartz']*2 + ['iron']*2],
            bang=[['tin']*4 + ['lead']*3, ['tin']*2 + ['gold']*2 + ['copper'] + ['coal'], ['gold']*3 + ['silver']*2 + ['ruby', 'topaz'] + ['iron'], ['lead']*3 + ['gold'] + ['silver']],
            naga=[['quartz']*3 + ['iron']*2 + ['emerald'], ['quartz']*2 + ['emerald']*2 + ['topaz']*2 + ['ruby'], ['namphi']*4 + ['emerald'] + ['silver']*2, ['leklai']*3 + ['ruby']*2 + ['gold'] + ['star']])
def build(F, DATA):
    CV = F['Caves']
    for c in CAVES:
        used = []
        def fy(x, z):
            """Real ground height: rooms curve up near the walls, so march down through the rock field."""
            y = np.arange(11, -14, -.25); d = c.field(np.stack([np.full(y.shape, float(x)), y, np.full(y.shape, float(z))], -1)); h = np.argmax(d > 0); return float(y[h]) + .12 if h else float(c.floor(x, z))
        def wall(o, r, a, gap):
            """Walk from the middle of a room to the wall in direction a; stop `gap` studs before the rock."""
            t = np.arange(6, max(r) + 20, 1.0); p = np.stack([o[0] + math.cos(a)*t, np.full(t.shape, 11.0), o[2] + math.sin(a)*t], -1); d = c.field(p); h = np.argmax(d > -gap); return (float(p[h, 0]), float(p[h, 2])) if h > 4 else None
        def spot(o, r, gap, apart, axis=10, tries=300):
            for _ in range(tries):
                q = wall(o, r, R.uniform(0, 6.283), gap)
                if q and all(math.hypot(q[0] - u[0], q[1] - u[1]) > (apart + u[2])/2 for u in used) and float(c.axis(*q)) > axis and float(c.pool(*q)) > 5 and np.hypot(q[0] - o[0], q[1] - o[2]) < max(r)*1.02: used.append((*q, apart)); return q
        def ceil(x, z):
            y = np.arange(8, 90, 1.0); d = c.field(np.stack([np.full(y.shape, x), y, np.full(y.shape, z)], -1)); h = np.argmax(d > 0); return float(y[h]) if h else None
        for x, z, rx, rz, isle in c.pools: used.append((x, z, 2))
        for ri, (o, r) in enumerate(c.rooms):
            boss = c is NAGA and ri == 3
            for k in LOOT[c.key][ri]:                       # ores against the walls
                if k == 'star': q = (c.pools[0][0], c.pools[0][1]) if c is NAGA else None      # on the island in the lake
                else: q = spot(o, r, 5.2, 11)
                if q: DATA['ores'].append((k, *q, (fy(*q) + max(fy(q[0] + i, q[1] + j) for i in (-1.8, 1.8) for j in (-1.8, 1.8)))/2))
                else: print('  no place for', c.key, ri, k)
            col = dict(lop=0xBFAE8C, bang=0xB08C66, naga=0x6B6B74)[c.key]
            for i in range(7 if r[0] < 70 else 11):         # hanging stone, rubble
                a, f = R.uniform(0, 6.283), R.uniform(.05, .72); x, z = o[0] + math.cos(a)*r[0]*f, o[2] + math.sin(a)*r[2]*f; y = ceil(x, z)
                if y and y > 17: drips(B(CV, x, y, z), min(9, (y - 11)*.6), col)
            for i in range(9 if r[0] < 70 else 12):
                q = spot(o, r, 2.6, 6, 11, 60)
                if q: b = B(CV, q[0], fy(*q), q[1], R.uniform(0, 360)); s = R.uniform(.7, 1.6); b.part(0, .8*s, 0, 4.4*s, 3*s, 3.6*s, shade(col, R.uniform(.62, .8)), 'Slate', r=(R.uniform(-15, 15), 0, R.uniform(-15, 15))); b.part(2.6*s, .4*s, 1.2*s, 2.2*s, 1.6*s, 2*s, shade(col, .7), 'Slate', r=(20, 40, 10)); b.part(-1.8*s, .3*s, -2.1*s, 1.6*s, 1.2*s, 1.7*s, shade(col, .85), 'Slate', r=(10, 70, 25))
            if c is not NAGA:
                for i in range(5):
                    q = spot(o, r, 7.5, 9, 9)
                    if q: torch(B(CV, q[0], fy(*q), q[1]))
                if ri == 3 or c is BANG and ri == 1:
                    for i in range(5):
                        q = spot(o, r, 3.5, 7, 8)
                        if q: (cluster(B(CV, q[0], fy(*q), q[1]), R.uniform(.7, 1.1), 0xD8C8F0 if c is LOP else 0xFFC45A, 5, 26) if i < 3 else shrooms(B(CV, q[0], fy(*q), q[1]), 0x8CF0C0, 5, 18))
            else:
                hue = ((0x6FD8FF, 0x7CF5C8), (0xB46CFF, 0x6FA8FF, 0xFF7AC8), (0x4FE0E8, 0x57B8FF), (0x49E8A0, 0x3FC8B8))[ri]
                for i in range((6, 13, 9, 8)[ri]):
                    q = spot(o, r, 4, 9, 9)
                    if q: cluster(B(CV, q[0], fy(*q), q[1]), R.uniform(.8, 1.9 if ri == 1 else 1.4), hue[i % len(hue)], R.randint(4, 7), 38 if i % 2 == 0 else 0)
                for i in range((6, 3, 8, 3)[ri]):
                    q = spot(o, r, 3.5, 7, 9)
                    if q: shrooms(B(CV, q[0], fy(*q), q[1]), (0x66F2D0, 0x7FB8FF)[i % 2], 7, 20 if i % 2 else 0)
                for i in range((3, 7, 4, 0)[ri]):           # crystals on the ceiling
                    a, f = R.uniform(0, 6.283), R.uniform(.1, .55); x, z = o[0] + math.cos(a)*r[0]*f, o[2] + math.sin(a)*r[2]*f; y = ceil(x, z)
                    if y: b = B(CV, x, y + .5, z, R=rot(180, R.uniform(0, 360), 0)); cluster(b, R.uniform(.8, 1.4), hue[i % len(hue)], 5, 40 if i % 2 == 0 else 0)
        for a, e, r in c.shafts:                            # daylight falling through the hole
            v = [e[i] - a[i] for i in range(3)]; L = math.sqrt(sum(q*q for q in v)); u = [q/L for q in v]; b = B(CV); g = [a[i] - u[i]*24 for i in range(3)]
            for k, tr in ((1.55, .95), (1.0, .93), (.55, .91)): seg(b, g, [a[i] + u[i]*62 for i in range(3)], r*k, 0xFFF1CF, 'Neon', tr=tr, solid=False, shadow=False, name='Beam')
            q = b.part(*[a[i] + u[i]*30 for i in range(3)], .4, .4, .4, 0xFFFFFF, tr=1.0, solid=False); b.light(q, 0xFFEBC4, 60, 1.3, tag='AlwaysLight'); q = b.part(a[0], 6, a[2], .4, .4, .4, 0xFFFFFF, tr=1.0, solid=False); b.light(q, 0xFFEBC4, 34, .6, tag='AlwaysLight')
            for i in range(9): x, z = a[0] - u[0]*30 + R.uniform(-9, 9), a[2] - u[2]*30 + R.uniform(-9, 9); y = fy(x, z); b.part(x, y + .5, z, R.uniform(1, 2), R.uniform(1, 2.2), R.uniform(1, 2), 0x6FA04A, 'LeafyGrass', r=(R.uniform(-30, 30), R.uniform(0, 90), 20), solid=False) if float(c.pool(x, z)) > 4 else None
        for x, z, rx, rz, isle in c.pools:                  # glow under the water
            for i in range(5 if isle else 2): a = i*1.256; b = B(CV, x + math.cos(a)*rx*.62, -9, z + math.sin(a)*rz*.62); q = b.ball(0, 0, 0, 1.6, 0x6FF2FF, 'Neon', solid=False, shadow=False); b.light(q, 0x4FD8F0, 32, 1.0, tag='AlwaysLight')
        a, e, rr = c.tuns[0]; dx, dz = e[0]-a[0], e[2]-a[2]; L = math.hypot(dx, dz); yw = math.degrees(math.atan2(dx, dz)); T = lambda s_, k=0, parent=CV: B(parent, a[0] + dx*s_/L + dz/L*k, 0, a[2] + dz*s_/L - dx/L*k, yw)
        if c is not NAGA:
            for s_ in range(58, int(L) - 14, 32): frame(T(s_))
            b = T(52); rails(b, L - 40); cart(T(L + 6), *((0xD07A3C, 'Metal') if c is LOP else (0xFFC93C, 'Foil')))
        else:
            for s_ in range(70, int(L) - 10, 38):
                b = T(s_)
                for k in (-1, 1): b.box(k*12, -1, 0, 3, 14.5, 3, shade(0x6E6A62, R.uniform(.85, 1.1)), 'Sandstone', r=(0, R.uniform(-6, 6), 0)); b.box(k*12, 13, 0, 4, 1.2, 4, 0x5A564F, 'Sandstone')
                b.box(0, 14, 0, 29, 2, 3.4, 0x65615A, 'Sandstone'); shrooms(T(s_ + 14, R.choice((-9, 9))), 0x66F2D0, 6, 22); cluster(T(s_ + 24, R.choice((-11, 11))), .6, (0x6FD8FF, 0xB46CFF)[s_ // 38 % 2], 4, 26)
        # the mouth
        m = 44
        for k in (-1, 1): torch(T(m - 6, k*13), rng=40); b = T(m, k*21); b.part(0, 4, 0, 11, 16, 10, 0x7B756A, 'Slate', r=(6, 20*k, 9*k)); b.part(k*5, 1.5, -5, 8, 8, 8, 0x6D675D, 'Slate', r=(12, 44, -8)); b.part(-k*2, 11.5, 1, 7, 7, 8, 0x857E72, 'Slate', r=(20, 10, 16*k))
        if c is NAGA:
            for k in (-1, 1): naga(B(CV, *T(m - 26, k*22).p, yw), 1.15, 0x7D8672, 0xA08E6A, stone=True)
        o, r = c.rooms[-1]
        if c is NAGA:                                       # the giant's hall
            f = B(CV, o[0], 0, o[2], math.degrees(math.atan2(-c.u[0], -c.u[1])))      # local +Z = deep end
            for i, (w_, h_) in enumerate(((46, 1.6), (36, 1.6), (26, 1.6))): f.box(0, i*1.6 - (1 if i == 0 else 0), 62 + i*4, w_, h_ + (1 if i == 0 else 0), 30 - i*7, shade(0x7C6A5C, 1 - .07*i), 'Sandstone')
            f.box(0, 4.8, 74, 15, 5, 9, 0x6B5A4E, 'Sandstone'); f.box(0, 9.8, 77.5, 15, 15, 2.6, 0x5E4F45, 'Sandstone'); f.box(0, 11, 75.9, 11, 12, .6, GOLD, 'Foil', solid=False); f.gable(0, 24.8, 77.5, 17, 7, 3, GOLD, 'Foil')
            for k in (-1, 1): f.box(k*6.6, 9.8, 73.5, 2, 3, 8, GOLD, 'Foil'); f.ball(k*6.6, 14, 70, 2.6, GOLD, 'Foil'); naga(f.at(k*27, 0, 66, k*-14), 1.75)
            for i, a in enumerate((38, 68, 112, 142, 218, 248, 292, 322)): pillar(f.at(math.sin(math.radians(a))*63, 0, math.cos(math.radians(a))*63, a), 24 if i % 3 else 11, broken=i % 3 == 0)
            for a in (50, 90, 130, 180, 230, 270, 310): x, z = math.sin(math.radians(a))*55, math.cos(math.radians(a))*55; q = f.at(x, 0, z); q.cyl(0, 0, 0, 4, 2.4, 0x4A423C, 'Slate'); q.cyl(0, 2.4, 0, 5.2, 1, 0x7A5A2E, 'Metal'); t = q.ball(0, 4.2, 0, 1.6, 0x49E8A0, 'Neon', solid=False, shadow=False); Inst('Fire', 'Fire', t, size=6.0, heat=8.0, Color=C3(0x49E8A0), SecondaryColor=C3(0x1C7F78)); q.light(t, 0x7CF5C8, 52, .7, tag='AlwaysLight')
            for k in (-1, 1):
                for i in range(26): a_, q_ = R.uniform(0, 6.3), R.uniform(0, 5.5); f.cyl(k*17 + math.cos(a_)*q_, 4.8 + max(0, 2.6 - q_*.55)*R.uniform(.3, 1), 60 + math.sin(a_)*q_*.6, 1.2, .25, shade(GOLD, R.uniform(.9, 1.2)), 'Foil', solid=False, shadow=False)
    for i, q in enumerate(DATA['ores']): ore(F['Ores'], i, *q[:1], q[1], q[3], q[2])

def arena(b, kind, r):
    """Open-air boss ground: tiger = Lao tiger band, general = Burmese war camp, spirit = royal ghost's grave."""
    if kind == 'tiger':
        for i in range(13):
            a = i*360/13 + 14
            if 235 < a % 360 < 300: continue                 # way in (west)
            q = b.at(math.sin(math.radians(a))*r, 0, math.cos(math.radians(a))*r, a); s = R.uniform(1, 1.9); q.part(0, 3*s, 0, 9*s, 8*s, 7*s, shade(0x6A6459, R.uniform(.85, 1.1)), 'Slate', r=(R.uniform(-12, 12), 20*i, R.uniform(-12, 12))); q.part(5*s, 1.5*s, -2*s, 5*s, 5*s, 5*s, 0x777064, 'Slate', r=(15, 40, 10))
        for i, a in enumerate((60, 120, 180, 0)):
            q = b.at(math.sin(math.radians(a))*(r - 11), 0, math.cos(math.radians(a))*(r - 11), a); q.box(0, -1, 0, .9, 15, .9, 0x4A2E1A, 'Wood'); q.box(0, 12, 0, 6, .7, .7, 0x4A2E1A, 'Wood'); q.box(0, 4, -.5, 4.6, 8, .25, 0xC9822E, solid=False)
            for j in range(5): q.part(0, 5 + j*1.5, -.66, 4.6, .45, .1, 0x1E1613, r=(0, 0, 14 if j % 2 else -14), solid=False)
            q.ball(0, 14.6, 0, 2, 0xE8DFC8, solid=False); torch(b.at(math.sin(math.radians(a + 24))*(r - 9), 0, math.cos(math.radians(a + 24))*(r - 9)), rng=40)
        q = b.at(r - 20, 0, 0); q.box(0, -.5, 0, 9, 2.4, 12, 0x5F584F, 'Slate'); q.box(1, 1.9, 0, 5, 3, 6, 0x4A2E1A, 'Wood'); q.box(3.2, 1.9, 0, 1, 9, 7, 0x3F2716, 'Wood'); q.box(.6, 4.95, 0, 5.4, .3, 6.4, 0xC9822E, solid=False)
        for k in (-1, 1): seg(q, (3.2, 9, k*3), (1, 13, k*4.6), .8, 0xE8DFC8)
    elif kind == 'general':
        for i in range(11):
            a = i*360/11 + 90
            if 55 < a % 360 < 125: continue                  # way in (east)
            q = b.at(math.sin(math.radians(a))*r, 0, math.cos(math.radians(a))*r, a)
            for j in range(9): q.cyl(-13 + j*3.2, -1, R.uniform(-.2, .2), 2.4, 12 + (j % 2)*1.2, shade(0x6B4629, R.uniform(.8, 1.1)), 'Wood'); q.pyramid(-13 + j*3.2, 11 + (j % 2)*1.2, 0, 2, 2, 2.4, 0x8A6A44, 'Wood', solid=False)
            q.box(0, 7, -1.4, 29, .8, .8, 0x4A2E1A, 'Wood', solid=False)
        for a in (100, 80, 180, 0): q = b.at(math.sin(math.radians(a))*(r - 8), 0, math.cos(math.radians(a))*(r - 8), a); q.box(0, -1, 0, .7, 22, .7, 0x3A2416, 'Wood'); q.box(3.2, 13, 0, 6, 8, .2, 0x9E1F1A, solid=False); q.part(3.2, 17, -.2, .15, 3.6, 3.6, GOLD, 'Foil', r=(0, 90, 0), shape=2, solid=False); q.ball(0, 21.6, 0, 1.4, GOLD, 'Foil', solid=False)
        q = b.at(-r + 19, 0, 0, 90); q.box(0, -.5, 0, 26, 2.3, 18, 0x6B4629, 'WoodPlanks')
        for k in (-1, 1):
            for j in (-1, 1): q.box(k*11, 1.8, j*7, .9, 12, .9, 0x7E1F1A, 'Wood')
        q.slopes(0, 13.6, 0, 0, 15, 7, 22, .5, 0x9E1F1A, 'SmoothPlastic', solid=False); q.box(0, 1.8, 4, 6, 3, 4, 0x7E1F1A, 'Wood'); q.box(0, 4.8, 5.6, 6, 7, .8, GOLD, 'Foil'); q.box(0, 1.85, -3, 7, .1, 11, 0x9E1F1A, solid=False, shadow=False)
        for a in (40, 140, 220, 320): torch(b.at(math.sin(math.radians(a))*(r - 10), 0, math.cos(math.radians(a))*(r - 10)), rng=44)
    elif kind == 'spirit':
        for w_, h_, y in ((20, 1.4, 0), (15, 1.4, 1.4), (10, 1.6, 2.8)): b.box(0, y - (.6 if y == 0 else 0), 24, w_, h_ + (.6 if y == 0 else 0), w_, 0x57524C, 'Sandstone')
        b.box(0, 4.4, 24, 6, 7, 6, 0x4E4943, 'Sandstone'); b.pyramid(0, 11.4, 24, 8, 8, 5, 0x423D38, 'Sandstone'); b.part(0, 7.6, 20.9, 3, 4, .3, 0x7C5CFF, 'Neon', solid=False)
        for i in range(12): a = i*30 + 15; q = b.at(math.sin(math.radians(a))*r*.86, 0, math.cos(math.radians(a))*r*.86, a); q.box(0, -1, 0, 3, R.uniform(4, 6.5), 1, 0x5F5B55, 'Slate', r=(0, 0, R.uniform(-9, 9)))
        for a in (45, 135, 225, 315): q = b.at(math.sin(math.radians(a))*r*.62, 0, math.cos(math.radians(a))*r*.62); q.cyl(0, -.5, 0, 2.4, 4, 0x3F3B38, 'Slate'); t = q.ball(0, 4.6, 0, 1.2, 0x9B7CFF, 'Neon', solid=False, shadow=False); Inst('Fire', 'Fire', t, size=4.0, heat=6.0, Color=C3(0x8C6BFF), SecondaryColor=C3(0x3A2C8C)); q.light(t, 0x9B7CFF, 34, 1.3, tag='AlwaysLight')
