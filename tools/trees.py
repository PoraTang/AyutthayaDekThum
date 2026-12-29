"""Trees of the game: one function for each species, all plain parts (rounded leaves are blocks with a sphere mesh).
The map holds the FAR half of every tree (trunk and main cushions, marked with far()). The rest is a template in
ReplicatedStorage/Assets/Trees that src/client/Trees.client.lua adds only to the trees near the player."""
import math, random, re
import numpy as np
from rbx import *
R = random.Random(4711)                 # own dice: changing a tree never moves a house
u = R.uniform; S, C, PI = math.sin, math.cos, math.pi
def shade(c, f): c = rgb(c); f = min(f, 250/max(c)) if f > 1 else f; return tuple(int(v*f) for v in c)     # never washes out
def mix(a, b, t): a, b = rgb(a), rgb(b); return tuple(int(a[i] + (b[i] - a[i])*t) for i in range(3))
def blob(b, x, y, z, w, h, d, c, mat='Grass', r=None, shadow=False, solid=False):
    if mat == 'Grass': c = shade(c, 1.3)        # Roblox draws grass darker than its colour
    i = b.part(x, y, z, w, h, d, c, mat, r=r, solid=solid, shadow=shadow, name='Leaf'); i.mesh = True; return i
def far(i, ok=True): i.far = i.far or ok; return i
def seg(b, p, q, d, c, mat='Wood', solid=False, shadow=True):
    v = [q[i] - p[i] for i in range(3)]; n = math.sqrt(sum(t*t for t in v)) or .01
    return b.part(*[(p[i] + q[i])/2 for i in range(3)], n + d*.22, d, d, c, mat, r=(0, math.degrees(math.atan2(-v[2], v[0])), math.degrees(math.asin(max(-1, min(1, v[1]/n))))), shape=2, solid=solid, shadow=shadow, name='Trunk')
def limb(b, pts, d0, d1, c, solid=False, shadow=True, knots=True, mat='Wood', keep=0):
    if solid:                               # main trunks bend and thin out softly
        P = [pts[0], *pts, pts[-1]]; pts = [tuple(.5*(2*B_[j] + (C_[j] - A[j])*t + (2*A[j] - 5*B_[j] + 4*C_[j] - D[j])*t*t + (3*B_[j] - A[j] - 3*C_[j] + D[j])*t**3) for j in range(3)) for A, B_, C_, D in zip(P, P[1:], P[2:], P[3:]) for t in (0, .5)] + [pts[-1]]
    n = len(pts) - 1
    for i in range(n):
        d = d0 + (d1 - d0)*i/max(n - 1, 1); far(seg(b, pts[i], pts[i + 1], d, shade(c, 1 + .025*(i % 2)), mat, solid, shadow), solid or i < keep)
        if knots and i: b.ball(*pts[i], d*1.04, c, mat, solid=False, shadow=False)
def roots(b, n, r, d, c, h=2.6, o=0.):
    for i in range(n): a = o + i*2*PI/n + u(-.25, .25); q = r*u(.8, 1.2); limb(b, [(C(a)*d*.25, h, S(a)*d*.25), (C(a)*q*.55, h*.32, S(a)*q*.55), (C(a)*q, -.5, S(a)*q)], d*.5, d*.3, shade(c, .93), shadow=False)
def lobe(b, x, y, z, w, h, c, tuft=4, top=True, bloom=None, nb=0, shadow=True, mat='Grass'):
    """One cushion of leaves: dark underneath, sunlit on top, small sprays that break the round edge."""
    ry = u(0, 180); far(blob(b, x, y, z, w, h, w*u(.86, 1), shade(c, .8), mat, r=(u(-6, 6), ry, u(-6, 6)), shadow=shadow))
    if top: far(blob(b, x + u(-.04, .04)*w, y + h*.17, z + u(-.04, .04)*w, w*.8, h*.78, w*.76, shade(c, 1.1), mat, r=(u(-8, 8), ry + 40, u(-8, 8))))
    o = u(0, 6)
    for i in range(tuft):
        a = o + i*2*PI/tuft + u(-.3, .3); e = u(-.35, 1); k = w*u(.34, .5)
        blob(b, x + C(a)*C(e)*w*.44, y + S(e)*h*.47, z + S(a)*C(e)*w*.44, k, k*.5, k*.8, shade(c, .92 + .42*max(e, 0) + u(-.06, .06)), mat, r=(u(-15, 15), -math.degrees(a), -28 + 40*e))
    for i in range(nb): a, e = u(0, 6.28), u(.05, 1.3); k = w*u(.13, .22); blob(b, x + C(a)*C(e)*w*.46, y + S(e)*h*.52, z + S(a)*C(e)*w*.46, k, k*.62, k, bloom, 'SmoothPlastic', r=(u(-30, 30), u(0, 90), 0))
def ring(b, n, r, y, w, h, c, o=None, jit=.12, **k):
    o = u(0, 6) if o is None else o
    for i in range(n): a = o + i*2*PI/n + u(-jit, jit); q = r*u(.9, 1.1); lobe(b, C(a)*q, y + u(-.12, .12)*h*2, S(a)*q, w*u(.9, 1.1), h*u(.9, 1.1), shade(c, u(.94, 1.06)), **k)
def petals(b, r, n, c):
    for i in range(n): a, q = u(0, 6.28), r*math.sqrt(u(.05, 1)); w = u(.7, 2.2); blob(b, C(a)*q, .03, S(a)*q, w, .1, w*u(.5, .9), shade(c, u(.92, 1.04)), 'SmoothPlastic', r=(0, u(0, 180), 0))
def cloth(b, y, d, cs, h=1.1):
    for i, c in enumerate(cs): b.cyl(0, y + i*h*.96, 0, d*(1 + .02*(i % 2)), h, c, 'Fabric', solid=False, shadow=False)
    b.ball(0, y + h*len(cs)/2, -d*.5, .95, cs[0], 'Fabric', solid=False, shadow=False)
    for k, c in ((-1, cs[0]), (1, cs[-1])): b.part(k*.45, y - .5, -d*.53, .7, 2.6, .14, c, 'Fabric', r=(5, 0, k*9), solid=False, shadow=False)
def sub(b, p, r): return Sized(b.o, *b.world(*p), R=mm(b.R, r), s=b.s)
# ---------- sacred and big trees ----------
def bodhi(b, holy=True):
    g, w = 0x6C9C3E, 0x8E7C68
    limb(b, [(0, -1, 0), (.2, 5, .2), (-.3, 9.5, 0), (0, 13, 0)], 4.3, 2.6, w, solid=True)
    for a, r in ((.6, 1.2), (2.6, 1.3), (4.6, 1.15)): limb(b, [(C(a)*r, -1, S(a)*r), (C(a)*r*.8, 5, S(a)*r*.8), (C(a)*r*1.4, 10, S(a)*r*1.4)], 2.3, 1.5, shade(w, .92), shadow=False)
    roots(b, 7, 6, 2.6, w)
    for i in range(5): a = .3 + i*1.257; limb(b, [(C(a)*1, 9.6, S(a)*1), (C(a)*4.4, 13, S(a)*4.4), (C(a)*8, 15.6, S(a)*8)], 1.5, .9, w)
    ring(b, 8, 9.4, 16.4, 8.4, 5.8, g, tuft=4); ring(b, 5, 5.2, 20.2, 8.4, 5.8, shade(g, 1.08), tuft=4); lobe(b, 0, 23, 0, 8.4, 5.4, shade(g, 1.16), tuft=5)
    for i in range(9): a, r = u(0, 6.28), u(8, 12); blob(b, C(a)*r, u(12.4, 13.8), S(a)*r, 1.5, u(2.2, 3.6), 1.3, shade(g, u(.85, 1)))
    if holy:
        cloth(b, 4, 4.9, (0xE9A62B, 0xF2E7CF, 0xE9A62B))
        for i in range(3): a = .9 + i*2.1; limb(b, [(C(a)*9.6, -.4, S(a)*9.6), (C(a)*6.4, 13.6, S(a)*6.4)], .5, .5, 0xB4926A); b.cyl(C(a)*8.6, 3.9, S(a)*8.6, .74, .9, (0xD8412F, 0xF2B632, 0xF2E7CF)[i], 'Fabric', solid=False, shadow=False)
def banyan(b):
    g, w = 0x47742F, 0x75655A
    limb(b, [(0, -1, 0), (.3, 6, 0), (0, 11, .3)], 4.4, 3.2, w, solid=True)
    for i in range(6): a = i*1.047 + u(-.2, .2); r = u(1.7, 2.5); limb(b, [(C(a)*r*1.5, -1, S(a)*r*1.5), (C(a + .3)*r, 5, S(a + .3)*r), (C(a + .5)*r*.8, 10.5, S(a + .5)*r*.8)], 1.7, 1.1, shade(w, u(.86, 1.08)), shadow=False)
    roots(b, 8, 7.6, 2.4, w, 2)
    for i in range(6): a = i*1.047 + .2; limb(b, [(C(a), 9, S(a)), (C(a)*6, 12.2, S(a)*6), (C(a)*9.4, 14.6, S(a)*9.4)], 1.7, .9, w)
    for i in range(9): a = i*.7 + u(-.1, .1); r = u(6, 11.5); limb(b, [(C(a)*r, 13, S(a)*r), (C(a)*r + u(-.4, .4), 6, S(a)*r), (C(a)*r + u(-.6, .6), -.5, S(a)*r)], .42, .66, shade(w, u(.9, 1.15)), shadow=False, knots=False)
    for i in range(12): a, r, l = u(0, 6.28), u(4, 13), u(3, 7.5); b.box(C(a)*r, 13.4 - l, S(a)*r, .16, l, .16, 0x9A8468, 'Wood', solid=False, shadow=False)
    ring(b, 8, 12, 15.6, 11, 5.6, g, tuft=4); ring(b, 5, 6, 18.6, 11, 5.6, shade(g, 1.1), tuft=4); lobe(b, 0, 20.6, 0, 10, 5, shade(g, 1.2), tuft=5)
def takian(b):
    g, w = 0x4F7B37, 0x6B4C38
    limb(b, [(0, -1, 0), (0, 10, 0), (.3, 20, .2), (0, 29, 0)], 4, 2, w, solid=True); roots(b, 6, 5.4, 2.8, w, 4.6)
    for i in range(8): a, y = i*2.4, 17 + i*1.5; limb(b, [(0, y, 0), (C(a)*(6.4 - i*.4), y + 2.6, S(a)*(6.4 - i*.4))], .9, .7, w, shadow=False)
    ring(b, 5, 6, 21, 7.6, 4.6, g, tuft=4); ring(b, 4, 4.4, 25.6, 7.2, 4.6, shade(g, 1.08), tuft=4); ring(b, 3, 2.6, 29.6, 6.2, 4.4, shade(g, 1.16), tuft=3); lobe(b, 0, 33, 0, 5, 4.2, shade(g, 1.25), tuft=4)
    cloth(b, 4.6, 4.5, (0xD93A5E, 0xF2B632, 0x3E9A5A, 0x3B76B8, 0xEE7FA8), .8)
    b.box(0, 0, -6.4, 4.6, 1.5, 2, 0x7A4A26, 'WoodPlanks', solid=False); b.box(0, 1.5, -6.4, 4.8, .14, 2.2, 0xB3261E, 'Fabric', solid=False, shadow=False)
    for x, c in ((-1.5, 0xF2B632), (1.5, 0xF2B632), (-.7, 0xF7EFE2), (.7, 0xEE7FA8)): b.cyl(x, 1.6, -6.4, .5, .5, 0xE9DFC8, solid=False, shadow=False); b.ball(x, 2.35, -6.4, .75, c, 'Grass', solid=False, shadow=False)
    b.cyl(0, 1.6, -6.4, .8, .7, 0xC9952E, 'Metal', solid=False, shadow=False)
    for x in (-.15, 0, .15): b.box(x, 2.2, -6.4, .06, 1.3, .06, 0xB3261E, solid=False, shadow=False); b.ball(x, 3.5, -6.4, .12, 0xFF8A3A, 'Neon', solid=False, shadow=False)
def mango(b):
    g, w = 0x3F7231, 0x5E4632
    limb(b, [(0, -1, 0), (.3, 3.4, 0), (0, 6.6, .3)], 2.3, 1.8, w, solid=True); roots(b, 5, 2.8, 1.5, w, 1.6)
    for i in range(4): a = .4 + i*1.57; limb(b, [(0, 5.6, 0), (C(a)*2.4, 8, S(a)*2.4), (C(a)*4.4, 10, S(a)*4.4)], 1, .7, w, shadow=False)
    ring(b, 6, 4.9, 10.2, 6.2, 4.8, g, tuft=4); ring(b, 4, 2.7, 13, 5.6, 4.4, shade(g, 1.12), tuft=4); lobe(b, 0, 15, 0, 5, 3.8, shade(g, 1.22), tuft=4)
    for i in range(8): a, r, y = i*.785 + u(-.2, .2), u(5.6, 7.4), u(6.2, 7.6); b.box(C(a)*r, y + .4, S(a)*r, .08, 1.8, .08, 0x6E7F3A, solid=False, shadow=False); blob(b, C(a)*r, y, S(a)*r, .72, 1.15, .66, R.choice((0xF0B52E, 0xD9BE3A, 0x9DB243)), 'SmoothPlastic', r=(0, u(0, 90), 14))
# ---------- palms ----------
def tan(b):                                 # ton tan: the fan palm that stands along Ayutthaya's rice fields
    w = 0x5F564C; H = 25
    limb(b, [(0, -1, 0), (.1, 6, 0), (0, 13, .15), (.1, 19, 0), (0, H, 0)], 2.1, 1.5, w, solid=True); b.cyl(0, -.6, 0, 3, 1.6, shade(w, .85), 'Wood', solid=False)
    for i in range(6): b.cyl(0, 3 + i*3.6, 0, 2.2 - i*.07, .26, shade(w, .78), 'Wood', solid=False, shadow=False)
    for i in range(22):
        t = i/21; e = math.radians(-46 + 122*t); a = i*2.4; c = mix(0x8C7A45, 0x5F8F45, min(1, t*3.2)) if t < .22 else mix(0x47763A, 0x759C4A, t); l = 3.1
        d = (C(a)*C(e), S(e), S(a)*C(e)); p = (0, H + .4, 0); q = tuple(p[j] + d[j]*l for j in range(3)); seg(b, p, q, .26, 0x8D9A4E, shadow=False)
        yaw = -math.degrees(a); f = tuple(p[j] + d[j]*(l + 1.5) for j in range(3)); roll = (0, 74, -74, 38, -38)[i % 5] + u(-10, 10)
        far(blob(b, *f, 3.5, .2, 4.3, c, 'SmoothPlastic', r=(roll, yaw, math.degrees(e)), shadow=i % 3 == 0))
        for k in (-1, 0, 1):                 # the pointed fingers of the fan
            m = B(None, *f, R=rot(roll, yaw, math.degrees(e))); s_ = math.radians(k*42); z = m.world(C(s_)*1.25, 0, S(s_)*1.55); o = sub(b, z, mm(m.R, rot(0, -k*42, 0))); blob(o, 0, 0, 0, 2.9, .16, 1.15, shade(c, .92 + .1*(k == 0)), 'SmoothPlastic')
    for i in range(6): a = i*1.05; b.ball(C(a)*1.25, H - .9 - .5*(i % 2), S(a)*1.25, 1.15, 0x33262B, solid=False, shadow=False); b.ball(C(a)*1.25, H - .45 - .5*(i % 2), S(a)*1.25, .8, 0x8E9A4A, solid=False, shadow=False)
def palm(b):                                # coconut
    w = 0x927A5C; pts = [(0, -1, 0), (.3, 5, 0), (1.2, 11, 0), (2.8, 17, 0), (4.6, 22.4, 0)]
    limb(b, pts, 1.75, 1.05, w, solid=True); b.ball(0, .3, 0, 2.7, shade(w, .85), 'Wood', solid=False)
    x, y = 4.7, 22.8
    for i in range(14):
        a = i*2.4; t = i/13; up = -16 + 78*t; c = mix(0x3C6A2A, 0x6A9640, t); p = (x, y, 0); e = up; yaw = -math.degrees(a)
        for j, (l, wd) in enumerate(((3.7, 1.25), (3.9, 1.6), (3.6, .85))):
            r_ = math.radians(e); q = (p[0] + C(a)*C(r_)*l, p[1] + S(r_)*l, p[2] + S(a)*C(r_)*l); m = [(p[k] + q[k])/2 for k in range(3)]
            for sg in (-1, 1): n_ = B(None, *m, R=rot(0, yaw, e)); z = n_.world(0, -.12*wd, sg*wd*.33); o = sub(b, z, mm(n_.R, rot(sg*30, 0, 0))); far(blob(o, 0, 0, 0, l*1.3, .13, wd*.74, shade(c, 1.08 if sg > 0 else .9), 'SmoothPlastic', shadow=j == 1 and i % 3 == 0 and sg > 0), j < 2 and sg == (1 if i % 2 else -1))
            p = q; e -= 27 + 7*j
    for i in range(5): a = i*1.26; b.ball(x + C(a)*1, y - .8, S(a)*1, 1.25, (0x8FA64A, 0x7A9440, 0xA9813F)[i % 3], solid=False, shadow=False)
def banana(b):
    def stem(x, z, h, d, n, lean, o):
        tx, tz = x + C(lean)*h*.08, z + S(lean)*h*.08
        limb(b, [(x, -.6, z), ((x + tx)/2, h*.5, (z + tz)/2), (tx, h, tz)], d, d*.7, 0x9DAE62, knots=False, keep=9); seg(b, (x, -.4, z), (x, h*.3, z), d*1.12, 0x8A6E45, shadow=False)
        for i in range(n):
            a = o + i*2.4; t = i/max(n - 1, 1); up = 24 + 46*t; L = h*.36*u(.92, 1.1); wd = L*.5; c = mix(0x3E7A2A, 0x6FA840, t); yaw = -math.degrees(a); p = (tx, h - .1, tz); e = up
            for j, l in enumerate((L, L*.95)):
                r_ = math.radians(e); q = (p[0] + C(a)*C(r_)*l, p[1] + S(r_)*l, p[2] + S(a)*C(r_)*l); m = [(p[k] + q[k])/2 for k in range(3)]
                for sg in (-1, 1): n_ = B(None, *m, R=rot(0, yaw, e)); z_ = n_.world(0, .02, sg*wd*.23); o_ = sub(b, z_, mm(n_.R, rot(-sg*16, 0, 0))); far(blob(o_, 0, 0, 0, l*1.3, .13, wd*.62, shade(c, 1.05 if sg > 0 else .93), 'SmoothPlastic', shadow=j == 0 and sg > 0 and i % 2 == 0), h > 5 and sg == (1 if i % 2 else -1))
                if j == 0: seg(b, p, q, .2, 0xBFD07A, 'SmoothPlastic', shadow=False)
                p = q; e -= 58
        return tx, tz
    tx, tz = stem(0, 0, 9.6, 1.5, 8, 0, 0); stem(-2.3, 1.5, 6.6, 1.1, 6, 2.5, 1); stem(1.9, 2, 3.8, .7, 4, 1, 2)
    for a in (2.2, 4.4): blob(b, tx + C(a)*1.1, 7.2, tz + S(a)*1.1, .9, 4.6, .2, 0xA08350, r=(0, -math.degrees(a) + 90, 0))
    limb(b, [(tx, 9.3, tz), (tx + 1.3, 9, tz - 1.2), (tx + 1.7, 6.6, tz - 1.6), (tx + 1.7, 4.6, tz - 1.6)], .3, .22, 0x8FA050, shadow=False)
    for i in range(4):
        for j in range(5): a = j*1.257 + i*.5; blob(b, tx + 1.7 + C(a)*(.72 - i*.08), 7.9 - i*.68, tz - 1.6 + S(a)*(.72 - i*.08), .34, .95, .34, (0xE3C23E, 0xCFC247, 0xA9B848, 0x8FAA44)[i], 'SmoothPlastic', r=(S(a)*22, 0, -C(a)*22))
    blob(b, tx + 1.7, 3.9, tz - 1.6, .95, 1.7, .95, 0x7E2B49, 'SmoothPlastic')
def bamboo(b):
    for i in range(8):
        a, r = i*2.4, .5 + .22*i; h = u(17, 23); k = 3 + r*2.2; x, z = C(a)*r, S(a)*r; c = R.choice((0x8DAA48, 0x7A9C40, 0xA9B24F)); P = lambda t: (x + C(a)*k*t**2.4*1.25, h*(t - .1*t**4), z + S(a)*k*t**2.4*1.25); pts = [P(t) for t in (0, .3, .58, .82, 1)]; pts[0] = (x, -.8, z)
        limb(b, pts, .62, .3, c, knots=False, mat='SmoothPlastic', shadow=i % 2 == 0, keep=2)
        for t in (.12, .24, .4, .52): p = P(t); b.cyl(p[0], p[1], p[2], .78 - .2*t, .14, shade(c, .72), solid=False, shadow=False)
        for j, t in enumerate((.62, .8, .97)):
            p = P(t); g = mix(0x4C7A2E, 0x7BA443, u(0, 1)); w_ = (4.4, 4.2, 3)[j]*u(.85, 1.15); aa = a + (0, 1.2, -.8)[j]; q = (p[0] + C(aa)*w_*.2, p[1], p[2] + S(aa)*w_*.2); far(blob(b, *q, w_, w_*.42, w_*.8, g, r=(u(-12, 12), -math.degrees(a), -24), shadow=j == 1), j > 0)
            for v in range(6): m = a + v*1.047 + u(-.3, .3); l = u(2.2, 3.4); blob(b, q[0] + C(m)*w_*.5, q[1] - .35 - .2*l*(v % 2), q[2] + S(m)*w_*.46, l, .12, .5, shade(g, u(.8, 1.08)), 'SmoothPlastic', r=(u(-25, 25), -math.degrees(m), u(-52, -22)))
    for i in range(7): a = i*.9; blob(b, C(a)*3, .08, S(a)*3, u(1.4, 2.6), .16, 1.2, 0xB49A58, r=(0, u(0, 180), 0))
# ---------- flowering trees ----------
def golden(b):                              # ratchaphruek
    g, w, y = 0x7DA445, 0x85705A, 0xFFD12E
    limb(b, [(0, -1, 0), (.4, 4, 0), (.1, 8, .3)], 1.5, 1.15, w, solid=True); roots(b, 4, 2, 1, w, 1)
    for i in range(5): a = i*1.257; limb(b, [(0, 6.6, 0), (C(a)*2.6, 10, S(a)*2.6), (C(a)*5, 12.2, S(a)*5)], .8, .5, w, shadow=False)
    ring(b, 5, 4.8, 12.8, 5.6, 3.8, g, tuft=3, bloom=y, nb=3); ring(b, 3, 2.2, 15.2, 5.4, 3.8, shade(g, 1.1), tuft=3, bloom=y, nb=4); lobe(b, 0, 16.8, 0, 4.2, 3, shade(g, 1.16), tuft=3, bloom=y, nb=4)
    for i in range(26):
        a = i*2.4; r = 2 + 5.4*math.sqrt(i/26); l = u(2.8, 4.4); t = 12 - r*.1 + u(-.3, .5)
        for f, wd, c_ in ((.18, .78, 0xF5B921), (.5, .62, y), (.82, .36, 0xFFE67A)): far(blob(b, C(a)*r, t - l*f, S(a)*r, wd, l*.42, wd, c_, 'SmoothPlastic', shadow=f == .5 and i % 4 == 0), f == .5 and i % 2 == 1)
    petals(b, 7, 12, y)
def flame(b):                               # thong kwao, flame of the forest: flowers on nearly bare crooked branches
    w, c = 0x6A594C, 0xF0561E
    limb(b, [(0, -1, 0), (.9, 3.4, .2), (-.2, 7, 0), (.7, 10, .3)], 1.8, 1.1, w, solid=True); roots(b, 5, 2.4, 1.2, w, 1.2)
    tips = []
    for i in range(6):
        a = i*1.047 + u(-.2, .2); r = u(5, 6.4); y = u(11, 14.4); k = a + u(-.35, .35); m = (C(a)*r*.5, 8.6 + u(0, 1), S(a)*r*.5); q = (C(k)*r, y, S(k)*r); limb(b, [(.2, 6.4 + i*.4, 0), m, q], .9, .55, w, shadow=False, keep=1); tips.append(q)
        q2 = (C(a + .6)*r*.72, y + 2.2, S(a + .6)*r*.72); limb(b, [m, q2], .45, .4, w, shadow=False); tips.append(q2)
    tips += [(.8, 16, .4), (-1.4, 15.2, -1), (0, 12.6, 0)]
    for i, q in enumerate(tips): lobe(b, q[0], q[1] + .5, q[2], u(3.8, 5), u(2.3, 3), R.choice((c, 0xF4682A, 0xE24A1E)), tuft=5, bloom=0xFFA23A, nb=3, shadow=i % 2 == 0, mat='Sand')
    for i in range(6): a = i*1.05; blob(b, C(a)*4.2, 9.8 + u(0, 1), S(a)*4.2, 2, .5, 1.7, 0x6E9440, r=(u(-20, 20), u(0, 90), u(-20, 20)))
    petals(b, 7.5, 16, c)
def frangipani(b):                          # lan thom of the temples: fat forked arms, stars of leaves, white flowers
    w = 0x857A6E; limb(b, [(0, -1, 0), (.3, 2.4, .1), (0, 4.4, 0)], 1.7, 1.45, w, solid=True); roots(b, 4, 1.9, 1.2, w, 1)
    for i in range(4):
        a = i*1.57 + .3; m = (C(a)*2.4, 6.6 + .3*(i % 2), S(a)*2.4); limb(b, [(0, 3.8, 0), m], .92, .8, w, keep=1); b.ball(*m, .84, w, 'Wood', solid=False, shadow=False)
        for k in (-.55, .12, .62):
            r = u(4, 5.2) if k != .12 else 2.9; t = (C(a + k)*r, u(8.6, 9.8) + (1.7 if k == .12 else 0), S(a + k)*r); limb(b, [m, t], .58, .5, w, shadow=False); o = u(0, 6); far(blob(b, t[0], t[1] + .15, t[2], 3.5, .7, 3.5, 0x4E8A3A, 'SmoothPlastic', shadow=True)); far(blob(b, t[0], t[1] + .72, t[2], 1.7, .5, 1.7, 0xFFF8EA, 'SmoothPlastic'))
            for j in range(6): v = o + j*1.047; e = u(-16, 14); blob(b, t[0] + C(v)*1.25, t[1] + .3 + S(math.radians(e))*1.1, t[2] + S(v)*1.25, 2.9, .16, 1.1, mix(0x3F7A32, 0x6FA046, u(0, 1)), 'SmoothPlastic', r=(0, -math.degrees(v), e), shadow=j % 3 == 0)
            for j in range(5): v = o + j*1.257 + .5; blob(b, t[0] + C(v)*.62, t[1] + .95, t[2] + S(v)*.62, 1.15, .3, .8, 0xFFF8EA, 'SmoothPlastic', r=(0, -math.degrees(v), 24))
            b.ball(t[0], t[1] + .95, t[2], .55, 0xFFC93C, solid=False, shadow=False)
    petals(b, 5, 9, 0xFFF6E4)
def sakura(b):
    w, c = 0x4E362C, 0xF2A3C0
    limb(b, [(0, -1, 0), (-.7, 3, 0), (.4, 6, .4), (0, 8.6, 0)], 1.8, 1.1, w, solid=True); roots(b, 5, 2.2, 1.2, w, 1.1)
    for i in range(5): a = i*1.257 + .4; limb(b, [(0, 5.6 + i*.4, 0), (C(a)*3, 8.4, S(a)*3), (C(a)*6, 10, S(a)*6)], .85, .5, w, shadow=False, keep=1)
    ring(b, 5, 5.8, 10.6, 6.2, 3.6, c, tuft=5, bloom=0xFFE3EC, nb=3, mat='Sand'); ring(b, 4, 3, 13, 5.8, 3.6, shade(c, 1.04), tuft=5, bloom=0xFFEFF4, nb=3, mat='Sand'); lobe(b, 0, 14.8, 0, 5, 3.2, 0xFBC9DB, tuft=5, bloom=0xFFF3F7, nb=3, mat='Sand')
    petals(b, 7.5, 16, 0xF7C0D4)
# ---------- water side, Japan town, haunted ----------
def lamphu(b):                              # the river tree where fireflies gather
    g, w = 0x6B9148, 0x6E6152
    limb(b, [(0, -1.5, 0), (.6, 3.5, 0), (.1, 7.4, .3), (.4, 10.4, 0)], 2, 1.2, w, solid=True); roots(b, 6, 3.6, 1.4, w, 2)
    for i in range(16): a, r = i*2.4, 3.2 + .27*i; h = u(.9, 2); b.part(C(a)*r, h/2 - .3, S(a)*r, .3, h, .3, shade(w, u(.85, 1.1)), 'Wood', r=(u(-8, 8), 0, u(-8, 8)), solid=False, shadow=False)
    for i in range(6): a = i*1.047; limb(b, [(0, 6.4, 0), (C(a)*3.4, 9.8, S(a)*3.4), (C(a)*6.4, 10.8, S(a)*6.4)], .9, .5, w, shadow=False)
    ring(b, 6, 6, 11.6, 5.8, 3.8, g, tuft=3); ring(b, 4, 3.2, 14, 5.8, 3.8, shade(g, 1.1), tuft=3); lobe(b, 0, 16, 0, 5, 3.4, shade(g, 1.2), tuft=4)
    for i in range(30): a, r = i*2.4, 4 + 4.2*math.sqrt(i/30); l = u(2.6, 4.6); blob(b, C(a)*r, 10.8 - l*.4, S(a)*r, .44, l, .32, mix(0x4A7034, 0x769A48, u(0, 1)), 'SmoothPlastic', r=(u(-7, 7), u(0, 180), u(-7, 7)), shadow=i % 4 == 0)
    for i in range(26): a, e = u(0, 6.28), u(-.5, 1.2); b.ball(C(a)*C(e)*8.2, 11 + S(e)*6.4, S(a)*C(e)*8.2, .3, 0xE8FF7A, 'Neon', solid=False, shadow=False)
def pine(b):
    w, g = 0x5A4032, 0x2F6140
    limb(b, [(0, -1, 0), (1.5, 3.2, .3), (.2, 6.6, -.2), (-1.5, 9.8, .3), (-.3, 13, 0)], 1.8, .9, w, solid=True); roots(b, 5, 2.4, 1.2, w, 1.1)
    for x, y, z, d, a0 in ((5.4, 6.6, 1, 6.4, .3), (-4.8, 8.4, -1.6, 6, .2), (3, 10, -3.6, 5.2, .1), (-4.4, 11.6, 2.2, 5, .7), (2.6, 12.8, 1.6, 4.6, .9), (-.4, 15, 0, 5.6, 1)):
        limb(b, [(.4 if y < 9 else -1, y - 1.8, 0), (x*.55, y - .5, z*.55), (x, y - .4, z)], .7, .5, w, shadow=False); far(blob(b, x, y, z, d, 1.4, d*.84, shade(g, .8), r=(0, u(0, 90), 0), shadow=True))
        for i in range(5): v = i*1.257 + a0; blob(b, x + C(v)*d*.27, y + .55, z + S(v)*d*.25, d*.46, 1.25, d*.42, shade(g, u(1, 1.22)))
        far(blob(b, x, y + 1.05, z, d*.5, 1.2, d*.46, shade(g, 1.36)))
def dead(b):
    w = 0x5B5049
    limb(b, [(0, -1, 0), (.8, 4.4, 0), (-.4, 9, .4), (.8, 13, 0), (.2, 17, .3)], 2.3, .9, w, solid=True); roots(b, 6, 4, 1.7, w, 2)
    blob(b, .5, 5, -1.1, 1, 1.8, .6, 0x1E1816, 'SmoothPlastic')
    for i in range(6):
        a = i*2.4 + .3; y = 7.4 + i*1.5; l = 6 - i*.55; m = (C(a)*l*.55, y + 1.2, S(a)*l*.55); limb(b, [(.1, y - .6, 0), m, (C(a + .5)*l, y + 3.4, S(a + .5)*l)], .8, .45, w, keep=9); q = (C(a - .5)*l*.95, y + 1.4 + u(-.6, 1.4), S(a - .5)*l*.95); limb(b, [m, q], .36, .3, w, shadow=False)
        seg(b, (C(a + .5)*l, y + 3.4, S(a + .5)*l), (C(a + 1)*l*1.05, y + 5, S(a + 1)*l*1.05), .24, w, shadow=False)
        if i % 2 == 0: b.box(m[0], y - 2.6, m[2], .14, 3.8, .14, 0x6F7148, 'Grass', solid=False, shadow=False); blob(b, m[0], y - 2.4, m[2], .7, 2, .5, 0x74784C)
    for x, y, z in ((-2.4, 11.2, -1.2), (.2, 17.6, .3)): blob(b, x, y, z, 1.3, .62, .6, 0x17161A, 'SmoothPlastic', r=(0, 30, 18)); b.ball(x + .55, y + .42, z - .3, .46, 0x17161A, solid=False, shadow=False); blob(b, x + .82, y + .4, z - .46, .5, .14, .14, 0x3A342E, 'SmoothPlastic', r=(0, 30, 0))
KINDS = dict(bodhi=bodhi, banyan=banyan, takian=takian, mango=mango, tan=tan, palm=palm, banana=banana, bamboo=bamboo, golden=golden, flame=flame, frangipani=frangipani, lamphu=lamphu, sakura=sakura, pine=pine, dead=dead)

# ---------- putting them on the map ----------
class P:                                    # one recorded part
    __slots__ = ('p', 'R', 's', 'c', 'mat', 'cls', 'shape', 'name', 'solid', 'tr', 'shadow', 'far', 'mesh')
class Rec(B):
    """Draws nothing: remembers every part in the frame of the tree."""
    def __init__(q, o, x=0, y=0, z=0, yaw=0, R=None): super().__init__(o, x, y, z, yaw, R)
    def part(q, x, y, z, sx, sy, sz, color, mat='SmoothPlastic', r=None, cls='Part', shape=None, name='P', solid=True, tr=0.0, shadow=True, anchored=True):
        i = P(); i.p, i.R, i.s, i.c, i.mat, i.cls, i.shape, i.name, i.solid, i.tr, i.shadow = q.world(x, y, z), mm(q.R, rot(*r)) if r else q.R, (sx, sy, sz), color, mat, cls, shape, name, solid, tr, shadow; i.far = solid; i.mesh = False
        if q.o is not None: q.o.append(i)
        return i
def sub(b, p, r): return Rec(b.o, *b.world(*p), R=mm(b.R, r))
SHAPES = 2                                  # two different trees of every species
def shapes():
    o = {}
    for k in KINDS:
        for v in range(SHAPES): R.seed('%s%d' % (k, v)); l = []; KINDS[k](Rec(l)); o[k, v] = l
    return o
def tint(c, t): return shade(c, t) if t != 1 else c
def put(l, parent, p=(0, 0, 0), RR=I3, s=1.0, t=1.0):
    for q in l:
        w = mv(RR, tuple(v*s for v in q.p)); b = B(parent, *(a + c for a, c in zip(p, w)), R=mm(RR, q.R))
        i = b.part(0, 0, 0, *(v*s for v in q.s), tint(q.c, t) if q.name == 'Leaf' else q.c, q.mat, cls=q.cls, shape=q.shape, name=q.name, solid=q.solid, tr=q.tr, shadow=q.shadow)
        if q.mesh: Inst('SpecialMesh', 'M', i, MeshType=Tok(3))
def solids(root, skip=('Nature', 'Labels', 'NPCs', 'Mounts', 'Ores', 'Herbs'), thin=0):
    """Boxes round everything built on the map except nature, sorted into 40 stud squares."""
    g = {}
    def walk(i):
        for q in i.kids:
            if q.props and q.props[0].startswith('<CoordinateFrame name="CFrame"') and 'name="size"' in q.props[1]:
                c = [float(v) for v in re.findall(r'>(-?[\d.e+-]+)<', q.props[0])]; z = [float(v) for v in re.findall(r'>(-?[\d.e+-]+)<', q.props[1])]; R_ = c[3:]
                e = [sum(abs(R_[3*a + k])*z[k] for k in range(3))/2 for a in range(3)]
                if e[1] < .3 and c[1] < 1 or max(e[0], e[2]) < thin: continue          # paving, blades of grass
                b = (c[0], c[1], c[2], *e)
                for a in range(int((c[0] - e[0])//40), int((c[0] + e[0])//40) + 1):
                    for k in range(int((c[2] - e[2])//40), int((c[2] + e[2])//40) + 1): g.setdefault((a, k), []).append(b)
            if q.kids and not q.name.startswith(('Tree_', 'Bush')): walk(q)      # other plants are not buildings
    for f in root.kids:
        if f.name not in skip: walk(f)
    return {k: np.array(v) for k, v in g.items()}
def plant(root, assets, asked, wet, paddy):
    """Runs after the whole map is built: every old tree that is still standing gets its new body on the same spot,
    so houses, grass and roads never move. asked = {model id: (kind, frame, size)} from kit.tree. Returns the list for the client."""
    d = random.Random(88); sh = shapes(); out = []; cnt = {}; spots = {}
    for n in root.kids:                     # the cloth of the two haunted takian trees now belongs to the tree itself
        for i in [i for i in n.kids if i.name == 'TakianCloth']: n.kids.remove(i); STATS['parts'] -= 1; spots[re.search('<X>(.*?)</X><Y>.*?</Y><Z>(.*?)</Z>', i.props[0]).groups()] = 1
    haunt = [tuple(map(float, q)) for q in spots]
    def walk(i):
        for q in i.kids:
            if q.id in asked: grow(q, *asked[q.id])
            elif q.kids: walk(q)
    box = solids(root); leaves = {k: (np.array([q.p for q in l if q.far and q.name == 'Leaf']).reshape(-1, 3), np.array([max(q.s[0], q.s[2])*.42 for q in l if q.far and q.name == 'Leaf']), np.array([q.s[1]*.35 for q in l if q.far and q.name == 'Leaf'])) for k, l in sh.items()}
    def hits(k, x, y, z, yaw, s):           # how many cushions of leaves would grow into a building
        p, r, h = leaves[k]; a = math.radians(yaw); X = x + (p[:, 0]*C(a) + p[:, 2]*S(a))*s; Z = z + (p[:, 2]*C(a) - p[:, 0]*S(a))*s; Y = y + p[:, 1]*s
        near = [box[q] for q in ((int((x + i*24)//40), int((z + j*24)//40)) for i in (-1, 0, 1) for j in (-1, 0, 1)) if q in box]
        if not near: return 0
        n = np.unique(np.concatenate(near), axis=0); r = r*s; h = h*s
        return int(((np.abs(X[:, None] - n[:, 0]) < n[:, 3] + r[:, None]) & (np.abs(Z[:, None] - n[:, 2]) < n[:, 5] + r[:, None]) & (np.abs(Y[:, None] - n[:, 1]) < n[:, 4] + h[:, None])).any(1).sum())
    fit = [0, 0, 0]
    left = {}
    def grow(m, kind, b, s):
        first = kind
        x, y, z = b.p; wild = d.random(); near = min((math.dist((x, z), h) for h in haunt), default=99)
        if near < 5: kind = 'takian'
        elif s >= .85 and kind in ('mango', 'banana') and wet(x, z) and wild < .75: kind = 'lamphu'
        elif s >= .85 and kind == 'palm' and wild < (.85 if paddy(x, z) else .45): kind = 'tan'
        elif s > 1 and kind == 'bodhi' and wild < .45: kind = 'banyan'
        elif s > 1 and kind == 'bodhi' and wild < .7: kind = 'takian'
        if kind in ('banyan', 'takian', 'tan'): s = min(s, 1.15)
        v = d.randrange(SHAPES); s = round(s, 2); t = round(d.uniform(.93, 1.07), 2); yaw = round(d.uniform(0, 360) if kind != 'takian' else math.degrees(math.atan2(b.R[2], b.R[0])), 1)
        h0 = hits((kind, v), x, y, z, yaw, s)
        if h0 and kind != 'takian':         # turn it, take the slimmer species, then a smaller one, until it clears the house
            best = (h0, kind, yaw, s)
            for f in (1, .88, .76, .66, .56):
                for k in dict.fromkeys((kind, first)):
                    for w in range(4):
                        t_ = hits((k, v), x, y, z, yaw + w*83, s*f)
                        if t_ < best[0]: best = (t_, k, (yaw + w*83) % 360, round(s*f, 2))
                if best[0] == 0: break
            if best[0] > (4 if first in ('golden', 'flame', 'frangipani') else 2):   # flowers along the roads stay unless badly buried; no room for a wide crown here: a tall palm keeps its leaves above the roofs
                for k in ('tan', 'palm', 'banana'):
                    for f in (1, .8):
                        for w in range(4):
                            t_ = hits((k, v), x, y, z, yaw + w*83, s*f)
                            if t_ < best[0]: best = (t_, k, (yaw + w*83) % 360, round(s*f, 2))
                    if best[0] == 0: break
            fit[0] += 1; fit[1] += best[0] == 0; _, kind, yaw, s = best; left[min(best[0], 6)] = left.get(min(best[0], 6), 0) + 1
        fit[2] += h0 > 0 and best[0] > 0 if kind != 'takian' else h0 > 0
        STATS['parts'] -= count(m); m.kids.clear(); m.name = 'Tree_' + kind; m.tag('Tree').attr(Id=len(out) + 1); put([q for q in sh[kind, v] if q.far], m, b.p, rot(0, yaw, 0), s, t)
        out.append((kind + str(v), round(x, 2), round(y, 2), round(z, 2), yaw, s, t)); cnt[kind] = cnt.get(kind, 0) + 1
    def count(m): return sum((q.cls in ('Part', 'WedgePart')) + count(q) for q in m.kids)
    n0 = STATS['parts']; walk(root); print('trees that touched a building', fit[0], 'cleared', fit[1], 'still touching', fit[2], 'by how many cushions', dict(sorted(left.items()))); n1 = STATS['parts']; f = Inst('Folder', 'Trees', assets)
    for (k, v), l in sh.items(): put([q for q in l if not q.far], Inst('Folder', k + str(v), f))
    print('trees', len(out), cnt, 'parts in the map %d -> %d' % (n0, n1), 'templates', STATS['parts'] - n1); print('  far/near parts', {k: (sum(q.far for q in l), len(l)) for (k, v), l in sh.items() if v == 0})
    return out
def table(out): return '-- Generated by tools/build.py: species, x, y, z, turn, size, tint\nreturn {\n' + ',\n'.join('{"%s",%g,%g,%g,%g,%g,%g}' % q for q in out) + '\n}\n'
