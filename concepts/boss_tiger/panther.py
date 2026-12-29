"""เสือดำแห่งผา ตัวใหญ่ + ร่างเสือดำยักษ์ + สกิล (ภาพเท่านั้น)   python panther.py big|back|size|beast|k1..k6 ..."""
from boss import *
from scenes import rocks
DK, IRB = 0x15121A, 0x3A3844
BIG = dict(R=(2.75, 2.2, -1.05), L=(-2.75, 2.2, -1.05), fr=(1.15, -.55), fl=(-1.15, .55))
def crack(m, a, b, w=.12, seed=0, n=4, j=.16): bolt(m, a, b, AMB, n, j, w, seed)
def waraxe(m):
    """ขวานศึกสองคม เหล็กดำคมเรืองแสง"""
    L = 2.6; m.cy(0, -1.1, 0, .3, L+1.3, 0x2A1A18); m.cy(0, -1.25, 0, .5, .3, GOLD); [m.cy(0, -.4+.3*i, 0, .36, .14, 0x8A1F1C) for i in range(4)]; m.bc(0, L-.2, 0, .4, 1.0, .6, IRB); m.bc(0, L-.2, 0, .46, .4, .4, AMB, (45, 0, 0), 1.2); m.b(0, L+.3, 0, .2, .6, .24, IRB)
    for q in (-1, 1):
        for h, z in ((.8, .5), (1.3, .82), (1.9, 1.12)): m.bc(0, L-.2, q*z, .2, h, .36, IRB, f=.95)
        m.bc(0, L-.2, q*1.36, .12, 2.2, .16, AMB, f=1.2); [m.bc(0, L-.2+e*1.1, q*1.22, .12, .5, .3, AMB, (q*e*36, 0, 0), 1.2) for e in (-1, 1)]
def big(axes=True, tilt=0, pr=(-18, -16), pl=(-18, 16), head_=True, **kw):
    p = dict(BIG); p.update(kw); w = 1.42; m = M(); H = fig(m, SK3, ('chong', 0x1F1C26, 0x8A1F1C), None, 0, w=w, boot=0x17141B, hr=(1, -.4, .4), hl=(-1, -.4, .4), **p)
    # อกและกล้าม ยันต์เรืองแสง
    m.two(.62, 3.02, -.5, 1.0, .72, .24, SK3, f=1.07); m.bc(0, 3.3, -.66, .95, .95, .08, AMB, (0, 0, 45), 1.2); m.bc(0, 3.3, -.69, .66, .66, .08, SK3, (0, 0, 45)); m.bc(0, 3.3, -.72, .3, .3, .08, AMB, (0, 0, 45), 1.2)
    [crack(m, (q*.6, 3.3-.1*i, -.66), (q*(1.25-.15*i), 3.66-.75*i, -.6), .1, i+(q > 0)*5) for q in (-1, 1) for i in range(3)]
    [m.two(.3, 2.28+.36*i, -.5, .5, .3, .08, SK3, f=1.05) for i in range(2)]
    # เข็มขัดหัวกะโหลก ผ้าห้อย
    m.b(0, 1.9, 0, 3.0, .46, 1.3, 0x8A1F1C); m.b(0, 2.32, 0, 2.96, .1, 1.26, GOLD); m.b(0, .5, -.76, .95, 1.6, .12, 0x8A1F1C); m.b(0, .5, -.8, .98, .16, .12, GOLD); m.bc(0, 1.1, -.84, .4, .4, .08, GOLD, (0, 0, 45))
    for x in (-1.05, 0, 1.05): k = 1.25 if x == 0 else .85; m.bc(x, 2.12, -.78, .56*k, .5*k, .3, BONE); m.two if False else [m.bc(x+q*.13*k, 2.14, -.94, .13*k, .15*k, .06, 0x1A1210) for q in (-1, 1)]; m.bc(x, 1.86-.05*(k > 1), -.8, .32*k, .16, .24, BONE, f=.92)
    cape(m, FUR, DK, FUR2, 3.1, 3.75); [paw(m, q, FUR, DK, FUR2, w*1.1) for q in (-1, 1)]
    for q in (-1, 1):
        shoulder(m, q, FUR, FUR2, w+.06, 4); m.b(q*(w+.5), 3.3, 0, 1.5, .16, 1.5, GOLD, (0, 0, -q*9))
        [m.path([(q*(w+.3+.42*i), 4.3-.13*i, .1), (q*(w+.55+.55*i), 4.95-.12*i, 0), (q*(w+.45+.6*i), 5.5-.22*i, -.3)], (.3, .2), BONE if i % 2 else 0xF3E6CE) for i in range(3)]
    for s in 'RL':
        el, hn = H['e'+s]; limb(m, lerp(el, hn, .1), lerp(el, hn, .98), 1.08, 1.12, 0x2A2228); [limb(m, lerp(el, hn, t), lerp(el, hn, t+.1), 1.16, 1.2, c, f) for t, c, f in ((.1, GOLD, 1), (.42, AMB, 1.2), (.86, GOLD, 1))]
    for q, (x, z) in ((1, p['fr']), (-1, p['fl'])): limb(m, (x*.8, 1.35, z*.6-.42), (x*.98, .5, z-.5), .8, .18, IRB); m.bc(x*.86, 1.25, z*.7-.58, .4, .4, .14, AMB, (0, 0, 45), 1.2)
    if head_:
        head(m, SK3, 'crew', BLK, None, face='angry', eye=0xFFC23A); m.two(.25, 4.5, -.68, .24, .2, .06, AMB, f=1.2); m.b(0, 3.98, -.56, 1.36, .38, .32, 0x8A1F1C); m.b(0, 3.95, .1, 1.44, .36, 1.2, 0x8A1F1C, f=.92); [m.bar((x, 4.0, .72), (x*1.9, 3.7, 2.0), .3, .1, 0x8A1F1C, 1-.1*(x > 0)) for x in (-.24, .24)]
        tigerhead(m, FUR, DK, FUR2, AMB, 1.1, 4.86, .12, 11); [m.path([(q*.5, 6.05, .55), (q*.7, 6.5, .9), (q*.62, 6.8, 1.4)], (.24, .16), GOLD) for q in (-1, 1)]
    if axes:
        for s, a in (('R', pr), ('L', pl)):
            if a:
                with hold(m, H[s], *a, 0, 1.12): waraxe(m)
    return m
def beast(leap=False, k=1., open_=True):
    """ร่างเสือดำยักษ์ 4 ขา หน้าหันไป -Z"""
    m = M()
    with m.at(0, 0, 0, 0, k, 12 if leap else 0):
        m.bc(0, 3.5, 1.6, 2.5, 2.3, 2.6, FUR); m.bc(0, 3.7, -.4, 2.35, 2.2, 2.6, FUR, f=.95); m.bc(0, 3.95, -2.0, 2.9, 2.8, 2.4, FUR); m.bc(0, 2.7, -.2, 1.7, .5, 4.6, FUR2); m.bc(0, 4.5, -3.2, 2.1, 1.9, 1.5, FUR, (-14, 0, 0))
        [m.bc(0, 4.72+.24*(z < -1), z, 1.9+.7*(z < -1), .3, .26, DK) for z in (2.4, 1.6, .8, 0, -.8, -1.6, -2.4)]; [crack(m, (q*1.5 if z < -1 else q*1.27, 4.6, z), (q*1.5 if z < -1 else q*1.27, 2.9, z+.5), .16, int(z*3+q+9)) for q in (-1, 1) for z in (2, .5, -2.1)]
        [m.path([(.0, 5.1-.1*i, -2.8+1.1*i), (0, 5.9-.12*i, -2.4+1.1*i), (0, 6.2-.2*i, -1.8+1.1*i)], (.36, .24), AMB, (1.2, 1.2)) for i in range(4)]
        F = ((1.05, -2.2, -5.4 if leap else -3.0, 1.9 if leap else 0), (-1.05, -2.2, -5.0 if leap else -1.4, 1.2 if leap else 0), (1.0, 2.0, 5.0 if leap else 2.9, .6 if leap else 0), (-1.0, 2.0, 4.6 if leap else 1.5, .2 if leap else 0))
        for x, z, fz, fy in F:
            a = (x, 3.3, z); kn, ft = ik(a, (x*1.12, fy+.45, fz), 1.75, 1.7, (0, 0, -1 if z > 0 else 1)); limb(m, a, kn, 1.25, 1.45, FUR, over=.3); limb(m, kn, ft, .95, 1.0, FUR, .95, .25); fx_, fy_, fz_ = ft; m.bc(fx_, fy_-.1, fz_-.25, 1.25, .6, 1.5, FUR2); [m.bar((fx_+.36*j, fy_-.1, fz_-.95), (fx_+.4*j, fy_-.32, fz_-1.5), .2, .24, AMB, 1.2) for j in (-1, 0, 1)]
        m.path([(0, 4.2, 2.8), (.2, 4.9, 4.2), (.6, 5.0, 5.6), (1.0, 6.2, 6.4), (.8, 7.3, 6.2)], (.6, .54, .48, .42), FUR); m.bc(.75, 7.7, 6.1, .6, .9, .6, AMB, f=1.2)
        tigerhead(m, FUR, DK, FUR2, AMB, 1.75, 4.4, -4.1, 8, False)
    return m
def floor(seed, W=46, D=34):
    m = M(); ground(m, W, D, 0x6E7A46, 0x4A3A30, seed, 0x5E6A3C); r = random.Random(seed)
    [m.b(-20+5.8*j, 0, 15+r.uniform(-.6, .6), 6.2, r.uniform(12, 18), 6, 0x4E4650, (0, r.uniform(-7, 7), 0), r.uniform(.84, 1.1)) for j in range(8)]
    for x in (-17, 17): m.b(x, 0, 9.4, 1, 7.5, 1, 0x2A2024); [m.b(x, 1.2+1.5*i, 9.4, 1.1, .4, 1.1, AMB, f=1.2) for i in range(4)]; tigerhead(m, FUR, DK, FUR2, AMB, 1.3, 7.6, 0) if False else m.ball(x, 8.3, 9.4, 1.7, BONE); brazier(m, x*.74, 9.6, 1.3)
    rocks(m, [(-20.5, 0, -4, 3.4, 2.6, 3), (20.5, 0, -7, 3, 3.4, 3), (-21, 0, 4, 3, 4, 3)], 0x4E4650, seed); return m
S = 2.6
def B(m, x, z, yaw, y=0, k=S, f=None, **kw): add(m, f if f is not None else big(**kw), x, z, yaw, k, y)
def P_(m, x, z, yaw, i=0, w=True, y=0, **kw):
    a = dict(R=(1.6, 3.2, -1.1), L=(-1.6, 3.0, -.9), fr=(.9, -.7), fl=(-.8, .8)); a.update(kw); add(m, player(**a, **(dict(wpn=sword, pr=(-20, 0)) if w else {})), x, z, yaw, 1., y); circ(m, x, .12, z, 1.7, CY, .12, 16)
def zone(m, x, z, r, c=CR, n=40): circ(m, x, .14, z, r, c, .28, n); [m.b(x+r*.0, .05, z, 2*r*math.cos(a)*.98, .04, .16, c, (0, 0, 0), 1.2) if False else None for a in (0,)]
def k1():   # ผ่าผา: กระโดดฟาดขวานคู่ พื้นแตกเป็น 3 ทาง
    m = floor(11); B(m, 13.5, 1.5, 80, .1, pr=(-104, -6), pl=(-104, 6), R=(1.6, 2.6, -2.2), L=(-1.6, 2.6, -2.2), fr=(1.2, -1.2), fl=(-1.2, 1.0)); r = random.Random(2)
    for a in (-24, 0, 24):
        u, v = -math.cos(math.radians(a)), math.sin(math.radians(a)); P = [(-3.5+u*t, .12, 1+v*t) for t in (0, 3, 6, 9, 12.5)]; [m.bar(p, q, 1.5-.2*i, .1, CR, 1.2, .3) or m.bar((p[0], .2, p[2]), (q[0], .2, q[2]), .6, .1, AMB, 1.2, .3) for i, (p, q) in enumerate(zip(P, P[1:]))]
        for i, p in enumerate(P[:-1]): [m.b(p[0]+u*1.5+r.uniform(-.4, .4)-v*q*1.4, -.3, p[2]+v*1.5+u*q*1.4, 1.3, 2.9-.4*i+r.uniform(-.3, .3), 1.2, 0x5A4E52, (r.uniform(-16, 16), a, q*18)) for q in (-1, 1)]
    burst(m, -3.2, 1.2, 1, 4, AMB, 16, 3, .8, .26); P_(m, -7, -7.5, -60, fr=(.9, -1.1), fl=(-.9, 1.1)); P_(m, -16, 7, -90); return m
def k2():   # เงาเสือสามตัว: ตัวจริงมียันต์สว่าง
    m = floor(12, 54); sh = [(c+0) for c in ()]
    for x, z, y in ((-14.5, 1, -52), (14.5, 1, 52)): add(m, paint(big(R=(2.6, 3.0, -1.4), L=(-2.7, 2.0, .6), fr=(1.1, -1.2), fl=(-1.1, 1.1), **({'pr': None} if x < 0 else {'pl': None})), 0x5A3A86, .75, .9), x, z, y, S, 0); motes(m, x, .5, z, 3.4, 11, VI, 20, int(x+20), .4)
    B(m, 0, 8, 0, 0, R=(2.5, 3.4, -1.3), L=(-2.5, 3.4, -1.3)); 
    for a, b in (((-9.5, -3), (-2, -7.4)), ((9.5, -3), (2, -7.4)), ((0, 2.4), (0, -5.6))): m.bar((a[0], .12, a[1]), (b[0], .12, b[1]), 1.6, .08, CR, 1.2)
    P_(m, 0, -8.6, 180); return m
def k3():   # กรงเล็บฟ้าฟาด: คลื่นเล็บ 5 เส้นพุ่งออกเป็นพัด
    m = floor(13); B(m, 12, 3, 76, 0, pr=None, pl=(-14, 16), R=(1.2, 3.3, -2.0), L=(-2.7, 2.2, .6), fr=(1.1, -1.2), fl=(-1.1, 1.1))
    for i, a in enumerate((-30, -15, 0, 15, 30)):
        u, v = -math.cos(math.radians(a)), math.sin(math.radians(a)); x, z = 4+u*13, 2.5+v*15; [m.b(4+u*t, .06, 2.5+v*t*15/13, 1.7, .06, .5, CR, (0, -a if False else a, 0), 1.2) for t in (4.5, 7, 9.5)]
        with m.at(x, 3.0, z, a+90 if False else 0): slash(m, 1.6, 0, 0, 3.4, AMB, a, 90, 0, 110, 250, 1.1, 12)
    P_(m, -2, -10.5, -50, fr=(.9, -1.1), fl=(-.9, 1.1)); P_(m, -14.5, -1, -90); return m
def k4():   # ขวานพายุ: ขว้างขวานคู่หมุนวนรอบลานแล้วกลับมือ
    m = floor(14); zone(m, 0, 2, 4.4, LG, 34); zone(m, 0, 2, 12.4, CR, 60); B(m, 0, 2, -16, 0, pr=None, pl=None, R=(3.3, 3.6, -.6), L=(-3.3, 3.6, -.6))
    for a0 in (20, 200):
        circ(m, 0, 3.2, 2, 10.6, AMB, .5, 26, a0-105, a0-12); t = math.radians(a0); x, z = 10.6*math.cos(t), 2+10.6*math.sin(t)
        with m.at(x, 3.2, z, -a0, 2.6, 0, 90):
            with m.at(0, -1.6, 0): waraxe(m)
    P_(m, 3.6, -2.2, 160); P_(m, -14.4, -6.6, 40); return m
def k5():   # คำรามถล่มผา: หินร่วง
    m = floor(15); B(m, 0, 7, 0, 0, R=(3.0, 2.6, 1.0), L=(-3.0, 2.6, 1.0), pr=(20, -30), pl=(20, 30)); [circ(m, 0, .2, 6, 6.5+2.6*i, AMB, .5-.12*i, 40) for i in range(3)]; [m.bar((1.3*q+.0, 12.6+1.2*e, 1.5), (3.4*q, 12.6+3.2*e, -1.6), .3, .3, AMB, 1.2) for q in (-1, 1) for e in (-.6, .1, .8)]
    r = random.Random(5)
    for x, z, y in ((-12, -3, 9), (-7, -9, 4.4), (7, -9.6, 4), (12.5, -2, 6), (15, 6, 11), (-15, 6, 5)): zone(m, x, z, 2.7, CR, 26); m.bc(x, y, z, 3.4, 3.0, 3.2, 0x5C525E, (r.uniform(-30, 30), r.uniform(0, 90), 20)); m.bc(x+.6, y+1.1, z+.3, 2.0, 1.8, 2.0, 0x6A606C, (20, r.uniform(0, 90), 0)); [m.b(x-1+j, y+2.4, z, .16, 2.4+.6*(j % 2), .16, WH, f=1.2) for j in range(3)]
    P_(m, 0, -5, 176, fr=(.9, -1.1), fl=(-.9, 1.1)); P_(m, -9.8, 2.4, 150); return m
def k6():   # ร่างเสือดำยักษ์: กระโจนตะครุบต่อกัน
    m = floor(16); add(m, beast(True), 5.5, 3, 76, 2.0, 1.8); zone(m, -12, -1.4, 5.6, CR, 44); circ(m, -12, .14, -1.4, 3.4, CR, .24, 30)
    for t in np.linspace(0, 1, 9): m.bc(18-15*t+.0, 1.5+6*math.sin(math.pi*(.5*t+.05)), 6-3*t, .7, .7, .7, AMB, (30*t*9, 40, 0), 1.2)
    burst(m, 17, 1, 6.5, 4, AMB, 12, 5, .8, .24); P_(m, -14, -10.5, -150, w=False, R=(1.9, 3.0, -.6), fr=(.9, -1.1), fl=(-.9, 1.1)); P_(m, 1, -11, -10); return m
def size():
    m = M(); m.b(-3, -.6, 0, 78, .6, 13, 0x8E8478)
    for x, k in ((27, 1.35), (14, 1.9), (-4, 2.6), (-28, 3.3)): add(m, big(), x, 1, 0, k)
    [add(m, player(), x, -3.6, 0) for x in (32.4, 21.6, 7.4, -15.4)]; return shot(m, 2000, 640, -6, 5, (.95, .93, .98), 2, .98)
NT = (.74, .68, .84)
def one(a):
    if a == 'big': m = stand(big, 0); m2 = M(); m2.cy(0, -.8, 0, 11, .8, 0x6E655C); add(m2, big(), 0, 0, 0, 1.35); return shot(m2, 900, 900, -24, 6, (.95, .93, .98), 2, 1.0)
    if a == 'back': m2 = M(); m2.cy(0, -.8, 0, 11, .8, 0x6E655C); add(m2, big(), 0, 0, 0, 1.35); return shot(m2, 700, 900, 160, 8, (.95, .93, .98), 2, 1.0)
    if a == 'beast': m2 = M(); m2.b(0, -.8, .5, 9, .8, 17, 0x6E655C); add(m2, beast(), 0, 0, 0); return shot(m2, 1000, 900, -42, 10, (.95, .93, .98), 2, 1.0)
    if a == 'size': return size()
    return shot(globals()[a](), 1000, 720, -12, 20, NT, 2, 1.3)
if __name__ == '__main__':
    for a in sys.argv[1:]: one(a).save(f'pan_{a}.png')
