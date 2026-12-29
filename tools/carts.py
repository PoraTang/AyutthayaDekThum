"""Ox carts: six designs on one Thai cart frame (big spoked wheels, twin beams that meet and sweep up in front, yoke, outer axle guards).
Origin on the ground, facing -Z, axle at z 3.6. Animals come from animals.py, so they already have joints to walk with."""
import math, random, re
import numpy as np
from rbx import *
import animals as A
from trees import shade, solids
R = random.Random(77); u = R.uniform; S, C, PI = math.sin, math.cos, math.pi
GOLD, IRON, ROPE = 0xE0A92E, 0x4A4E54, 0xB79D68
AX = 3.6; WR = 4.0; WX = 3.75
K = dict(solid=False)
def blob(b, x, y, z, w, h, d, c, mat='Sand', r=None, shadow=False, solid=False): i = b.part(x, y, z, w, h, d, c, mat, r=r, solid=solid, shadow=shadow); Inst('SpecialMesh', 'M', i, MeshType=Tok(3)); return i
def seg(b, p, q, d, c, mat='Wood', solid=False, shadow=True):
    v = [q[i] - p[i] for i in range(3)]; n = math.sqrt(sum(t*t for t in v)) or .01
    return b.part(*[(p[i] + q[i])/2 for i in range(3)], n + d*.22, d, d, c, mat, r=(0, math.degrees(math.atan2(-v[2], v[0])), math.degrees(math.asin(max(-1, min(1, v[1]/n))))), shape=2, solid=solid, shadow=shadow)
# ---------- oxen ----------
OXH = [(.5, 5.8, -4.75), (1.0, 6.15, -4.7), (1.4, 6.65, -4.65), (1.62, 7.25, -4.6), (1.62, 7.85, -4.6), (1.45, 8.4, -4.65)]
def ox(c, muz=0x3A302B, horn=0x8E8172, cloth=None, trim=A.G, flowers=False):
    m = A.buf(c, tuple2hex(shade(c, .86)), muz, horn, 0x120D0A, None, .62, 0x2A211B, OXH, 0x2A2320)
    m.b(0, 6.65, -2.0, 1.35, 1.0, 1.7, c, (6, 0, 0), 1.04); m.b(0, 7.2, -1.85, 1.0, .5, 1.1, c, (8, 0, 0), 1.08)          # hump
    m.b(0, 3.15, -3.35, .42, 1.7, 1.9, c, (-14, 0, 0), .9); m.b(0, 2.55, -2.6, .4, .8, 1.5, c, f=.86)                          # dewlap
    A.halter(m, 0x9C1F1B if cloth else ROPE); A.bell(m)
    if cloth: A.bcloth(m, cloth, trim, 3.0, 1.8)
    for i, (k, p, z, r, col, t, mat) in enumerate(m):       # leaner than a buffalo
        if p[2] > -3.9: p[0] *= .84; z[0] *= .86
    if flowers: A.flowers(m, 11, -4.5, 3.6); m.h(0, .95, -.5, 1.2, .3, .4, 0xF7D046); m.h(0, 1.1, -.5, .5, .45, .45, 0xD94A2B)
    return m
def tuple2hex(c): return c[0] << 16 | c[1] << 8 | c[2]
OXEN = {}
for n, a in dict(OxCream=(0xE6D6BC, 0x8C7466, 0xC9BBA2), OxTan=(0xB07A48,), OxRed=(0x8A4A2C,), OxGrey=(0x9A938C,), OxWhite=(0xF3ECE0, 0xC79A8A, 0xE0A92E, 0x9C1F1B, A.G, True)).items():
    OXEN[n] = ((lambda a: lambda: ox(*a))(a), 'Ox', A._buf, 0, .92)      # joints: rig Ox in src/shared/HorseRig.lua
# ---------- frame ----------
def curve(b, pts, d0, d1, c, mat='Wood', n=3, shadow=True):
    P = [pts[0], *pts, pts[-1]]; q = [tuple(.5*(2*b_[j] + (c_[j] - a[j])*t + (2*a[j] - 5*b_[j] + 4*c_[j] - d[j])*t*t + (3*b_[j] - a[j] - 3*c_[j] + d[j])*t**3) for j in range(3)) for a, b_, c_, d in zip(P, P[1:], P[2:], P[3:]) for t in [i/n for i in range(n)]] + [pts[-1]]
    for i in range(len(q) - 1): seg(b, q[i], q[i + 1], d0 + (d1 - d0)*i/(len(q) - 2), shade(c, 1 + .03*(i % 2)), mat, shadow=shadow)
def wheel(b, x, z, c, tyre=IRON, hub=None, spokes=14):
    sg = 1 if x > 0 else -1; w = b.at(x, WR, z); k_ = 'Wheel1' if x < 0 else 'Wheel2'; hub = hub or shade(c, .8); n = 20
    for i in range(n):
        a = i*360/n; r = math.radians(a); l = 2*PI*WR/n
        for rad, t, wd, col, m in ((WR - .5, .62, .62, shade(c, 1 + .07*(i % 2)), 'Wood'), (WR - .1, .2, .7, tyre, 'Metal')): w.part(0, C(r)*rad, S(r)*rad, wd, t, l*(rad/WR)*1.04, col, m, r=(a, 0, 0), name=k_, shadow=rad < WR - .3, **K)
    for i in range(spokes):
        a = (i + .5)*360/spokes; r = math.radians(a); w.part(0, C(r)*2.1, S(r)*2.1, .3, 2.9, .36, shade(c, 1.12), 'Wood', r=(a, 0, 0), name=k_, shadow=False, **K)
    for d, l, off, col, m in ((1.5, 1.3, 0, hub, 'Wood'), (1.7, .24, .35, tyre, 'Metal'), (1.7, .24, -.35, tyre, 'Metal'), (1.0, 1.9, 0, shade(c, .7), 'Wood')): w.part(sg*off, 0, 0, l, d, d, col, m, shape=2, name=k_ if d != 1.5 else k_.replace('Wheel', 'Hub'), shadow=False, **K).attr(R=WR)
def frame(b, c, trim=None, tyre=IRON, rails=True, planks=False, tip=None):
    d = shade(c, .78); t = trim or d; tip = tip or t
    for x in (-1, 1):
        wheel(b, x*WX, AX, c, tyre, trim); curve(b, [(x*1.75, 4.15, 9), (x*1.7, 4.15, 1), (x*.62, 4.4, -2.8), (x*.24, 5.5, -7.4), (x*.08, 6.4, -9.4)], .55, .42, d)
        curve(b, [(x*4.8, 4.9, -1.5), (x*4.8, 4.15, .6), (x*4.8, 3.98, AX), (x*4.8, 4.15, 6.6), (x*4.8, 4.9, 8.7)], .46, .46, d, n=2); b.part(x*4.8, 4, AX, .8, .8, .8, shade(c, .65), 'Wood', shape=2, shadow=False, **K)
    curve(b, [(0, 6.2, -9), (0, 7.6, -10.8), (0, 9.6, -11.7), (0, 11.6, -11.3)], .62, .26, d); b.ball(0, 11.8, -11.25, .42, tip, 'Metal' if trim else 'Wood', shadow=False, **K)
    for y, z in ((7.0, -10.2), (8.4, -11.3)): b.cyl(0, y - .1, z, .82, .22, t, 'Metal' if trim else 'Wood', shadow=False, **K)
    b.part(0, 4, AX, 10.4, .6, .6, d, 'Wood', shape=2, **K)
    for z in (.4, 6.8): b.part(0, 4.05, z, 10.2, .42, .42, d, 'Wood', shape=2, shadow=False, **K)
    for i in range(5): b.box(-1.84 + i*.92, 4.42, 3.6, .88, .26, 10.2, shade(c, .95 + .06*(i % 2)), 'WoodPlanks', shadow=i == 2, **K)
    for z in (-1.3, 3.6, 8.4): b.box(0, 4.2, z, 4.9, .3, .4, d, 'Wood', shadow=False, **K)
    # yoke over the two necks
    curve(b, [(-4.3, 7.15, -8.6), (-3.5, 6.75, -8.7), (-2.1, 6.95, -8.7), (0, 6.5, -8.7), (2.1, 6.95, -8.7), (3.5, 6.75, -8.7), (4.3, 7.15, -8.6)], .46, .46, shade(c, 1.1), n=2)
    for x in (-3.15, -1.15, 1.15, 3.15): seg(b, (x, 7.4, -8.7), (x*1.0, 4.9, -8.6), .2, shade(c, 1.2), shadow=False)
    for x in (-.2, .2): b.part(x, 6.25, -8.75, .16, .9, .8, ROPE, 'Sand', r=(0, 0, x*60), shadow=False, **K)
    for x in (-2.15, 2.15): curve(b, [(x - 1, 5.0, -8.6), (x, 4.25, -8.8), (x + 1, 5.0, -8.6)], .14, .14, ROPE, 'Sand', n=2, shadow=False)
    if rails:
        for x in (-1, 1):
            top = lambda z: 6.75 + .032*(z - 3.4)**2; X = lambda y: x*(2.32 + (y - 4.6)*.12)
            curve(b, [(X(top(z)), top(z), z) for z in (-2.3, .6, 3.5, 6.4, 9.6)], .36, .36, shade(c, 1.08), n=2); b.box(x*2.36, 4.55, 3.6, .3, .36, 10.6, d, 'Wood', shadow=False, **K); b.box(X(5.75), 5.65, 3.6, .2, .22, 10.4, d, 'Wood', shadow=False, **K)
            if trim: b.ball(X(top(-2.3)), top(-2.3) + .15, -2.4, .5, trim, 'Metal', shadow=False, **K); b.ball(X(top(9.6)), top(9.6) + .15, 9.7, .5, trim, 'Metal', shadow=False, **K)
            if planks:
                for i in range(3): b.part(x*(2.42 + .07*i), 5.1 + i*.62, 3.6, .22, .58, 10.3, shade(c, .92 + .08*(i % 2)), 'WoodPlanks', r=(0, 0, -x*7), shadow=False, **K)
            else:
                for i in range(12):
                    z = -1.3 + i*.89; y = top(z); seg(b, (x*2.34, 4.6, z), (X(y), y, z), .19, shade(c, 1.15), shadow=False)
                    b.ball(X(6.2), 6.2, z, .32, trim or shade(c, .9), 'Metal' if trim else 'Wood', shadow=False, **K)
        for y in (5.0, 5.7): b.box(0, y, 8.6, 4.8, .24, .24, d, 'Wood', shadow=False, **K)
        for i in range(6): b.box(-1.9 + i*.76, 4.6, 8.6, .18, 1.5, .18, shade(c, 1.12), 'Wood', shadow=False, **K)
    b.box(0, 5.25, -1.1, 4.4, .28, 1.7, shade(c, 1.12), 'WoodPlanks', shadow=False, **K)
def team(b, a, a2=None, rein=0x5A3A22):
    for x, k in ((-2.15, a), (2.15, a2 or a)): A.build(b.at(x, 0, -5.9), k)
    for x in (-1, 1): curve(b, [(x*1.7, 5.9, -10.9), (x*1.2, 6.9, -6.5), (x*.5, 6.6, -1.4)], .09, .09, rein, 'SmoothPlastic', n=2, shadow=False)
# ---------- things on board ----------
def sack(b, x, y, z, c=0xD2B98A, yaw=0, s=1.):
    q = b.at(x, y, z, yaw); blob(q, 0, .8*s, 0, 1.9*s, 1.8*s, 1.5*s, c, 'Sand', shadow=True); q.cyl(0, 1.55*s, 0, .5*s, .22*s, 0x8A6A3A, 'Sand', shadow=False, **K); blob(q, 0, 1.95*s, 0, .85*s, .5*s, .7*s, shade(c, 1.08), 'Sand')
def pot(b, x, y, z, s=1., c=0x9A4F30, band=None):
    b.cyl(x, y, z, .8*s, .2*s, shade(c, .8), 'Sand', shadow=False, **K); blob(b, x, y + .85*s, z, 1.55*s, 1.5*s, 1.55*s, c, 'Sand', shadow=True); b.cyl(x, y + 1.45*s, z, .8*s, .4*s, shade(c, .92), 'Sand', shadow=False, **K); b.cyl(x, y + 1.8*s, z, 1.1*s, .16*s, shade(c, 1.12), 'Sand', shadow=False, **K)
    if band: b.cyl(x, y + .8*s, z, 1.6*s, .2*s, band, 'Sand', shadow=False, **K)
def basket(b, x, y, z, d=1.7, h=1.1, fill=None, c=0xB98A4A):
    for i in range(3): b.cyl(x, y + i*h/3, z, d*(.8 + .1*i), h/3, shade(c, .9 + .12*(i % 2)), 'Sand', shadow=i == 1, **K)
    if fill:
        for i in range(6): a = i*1.047; b.ball(x + C(a)*d*.26, y + h + .1, z + S(a)*d*.26, d*.32, shade(fill, u(.88, 1.1)), shadow=False, **K)
        b.ball(x, y + h + .3, z, d*.34, fill, shadow=False, **K)
def sheaf(b, x, y, z, yaw=0, r=0, c=0xD9B04E):
    q = B(b.o, *b.world(x, y, z), R=mm(b.R, rot(0, yaw, 0)))
    for i in range(5): v = (i - 2)*.2; seg(q, (v*.6, .1 + .18*(i % 2), -1.5), (v, .1 + .2*(i % 2), 1), .3, shade(c, .92 + .06*i), 'Sand', shadow=i == 2); blob(q, v*2, .15 + .22*(i % 2), 1.6, .4, .4, 1.4, shade(c, 1.12), 'Sand', r=(8, v*40, 0))
    q.box(0, -.1, -.3, 1, .6, .2, 0x8A6A3A, 'Sand', shadow=False, **K)
def lantern(b, x, y, z, c=0xFFB25A):
    b.box(x, y + .5, z, .06, .9, .06, 0x2A211B, shadow=False, **K); b.cyl(x, y + .42, z, .6, .12, 0x3A2A1C, 'Wood', shadow=False, **K); q = blob(b, x, y, z, .75, .95, .75, c, 'Neon'); b.cyl(x, y - .52, z, .5, .1, 0x3A2A1C, 'Wood', shadow=False, **K); b.light(q, rng=20, br=1.2)
def arch(b, z0, z1, r=2.75, y=6.9, c=0xC79F5C, rows=6, n=9, rib=0x6B4326, lift=.0, sq=.95):
    L = (z1 - z0)/rows; w = PI*r/n*1.12
    for i in range(n):
        a = PI*(i + .5)/n; t = math.degrees(a) - 90
        for j in range(rows): z = z0 + (j + .5)*L; f = lift*((2*(j + .5)/rows - 1)**2); b.part(C(a)*r, y + S(a)*(r*sq + f), z, w, .16, L*1.02, shade(c, (.86, 1.04)[(i + j) % 2]), 'Sand', r=(0, 0, t), shadow=j % 2 == 0, **K)
    for z in [z0 + (z1 - z0)*k/3 for k in range(4)]:
        f = lift*((2*(z - z0)/(z1 - z0) - 1)**2)
        for i in range(n): p, q = PI*i/n, PI*(i + 1)/n; e = r + .1; seg(b, (C(p)*e, y + S(p)*(e*sq + f), z), (C(q)*e, y + S(q)*(e*sq + f), z), .22, rib, shadow=False)
    for a in (0, 45, 90, 135, 180): p = math.radians(a); seg(b, (C(p)*(r + .16), y + S(p)*(r + .16)*sq + S(p)*lift*.5, z0 - .2), (C(p)*(r + .16), y + S(p)*(r + .16)*sq + S(p)*lift*.5, z1 + .2), .18, rib, shadow=False)
def flag(b, x, z, h, c, trim=GOLD, base=4.6):
    b.cyl(x, base, z, .2, h, 0x5A3A22, 'Wood', **K); b.pyramid(x, base + h, z, .5, .3, .9, 0xC9CED3, 'Metal', shadow=False, **K)
    for i in range(4): w = 3.4 - i*.0; b.part(x, base + h - .7 - i*.62, z + 1.5 - i*.18, .1, .62, 2.9 - i*.36, c if i % 3 else trim, 'Fabric', r=(0, 6, 0), shadow=False, **K)
# ---------- the six carts ----------
def farm(b):
    frame(b, 0x9A6B40); team(b, 'OxCream', 'OxTan')
    for i, (x, z) in enumerate(((-1.1, .9), (1.0, 1.1), (-1.05, 2.9), (1.05, 3.1))): sack(b, x, 4.7, z, (0xD6BE90, 0xCBAF7C)[i % 2], u(-20, 20), 1.05)
    sack(b, 0, 6.2, 2, 0xDCC698, 70, .95)
    for k in range(3):
        for i in range(3 - k): sheaf(b, -1.35 + k*.68 + i*1.35, 4.9 + k*.85, 6.4, u(-5, 5))
    basket(b, 1.1, 5.55, -1.1, 1.3, .7, 0xE08A2E); b.at(-1.2, 5.55, -1).part(0, .5, 0, 1, 1.4, 1, 0xB07A3C, 'Sand', shape=0, shadow=False, **K)
    lantern(b, 2.75, 6.7, 9.9)
def family(b):                              # kwian prathun
    frame(b, 0x855632); team(b, 'OxRed', 'OxTan'); arch(b, .6, 9.6, 2.8, 6.8, lift=.55); arch(b, -2.6, .9, 2.35, 7.0, 0xB58B4A, 3, 7, sq=.95)
    b.box(0, 4.7, 5, 4.2, .5, 7, 0x9C3B2A, 'Fabric', shadow=False, **K); b.box(0, 5.0, 5, 4.3, .25, 1.2, 0xE0A92E, 'Fabric', shadow=False, **K)
    for x, c in ((-1.2, 0xD8B04A), (1.2, 0x2F6B5E)): b.part(x, 5.5, 7.6, 1.7, .9, 1, c, 'Fabric', r=(18, 0, 0), shadow=False, **K)
    lantern(b, 0, 7.9, -2.8); pot(b, 3.0, 4.35, -.9, .8, 0x9A4F30, 0xD9A06A); b.box(3.0, 4.2, -.9, 1.5, .16, 1.5, 0x6B4326, 'Wood', shadow=False, **K); basket(b, 0, 4.4, 9.7, 1.9, 1.1, 0x6FA13A)
    for x in (-1, 1): b.part(x*1.6, 7.0, 9.75, 1.5, 3.4, .14, 0xB3412F, 'Fabric', r=(0, 0, x*8), shadow=False, **K); b.box(x*1.5, 5.4, 9.8, 1.5, .3, .18, GOLD, 'Fabric', shadow=False, **K)
def merchant(b):
    frame(b, 0x8A4F2C, trim=0xC98A3A); team(b, 'OxTan', 'OxCream')
    for x, z, s, c, k in ((-1.2, 7.4, 1.1, 0x3F7A72, 0xE9DFC8), (1.1, 7.5, 1.15, 0x9A4F30, 0xE0A92E), (0, 7.3, .8, 0xE9DFC8, 0x3B6EA8)): pot(b, x, 4.7, z, s, c, k)
    pot(b, -.1, 6.4, 7.5, .85, 0x2F5F8A, 0xE9DFC8)
    for i, (y, x, c) in enumerate(((5.1, -1.5, 0xB3261E), (5.1, -.55, 0x2F6B5E), (5.1, .4, 0xE0A92E), (5.1, 1.35, 0x6A3D8A), (5.95, -1.05, 0x2F5F9A), (5.95, -.1, 0xE8517A), (5.95, .85, 0xE9DFC8), (6.8, -.6, 0xD86A2B), (6.8, .35, 0x3E9A8A))):
        b.part(x, y, 4.7, 3.4, .9, .9, c, 'Fabric', r=(0, 90, 0), shape=2, shadow=i % 3 == 0, **K)
        for z in (3.7, 5.7): b.part(x, y, z, .24, .96, .96, shade(GOLD, .95 + .1*(i % 2)), 'Fabric', r=(0, 90, 0), shape=2, shadow=False, **K)
    b.box(-1.0, 4.7, 1.5, 2, 1.5, 2, 0x6B2A1E, 'Wood', **K); b.box(-1.0, 5.2, 1.5, 2.1, .25, 2.1, GOLD, 'Metal', shadow=False, **K); b.box(-1.0, 5.35, .46, .5, .5, .12, GOLD, 'Metal', shadow=False, **K); basket(b, 1.2, 4.7, 1.6, 1.9, 1.2, 0xD94A2B)
    x, y, z = 0, 12.2, 1.6; b.cyl(x, 4.6, z, .24, 7.9, 0x5A3A22, 'Wood', **K)      # big paper parasol
    for i in range(16):
        a = i*22.5; p = math.radians(a)
        for r0, r1, y0, y1, c in ((0, 2.3, 0, -.65, 0xC43A2A), (2.3, 4.4, -.65, -1.75, 0xD64A32)):
            m = (r0 + r1)/2; ln = math.hypot(r1 - r0, y1 - y0); t = math.degrees(math.atan2(y0 - y1, r1 - r0)); b.part(x + S(p)*m, y + (y0 + y1)/2, z + C(p)*m, 2*r1*math.tan(PI/16)*1.02, .1, ln*1.04, shade(c, 1 + .14*(i % 2)), 'Fabric', r=(t, a, 0), shadow=i % 2 == 0, **K)
        b.part(x + S(p)*4.35, y - 1.74, z + C(p)*4.35, 1.78, .2, .16, GOLD, 'Fabric', r=(0, a, 0), shadow=False, **K)
    b.ball(x, y + .2, z, .5, GOLD, 'Metal', shadow=False, **K)
    for q in (-1, 1): lantern(b, q*2.95, 6.7, 9.9, 0xFF8A4A)
def hay(b):
    frame(b, 0x74604A); team(b, 'Buffalo1', 'Buffalo3b'); c = 0xD2A94C
    blob(b, 0, 6.6, 4, 6, 4, 11, shade(c, .84), 'Sand', shadow=True); blob(b, 0, 8.2, 4.2, 5.6, 4.6, 9.4, c, 'Sand', shadow=True); blob(b, 0, 9.8, 4.4, 4, 3.4, 6.6, shade(c, 1.1), 'Sand', shadow=True)
    for i in range(70): a, e, z = u(0, PI), u(.94, 1.02), u(-.8, 8.8); k = math.sqrt(max(.1, 1 - ((z - 4)/5.8)**2)); b.part(C(a)*3.05*k*e, 6.8 + S(a)*4.75*k*e, z, .13, .13, u(1.6, 3), shade(c, u(.8, 1.25)), 'Sand', r=(u(-35, 35), u(-60, 60), 0), shadow=False, **K)
    for z in (2, 6): curve(b, [(2.7, 6.4, z), (2.5, 9.4, z), (0, 11.55 if z == 6 else 11.2, z), (-2.5, 9.4, z), (-2.7, 6.4, z)], .16, .16, ROPE, 'Sand', n=3, shadow=False)
    seg(b, (1.2, 8.6, 5), (3.6, 14.2, 7), .2, 0x6B4326)
    for i in (-1, 0, 1): seg(b, (1.2 + i*.35, 8.9, 5 - i*.3), (.7 + i*.5, 7.4, 4.5 - i*.4), .12, IRON, 'Metal', shadow=False)
    for x in (-1.4, 1.4): blob(b, x, 5.6, -.9, 1.4, .4, 1.3, 0xC9A05A, 'Sand')
def army(b):
    frame(b, 0x5E4030, trim=0x8E949B, planks=True); team(b, 'Buffalo5')
    for x in (-1, 1):
        for i in range(4):
            z = .2 + i*2.35; b.part(x*2.95, 6.1, z, .24, 2.1, 2.1, (0xA3221C, 0x7A1914)[i % 2], 'Wood', r=(0, 0, -x*7), shape=2, shadow=False, **K); b.part(x*3.0, 6.1, z, .26, 1.5, 1.5, 0xD9A233, 'Metal', r=(0, 0, -x*7), shape=2, shadow=False, **K); b.part(x*3.05, 6.1, z, .3, 1.15, 1.15, 0x8A1D18, 'Wood', r=(0, 0, -x*7), shape=2, shadow=False, **K); blob(b, x*3.2, 6.1, z, .4, .6, .6, 0xD9A233, 'Metal')
        for z in (-1.2, 3.6, 8.4): b.part(x*2.62, 5.75, z + .01, .5, 2.6, .34, IRON, 'Metal', r=(0, 0, -x*7), shadow=False, **K)
    for i in range(4):
        x, z = (-1.05, 1.05)[i % 2], (1, 2.95)[i//2]; b.cyl(x, 4.7, z, 1.75, 2.1, 0x7A4A26, 'WoodPlanks', **K); b.cyl(x, 6.8, z, 1.5, .06, 0x4A2E1A, 'Wood', shadow=False, **K)
        for y in (5.0, 6.2): b.cyl(x, y, z, 1.84, .2, IRON, 'Metal', shadow=False, **K)
    b.box(0, 4.7, 5.6, 4, 1.4, 2.6, 0x4F5A3A, 'WoodPlanks', **K); b.box(0, 5.2, 5.6, 4.1, .24, 2.7, IRON, 'Metal', shadow=False, **K)
    for i in range(9): x = -1.8 + i*.45; seg(b, (x, 4.8, 7.4), (x*1.25, 13 + .5*(i % 3), 8.6), .18, 0x6B4326, shadow=i % 3 == 0); q = (x*1.25, 13 + .5*(i % 3), 8.6); b.part(q[0], q[1] + .5, q[2] + .08, .4, 1.4, .12, 0xD5DADF, 'Metal', r=(8, 0, 0), shadow=False, **K); b.ball(q[0], q[1] - .25, q[2], .4, 0xB3261E, 'Fabric', shadow=False, **K)
    b.box(0, 7.4, 7.95, 5, .3, .3, IRON, 'Metal', shadow=False, **K); flag(b, -2.55, -1.9, 11, 0xB3261E); flag(b, 2.55, -1.9, 11, 0xB3261E)
def noble(b):
    c, g = 0x8E1F1A, GOLD; frame(b, c, trim=g, tyre=shade(g, .9), tip=g); team(b, 'OxWhite', rein=0xB3261E)
    for i in range(5): b.part(0, 8.2 + i*.75, -11.9 + .1*(i - 2)**2, .16, .9, .7, g, 'Metal', r=(-30, 0, 0), shadow=False, **K)      # crest on the prow
    for x in (-1, 1):
        for i in range(8): b.part(x*2.52, 5.15, -.9 + i*1.25, .14, .62, .62, g, 'Metal', r=(45, 0, 0), shadow=False, **K); b.part(x*2.56, 5.15, -.9 + i*1.25, .16, .32, .32, (0x1F6B57, 0x2F5F9A)[i % 2], 'SmoothPlastic', r=(45, 0, 0), shadow=False, **K)
        for z in (.4, 4.6, 8.8):
            b.cyl(x*2.25, 4.6, z, .34, 6.6, c, 'Wood', **K)
            for y in (4.7, 7.4, 10.7): b.cyl(x*2.25, y, z, .5, .4, g, 'Metal', shadow=False, **K)
        for z in (1.0, 4.05, 5.2, 8.2): b.part(x*2.3, 9.2, z, .16, 3.2, .9, 0xF2E3BE, 'Fabric', r=(0 if z in (1.0, 5.2) else 0, 0, 0), shadow=False, **K); b.part(x*2.32, 8.9, z, .2, .22, .95, g, 'Fabric', shadow=False, **K)
    b.box(0, 4.7, 5, 4.2, .6, 6.6, 0xB3261E, 'Fabric', shadow=False, **K); b.box(0, 5.3, 6.6, 3.6, .5, 2.6, 0xE9C25C, 'Fabric', shadow=False, **K); b.part(0, 6.6, 8.2, 3.6, 2.2, .5, 0xB3261E, 'Fabric', r=(10, 0, 0), shadow=False, **K); b.part(0, 7.75, 8.42, 3.8, .24, .6, g, 'Metal', r=(10, 0, 0), shadow=False, **K)
    y = 11.2; b.box(0, y, 4.6, 5.6, .3, 9.6, g, 'Metal', **K)
    for w, L, h, yy in ((3.5, 10.8, 1.5, 0), (2.5, 9.0, 1.5, 1.35), (1.55, 7.2, 1.9, 2.7)):      # three-tier roof
        b.slopes(0, y + .3 + yy, 4.6, w*.42, w, h, L, .22, 0xA8382A, 'ClayRoofTiles', **K); b.slopes(0, y + .24 + yy, 4.6, w*.93, w*1.06, .22, L + .2, .26, g, 'Metal', shadow=False, **K)
        for q in (-1, 1): b.slopes(0, y + .34 + yy, 4.6 + q*(L/2), w*.42, w, h, .26, .34, g, 'Metal', shadow=False, **K)
    b.slopes(0, y + 4.55, 4.6, -.1, .75, .7, 7.2, .22, 0xA8382A, 'ClayRoofTiles', **K); b.box(0, y + 5.2, 4.6, .3, .26, 7.4, g, 'Metal', shadow=False, **K)
    for q in (-1, 1):
        curve(b, [(0, y + 5.2, 4.6 + q*3.5), (0, y + 6, 4.6 + q*4.1), (0, y + 7.3, 4.6 + q*4.0)], .34, .14, g, 'Metal', n=2, shadow=False); b.gable(0, y + .4, 4.6 + q*4.75, 6, 2.3, .14, 0x1F6B57, 'SmoothPlastic', shadow=False, **K)
        for i in range(3): b.part(0, y + .95 + i*.5, 4.6 + q*4.86, .62 - .14*i, .62 - .14*i, .12, g, 'Metal', r=(0, 0, 45), shadow=False, **K)
        for x in (-1, 1): curve(b, [(x*3.45, y + .4, 4.6 + q*5.3), (x*3.9, y + .7, 4.6 + q*5.8), (x*4.0, y + 1.5, 4.6 + q*5.9)], .24, .1, g, 'Metal', n=2, shadow=False); lantern(b, x*2.6, y - .9, 4.6 + q*4.9)
    b.cyl(0, y + 5.3, 4.6, .5, .5, g, 'Metal', shadow=False, **K); b.cyl(0, y + 5.7, 4.6, .28, 1.4, g, 'Metal', shadow=False, **K)
def b3b(): m = A.buf(0x57504B, 0x4B3A2C, chev=0x958B80, hoof=0x33261B); A.halter(m); return m
OXEN['Buffalo3b'] = (b3b, 'Buffalo', A._buf, 0, 1)
# design: (maker, name shown in the game, speed, places of the two passengers)
CARTS = dict(farm=(farm, 'เกวียนชาวนา', 20, ((-1.05, 6.35, 3), (1.05, 6.35, 3.2))), family=(family, 'เกวียนประทุน', 22, ((-1, 5.05, 3.4), (1, 5.05, 5.4))), merchant=(merchant, 'เกวียนพ่อค้า', 20, ((-1, 6, 1.4), (1.2, 5.85, 1.6))),
    hay=(hay, 'เกวียนฟาง', 17, ((.7, 11, 3.2), (-.7, 11, 5.4))), army=(army, 'เกวียนเสบียงทัพ', 19, ((-1, 5.9, 5.6), (1, 5.9, 5.6))), noble=(noble, 'เกวียนขุนนาง', 26, ((-1, 5.65, 6.6), (1, 5.65, 6.6))))
def build(b, style):
    """Drivable, same parts as kit.vehicle: invisible Root at ground+2, Driver, two Passengers. The rest is joined by src/server/Vehicles.lua."""
    fn, title, speed, seats = CARTS[style]; m = b.model('Cart'); m.o.tag('Vehicle').attr(Kind='Cart', Style=style, Title=title, Speed=float(speed), Hubs=2.0, Team=2.0)
    r = m.part(0, 2, 0, 8, 2, 12, 0x888888, name='Root', tr=1.0, solid=False); m.o.set('PrimaryPart', Raw('<Ref name="@">%s</Ref>' % r.id))
    m.part(0, 5.3, -1.1, 2.2, .5, 2, 0x8C2A22, cls='VehicleSeat', name='Driver', tr=1.0).set('HeadsUpDisplay', False)
    for p in seats: m.part(*p, 2.2, .5, 2, 0x8C2A22, cls='Seat', name='Passenger', tr=1.0)
    A.ANIMALS.update(OXEN); fn(m); [A.ANIMALS.pop(k) for k in OXEN]; return m
WANT = (('hay', -900, 300), ('army', 480, -215), ('noble', -95, -385))        # new ones: the nearest free spot to these points
def place(root, w, trees):
    """After the whole map is built: the three old ox carts change body on the spot, three more find free ground. Nothing else moves."""
    f = next(q for q in root.kids if q.name == 'Vehicles'); n0 = STATS['parts']
    def spot(q): q = next(k for k in q.kids if k.name == 'Root'); v = [float(t) for t in re.findall(r'>(-?[\d.e+-]+)<', q.props[0])]; return v[0], v[1] - 2, v[2], tuple(v[3:])
    out = []
    for q in [q for q in f.kids if q.name == 'Cart']:
        x, y, z, R_ = spot(q); style = 'merchant' if z < 400 and x < 0 else 'farm' if z < 0 else 'family'; STATS['parts'] -= sum(1 for _ in every(q)); f.kids.remove(q); build(B(f, x, y, z, R=R_), style); out.append((style, round(x), round(z)))
    box = np.unique(np.concatenate(list(solids(root, ('Labels',), .35).values())), axis=0); tr = np.array([(p[0], p[2]) for p in trees])
    def fits(x, z, a):
        y = w.ground(x, z); s_, c_ = math.sin(a), math.cos(a)
        for d in range(-40, 14, 4):             # the cart itself, then a lane to drive away
            px, pz = x + s_*d, z + c_*d; r = 7 if d > -16 else 5
            for e in (-r, 0, r):
                if w.is_water(px + c_*e, pz - s_*e) or abs(w.ground(px + c_*e, pz - s_*e) - y) > (.7 if d > -16 else 2): return False
            if (np.hypot(tr[:, 0] - px, tr[:, 1] - pz) < r + 2).any(): return False
            if ((np.abs(box[:, 0] - px) < box[:, 3] + r) & (np.abs(box[:, 2] - pz) < box[:, 5] + r) & (box[:, 1] + box[:, 4] > y + 1) & (box[:, 1] - box[:, 4] < y + 14)).any(): return False
        return True
    for style, x0, z0 in WANT:
        c = sorted((math.hypot(i, k), x0 + i, z0 + k) for i in range(-160, 161, 8) for k in range(-160, 161, 8))
        got = next(((x, z, t) for _, x, z in c for t in range(0, 360, 45) if fits(x, z, math.radians(t))), None)
        if not got: print('  NO ROOM for cart', style); continue
        x, z, t = got; build(B(f, x, w.ground(x, z), z, t), style); out.append((style, x, z, t))
    print('carts', out, 'parts +%d' % (STATS['parts'] - n0))
def every(q):
    for k in q.kids:
        if k.cls in ('Part', 'WedgePart', 'Seat', 'VehicleSeat', 'CornerWedgePart'): yield k
        yield from every(k)
