"""ม้าแบบ 3-14 ช้าง 1-8 ควาย 1-8: รูปทรงบล็อกพร้อมชื่อข้อต่อ (ภาพต้นแบบอยู่ใน concepts/)
หันหน้าไป -Z พื้น y=0  ชื่อชิ้น: Body, HNeck, HUp/HLo/HHoof 1-4, HTail 1-4, HS<ตัวอักษร><n> = โซ่ที่แกว่ง (งวง หาง), HEarL/HEarR = หูช้าง
W:X = ติดไปกับชิ้น X, ชื่ออื่นติดกับ Body   ตัวเลขข้อต่อต้องตรงกับ src/shared/HorseRig.lua"""
import math, random
import numpy as np
from rbx import B, Raw, mm
V = lambda *a: np.array(a, float)
G, LEA, RED, IRON, SIL, IV, ROPE, WOOD, HC = 0xD9A233, 0x5A2F1C, 0x9C1F1B, 0x5B626B, 0xC9CDD2, 0xF3EBD6, 0xB79D68, 0x6B4326, V(0, 8.15, -4.8)
GLOW = {0x5CFF9A, 0xC8FFE0, 0xFF4A1E, 0x7CFF5A}
def rot(x=0, y=0, z=0):
    x, y, z = map(math.radians, (x, y, z)); c, s = math.cos, math.sin
    return np.array([[c(y), 0, s(y)], [0, 1, 0], [-s(y), 0, c(y)]])@np.array([[1, 0, 0], [0, c(x), -s(x)], [0, s(x), c(x)]])@np.array([[c(z), -s(z), 0], [s(z), c(z), 0], [0, 0, 1]])
def rgb(h, f=1): return np.clip(V(h >> 16 & 255, h >> 8 & 255, h & 255)*f, 0, 255)
class M(list):
    """รายการชิ้น (ชนิด, กลาง, ขนาด, หมุน, สี, ชื่อ, วัสดุ)  t = ชื่อที่ใช้กับชิ้นถัดไป  J = จุดหมุนของข้อ"""
    def __init__(s): s.t = None; s.J = {}
    def p(s, k, c, size, col, r=(0, 0, 0), f=1): s.append((k, V(*c), V(*size), r if isinstance(r, np.ndarray) else rot(*r), rgb(col, f), s.t, 'Neon' if col in GLOW else 'Metal' if col == IRON else 'SmoothPlastic'))
    def limb(s, k, a, b, w, d, col, over=.3, f=1):
        a, b = V(*a), V(*b); y = a-b; L = np.linalg.norm(y); y /= L; x = np.cross(y, V(0, 0, 1)); x = V(1, 0, 0) if np.linalg.norm(x) < 1e-3 or abs(y[0]) < 1e-6 else x/np.linalg.norm(x)
        s.p(k, (a+b)/2, (w, L*(1+over), d), col, np.stack([x, y, np.cross(x, y)], 1), f)
    def on(s, t): s.t = t; return s
def legs(m, hips, hy, up, lo, ank, knee, U, L, F, cu, cl, ch, ring=None):
    """ขาสองท่อนพร้อมเท้า ยืนงอเล็กน้อย"""
    for i, (x, z) in enumerate(hips):
        n = i+1; h = hy-ank; a = math.acos((up*up+h*h-lo*lo)/(2*up*h))*knee[i]; J = (x, hy-math.cos(a)*up, z-math.sin(a)*up)
        m.on('HUp%d' % n).limb('b', (x, hy, z), J, U[0], U[1] if i < 2 else U[2], cu, U[3], .97); m.on('HLo%d' % n).limb('b', J, (x, ank, z), L[0], L[1], cl, L[2])
        m.on('HHoof%d' % n).b(x, F[1]/2, z, F[0], F[1], F[2], ch); m.t = 'W:HHoof%d' % n
        if ring: ring(x, z)
    m.t = None
class Hs(M):
    def b(s, x, y, z, sx, sy, sz, c, r=(0, 0, 0), f=1): s.p('b', (x, y, z), (sx, sy, sz), c, r, f)
    def two(s, x, y, z, sx, sy, sz, c, r=(0, 0, 0), f=1):
        for q in (-1, 1): s.b(q*x, y, z, sx, sy, sz, c, (r[0], q*r[1], q*r[2]), f)
    def h(s, x, y, z, sx, sy, sz, c, r=(0, 0, 0), f=1):
        """ชิ้นบนหัว: พิกัดตามแนวหน้า (y = หน้าผาก, -z = ปลายจมูก)"""
        R = rot(-28); t, s.t = s.t, s.t or 'W:HNeck'; s.p('b', HC + R@V(x, y, z), (sx, sy, sz), c, R@rot(*r), f); s.t = t
    def h2(s, x, *a, **k):
        for q in (-1, 1): s.h(q*x, *a, **k)
    def hl(s, a, b, w, c):
        R = rot(-28); A, C = HC+R@V(*a), HC+R@V(*b); s.t = 'W:HNeck'
        for q in (-1, 1): s.limb('b', (q*A[0], *A[1:]), (q*C[0], *C[1:]), w, w, c, .15)
        s.t = None
    def st(s, a, b, w, d, c, over=.05):
        for q in (-1, 1): s.limb('b', (q*a[0], *a[1:]), (q*b[0], *b[1:]), w, d, c, over)
    def disc(s, x, y, z, d, t, c):
        for q in (-1, 1): s.p('c', (q*x, y, z), (d, t, d), c, (0, 0, 90))
def base(c, mane, hoof, sock=None, muz=.75, eye=0x120D0A, tail=True, cut=1.):
    m = Hs(); s = sock or c
    m.on('Body').b(0, 4.75, .1, 2.3, 2.3, 5.2, c); m.t = None; m.b(0, 4.75, -2.05, 2.5, 2.75, 2.1, c, (8, 0, 0), 1.03); m.b(0, 4.95, 2.1, 2.5, 2.55, 2.3, c, (-8, 0, 0), .98); m.b(0, 5.85, -1.3, 1.5, .5, 2.6, c, (4, 0, 0)); m.b(0, 3.6, .2, 2, .4, 4.2, c, f=.88)
    m.J['HNeck'] = V(0, 5.7, -2.4); m.on('HNeck').b(0, 6, -2.9, 1.6, 2.7, 2.1, c, (-34, 0, 0)); m.t = None; m.b(0, 7.3, -3.85, 1.4, 2.2, 1.8, c, (-30, 0, 0), 1.03)
    m.h(0, 0, 0, 1.35, 1.5, 1.7, c); m.h(0, .05, -1.16, 1.1, 1.12, 1.5, c, f=1.03); m.h(0, .05, -2.12, 1.16, 1.1, .75, c if isinstance(muz, float) else muz, f=muz if isinstance(muz, float) else 1)
    m.h2(.62, .43, -.2, .2, .36, .36, eye); m.h2(.69, .52, -.27, .1, .12, .12, 0xFFFFFF); m.h2(.3, .3, -2.47, .2, .2, .1, 0x1A120D)
    m.two(.42, 9.15, -4.3, .36, .85, .3, c, (-10, 0, -8)); m.two(.42, 9.12, -4.45, .2, .55, .08, c, (-10, 0, -8), .6)
    m.two(.8, 4.25, -2.2, 1.05, 2.3, 1.5, c, (-6, 0, 0), .97); m.two(.78, 4.3, 2.35, 1.1, 2.6, 1.9, c, (10, 0, 0), .95)
    y = -.45     # ขาวัดจากพื้นจริง ลำตัวเลื่อนขึ้น .45 ตอนจบ
    n = Hs(); legs(n, ((-.78, -2.25), (.78, -2.25), (-.78, 2.4), (.78, 2.4)), 4.5, 2.2, 2, .55, (1, 1, -1, -1), (.84, .95, 1.1, .18), (.68, .74, .14), (.84, .54, .95), c, s, hoof, lambda x, z: n.b(x, .53, z, .78, .26, .84, s, f=.92)); join(m, n, move=(0, y, 0))
    if mane:
        for i in range(7):
            q = i/6; f = .9+.14*(i % 2); m.b(0, 8.95-q*2.9, -3.95+q*2, .5, .95*cut, .85, mane, (-32, 0, 0), f)
            if cut >= 1: L = (1.2+.3*q)*cut; m.b(.7+.14*q, 8.95-q*2.7-L/2, -3.7+q*1.9, .26, L, .62, mane, (-22, 0, 8), f)
        m.h(0, .8, -.2, .6, .3, .95, mane); m.h(0, .72, -.98, .45, .2, .75, mane, (-14, 0, 0), .92)
    if tail:
        q, a = (5.75, 3.05), 30
        for i in range(4): m.t = 'HTail%d' % (i+1); a -= 5; e = (q[0]-math.cos(math.radians(a))*1.2, q[1]+math.sin(math.radians(a))*1.2); m.limb('b', (0, *q), (0, *e), (.62, .8, .7, .45)[i], (.62, .78, .62, .4)[i], mane or 0x222222, .12, 1-.05*i); q = e
        m.t = None
    return m
def cloth(m, c, e, L=2.9, dr=1.4, z=.2, fringe=False, top=True):
    y = 6.15-dr/2
    if top: m.b(0, 6.1, z, 2.5, .16, L, c)
    m.two(1.41, y, z, .14, dr, L, c); m.two(1.47, y-dr/2+.1, z, .1, .2, L+.02, e)
    for q in (-1, 1): m.two(1.47, y, z+q*(L/2-.1), .1, dr, .2, e)
    if fringe:
        n = int(L/.33)
        for j in range(n): m.two(1.46, y-dr/2-.13, z-L/2+(j+.5)*L/n, .08, .28, .2, e, f=.92+.12*(j % 2))
def saddle(m, c, e=None, horn=False, stir=SIL, dr=1.4):
    e = e or c; m.b(0, 6.24, .15, 1.6, .24, 2, c); m.b(0, 6.52, 1.15, 1.6, .75, .26, e, (-14, 0, 0), 1.1); m.b(0, 6.48, -.85, 1.2, .55, .24, e, (14, 0, 0), 1.1)
    if horn: m.b(0, 6.95, -.92, .24, .5, .24, c); m.b(0, 7.22, -.92, .5, .16, .5, c, f=1.25)
    if stir:
        m.two(1.53, 5.45, .15, .12, 1.15, 1.0, c, f=1.15); m.st((1.56, 6.0, .1), (1.72, 5.5, .1), .1, .18, c)
        m.two(1.74, 4.88, -.05, .5, .1, .66, stir)
def bridle(m, c=LEA, e=SIL, rein=True):
    m.h(0, .05, -1.72, 1.2, 1.22, .18, c); m.h2(.7, .1, -.5, .07, 1.35, .16, c); m.h(0, .78, -.55, 1.46, .1, .16, c); m.h2(.62, .1, -1.1, .08, .16, 1.2, c); m.h2(.64, -.15, -1.72, .12, .32, .32, e); m.h2(.74, .62, -.5, .08, .28, .28, e)
    if rein: m.st((.68, 7.1, -6.15), (.98, 6.2, -3.4), .08, .12, c); m.st((.98, 6.2, -3.4), (.5, 6.75, -.95), .08, .12, c)
def breast(m, c, e): m.st((1.36, 5.6, -1.2), (1.4, 4.55, -3.05), .12, .3, c); m.b(0, 4.45, -3.2, 2.86, .32, .14, c, (8, 0, 0)); m.b(0, 4.4, -3.3, .5, .5, .14, e, (8, 0, 45)); m.two(1.44, 4.95, -2.35, .12, .34, .34, e, (45, 0, 0))
def crupper(m, c, e): m.st((1.4, 5.5, 1.6), (1.4, 4.95, 3.3), .1, .24, c); m.b(0, 4.95, 3.42, 2.8, .24, .12, c); m.st((.12, 6.3, 1.9), (1.36, 5.25, 2.45), .1, .22, c, .1); m.two(1.46, 5.22, 2.45, .1, .34, .34, e, (45, 0, 0))
def tassel(m, x, y, z, c, L=.7): m.two(x, y, z, .28, .28, .28, G); m.two(x, y-.14-L/2, z, .2, L, .2, c)
def patch(m, *a):
    for q, x, y, z, sy, sz, c in a: m.b(q*x, y, z, .06, sy, sz, c)

def b3(): m = base(0xEDE6DA, 0xD9C79B, 0x7A6252, muz=0x9A8D84); cloth(m, 0xA8482A, 0xD8993F); saddle(m, LEA, horn=True); bridle(m); breast(m, LEA, SIL); crupper(m, LEA, SIL); return m
def b4():
    m = base(0x7E4022, 0x1C1310, 0x1A110C, 0x2B1A13, .45); cloth(m, RED, G, 3.1, 1.8, fringe=True); saddle(m, 0x6B1512, G, stir=G); bridle(m, RED, G); breast(m, RED, G); crupper(m, RED, G)
    for y, z in ((4.6, -2.75), (5.05, -2.05), (4.75, 2.9), (4.95, 2.1)): tassel(m, 1.5, y, z, G, .55)
    m.h(0, 1.0, -.45, .7, .3, .5, G); m.b(0, 9.55, -4.95, .4, .5, .4, G); m.b(0, 10.1, -4.9, .3, .7, .3, RED); m.b(0, 10.6, -4.85, .16, .4, .16, G); return m
def b5():
    m = base(0x87929E, 0xE3E9EF, 0x3B4048, 0x4B535D, .5, 0x3F9BFF); r = random.Random(4)
    for z0, z1, y0, y1, x in ((-2.75, -1.65, 3.5, 5.2, 1.34), (1.75, 3.0, 3.6, 5.2, 1.34)):
        for q in (-1, 1):
            for i in range(9): w = r.choice((.12, .2, .3)); m.b(q*x, y0+(i//3+.5)*(y1-y0)/3+(i % 3-1)*.16+r.uniform(-.08, .08), z0+(i % 3+.5)*(z1-z0)/3+r.uniform(-.1, .1), .06, w, w, 0xA6B1BD, (45, 0, 0))
    cloth(m, 0x1D2C4D, 0xB9C4D2, dr=1.5, fringe=True); saddle(m, 0x2A2320); bridle(m, 0x2A2320); breast(m, 0x2A2320, SIL); return m
def b6(): m = base(0xC58A48, 0xF1E3BF, 0x6A5140, 0xEFE6D6, .7); m.h(0, .62, -1.1, .34, .08, 1.9, 0xF4EEE2); m.h(0, .78, -.7, .34, .06, .3, 0xF4EEE2); cloth(m, 0x2E5A3A, 0xC9A24A, 2.6, 1.2); saddle(m, 0x6B3B20); bridle(m, 0x6B3B20, G); return m
def b7():
    br = 0x7A4226; m = base(0xEFE9DD, 0x4A2616, 0x4A3728, muz=0xC99A86)
    patch(m, (1, 1.34, 4.6, -2.0, 1.5, 1.0, br), (1, 1.34, 4.9, 2.5, 1.2, 1.1, br), (1, 1.34, 4.1, 1.85, .7, .6, br), (-1, 1.34, 4.3, -2.3, 1.2, .8, br), (-1, 1.34, 4.7, 2.2, 1.6, 1.3, br), (1, .72, 7.6, -3.8, 1.0, .9, br), (-1, .72, 7.0, -3.7, 1.1, .8, br)); m.b(0, 6.17, 2.4, 1.8, .14, 1.3, br, (-8, 0, 0)); m.h2(.69, .2, -.15, .04, 1.0, 1.2, br); m.h2(.72, .43, -.2, .06, .36, .36, 0x120D0A); m.h2(.76, .52, -.27, .04, .12, .12, 0xFFFFFF)
    for i, c in enumerate((0xB5452B, 0xE8D9B0, 0x2F6B5E, 0xE0A93C, 0x2F6B5E, 0xE8D9B0, 0xB5452B)): z = -1.0+i*.4; m.b(0, 6.12, z, 2.56, .18, .4, c); m.two(1.41, 5.5, z, .16, 1.2, .4, c); m.two(1.41, 4.8, z, .08, .24, .22, c)
    m.b(0, 6.3, .2, 1.4, .2, 1.8, 0x8A5A36); bridle(m, 0xB08A55, 0xB08A55); return m
def b8():
    k = 0x1D1B1E; m = base(k, 0x0D0C0E, 0x0B0B0C, muz=.8, eye=0xC23B22); D = 0x3B4048
    cloth(m, 0x5A1414, 0x2A2D33, 3.0, 1.9); saddle(m, 0x2B1A14, IRON, stir=IRON)
    for i in range(3): m.two(1.42+.03*i, 5.35-i*.62, -2.15, .16, .66, 1.75, IRON, f=1-.1*i); m.two(1.42+.03*i, 5.4-i*.62, 2.5, .16, .66, 1.7, IRON, f=1-.1*i); m.b(0, 5.35-i*.62, -3.28-.05*i, 2.9, .66, .16, IRON, (8, 0, 0), 1-.1*i)
    m.b(0, 6.3, 2.35, 2.75, .16, 1.9, IRON, (-8, 0, 0)); m.b(0, 5.5, 3.42, 2.7, .9, .14, D)
    for i in range(4): R = (-32, 0, 0); m.b(0, 8.35-i*.72, -3.75+i*.5, 1.62+.08*i, .5, 1.75+.12*i, IRON, R, 1.04-.1*(i % 2))
    m.h(0, .82, -.55, 1.0, .14, .9, IRON); m.h(0, .68, -1.45, .8, .14, 1.4, IRON, f=1.08); m.h(0, .9, -.8, .22, .5, .22, SIL); m.h2(.72, .05, -.75, .08, .9, .5, D); bridle(m, 0x2B1A14, IRON)
    for z in (-2.7, -1.6, 2.0, 3.0): m.two(1.53, 5.35, z, .1, .18, .18, SIL)
    return m
def b9():
    m = base(0x9A7B58, 0x4B3826, 0x3B2C20, muz=0xCDB99A); cloth(m, 0xC8B486, 0x9A8558, 3.0, 1.0); wk = 0xB98A4A
    for q in (-1, 1):
        for i in range(5): m.b(q*2.05, 3.95+i*.38, .2, 1.2+.05*i, .38, 2.1+.06*i, wk, f=.86+.16*(i % 2))
        m.b(q*2.05, 5.85, .2, 1.56, .16, 2.5, 0x8A6230)
        for j, c in enumerate((0x6FA13A, 0xD98A2B, 0xB93A2B, 0x6FA13A, 0xE2BC4A)): m.b(q*(1.8+.45*(j % 2)), 6.05, -.6+j*.4, .5, .42, .5, c, (0, 20*j, 0))
        for z in (-.6, 1.0): m.b(q*1.3, 6.15, z, 1.3, .12, .2, 0x6B4A28)
    m.b(0, 6.45, .2, 1.5, .6, 2.4, 0xDCCDA6); m.b(0, 6.95, .2, 1.15, .5, 1.9, 0xD2C096); m.b(0, 6.75, -.3, 1.6, .12, .14, 0x6B4A28); m.b(0, 6.75, .7, 1.6, .12, .14, 0x6B4A28)
    m.h(0, .05, -1.72, 1.2, 1.22, .16, 0xB39A66); m.h2(.7, .1, -.5, .07, 1.35, .14, 0xB39A66); m.h(0, .78, -.55, 1.46, .1, .14, 0xB39A66); m.b(0, 5.35, -4.0, .34, .42, .34, G); m.st((.85, 6.9, -3.2), (.12, 5.5, -4.0), .08, .12, 0xB39A66); return m
def b10():
    N, O = 0x23355C, 0xC8502E; m = base(0x4A2A1B, 0x120D0B, 0x17100C, 0x17100C, .6, cut=.75); cloth(m, 0x2A2A30, O, 2.8, 1.1); saddle(m, 0x1A1A1D, G, stir=0x1A1A1D)
    for i in range(4):
        for z, w in ((-2.2, 1.6), (2.45, 1.6)): m.two(1.42+.02*i, 5.45-i*.42, z, .14, .36, w, N, f=1+.12*(i % 2)); m.two(1.44+.02*i, 5.25-i*.42, z, .14, .08, w, O)
    for i in range(3): m.b(0, 5.2-i*.42, -3.28, 2.9, .36, .14, N, (8, 0, 0), 1+.12*(i % 2)); m.b(0, 5.0-i*.42, -3.3, 2.9, .08, .14, O, (8, 0, 0))
    bridle(m, O, G); m.h(0, .8, -.6, .8, .12, .8, 0x1A1A1D); m.h(0, .9, -.65, .4, .1, .4, G); m.h2(.4, 1.15, -.65, .14, .75, .3, G, (0, 0, -28)); m.h2(.78, -.75, -.5, .2, .8, .2, O); tassel(m, 1.5, 4.4, -3.0, O, .6); tassel(m, 1.5, 4.55, 3.1, O, .6); return m
def b11():
    E, P = 0x5CFF9A, 0x2B1A38; m = base(0x201A2A, 0x3E2A5C, 0x4E8F6A, 0x2E2640, .7, E); r = random.Random(3); m.h2(.74, .43, -.2, .05, .22, .46, 0xC8FFE0)
    m.b(0, 6.1, .2, 2.5, .16, 3, P)
    for i in range(6): L = r.uniform(1.0, 2.1); m.two(1.41, 6.15-L/2, -1.05+i*.5, .14, L, .46, P, f=.9+.3*(i % 2))
    m.b(0, 6.24, .15, 1.5, .24, 2, 0x120E18); m.b(0, 6.55, 1.15, 1.5, .8, .24, 0xD8D2C0, (-14, 0, 0)); m.b(0, 6.5, -.85, 1.1, .6, .22, 0xD8D2C0, (14, 0, 0))
    for y, z, a, b in ((4.9, -2.2, .9, .1), (4.9, -2.2, .1, .9), (5.25, -2.2, .1, .5), (4.55, -2.2, .1, .5), (4.7, 2.5, .9, .1), (4.7, 2.5, .1, .9), (5.05, 2.5, .1, .5), (4.35, 2.5, .1, .5)): m.two(1.35, y, z, .08, a, b, E)
    for i in range(4): m.two(1.2, 5.15-i*.42, .2+1.55, .1, .14, .1, E)
    for i in range(7): m.b((i-3)*.4, 4.75-.12*(3-abs(i-3)), -3.3, .34, .34, .2, 0xD8D2C0 if i != 3 else E)
    for i in range(4): q = i/3; m.b(0, 9.3-q*2.75, -3.72+q*1.95, .24, .6, .4, E, (-32, 0, 0))
    m.h2(.42, 1.05, .1, .2, .9, .2, 0xD8D2C0, (-18, 0, -14)); bridle(m, 0x120E18, E, False); return m
def b12():
    W = 0xF6F1E6; m = base(W, 0xE9C25C, G, muz=0xD9BFA8); cloth(m, 0xF2E6C4, G, 3.0, 2.2, fringe=True); saddle(m, 0x9C1F1B, G, stir=None)
    m.b(0, 6.32, 2.3, 2.6, .14, 2.0, 0xF2E6C4, (-8, 0, 0)); m.two(1.42, 5.15, 2.55, .14, 2.2, 1.7, 0xF2E6C4); m.two(1.48, 4.1, 2.55, .1, .24, 1.74, G); m.two(1.42, 5.1, -2.2, .14, 2.0, 1.7, 0xF2E6C4); m.two(1.48, 4.15, -2.2, .1, .24, 1.74, G); m.b(0, 5.0, -3.28, 2.9, 1.7, .14, 0xF2E6C4, (8, 0, 0)); m.b(0, 4.2, -3.44, 2.95, .24, .1, G, (8, 0, 0)); m.b(0, 5.2, 3.45, 2.7, 1.6, .12, 0xF2E6C4)
    for z in (-2.2, .2, 2.55):
        for s, c, x in ((.95, G, 1.52), (.6, RED, 1.56), (.28, G, 1.6)): m.two(x, 5.05, z, .08, s, s, c, (45, 0, 0))
    m.b(0, 5.1, -3.42, .8, .8, .1, G, (8, 0, 45)); m.b(0, 5.1, -3.48, .4, .4, .1, RED, (8, 0, 45)); bridle(m, G, RED); m.h(0, .8, -.6, .9, .12, .9, G)
    for i, (s, h) in enumerate(((.95, .3), (.72, .32), (.5, .36), (.3, .42), (.14, .6))): m.b(0, 9.35+[0, .3, .62, 1.0, 1.48][i], -4.75, s, h, s, G, f=1+.1*(i % 2))
    m.two(.78, 8.7, -4.55, .1, .8, .5, G, (-28, 0, -16)); return m
def b13():
    m = base(0xB48A5C, 0x3A271A, 0x33241A, 0x5A3D28, 0xE2CFAE, cut=1.15); m.b(0, 6.12, .2, 2.45, .2, 2.2, 0xC9A968); m.two(1.38, 5.6, .2, .16, 1.0, 2.2, 0xC9A968)
    for i in range(4): m.two(1.43, 5.95-i*.25, .2, .1, .08, 2.22, 0x9A7A42)
    m.b(0, 4.8, .2, 2.44, 2.5, .22, 0x8A6A3A); m.h(0, .05, -1.72, 1.2, 1.22, .16, 0xD8C595); m.h2(.7, .1, -.5, .07, 1.35, .14, 0xD8C595); m.h(0, .78, -.55, 1.46, .1, .14, 0xD8C595); m.st((.68, 7.1, -6.15), (.98, 6.2, -3.4), .1, .12, 0xD8C595); m.st((.98, 6.2, -3.4), (.5, 6.6, -.9), .1, .12, 0xD8C595)
    for i, c in enumerate((0xD9562B, 0xF0C23A, 0xF4EEE2, 0xF0C23A, 0xD9562B, 0xF0C23A, 0xD9562B)): m.b((i-3)*.34, 4.95-.14*(3-abs(i-3)), -3.3, .36, .36, .28, c)
    return m
def b14():
    T, F = 0x1E8F86, 0xE0552B; m = base(0x14232B, F, G, 0x1B3B42, 0x1B3B42, 0xFFD23A, tail=False)
    for q in (-1, 1):
        for z0, n in ((-2.75, 4), (1.75, 4)):
            for i in range(4):
                for j in range(n): m.b(q*1.36, 5.25-i*.45, z0+j*.36+(i % 2)*.16, .1, .34, .3, T, (45, 0, 0), .75+.12*((i+j) % 4))
        for i in range(3):
            for j in range(4): m.b(q*1.17, 5.4-i*.6, -1.0+j*.62+(i % 2)*.3, .08, .34, .34, T, (45, 0, 0), .7+.1*((i+j) % 3))
    for z in (1.9, 2.5): m.b(0, 6.5, z, .24, .6, .4, F, (-20, 0, 0))
    m.hl((.4, .6, .1), (.62, 1.6, .6), .24, G); m.hl((.62, 1.5, .55), (.78, 2.4, .45), .18, G); m.hl((.6, 1.5, .55), (.95, 2.0, -.05), .16, G); m.h2(.66, -.1, -2.45, .08, .12, .9, F, (0, -35, 0)); m.h(0, .7, -2.1, .5, .2, .4, T); m.h2(.74, -.35, -.1, .1, .7, .9, F, (20, 0, 0))
    q, a = (5.7, 3.0), 62; W = (.8, .74, .66, .58, .48, .38)
    for i in range(6): a += (-14, -10, 4, 14, 20, 16)[i]; e = (q[0]-math.cos(math.radians(a))*.95, q[1]+math.sin(math.radians(a))*.95); n = 'HSD%d' % (i+1); m.J[n] = V(0, *q); m.on(n).limb('b', (0, *q), (0, *e), W[i], W[i], 0x1B3B42, .15, 1+.15*(i % 2)); m.on('W:'+n).b(0, (q[0]+e[0])/2+.42, (q[1]+e[1])/2+.12, .18, .5, .4, F, (-a+60, 0, 0)); q = e
    for d in (-35, 0, 35): m.b(0, q[0]+.25*math.cos(math.radians(d)), q[1]+.3, .2, .9, .32, F, (70+d, 0, 0))
    m.t = None
    cloth(m, 0x5E1A3A, G, 2.4, 1.2); saddle(m, 0x3A1024, G, stir=None); breast(m, G, 0xE0552B); return m
def chain(m, P, W, c, f=(1, .93), over=.12, both=False, tag=None):
    """ท่อนต่อกันตามจุด P=(x,y,z) ความหนา W  tag = ตัวอักษรของโซ่ที่แกว่งได้"""
    for q in ((-1, 1) if both else (1,)):
        for i, (a, b) in enumerate(zip(P, P[1:])):
            if tag: m.t = 'HS%s%d' % (tag, i+1); m.J[m.t] = V(*a)
            m.limb('b', (q*a[0], *a[1:]), (q*b[0], *b[1:]), W[i], W[i], c, over, f[i % len(f)])
    if tag: m.t = None
def join(m, n, R=np.eye(3), piv=(0, 0, 0), move=(0, 0, 0), s=1.):
    p = V(*piv); f = lambda c: R@((c-p)*s)+p+V(*move)
    for k, c, sz, r, col, t, mat in n: m.append((k, f(c), sz*s, R@r, col, t, mat))
    m.J.update({k: f(c) for k, c in n.J.items()}); return m
def gem(m, x, y, z, s, a=G, b=RED):
    for w, c, d in ((s, a, 0), (s*.62, b, .06), (s*.28, a, .12)): m.two(x+d, y, z, .12, w, w, c, (45, 0, 0))
def fringe(m, x, y, z, L, c, w=.4, h=.5):
    n = int(L/w)
    for j in range(n): m.two(x, y, z-L/2+(j+.5)*L/n, .12, h, w*.6, c, f=.9+.14*(j % 2))

# ---------------- ช้าง ----------------
DOWN = [(0, 10.6, -8.7), (0, 9, -9.8), (0, 7.4, -10.3), (0, 5.8, -10.4), (0, 4.3, -10.3), (0, 2.9, -10.4), (0, 1.8, -11), (0, 1.5, -11.9)]
UP = [(0, 10.6, -8.7), (0, 9.4, -10.2), (0, 9.1, -11.7), (0, 9.8, -13), (0, 11.2, -13.7), (0, 12.7, -13.8), (0, 13.9, -13.2), (0, 14.4, -12.4)]
def ehead(c, d, pink, trunk=DOWN, tusk=1., eye=0x15100D, ears=(-1, 1), tc=IV, tag='T'):
    m = Hs(); m.J['HNeck'] = V(0, 10.6, -5); m.on('HNeck' if tag == 'T' else 'W:HNeck').b(0, 11.1, -6.7, 4.7, 4.8, 3.6, c); m.t = 'W:HNeck'; m.b(0, 11.5, -8.5, 3.9, 3.7, .9, c, (6, 0, 0), 1.04); m.two(1.15, 13.8, -6.7, 2.15, 1.5, 2.9, c, (0, 0, -7), 1.04); m.b(0, 8.6, -7.3, 2.5, 1.3, 2.6, d)
    m.two(1.55, 9.7, -8.3, 1.3, 1.9, 1.3, c, (10, 0, 0), .97); chain(m, trunk, (2.3, 2.05, 1.85, 1.65, 1.45, 1.25, 1.05), c, (1, .9), tag=tag); m.t = 'W:HNeck'
    m.two(2.38, 11.7, -7.6, .12, .5, .6, eye); m.two(2.45, 11.85, -7.75, .08, .16, .18, 0xFFFFFF); m.two(2.4, 12.15, -7.6, .2, .22, .95, d)
    for q in ears:
        e = 'HEar'+'LR'[q > 0]; m.J[e] = V(q*3.3, 11, -7.1)      # หูหมุนที่ขอบหน้า
        for x, y, z, sy, sz, r in ((3.45, 11.7, -5.65, 3.4, 3.0, 0), (3.6, 9.55, -5.5, 1.6, 2.1, 0)): m.on(e if y > 11 else 'W:'+e).b(q*x, y, z, .4, sy, sz, c, (0, q*38, q*6), .94); m.on('W:'+e).b(q*(x+.17), y-.05, z-.13, .1, sy*.76, sz*.7, pink, (0, q*38, q*6))
    m.t = 'W:HNeck'
    if tusk: chain(m, [(1.35, 9.2, -8.7), (1.65, 7.7, -9.9), (1.7, 7.2, -9.9-1.5*tusk), (1.5, 7.5, -9.9-3*tusk)], (.72, .6, .42), tc, (1, .97), both=True)
    return m
def ele(c=0x7D7A78, pink=0xA98C84, head=True, nail=0xD9CDB8, tail=True, **k):
    m = Hs(); m.t = 'Body'; d = tuple(int(v*.86) for v in (c >> 16 & 255, c >> 8 & 255, c & 255)); d = d[0] << 16 | d[1] << 8 | d[2]
    m.b(0, 8.6, .2, 7.2, 6.1, 9, c); m.t = None; m.b(0, 9, -3.2, 6.9, 6.5, 3.8, c, (5, 0, 0), 1.03); m.b(0, 8.8, 3.9, 6.7, 6, 3.6, c, (-8, 0, 0), .98); m.b(0, 11.9, .2, 5, 1.2, 8.4, c, f=1.04); m.b(0, 5.5, .2, 5.9, 1, 7.4, d)
    def nails(x, z):
        for j in (-1, 0, 1): m.b(x+j*.85, .35, z-1.48, .6, .55, .12, nail)
    legs(m, ((-2.25, -3.3), (2.25, -3.3), (-2.25, 3.7), (2.25, 3.7)), 6.6, 3, 2.84, .8, (1, 1, 1, 1), (2.95, 3.2, 3.2, .33), (2.5, 2.6, .13), (2.8, .9, 2.9), c, d, d, nails)
    if tail: chain(m, [(0, 10.2, 5.6), (0, 8, 6.5), (0, 5.8, 6.7)], (.6, .45), d, tag='D'); m.on('W:HSD2').b(0, 5.2, 6.75, .6, 1.4, .5, 0x2A2523); m.t = None
    if head: join(m, ehead(c, d, pink, **k))
    m.b(0, 10.6, -4.9, 4.4, 4, 1.6, c, f=.97); return m
def ecloth(m, c, e, L=6, drop=4.4, z=.4, fr=True, top=True):
    if top: m.b(0, 12.62, z, 5.3, .2, L, c)
    for q in (-1, 1): m.limb('b', (q*2.5, 12.68, z), (q*3.82, 11.75, z), .2, L, c, .1); y = 11.85-drop/2; m.b(q*3.82, y, z, .2, drop, L, c); m.b(q*3.9, y-drop/2+.25, z, .16, .5, L+.04, e); [m.b(q*3.9, y, z+s*(L/2-.2), .16, drop, .4, e) for s in (-1, 1)]
    if fr: fringe(m, 3.88, 11.85-drop-.25, z, L, e)
def seat(m, c=WOOD, e=G, z=.6):
    """สัปคับเปิด"""
    m.b(0, 13, z, 4.6, .6, 5, c); m.b(0, 13.4, z, 4, .3, 4.4, 0x8C2A22); m.two(2.2, 14.3, z, .3, .3, 5, e)
    for a in (-2.3, -.8, .8, 2.3): m.two(2.2, 13.75, z+a, .3, 1, .3, c)
    m.b(0, 14.5, z+2.4, 4.7, 2.4, .35, c); m.b(0, 15.8, z+2.4, 4.9, .35, .45, e); m.b(0, 14.5, z+2.2, 3.4, 1.4, .1, 0x8C2A22); m.b(0, 13.8, z-2.4, 4.7, .7, .3, c)
def front(m, c, e):      # แผ่นหน้าผากและสายรัด
    m.b(0, 12.7, -8.75, 3.2, 1.6, .25, c, (6, 0, 0)); m.b(0, 11.5, -8.95, 2.2, 1.5, .25, c, (6, 0, 0)); m.b(0, 12.7, -8.95, 1.1, 1.1, .2, e, (6, 0, 45)); m.b(0, 14.45, -7, 4.6, .3, 1.2, c); m.two(2.42, 13, -7.0, .14, 2.8, .4, c)
def necklace(m, c, bell=G): m.st((3.5, 11, -4.2), (2.6, 6.9, -5.35), .2, .45, c); m.b(0, 6.9, -5.4, 5.4, .45, .3, c); m.b(0, 6.0, -5.5, 1, 1.2, .9, bell); m.b(0, 5.35, -5.5, .4, .3, .4, 0x3A2A18)
def crup(m, c, e): m.st((3.75, 11, 3), (3.5, 9.2, 5.7), .16, .45, c); m.b(0, 9.2, 5.95, 6.9, .45, .2, c); m.st((3.72, 11, -2.4), (3.62, 8.6, -4.7), .16, .45, c); m.b(0, 8.55, -5.1, 7.1, .45, .25, c); gem(m, 3.72, 9.9, 4.55, .8, e, c)
def rings(m, c, n=2):
    for i in range(n): m.two(1.66+.02*i, 7.6-.3*i, -10.1-.75*i, .82-.1*i, .82-.1*i, .3, c)
def roof(m, z=.6, c=G, r=RED, tiers=4):
    for x in (-1, 1):
        for a in (-2.1, 2.1): m.b(x*2.1, 15.6, z+a, .35, 4.4, .35, c)
    for i in range(tiers): w = 5.8-i*1.35; m.b(0, 17.9+i*.85, z, w, .35, w+.3, c); m.b(0, 18.35+i*.85, z, w-.6, .55, w-.3, r)
    y = 17.9+tiers*.85
    for i, (w, h) in enumerate(((.9, .6), (.55, .8), (.25, 1.3))): m.b(0, y+[0, .6, 1.5][i], z, w, h, w, c)
    for x in (-1, 1):
        for a in (-1, 1): m.b(x*2.8, 18.5, z+a*2.9, .25, .9, .25, c, (a*16, 0, -x*16))

def e1(): m = ele(0x827D79, tusk=.55); m.b(0, 12.65, .4, 5.2, .25, 5, 0xB9925A); ecloth(m, 0xB9925A, 0x8A6232, 5, 2.6, fr=False); m.b(0, 12.95, .4, 3.8, .4, 3.6, 0xD2B27A); m.b(0, 5.0, .4, 6.1, .2, .5, ROPE); m.two(3.72, 7.4, .4, .16, 4.8, .45, ROPE); necklace(m, ROPE, 0xA9772F); return m
def e2():
    m = ele(0x6E6A69, tusk=1.15, trunk=UP); ecloth(m, RED, G, 6.4, 4.8); gem(m, 3.95, 9.6, .4, 1.9); seat(m); front(m, RED, G); crup(m, RED, G); rings(m, G)
    for z in (-1.4, .4, 2.2): m.two(2.5, 14.0, z+.3, .2, 1.5, 1.5, 0x8C2A22, (45, 0, 0)); m.two(2.62, 14.0, z+.3, .1, .6, .6, G, (45, 0, 0))
    for x, c in ((-1.9, 0xB3261E), (1.9, 0xE0A92E)): m.b(x, 17.5, 3.3, .22, 7, .22, WOOD); m.b(x, 21.2, 3.3, .3, .9, .3, SIL); m.b(x, 19.3, 4.7, .12, 2.6, 2.6, c); m.b(x, 18.0, 4.7, .16, .3, 2.6, G)
    return m
def e3():
    m = ele(0xE9DCD2, 0xE2AFA4, nail=G, tusk=1.1, trunk=UP); ecloth(m, 0xF4E8C6, G, 7, 5); gem(m, 3.95, 9.4, .4, 2.3); gem(m, 3.95, 9.4, -2.0, 1.0); gem(m, 3.95, 9.4, 2.8, 1.0); seat(m, G, G); roof(m); front(m, G, RED); crup(m, G, RED); rings(m, G, 3); necklace(m, G); m.b(0, 14.9, -7, 1.4, .6, 1.4, G); m.b(0, 15.6, -7, .8, .8, .8, G); m.b(0, 16.4, -7, .35, 1, .35, G); return m
def e4():
    m = ele(0x77706A, tusk=.85); m.b(0, 12.65, .6, 4.6, .3, 3.2, 0xB9925A); m.b(0, 12.7, -1.6, 5.4, .3, 1.6, 0x8A6A3E); m.b(0, 13.0, -1.6, 3.4, .4, 1.4, WOOD); m.two(3.7, 9, -1.6, .2, 7, .7, 0x8A6A3E); m.b(0, 5.0, -1.6, 6.4, .25, .7, 0x8A6A3E); m.st((3.75, 9, -1.6), (3.9, 3.2, 8.6), .22, .3, IRON)
    m.p('c', (0, 8.65, -11.7), (1.5, 9.5, 1.5), 0x7A4F2C, (0, 0, 90)); m.p('c', (0, 8.65, -11.7), (1.15, 9.6, 1.15), 0xD8B27C, (0, 0, 90)); m.p('c', (.9, 9.95, -11.5), (1.2, 8.6, 1.2), 0x8A5A33, (0, 0, 90)); m.p('c', (.9, 9.95, -11.5), (.9, 8.7, .9), 0xD8B27C, (0, 0, 90))
    for x, y in ((-1.7, 1.2), (1.7, 1.2), (0, 3.2)): m.p('c', (x, y, 11.4), (2.4, 7, 2.4), 0x7A4F2C, (90, 0, 0)); m.p('c', (x, y, 11.4), (1.9, 7.1, 1.9), 0xD8B27C, (90, 0, 0))
    m.b(0, 3.2, 8.9, 5.6, .3, .4, IRON); m.b(0, 4.5, 10, 2.8, .2, .4, ROPE); necklace(m, ROPE, 0xA9772F); return m
def e5():
    k = 0x3A393C; m = ele(k, 0x5A4A4A, eye=0xD2341F, tusk=1.35, nail=0x8A8A8A); ecloth(m, 0x4A1212, 0x2A2D33, 4.4, 4.6, fr=False); P = IRON
    for i in range(4): m.two(3.72+.05*i, 11.2-i*1.35, -3.2, .3, 1.45, 3.4, P, f=1-.08*i); m.two(3.72+.05*i, 11.2-i*1.35, 4.0, .3, 1.45, 3.2, P, f=1-.08*i); m.b(0, 9.6-i*1.2, -5.55, 6.6-.1*i, 1.3, .3, P, f=1-.08*i)
    for z in (-4.4, -2.0, 2.8, 5.2): m.two(3.95, 11.4, z, .16, .35, .35, SIL)
    m.b(0, 12.6, -8.75, 3.9, 2.0, .35, P, (6, 0, 0)); m.b(0, 11.2, -9.0, 2.8, 1.6, .35, P, (6, 0, 0), 1.08); m.b(0, 14.7, -6.7, 4.6, .35, 3, P); m.b(0, 15.3, -7.3, .6, 1.3, .6, SIL); m.two(1.4, 15.1, -7.3, .5, .9, .5, SIL); m.two(2.42, 12.9, -6.8, .2, 2.2, 3.0, P)
    for i in range(4): a, b = DOWN[i+1], DOWN[i+2]; m.on('W:HST%d' % (i+2)).b(0, (a[1]+b[1])/2, (a[2]+b[2])/2-1.05+.08*i, 1.9-.18*i, 1.3, .3, P, f=1.06-.08*(i % 2))
    m.t = None; rings(m, IRON, 3); m.two(1.5, 7.55, -14.3, .36, .36, 1.4, SIL)
    m.b(0, 13.2, .5, 5.4, .9, 5.6, 0x33241B); m.two(2.6, 14.7, .5, .35, 2.4, 5.6, P); m.b(0, 14.7, 3.2, 5.4, 2.4, .35, P); m.b(0, 14.4, -2.2, 5.4, 1.7, .35, P)
    for a in (-2, 0, 2): m.two(2.6, 16.2, .5+a, .37, .7, .9, P, f=1.1)
    for x in (-1.8, 0, 1.8): m.b(x, 16.2, 3.2, .9, .7, .37, P, f=1.1)
    m.b(2, 18, 2.6, .22, 5.4, .22, 0x33241B); m.b(2, 19.4, 4.0, .12, 2.2, 2.6, 0x8C1D18); return m
def e6():
    c, d = 0xF1EEEA, 0xD5CFCB; m = ele(c, 0xE7B9B0, head=False, nail=G); kk = dict(c=c, d=d, pink=0xE7B9B0, tusk=1.0, trunk=DOWN[:7]); pv = (0, 11, -4.6)
    def H(ears, up=False, tag='T'):
        h = ehead(**{**kk, 'trunk': UP if up else DOWN[:7]}, ears=ears, tag=tag); h.t = 'W:HNeck'; front(h, G, RED); rings(h, G, 2)
        for i, (w, t) in enumerate(((2.6, .5), (1.9, .55), (1.25, .65), (.7, .9), (.3, 1.4))): h.b(0, [14.7, 15.2, 15.8, 16.55, 17.6][i], -6.9, w, t, w, G, f=1+.1*(i % 2))
        return h
    join(m, H((), True), move=(0, .5, -.9), piv=pv)
    for q in (-1, 1): J = m.J['HNeck']; join(m, H((q,), tag='LR'[q > 0]), rot(0, -q*44, 0), pv, (q*1.5, -.3, .5), .88); m.J['HNeck'] = J
    ecloth(m, 0x1F5F8C, G, 6.6, 5); gem(m, 3.95, 9.4, .4, 2.3, G, 0x1F5F8C); seat(m, G, G); roof(m, r=0x1F5F8C, tiers=3); m.b(0, 9.2, 5.95, 6.9, .45, .2, G); m.st((3.75, 11, 3), (3.5, 9.2, 5.7), .16, .45, G); return m
def e7():
    m = ele(0x9A928D, 0xD8A79C, tusk=0, trunk=UP); r = random.Random(2)
    for i in range(12): m.b(r.uniform(-1.8, 1.8), 14.7, r.uniform(-7.8, -5.6), .16, r.uniform(.7, 1.3), .16, 0x3A2A22, (r.uniform(-25, 25), 0, r.uniform(-25, 25)))
    ecloth(m, 0xE07A3A, 0xF2D06B, 4, 1.8, fr=False)
    for i in range(9): x = (i-4)*.6; m.b(x, 7.0+.11*(i-4)**2, -5.7, .75, .75, .75, (0xF08A24, 0xF7D046, 0xF7F2E4)[i % 3])
    return m
def e8():
    E, D = 0x5CFF9A, 0x3A2A52; m = ele(0x24202C, 0x34284A, eye=E, nail=0x4E8F6A, tusk=1.2, tc=0xD8D2C0, trunk=UP); r = random.Random(5); m.b(0, 12.62, .4, 5.3, .2, 6, D)
    for i in range(10): L = r.uniform(2.6, 5.6); m.two(3.84, 11.9-L/2, -2.3+i*.6, .2, L, .56, D, f=.9+.3*(i % 2))
    for z in (-3.6, 4.4):
        for y, a, b in ((9, 2.6, .22), (9, .22, 2.2), (9.9, .22, 1.3), (8.1, .22, 1.3)): m.two(3.62, y, z, .16, a, b, E)
        m.two(3.62, 10.6, z, .16, .4, .4, E, (45, 0, 0))
    for y, w in ((12.9, 1.8), (12.1, 1.2)): m.b(0, y, -8.9, w, .22, .2, E, (6, 0, 0))
    m.b(0, 12.4, -8.95, .22, 1.9, .2, E, (6, 0, 0)); rings(m, E, 2)
    for i in range(9): m.b((i-4)*.72, 6.7+.1*(i-4)**2, -5.6, .62, .75, .5, 0xD8D2C0 if i != 4 else E); 
    m.b(0, 13, .6, 4.4, .6, 4.6, 0x17131C); m.b(0, 14.5, 2.9, 4.4, 2.6, .35, 0xD8D2C0); m.two(2.2, 16, 2.9, .4, 1.6, .4, 0xD8D2C0, (0, 0, -14))
    for x in (-1, 1): m.b(x*2, 14.4, -1.5, .3, 2.2, .3, 0x17131C); m.b(x*2, 15.8, -1.5, .7, .7, .7, E)
    return m

# ---------------- ควาย ----------------
BC, BR = V(0, 5.0, -5.0), rot(-32)
class Bf(Hs):
    def h(s, x, y, z, sx, sy, sz, c, r=(0, 0, 0), f=1): t, s.t = s.t, s.t or 'W:HNeck'; s.p('b', BC+BR@V(x, y, z), (sx, sy, sz), c, BR@rot(*r), f); s.t = t
HORN = [(.6, 5.75, -4.75), (1.6, 6.05, -4.45), (2.55, 6.55, -3.9), (2.95, 7.25, -3.2), (2.75, 7.95, -2.55), (2.3, 8.45, -2.1)]
BL = ((-.98, -2.15), (.98, -2.15), (-.98, 2.55), (.98, 2.55))
def buf(c=0x4A4745, sock=0x6B6560, muz=0x2B2827, horn=0x2A2726, eye=0x120D0A, chev=0x8F8880, hw=1., hoof=0x1D1A19, H=HORN, tip=None):
    m = Bf(); m.J['HNeck'] = V(0, 5.1, -3.6); m.on('Body').b(0, 4.35, .3, 3.4, 2.9, 5.6, c); m.t = None; m.b(0, 4.7, -2, 3.2, 3, 2.3, c, (6, 0, 0), 1.03); m.b(0, 4.4, 2.7, 3.15, 2.6, 1.9, c, (-9, 0, 0), .98); m.b(0, 6.05, -1, 1.7, .5, 3.6, c, (3, 0, 0), 1.03); m.b(0, 2.9, .3, 2.9, .5, 4.6, c, f=.86)
    m.b(0, 4.95, -3.5, 2.2, 2.3, 1.9, c, (-12, 0, 0)); m.b(0, 3.95, -3.45, 1.3, 1, 1.5, c, (-10, 0, 0), .92)
    m.on('HNeck').h(0, 0, 0, 1.75, 1.6, 1.7, c, f=1.03); m.t = None; m.h(0, -.08, -1.25, 1.35, 1.2, 1.3, c); m.h(0, -.1, -2.05, 1.5, 1.15, .6, muz); m.h2(.4, .1, -2.37, .26, .26, .08, 0x0E0B0A); m.h2(.89, .3, -.35, .1, .34, .36, eye); m.h2(.93, .39, -.42, .08, .11, .12, 0xFFFFFF)
    m.on('W:HNeck').two(1.45, 5.35, -4.35, 1.2, .5, .28, c, (0, 12, -14), .92); m.two(1.5, 5.32, -4.5, .8, .28, .1, chev or 0x7A3A34, (0, 12, -14))
    m.t = None
    if chev:
        for y, z in ((4.7, -4.52), (3.85, -4.22)): m.st((.9, y+.35, z+.12), (.0, y-.25, z-.02), .12, .24, chev, .1)
    legs(m, BL, 3.7, 1.65, 1.65, .5, (1, 1, -1, -1), (1.25, 1.5, 1.5, .27), (.92, 1, .15), (1.06, .5, 1.15), c, sock, hoof, lambda x, z: m.b(x, .58, z, 1.0, .22, 1.06, c, f=.85))
    m.t = 'W:HNeck'; W = [v*hw for v in (.78, .7, .58, .44, .28)]; chain(m, H, W, horn, (1, 1.14), .16, True)
    if tip: a, b = V(*H[-2]), V(*H[-1]); chain(m, [tuple(a+(b-a)*.3), tuple(b+(b-a)*.5)], (W[-1]*1.35,), tip, both=True)
    m.t = None; chain(m, [(0, 5.2, 3.6), (0, 3.8, 4.1), (0, 2.4, 4.15)], (.34, .28), c, tag='D'); m.on('W:HSD2').b(0, 1.95, 4.15, .42, .9, .36, 0x1D1A19); m.t = None; return m
def bcloth(m, c, e, L=2.8, dr=1.7, z=.3, fr=True):
    m.b(0, 6.1, z, 3.5, .5, L, c); y = 6.3-dr/2; m.two(1.78, y, z, .14, dr, L, c); m.two(1.84, y-dr/2+.12, z, .1, .24, L+.02, e)
    for q in (-1, 1): m.two(1.84, y, z+q*(L/2-.1), .1, dr, .2, e)
    if fr: fringe(m, 1.82, y-dr/2-.13, z, L, e, .33, .28)
def pad(m, c=0x7A4A28, e=None): m.b(0, 6.42, .3, 1.9, .3, 2.1, c); m.b(0, 6.65, 1.3, 1.9, .6, .28, e or c, (-12, 0, 0), 1.12); m.b(0, 6.6, -.75, 1.5, .4, .26, e or c, (12, 0, 0), 1.12)
def halter(m, c=ROPE, ring=0): m.h(0, -.08, -1.45, 1.45, 1.3, .16, c); m.h2(.92, .0, -.75, .07, .16, 1.5, c); m.h(0, .83, -.55, 1.8, .1, .16, c); m.st((.75, 4.2, -5.95), (1.35, 5.6, -3.1), .09, .12, c); m.st((1.35, 5.6, -3.1), (.6, 6.4, -1), .09, .12, c); (m.h(0, -.35, -2.42, .6, .5, .12, ring) if ring else 0)
def bell(m, c=0xA9772F, r=ROPE): m.st((1.2, 5.6, -3.3), (.2, 3.6, -4.45), .1, .2, r); m.b(0, 3.2, -4.5, .6, .75, .5, c); m.b(0, 2.78, -4.5, .22, .2, .22, 0x2A1C10)
def flowers(m, n=9, z=-4.5, y=3.4, C=(0xF08A24, 0xF7D046, 0xF7F2E4)):
    for i in range(n): x = (i-(n-1)/2)*.34; m.b(x, y+.42*abs(x)**1.6, z+.25*abs(x), .42, .42, .42, C[i % len(C)])

def f1(): m = buf(); halter(m); bell(m); m.b(0, 6.32, .3, 1.9, .2, 2.0, 0xC9A968); m.two(1.0, 6.2, .3, .3, .3, 2.0, 0xB08D4E); return m
def f2(): m = buf(0xE3BFB0, 0xEFD8CB, 0xD99A8E, 0xCDB79A, 0x8C3B34, 0xF6E9E0, hoof=0x9A7A6A); bcloth(m, 0x2E5A3A, G, 2.6, 1.4); pad(m); halter(m, 0x8C2A22); flowers(m); return m
def f3():
    m = buf(0x57504B, 0x4B3A2C, chev=0x958B80, hoof=0x33261B); halter(m); m.b(0, 6.65, -2.55, 4.0, .42, .5, WOOD); m.two(1.75, 6.95, -2.55, .4, .7, .55, WOOD); m.st((1.0, 6.4, -2.5), (1.0, 4.2, -2.75), .12, .22, ROPE)
    m.st((1.9, 6.5, -2.5), (1.95, 3.0, 4.6), .12, .14, ROPE); m.b(0, 2.9, 4.8, 4.2, .3, .3, WOOD); m.limb('b', (0, 2.9, 4.8), (0, 1.6, 8.2), .35, .4, WOOD, .05); m.limb('b', (0, .5, 7.2), (0, 4.6, 10), .4, .5, 0x7A5230, .05); m.b(0, 4.75, 10.3, .4, .4, 1.3, 0x7A5230, (-10, 0, 0)); m.b(0, .5, 7.0, .9, .3, 1.8, IRON, (18, 0, 0)); m.b(0, .15, 7.6, 2.2, .3, 3.6, 0x5B4030)
    for i, (x, z) in enumerate(BL): m.on('W:HLo%d' % (i+1)).b(x, .95, z, 1.0, .7, 1.1, 0x6B4A32)
    m.t = None
    return m
def f4():
    E, K = 0xFF4A1E, 0x1D1614; m = buf(K, 0x2B1E19, 0x120D0C, 0x120D0C, 0xFFD23A, None, 1.15, 0x7A2412, tip=E)
    for z in (-2.05, 2.6):
        for y, a, b in ((4.6, 1.7, .13), (4.6, .13, 1.4), (5.15, .13, .8), (4.05, .13, .8)): m.two(1.68, y, z, .12, a, b, E)
    for i in range(6): m.two(1.73, 5.4-.36*i, .3+(.12 if i % 2 else -.12), .08, .12, 1.6-.12*i, E)
    for i in range(5): m.b(0, 6.35, -2.4+i*1.1, .24, .7, .5, E, (-20, 0, 0), 1-.06*i)
    m.h(0, .85, -.3, .16, .1, 1.3, E); m.h(0, .85, -.3, .9, .1, .16, E); m.h2(.45, .15, -2.4, .3, .3, .1, E); m.h(0, -.35, -2.42, .7, .6, .14, G)
    for i in range(3): m.st((1.2, 5.55-.0*i, -3.0-.3*i), (0, 3.45, -4.25-.12*i), .12, .13, 0xC9B27A)
    for x in (-1, 1): m.b(x*1.5, 6.2, .3, .7, .18, 3.0, 0xC9B27A, (0, 0, -x*20)); 
    m.b(0, 6.35, .3, 1.6, .18, 3.0, 0xC9B27A); m.on('W:HSD2').b(0, 1.95, 4.15, .5, 1.0, .44, E); m.t = None; return m
def f5():
    m = buf(0x3B3533, 0x4B4441, chev=0x8A8078, hw=1.12, tip=SIL); bcloth(m, RED, G, 3.0, 2.0); pad(m, 0x5A2F1C, G); halter(m, RED, G); m.st((1.72, 5.3, -1.3), (1.4, 4.2, -4.0), .12, .3, RED); m.b(0, 4.1, -4.3, 2.4, .34, .16, RED); m.b(0, 4.1, -4.42, .55, .55, .14, G, (0, 0, 45)); m.h(0, .85, -.45, 1.3, .12, 1.1, IRON); m.h(0, .6, -1.3, .9, .12, 1.0, IRON); m.h(0, .95, -.4, .5, .1, .5, G, (0, 45, 0))
    for y in (5.6, 5.0, 4.4): m.two(1.72, y, -2.1, .16, .64, 1.5, IRON, f=.9+.05*y-.2)
    m.two(1.9, 5.2, .3, .12, 1.0, 1.0, G, (45, 0, 0)); m.two(1.96, 5.2, .3, .1, .55, .55, RED, (45, 0, 0)); m.limb('b', (1.5, 6.0, 2.6), (1.5, 9.6, 3.0), .16, .16, WOOD); m.b(1.5, 8.7, 3.95, .1, 1.7, 1.9, RED); m.b(1.5, 7.9, 3.95, .13, .2, 1.9, G); m.b(1.5, 9.8, 3.03, .2, .5, .2, SIL); return m
def f6():
    H = [(.6, 5.75, -4.75), (1.9, 5.95, -4.6), (3.2, 6.4, -4.2), (4.0, 7.2, -3.6), (4.1, 8.2, -3.0), (3.6, 9.0, -2.6)]; m = buf(0x5A4030, 0xE0D6C4, horn=0x4B4239, chev=0xE0D6C4, hw=1.2, H=H); r = random.Random(8)
    m.b(0, 6.2, -1.7, 1.5, .6, 2.6, 0x523A2B, (4, 0, 0))
    for i in range(9): m.b(r.uniform(-.55, .55), 6.5, -2.9+i*.32, .2, .4, .3, 0x2B1D15, (-25, 0, r.uniform(-20, 20)))
    for q in (-1, 1):
        for i in range(10): m.b(q*1.73, r.uniform(3.2, 4.3), r.uniform(-1.4, 2.2), .08, r.uniform(.3, .8), r.uniform(.3, .8), 0x8A6A48)
    m.h(0, .82, -.2, .9, .3, .9, 0x2B1D15); return m
def f7():
    m = buf(0x4F4A48, 0x5F5955); C = (0xE0407A, 0xF7D046, 0x2FA7A0, 0xF7F2E4)
    for i, c in enumerate((0xE0407A, 0xF7D046, 0x2FA7A0, 0xE0407A, 0x2FA7A0, 0xF7D046, 0xE0407A)): m.b(0, 6.1, -.9+i*.4, 3.52, .52, .4, c); m.two(1.8, 5.5, -.9+i*.4, .14, 1.5, .4, c); m.two(1.8, 4.62, -.9+i*.4, .1, .3, .22, C[(i+1) % 4])
    m.b(0, 6.45, .3, 1.7, .25, 1.8, 0xF7F2E4); halter(m, 0xE0407A); flowers(m, 11, -4.45, 3.3, C); m.h(0, .95, -.35, 1.5, .3, .4, 0xF7D046)
    for i in range(5): m.h((i-2)*.36, 1.15, -.35, .4, .4, .4, C[i % 4])
    m.t = 'W:HNeck'
    for i in (1, 2, 3, 4): a, b = V(*HORN[i]), V(*HORN[i+1] if i < 5 else HORN[i]); chain(m, [tuple(a+(b-a)*.35), tuple(a+(b-a)*.7)], ((0, .86, .74, .6, .44)[i],), C[i % 4], both=True)
    m.t = None
    m.two(1.6, 4.75, -4.3, .4, .5, .4, 0xF7D046); m.two(1.6, 4.2, -4.3, .2, .7, .2, 0xE0407A); m.two(1.72, 5.0, 2.6, .12, .7, .7, 0xF7D046, (45, 0, 0)); m.two(1.78, 5.0, 2.6, .1, .35, .35, 0xE0407A, (45, 0, 0)); return m
def f8():
    H = [(.6, 5.75, -4.75), (1.7, 6.3, -4.7), (2.6, 7.2, -4.4), (2.8, 8.3, -4.0), (2.3, 9.3, -3.7), (1.7, 9.9, -3.6)]; m = buf(0x6B1F1A, 0x3A1210, 0x2A0D0B, 0x1A1210, 0x7CFF5A, None, 1.2, G, H, G)
    for i, (w, h) in enumerate(((1.6, .4), (1.15, .45), (.75, .5), (.4, .6), (.18, .8))): m.b(0, 6.2+[0, .42, .88, 1.4, 2.05][i], -4.65, w, h, w, G, f=1+.1*(i % 2))
    for z in (-2.1, 2.65): gem(m, 1.7, 4.9, z, 1.0, G, 0x1F6B57); m.two(1.7, 3.95, z, .12, .22, 1.7, G)
    for i in range(4): m.b(0, 5.6-.55*i, -4.5+.12*i, 1.9-.25*i, .3, .2, G, (-12, 0, 0), 1-.05*i)
    m.h2(.55, -.75, -2.0, .2, .8, .2, IV); m.h2(.85, .62, -.45, .24, .2, .8, G); m.h(0, .55, -1.5, .4, .12, 1.0, G); bcloth(m, 0x1F4F45, G, 2.8, 1.7); pad(m, 0x3A1210, G); 
    for i, (x, z) in enumerate(BL): m.on('W:HLo%d' % (i+1)).b(x, 1.4, z, 1.02, .4, 1.14, G)
    m.t = None
    for i in range(5): m.b(0, 6.45, 1.9+i*.4, .22, .7-.06*i, .3, 0xE0552B, (-25, 0, 0))
    m.on('W:HSD2').b(0, 1.95, 4.15, .55, 1.1, .5, 0xE0552B); m.t = None; return m

# ---------------- รวม ----------------
def _horse(c): return c[1] > 6.1 and c[2] < -2.2
def _ele(c): return c[2] < -6 or (c[2] < -5.5 and c[1] > 12)
def _buf(c): return c[2] < -4.4 and c[1] > 5.9 or (c[2] < -4.25 and abs(c[0]) > 1.5)
# ชื่อ -> (ฟังก์ชัน, โครงข้อต่อใน HorseRig.lua, กฎว่าชิ้นไหนติดหัว, เลื่อนขึ้น, ย่อ)
ANIMALS = {'Horse%d' % i: (globals()['b%d' % i], 'Pony' if i == 13 else 'Horse', _horse, .45, .84 if i == 13 else 1) for i in range(3, 15)}
ANIMALS.update({'Elephant%d' % i: (globals()['e%d' % i], 'Calf' if i == 7 else 'Elephant', _ele, 0, .62 if i == 7 else 1) for i in range(1, 9)})
ANIMALS.update({'Buffalo%d' % i: (globals()['f%d' % i], 'Buffalo', _buf, 0, 1) for i in range(1, 9)})
# ฉากเปิดเรื่อง (ไม่มีในเมือง): ม้าขาวเกราะเหล็กของเรา และช้างศึกฝ่ายข้าศึกผ้าสีเข้ม
def hero():
    n = len(base(0x1D1B1E, 0x0D0C0E, 0x0B0B0C, muz=.8, eye=0xC23B22)); m = b8(); w = base(0xF4EFE6, 0xE6DDC8, 0x5A4A40, muz=0xC4B4AC); q = M(); q.J = dict(m.J); q += list(w[:n]); q += [(*p[:4], np.clip(p[4]*1.35, 0, 255), *p[5:]) for p in m[n:]]; return q
def dark():
    global RED, G; keep = RED, G
    try: RED, G = 0x26303E, 0x8A8F98; return e2()
    finally: RED, G = keep
ANIMALS['HorseHero'] = (hero, 'Horse', _horse, .45, 1); ANIMALS['ElephantFoe'] = (dark, 'Elephant', _ele, 0, 1)
_cache = {}
SHADE = .8      # แสงในเกมสว่างกว่าภาพต้นแบบ จึงลดสีลง
def parts(kind):
    if kind not in _cache:
        fn, rig, head, lift, s = ANIMALS[kind]; m = fn(); up = V(0, lift, 0)
        _cache[kind] = [(k, (c+up)*s, z*s, R, col, t or ('W:HNeck' if head(c) else 'P'), mat) for k, c, z, R, col, t, mat in m], {k: (c+up)*s for k, c in m.J.items()}, rig
    return _cache[kind]
def build(b, kind, name=None, anchored=True):
    """วางสัตว์ลงใน B (จุดเริ่มอยู่ที่พื้น)"""
    P, J, rig = parts(kind); m = b.model(name or kind); m.o.attr(Rig=rig); body = next(c for _, c, _, _, _, t, _ in P if t == 'Body')
    turn = rot(0, 0, 90)
    for k, c, z, R, col, t, mat in P:
        if k == 'c': R = R@turn; z = (z[1], z[0], z[2])      # ทรงกระบอกของ Roblox นอนตามแกน X
        i = B(m.o, *m.world(*c), R=mm(m.R, tuple(R.ravel()))).part(0, 0, 0, *z, tuple(int(v*(1 if mat == 'Neon' else SHADE)) for v in col), mat, shape=2 if k == 'c' else None, name=t, solid=False, shadow=bool(z[0]*z[1]*z[2] > 1.2), anchored=anchored)
        if t in J: i.attr(J='%.4g,%.4g,%.4g' % tuple(J[t]-body))
        if t == 'Body': m.o.set('PrimaryPart', Raw('<Ref name="@">%s</Ref>' % i.id))
    return m
