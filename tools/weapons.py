"""โมเดลอาวุธทั้งหมด: 14 แบบจาก concepts/ayutthaya_swords (พิกัดเดียวกับภาพวาด)
ทุกเล่ม: จุด 0 = ฝ่ามือที่จับ, -Z = ปลายอาวุธ, -Y = ด้านคม   (ผลลัพธ์อยู่ใน ReplicatedStorage.Assets.Weapons)"""
import math, os, re
from rbx import *
STEEL, EDGE, SPINE = 0xAEB8C2, 0xEDF2F6, 0x4A525C
METAL = dict(steel=(STEEL, EDGE, SPINE), copper=(0xC06A35, 0xF4B48A, 0x7A3517), bronze=(0xB48F42, 0xF0DA9C, 0x5F4A1A), gold=(0xDDA22E, 0xFFEFB4, 0x9A6410), blue=(0x7FB2EA, 0xE8F6FF, 0x2F6FC8), tool=(0x9AA2A8, 0xDDE2E6, 0x60686E))
GOLD, IRON, SILVER, WOOD, RED, ROPE, LAC, BLACK, INK = 0xD9A53A, 0x565D66, 0xC2CAD2, 0x744826, 0xA8322A, 0xC9A873, 0x7D1A18, 0x1E1A18, 0x6B3F06

def smooth(a, b, x): t = min(1, max(0, (x - a) / (b - a))); return t*t*(3 - 2*t)
def cross(a, b): return (a[1]*b[2]-a[2]*b[1], a[2]*b[0]-a[0]*b[2], a[0]*b[1]-a[1]*b[0])
def flat(d, n=5):
    """แปลงเส้น SVG (M L Q C Z) เป็นจุด"""
    tk = re.findall(r'[MLQCZ]|-?\d*\.?\d+', d); out = []; i = 0; c = 'L'; cur = None
    def pt(k): return (float(tk[k]), float(tk[k+1]))
    while i < len(tk):
        if tk[i] in 'MLQCZ': c = tk[i]; i += 1
        if c == 'Z' or i >= len(tk): continue
        if c in 'ML': cur = pt(i); out.append(cur); i += 2; c = 'L'
        elif c == 'Q':
            a, b = pt(i), pt(i+2); p = cur; i += 4
            for k in range(1, n+1): t = k/n; out.append(tuple((1-t)**2*p[j] + 2*t*(1-t)*a[j] + t*t*b[j] for j in (0, 1)))
            cur = b
        else:
            a, b, e = pt(i), pt(i+2), pt(i+4); p = cur; i += 6
            for k in range(1, n+1): t = k/n; out.append(tuple((1-t)**3*p[j] + 3*t*(1-t)**2*a[j] + 3*t*t*(1-t)*b[j] + t**3*e[j] for j in (0, 1)))
            cur = e
    o = [out[0]]
    for q in out[1:]:
        if math.dist(q, o[-1]) > .8: o.append(q)
    if math.dist(o[0], o[-1]) < .8: o.pop()
    return o
def tris(P):
    """ตัดรูปหลายเหลี่ยมเป็นสามเหลี่ยม"""
    P = list(P); ar = sum(P[i-1][0]*P[i][1] - P[i][0]*P[i-1][1] for i in range(len(P)))
    if ar < 0: P.reverse()
    out = []
    def cr(a, b, c): return (b[0]-a[0])*(c[1]-a[1]) - (b[1]-a[1])*(c[0]-a[0])
    while len(P) > 3:
        best = None
        for i in range(len(P)):
            a, b, c = P[i-1], P[i], P[(i+1) % len(P)]
            if cr(a, b, c) <= 1e-9: continue
            if any(q not in (a, b, c) and cr(a, b, q) >= 0 and cr(b, c, q) >= 0 and cr(c, a, q) >= 0 for q in P): continue
            l = math.dist(a, c)
            if best is None or l < best[0]: best = (l, i)
        i = best[1] if best else 1
        out.append((P[i-1], P[i], P[(i+1) % len(P)])); P.pop(i)
    out.append(tuple(P)); return out

class Wpn:
    """ปั้นด้วยพิกัดของภาพวาด: x = ตามยาวไปทางปลาย, y = ลงล่าง (ด้านคม), px = ขนาดพิกเซล"""
    def __init__(s, parent, name, gx, k=1/225, v=1.5): s.m = Inst('Model', name, parent); s.gx, s.k, s.v, s.n = gx, k, v, 0; s.ys = 0
    def P(s, x, y, t=0): return (t, -y*s.v*s.k, -(x - s.gx)*s.k)
    def raw(s, size, pos, X, Y, Z, color, mat='Metal', cls='Part', shape=None, name='P', refl=0.0, tr=0.0, mesh=None):
        c = rgb(color); s.n += 1; STATS['parts'] += 1; i = Inst(cls, name, s.m)
        i.props += [cfxml('CFrame', pos, (X[0], Y[0], Z[0], X[1], Y[1], Z[1], X[2], Y[2], Z[2])),
            '<Vector3 name="size"><X>%.4g</X><Y>%.4g</Y><Z>%.4g</Z></Vector3>' % tuple(max(q, .012) for q in size),
            '<Color3uint8 name="Color3uint8">%d</Color3uint8><token name="Material">%d</token>' % (0xFF000000 | c[0] << 16 | c[1] << 8 | c[2], MAT[mat]),
            '<bool name="CanCollide">false</bool><bool name="CanTouch">false</bool><bool name="CanQuery">false</bool><bool name="Massless">true</bool><bool name="CastShadow">false</bool><bool name="Anchored">true</bool>']
        if shape is not None: i.props.append('<token name="shape">%d</token>' % shape)
        if refl: i.props.append('<float name="Reflectance">%g</float>' % refl)
        if tr: i.props.append('<float name="Transparency">%g</float>' % tr)
        return i
    def tri(s, a, b, c, th, color, t0=0, **k):
        """แผ่นสามเหลี่ยมหนา th (หน่วย stud)"""
        p = [s.P(*q)[1:] for q in (a, b, c)]
        L = [(math.dist(p[i], p[(i+1) % 3]), i) for i in range(3)]; i = max(L)[1]; A, B_, C = p[i], p[(i+1) % 3], p[(i+2) % 3]; l = max(L)[0]
        if l < 1e-6: return
        u = ((B_[0]-A[0])/l, (B_[1]-A[1])/l); q = (C[0]-A[0])*u[0] + (C[1]-A[1])*u[1]; F = (A[0]+u[0]*q, A[1]+u[1]*q); h = math.dist(F, C)
        if h < .004: return
        Y = (0, (C[0]-F[0])/h, (C[1]-F[1])/h)
        for E_, ln in ((A, q), (B_, l - q)):
            if ln < .004: continue
            sg = -1 if E_ is A else 1; Z = (0, -u[0]*sg, -u[1]*sg); X = cross(Y, Z)
            pos = (t0, F[0] + Y[1]*h/2 - Z[1]*ln/2, F[1] + Y[2]*h/2 - Z[2]*ln/2)
            s.raw((th, h, ln), pos, X, Y, Z, color, cls='WedgePart', **k)
    def plate(s, d, th, color, t0=0, n=5, **k):
        for t in tris(flat(d, n) if isinstance(d, str) else d): s.tri(*t, th, color, t0, **k)
    def strip(s, a, b, w, th, color, t0=0, **k):
        """แท่งแบนจากจุด a ไป b กว้าง w พิกเซล"""
        p, q = s.P(*a), s.P(*b); l = math.dist(p, q); Z = tuple((p[i]-q[i])/l for i in range(3)); X = (1, 0, 0); Y = cross(Z, X)
        return s.raw((th, w*s.v*s.k, l), tuple((p[i]+q[i])/2 for i in range(3)) if not t0 else (t0, (p[1]+q[1])/2, (p[2]+q[2])/2), X, Y, Z, color, **k)
    def rod(s, x0, x1, d, color, mat='Metal', y=0, **k):
        """ทรงกระบอกตามยาว"""
        a, b = s.P(x0, y), s.P(x1, y); return s.raw((abs(b[2]-a[2]), d*s.v*s.k, d*s.v*s.k), (0, a[1], (a[2]+b[2])/2), (0, 0, 1), (0, 1, 0), (-1, 0, 0), color, mat, shape=2, **k)
    def line(s, pts, d, color, mat='Metal', **k):
        """เส้นกลมโค้งต่อกันหลายท่อน"""
        for a, b in zip(pts, pts[1:]):
            p, q = s.P(*a), s.P(*b); l = math.dist(p, q)
            if l < .01: continue
            X = tuple((q[i]-p[i])/l for i in range(3)); Y = (1, 0, 0); Z = cross(X, Y)
            s.raw((l + d*s.k*.5, d*s.k, d*s.k), tuple((p[i]+q[i])/2 for i in range(3)), X, Y, Z, color, mat, shape=2, **k)
    def dot(s, x, y, r, th, color, mat='Metal', **k): p = s.P(x, y); return s.raw((th, 2*r*s.v*s.k, 2*r*s.v*s.k), p, (1, 0, 0), (0, 1, 0), (0, 0, 1), color, mat, shape=2, **k)
    def ring(s, x, h, w=9, c=GOLD, y=0): return s.rod(x - w/2, x + w/2, h, c, y=y, refl=.12)
    def pommel(s, x, h, c=GOLD, L=46):
        for a, b, f in ((0, .18, 1), (.18, .42, 1.12), (.42, .64, .92), (.64, .84, .6), (.84, 1, .28)): s.rod(x - a*L, x - b*L, h*f, c, refl=.12)
    def wrap(s, x0, x1, h, c, step=12):
        """เชือกพันด้าม เอียงเล็กน้อยทุกวง"""
        x = x0; a = math.radians(12); X = (0, math.sin(a), math.cos(a)); Y = (0, math.cos(a), -math.sin(a)); Z = cross(X, Y)
        while x < x1: p = s.P(x + step/2, 0); d = (h + 5)*s.v*s.k; s.raw((step*.72*s.k, d, d), p, X, Y, Z, c, 'SmoothPlastic', shape=2); x += step
    def leaf(s, x0, x1, h, c, step=26, th=None, y=0):
        """ลายกระจังตาอ้อย: ข้าวหลามตัดเรียงกัน สองข้าง"""
        x = x0 + step/2; q = math.sqrt(.5); th = th or (h*.94)*s.v*s.k + .012
        while x < x1 - step/3:
            for f, col in ((.5, c), (.26, 0xFFE9A8 if c != 0xFFE9A8 else INK)):
                e = step*f*s.k*1.05; p = s.P(x, y); s.raw((th + (.012 if f < .4 else 0), e, e), p, (1, 0, 0), (0, q, q), (0, -q, q), col)
            x += step
    def blade(s, L, curve, w0, w1, tip, metal='steel', fuller=True, dx=0, N=11, th=.085, body='Metal', refl=.14, text=None):
        """ใบดาบ: ตัวใบแบน + คมสองข้างลาดเข้าหากัน + ปลายผายแล้วแหลม"""
        base, edge, dark = METAL[metal]
        def sec(x):
            c = -curve*(x/L)**2; w = w0 + (w1 - w0)*smooth(0, L - tip, x); t = max(0, (x - (L - tip))/tip)
            a, b = c - w/2 + w*.62*t**1.7, c + w/2 - w*.38*t**2.6; return a, b - (b - a)*.36, b
        xs = [(L - tip)*i/N for i in range(N + 1)]; tp = [L - tip + tip*q for q in (.3, .56, .78, .92, 1)]
        for i, (x0, x1) in enumerate(zip(xs, xs[1:])):
            a0, h0, b0 = sec(x0); a1, h1, b1 = sec(x1); m = s.strip((x0 + dx, (a0 + h0)/2), (x1 + dx + 2, (a1 + h1)/2), (h0 - a0 + h1 - a1)/2, th, base, mat=body, refl=refl, name='Blade')
            p, q = s.P(x0 + dx, (h0 + b0)/2), s.P(x1 + dx + 2, (h1 + b1)/2); l = math.dist(p, q); Xa = tuple((q[j]-p[j])/l for j in range(3)); d = ((b0 - h0) + (b1 - h1))/2*s.v*s.k; mid = tuple((p[j]+q[j])/2 for j in range(3))
            up = cross((1, 0, 0), Xa); up = up if up[1] > 0 else tuple(-v for v in up)     # ตั้งฉากกับใบ ชี้ไปทางสัน
            for sg in (1, -1): Y = (sg, 0, 0); X = cross(Y, up); s.raw((l, th/2, d), (sg*th/4, mid[1], mid[2]), X, Y, up, edge, body, 'WedgePart', refl=refl + .08, name='Edge')
            if fuller and i: s.strip((x0 + dx, a0 + (h0 - a0)*.42), (x1 + dx + 2, a1 + (h1 - a1)*.42), 3.4, th + .012, dark, name='Fuller')
            if text and i and i <= len(text):
                for face in (0, 3): g = Inst('SurfaceGui', 'Yantra', m, Face=Tok(face), SizingMode=Tok(1), PixelsPerStud=160.0, LightInfluence=0.0, Brightness=1.6); Inst('TextLabel', 'T', g, Size=UD2(1, 0, 1, 0), BackgroundTransparency=1.0, Text=text[i-1], TextScaled=True, TextColor3=C3(0x123F86), FontFace=FontFace())
        x = [xs[-1]] + tp
        for x0, x1 in zip(x, x[1:]):
            a0, h0, b0 = sec(x0); a1, h1, b1 = sec(x1)
            if x1 == L: s.tri((x0+dx, a0), (x0+dx, b0), (x1+dx, (a1+b1)/2), th*.6, edge, refl=refl, mat=body, name='Edge'); continue
            for (u0, v0), (u1, v1), col, t in (((a0, h0), (a1, h1), base, th), ((h0, b0), (h1, b1), edge, th*.55)): s.tri((x0+dx, u0), (x0+dx, v0), (x1+dx, u1), t, col, refl=refl, mat=body, name='Blade'); s.tri((x0+dx, v0), (x1+dx, u1), (x1+dx, v1), t, col, refl=refl, mat=body, name='Blade')
        s.tip = L + dx; s.base = dx
    def done(s, muzzle=None):
        """บอกจุดโคนและปลายใบให้ฝั่งผู้เล่นใช้วางรอยฟัน"""
        t = s.P(s.tip, s.ys); s.m.attr(Base=-(s.base - s.gx)*s.k, Tip=t[2], TipY=t[1]); return s

def scab(o, L, curve, w0, w1, color, bands, deco=None):
    """ฝักดาบ เหน็บเอวขณะถือดาบ"""
    N = 8
    def c(x): return -curve*(x/L)**2, w0 + 14 + (w1 - w0)*smooth(0, L*.85, x)
    for i in range(N):
        x0, x1 = L*.96*i/N, L*.96*(i+1)/N; (a, w), (b, w2) = c(x0), c(x1); o.strip((x0, a), (x1 + 3, b), (w + w2)/2, .19, color, mat='SmoothPlastic', refl=.06)
        if deco and i % 1 == 0 and 0 < i < N - 1: o.dot((x0 + x1)/2, (a + b)/2, 5, .21, deco)
    for u, wd in bands: x0 = L*.96*u; x1 = min(L*.965, x0 + L*wd); (a, w), (b, w2) = c(x0), c(x1); o.strip((x0, a), (x1, b), max(w, w2) + 5, .22, GOLD, refl=.12)

def soldier(par, metal):
    w = Wpn(par, 'Main', -62); w.blade(900, 62, 34, 50, 130, metal); w.rod(-300, -150, 33, WOOD, 'Wood'); w.rod(-150, 0, 30, WOOD, 'Wood'); w.wrap(-215, -30, 31, ROPE)
    w.ring(-222, 41, 9, IRON); w.ring(-22, 39, 9, IRON); w.pommel(-300, 34, IRON); w.ring(2, 62, 11, IRON); w.done()
    scab(Wpn(par, 'Scabbard', 0), 900, 62, 34, 50, 0x4A2E1E, ((0, .05), (.33, .03), (.66, .03), (.9, .1)))
def machete(par):
    w = Wpn(par, 'Main', -80); w.blade(520, -14, 34, 74, 60, 'tool', fuller=False, N=8, th=.07); w.rod(-230, 0, 32, WOOD, 'Wood'); w.wrap(-60, -14, 30, ROPE); w.ring(0, 38, 12, IRON); w.ring(-226, 38, 9, IRON)
    for x in (-180, -118): w.dot(x, 0, 4, .24, SILVER)
    w.done(); scab(Wpn(par, 'Scabbard', 0), 520, -14, 34, 74, 0x5A3A22, ((0, .07), (.5, .05), (.88, .1)))
def twin(par):
    for nm in ('Main', 'Off'):
        w = Wpn(par, nm, -55); w.blade(740, 44, 30, 43, 110, N=10); w.rod(-250, 0, 29, WOOD, 'Wood'); w.wrap(-180, -26, 29, RED); w.ring(-186, 37); w.ring(-18, 35); w.pommel(-250, 31); w.ring(2, 53, 10); w.done()
    scab(Wpn(par, 'Scabbard', 0), 740, 44, 30, 43, LAC, ((0, .06), (.45, .035), (.88, .11)))
def noble(par):
    w = Wpn(par, 'Main', -70); w.blade(900, 70, 34, 50, 140, 'gold', refl=.22); w.rod(-330, -235, 37, GOLD, refl=.15); w.rod(-235, -85, 34, LAC, 'SmoothPlastic', refl=.08); w.rod(-85, 0, 32, GOLD, refl=.15)
    w.leaf(-232, -90, 34, 0xF2CF6C); w.leaf(-82, -12, 31, INK, 22)
    for x in (-322, -240, -85, -12): w.ring(x, 45, 8)
    w.pommel(-330, 40); w.ring(2, 62, 13); w.done()
    o = Wpn(par, 'Scabbard', 0); scab(o, 900, 70, 34, 50, LAC, ((0, .05), (.315, .025), (.66, .025), (.9, .1)), 0xE9BF55)
def longhilt(par):
    w = Wpn(par, 'Main', -95); w.blade(660, 58, 34, 38, 75, fuller=False, N=10); w.rod(-540, 0, 32, BLACK, 'SmoothPlastic')
    x = -500
    while x < -60:       # ลายไขว้พันด้าม
        for sg in (1, -1): w.strip((x, -14*sg), (x + 34, 14*sg), 5, 34*1.5/225 + .01, 0xB98A3A)
        x += 34
    w.ring(-508, 43); w.ring(-26, 39, 18); w.pommel(-540, 34); w.ring(2, 76, 13); w.done()
    scab(Wpn(par, 'Scabbard', 0), 660, 58, 34, 38, BLACK, ((0, .07), (.45, .04), (.87, .12)))
def spear(par):
    w = Wpn(par, 'Main', 560, 1/185, 1.7); x = 0
    while x < 800: w.rod(x, min(800, x + 88), 23, 0xC98F38 if (x//88) % 2 else 0xD9A046, 'Wood'); w.rod(x + 84, min(804, x + 92), 27, 0x7A4D16, 'Wood'); x += 88
    w.rod(800, 985, 30, SILVER, refl=.14); w.leaf(806, 858, 34, 0x4D555D); w.leaf(872, 925, 34, 0x4D555D); w.leaf(936, 980, 34, 0x4D555D, 22); w.wrap(770, 802, 24, 0x33241A, 10)
    for x in (804, 865, 930, 985): w.ring(x, 39, 9, SILVER)
    w.rod(986, 997, 60, SILVER); up = 'M996 0 L996 -11 C1060 -13 1130 -27 1200 -25 C1250 -22 1285 -10 1310 0Z'
    w.plate(up, .07, STEEL, n=4, refl=.14); w.plate(up.replace('-', ''), .07, EDGE, n=4, refl=.2); w.strip((996, 0), (1296, 0), 5, .12, 0x8B95A0)
    w.base, w.tip = 996, 1310; w.done()
def staff(par):
    w = Wpn(par, 'Main', 520, 1/185, 1.6); w.rod(0, 850, 25, WOOD, 'Wood'); w.pommel(0, 28); w.wrap(430, 610, 26, RED)
    for x in (6, 300, 424, 616): w.ring(x, 36)
    w.rod(840, 890, 36, GOLD, refl=.14); w.ring(838, 46); w.ring(892, 44); w.line(arc(978, 0, 74, 0, 360, 16), 13, GOLD); w.line(arc(978, 0, 54, 0, 360, 14), 5, 0xFFF0A8, 'Neon')
    w.dot(978, 0, 32, .3, 0xFFE27A, 'Neon'); w.dot(978, 0, 23, .42, 0xFFF3C0, 'Neon')
    for a in range(0, 360, 45): c, s = math.cos(math.radians(a)), math.sin(math.radians(a)); w.strip((978 + 78*c, 78*s), (978 + 96*c, 96*s), 9, .1, GOLD)
    w.base, w.tip = 860, 1074; w.done()
def glaive(par):
    w = Wpn(par, 'Main', 520, 1/185, 1.6); w.rod(0, 900, 23, 0x5E1C18, 'SmoothPlastic', refl=.08); w.pommel(0, 27, IRON)
    for x in (6, 300, 600): w.ring(x, 34)
    w.plate('M868 8 C872 50 872 78 860 100 C850 120 830 126 812 120 C836 112 846 98 847 80 C848 55 846 30 846 8Z', .09, IRON, n=4); w.rod(830, 960, 31, GOLD, refl=.14); w.leaf(842, 952, 28, INK, 27); w.ring(830, 42); w.ring(960, 44)
    w.plate('M1010 -12 C1004 -28 990 -38 972 -42 C984 -30 986 -20 984 -8Z', .06, STEEL, n=3); w.blade(350, 46, 26, 46, 110, dx=964, N=7, th=.1); w.done()
def axes(par):
    for nm in ('Main', 'Off'):
        w = Wpn(par, nm, 120, 1/175, 1.12); w.plate('M478 -11 C510 -17 545 -13 596 0 C545 13 510 17 478 11Z', .1, STEEL, n=3, refl=.14)
        w.plate('M398 12 C394 62 376 96 306 122 Q432 206 568 112 C500 92 466 62 462 12Z', .1, STEEL, n=4, refl=.14); w.plate('M306 122 Q432 206 568 112 Q434 172 306 122Z', .115, EDGE, n=5, refl=.2)
        w.plate('M412 28 C408 72 400 92 372 116 Q434 138 498 110 C468 90 454 66 450 28Z', .125, 0xC8932F, n=3); w.plate('M417 32 C413 72 406 92 382 114 Q434 132 488 108 C462 88 449 66 445 32Z', .135, LAC, n=3, mat='SmoothPlastic'); w.leaf(414, 448, 40, 0xF2CF6C, 34, .15, 92)
        w.plate('M404 -12 C402 -40 388 -62 344 -74 Q432 -124 520 -72 C474 -62 460 -40 456 -12Z', .1, STEEL, n=4, refl=.14); w.plate('M344 -74 Q432 -124 520 -72 Q432 -104 344 -74Z', .115, EDGE, n=4, refl=.2)
        w.rod(0, 400, 27, WOOD, 'Wood'); w.wrap(40, 215, 27, RED); w.ring(34, 37); w.ring(222, 35); w.ring(330, 33); w.pommel(0, 30); w.rod(384, 476, 40, GOLD, refl=.14); w.leaf(390, 472, 36, INK, 27); w.ring(384, 49, 10); w.ring(478, 47, 10)
        w.base, w.tip = 330, 570; w.ys = 100; w.done()
def arc(cx, cy, r, a0, a1, n=6): return [(cx + r*math.cos(math.radians(a0 + (a1-a0)*i/n)), cy + r*math.sin(math.radians(a0 + (a1-a0)*i/n))) for i in range(n+1)]
def guard(w, x, y, wd=78, h=34): w.line(flat(f'M{x} {y} C{x+4} {y+h} {x+wd-8} {y+h+4} {x+wd} {y}', 6), 8, GOLD); w.line(flat(f'M{x+wd*.5} {y} Q{x+wd*.58} {y+h*.4} {x+wd*.4} {y+h*.62}', 3), 7, IRON)
def flint(w, q=1):
    f = lambda d: re.sub(r'-?\d*\.?\d+', lambda m: '%.2f' % (float(m[0])*q), d); t = .22
    w.plate(f('M-62 8 C-50 -6 -20 -10 20 -10 L96 -8 C104 0 100 12 88 15 L10 24 C-20 28 -50 24 -62 8Z'), t, SILVER, n=3); w.strip((50*q, -11*q), (80*q, -11*q), 12*q, .24, GOLD); w.plate(f('M82 -8 C92 -26 86 -46 74 -62 L64 -58 C72 -40 70 -26 62 -14Z'), .1, SILVER, n=3)
    w.plate(f('M-2 14 C-30 -4 -26 -34 2 -42 L18 -44 L16 -34 C0 -30 -6 -16 14 2Z'), .1, SILVER, n=3); w.line([(4*q, -38*q), (-10*q, -54*q), (-28*q, -66*q)], 7, 0xAEB6BE); w.strip((10*q, -53*q), (34*q, -50*q), 8*q, .11, SILVER); w.strip((10*q, -44*q), (34*q, -42*q), 8*q, .11, SILVER); w.strip((28*q, -47*q), (50*q, -47*q), 6*q, .09, 0x5B4A3A, mat='Slate'); w.dot(4*q, 10*q, 7*q, .25, 0xE4E8EC)
def matchlock(par):
    w = Wpn(par, 'Main', -62, 1/245, 1.2); guard(w, -52, 26)
    w.plate('M930 2 L930 15 L60 30 L-40 32 C-90 34 -120 50 -150 84 L-228 66 L-214 14 C-170 6 -110 -14 -50 -16 L0 -16 L0 2Z', .19, WOOD, n=4, mat='Wood'); w.rod(-30, 1000, 23, IRON, y=-6, refl=.1); w.rod(1000, 1012, 32, IRON, y=-6)
    for x in (925, 640, 330, 150): w.ring(x, 36, 17, GOLD, y=0)
    w.plate('M-70 0 L92 -2 L92 20 L-60 24Z', .215, GOLD, refl=.12); w.dot(-46, 12, 4, .23, INK); w.dot(74, 9, 4, .23, INK); w.dot(-160, 38, 14, .21, SILVER); w.leaf(-180, -140, 20, INK, 22, .22, 38)
    w.strip((72, -17), (104, -17), 17, .2, GOLD); w.line(flat('M0 12 C-26 -20 -10 -62 34 -64 C62 -65 76 -52 80 -36', 7), 8, 0xE0AD42); w.dot(0, 12, 8, .24, GOLD); w.line(flat('M82 -32 C90 -62 60 -84 34 -92 C4 -100 -16 -84 -46 -96', 5), 6, 0x8A7350, 'SmoothPlastic'); w.dot(82, -32, 6, .1, 0xFF7A24, 'Neon', name='Match')
    w.base, w.tip, w.ys = 900, 1012, -6; w.done()
def flintlock(par):
    w = Wpn(par, 'Main', -78, 1/245, 1.15); guard(w, -62, 28)
    w.plate('M880 4 L880 17 L120 32 L-40 34 C-90 36 -120 50 -160 66 L-322 116 L-338 24 C-250 12 -140 -14 -40 -14 L0 -14 L0 4Z', .19, WOOD, n=4, mat='Wood'); w.plate('M-322 116 L-338 24 L-322 22 L-304 110Z', .21, GOLD); w.plate('M-280 36 L-200 24 C-184 34 -186 48 -198 56 L-272 76Z', .205, GOLD, n=2); w.leaf(-262, -205, 24, INK, 24, .215, 46)
    w.rod(100, 860, 5, SILVER, y=23); w.rod(-24, 930, 23, IRON, y=-5, refl=.1); [w.ring(x, 44, 12, GOLD, y=4) for x in (850, 560, 280)]; w.dot(914, -19, 4, .05, GOLD); flint(w)
    w.base, w.tip, w.ys = 860, 930, -5; w.done()
def pistols(par):
    for nm in ('Main', 'Off'):
        w = Wpn(par, nm, -95, 1/215, 1.12); w.gy = 40; guard(w, -54, 28, 76, 32)
        w.plate('M350 4 L350 17 L110 32 L-30 34 C-80 40 -110 72 -128 122 L-188 112 C-184 50 -130 -14 -50 -16 L0 -16 L0 4Z', .18, WOOD, n=5, mat='Wood'); w.plate('M-122 106 C-112 130 -124 152 -152 154 C-186 154 -202 132 -190 96 C-170 110 -146 114 -122 106Z', .21, GOLD, n=4, refl=.12)
        w.rod(120, 350, 5, SILVER, y=23); w.rod(-24, 390, 24, IRON, y=-5, refl=.1); [w.ring(x, 46, 11, GOLD, y=4) for x in (330, 200)]; w.rod(384, 394, 31, GOLD, y=-5); w.leaf(110, 185, 20, 0xD9A53A, 26, .19, 14); flint(w, .95); w.base, w.tip, w.ys = 340, 394, -5; w.done()
def fafuen(par):
    w = Wpn(par, 'Main', -78, 1/215, 1.55); w.blade(900, 78, 36, 48, 170, 'blue', fuller=False, N=11, th=.095, refl=.1, text=['นะ', 'โม', 'พุท', 'ธา', 'ยะ', '๛', 'นะ', 'โม', 'พุท', 'ธา']); w.rod(-330, 0, 34, BLACK, 'SmoothPlastic'); w.wrap(-215, -92, 34, 0x3B2F2A)
    w.rod(-330, -225, 44, GOLD, refl=.14); w.leaf(-324, -230, 40, INK, 22); w.rod(-84, -8, 40, GOLD, refl=.14); w.leaf(-83, -11, 36, INK, 16)
    for x in (-330, -278, -222, -88, -46, -8): w.ring(x, 50, 8)
    w.pommel(-334, 46); w.ring(4, 66, 13); w.plate('M12 -19 L58 -15 Q36 -4 74 0 Q36 6 58 17 L12 19Z', .12, GOLD, n=2, refl=.14); w.done()
    o = Wpn(par, 'Scabbard', 0, 1/215, 1.55); scab(o, 900, 78, 36, 48, BLACK, ((0, .12), (.3, .09), (.62, .09), (.88, .1)))

OWN = dict(staff=staff, machete=machete, spear=spear, copper_sword=lambda p: soldier(p, 'copper'), bronze_sword=lambda p: soldier(p, 'bronze'), iron_sword=lambda p: soldier(p, 'steel'), twin=twin, glaive=glaive, gold_sword=noble, long_hilt=longhilt, twin_axes=axes, matchlock=matchlock, flintlock=flintlock, twin_pistols=pistols, fa_fuen=fafuen)
def build(assets, root):
    """ใส่อาวุธทุกเล่มลงใน assets/Weapons"""
    f = Inst('Folder', 'Weapons', assets); n = {}
    import json; J = json.load(open(os.path.join(root, 'tools', 'foe_weapons.json')))      # อาวุธเฉพาะศัตรู สร้างจาก tools/foeart.py
    J.update(json.load(open(os.path.join(root, 'tools', 'sita_weapons.json'))))      # สากของโจรเขาควาย สร้างจาก tools/sitaart.py
    J.update(json.load(open(os.path.join(root, 'tools', 'monkey_weapons.json'))))      # กระบอง หนังสติ๊ก และไม้พลองของโจรลิง สร้างจาก tools/monkeyart.py
    for k, sets in J.items():
        g = Inst('Folder', k, f)
        for nm, L in sets.items():
            w = Wpn(g, nm, 0)
            for kd, c, z, R, col, glow in L: i = w.raw(z, c, (R[0], R[3], R[6]), (R[1], R[4], R[7]), (R[2], R[5], R[8]), int(col, 16), 'Neon' if glow else 'SmoothPlastic', shape=2 if kd == 'c' else None); kd == 'e' and Inst('SpecialMesh', 'Mesh', i, MeshType=Tok(3))      # 3 = ทรงกลม
            tip = min(q[1][2] - .3 for q in L); w.m.attr(Base=tip*.55, Tip=tip, TipY=0.0)
    for k, d in json.load(open(os.path.join(root, 'tools', 'bows.json'))).items():      # ธนู สร้างจาก concepts/bows/export.py
        g = Inst('Folder', k, f); a = STATS['parts']; t = d['string']; bow = t['kind'] == 'bow'
        for nm in ('Main', 'Arrow', 'Quiver'):
            if nm not in d: continue
            w = Wpn(g, nm, 0)
            for kd, c, z, R, col, glow in d[nm]: w.raw(z, c, (R[0], R[3], R[6]), (R[1], R[4], R[7]), (R[2], R[5], R[8]), int(col, 16), 'Neon' if glow else 'SmoothPlastic', shape=2 if kd == 'c' else None)
            if nm != 'Main': continue
            for s in (1, -1):      # สายธนูสองท่อน จากปลายคันมาที่จุดพาดลูก หน้าจอยืดตามมือที่ดึง
                A, B = ((0, t['y'], -s*t['z']), (0, t['y'], 0)) if bow else ((s*t['x'], t['y'], t['z']), (0, t['ny'], t['nz']))
                v = [q-p for p, q in zip(A, B)]; L = math.sqrt(sum(q*q for q in v)); Z = tuple(-q/L for q in v); h = (1, 0, 0) if bow else (0, 1, 0); X = cross(h, Z); l = math.sqrt(sum(q*q for q in X)); X = tuple(q/l for q in X); Y = cross(Z, X)
                w.raw((.05, .05, L), tuple((p+q)/2 for p, q in zip(A, B)), X, Y, Z, int(t['c'], 16), 'Neon' if t['glow'] else 'SmoothPlastic', name='String%d' % (1 if s > 0 else 2))
            if bow: w.m.attr(Base=2.3, Tip=-2.3, TipY=0.0, Sy=float(t['y']), Sz=float(t['z']))
            else: w.m.attr(Base=1.0, Tip=-1.6, TipY=0.0, Sx=float(t['x']), Sy=float(t['y']), Sz=float(t['z']), Ny=float(t['ny']), Nz=float(t['nz']))
        n[k] = STATS['parts'] - a
    for k, fn in OWN.items(): a = STATS['parts']; fn(Inst('Folder', k, f)); n[k] = STATS['parts'] - a
    return f, n
