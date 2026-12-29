"""สกิลจอมกระดูก (ผีหลวงแบบ 3 ขนาด ข.)   python skills3.py 1..6"""
from spirit import *
K3 = 1.5
def B3(m, x, z, yaw, y=0, k=K3, **kw): add(m, s3(**kw), x, z, yaw, k, y)
def rib(m, x, z, yaw, k, c=BONE):
    """ซี่โครงคู่โค้งงับเข้าหากัน"""
    with m.at(x, 0, z, yaw, k): [m.path([(q*1.5, -.3, 0), (q*2.0, 1.3, 0), (q*1.75, 2.8, -.1), (q*.9, 3.8, -.2), (q*.15, 4.0, -.3)], (.56, .5, .4, .26), c) for q in (-1, 1)]
def strip(m, x, z, yaw, L, w, c=CR):
    with m.at(x, 0, z, yaw): m.b(0, .04, -L/2, w, .06, L, c, f=1.2)
def g1():   # พายุดาบคู่
    m = crypt(41); X, Z = 9, 1.5; B3(m, X, Z, 40, .5, R=(3.7, 3.4, -.3), L=(-3.7, 3.4, -.3), pR=(0, -84), pL=(0, 84))
    for i, y in enumerate((.6, 2.4, 5.2, 7.6)): r = 4.2+.8*i; [slash(m, X, y, Z, r, (GN, GN2)[i % 2], 0, 0, 0, a+50*i, a+50*i+100, .9, 14) for a in (0, 180)]
    motes(m, X, .5, Z, 5.5, 8, GN, 34, 2, .3)
    strip(m, 5, .5, 74, 27, 6.4); [m.bar((x+1.2, .12, z+q*1.5), (x-.8, .12, z), .4, .08, WH, 1.2) for x, z in ((-1, -1.2), (-8, -3.2), (-15, -5.2)) for q in (-1, 1)]
    P_(m, -1.5, -11, -150, fr=(.9, -1.1), fl=(-.9, 1.1)); P_(m, -11, 3.5, -120); return m
def g2():   # ดงซี่โครงงับ
    m = crypt(42); B3(m, 0, 9, 0, 1, R=(1.9, 2.4, -1.7), L=(-1.9, 2.4, -1.7), pR=(180, 0), pL=(180, 0))
    for a in (-62, -31, 0, 31, 62):
        s, c = math.sin(math.radians(a)), math.cos(math.radians(a)); strip(m, 4*s, 6-4*c, -a, 14.5 if abs(a) < 50 else 16, 4.0); [rib(m, d*s, 6-d*c, -a, k) for d, k in ((6.5, .7), (10, .95), (13.8, 1.2))]
    P_(m, 5.2, -5.2, 160); P_(m, -5.2, -5.2, 200); return m
def g3():   # ถอดหัวพ่นไฟผี
    m = crypt(43); B3(m, 13, 8, 20, 1, hd=False, R=(3.1, 3.6, -1.0), L=(-3.1, 3.6, -1.0)); X, Y, Z = 1, 7.4, 8
    with m.at(X, Y, Z, 22, 2.5, -14): skull(m, GN, y=0); chadaT(m, GOLD, GN, 0, 1.0, 5)
    P = [(X-1.4, Y-.2, Z-3), (-5, 3.8, -1.5), (-9.5, .6, -7.5)]; m.path(P, (1.5, 2.1), GN, (1.2, 1.2)); m.path([(a, b+.1, c-.3) for a, b, c in P], (.8, 1.2), 0xFFFFFF, (1.2, 1.2)); burst(m, -9.5, .5, -7.5, 4, GN, 18, 3, .5, .5)
    for a in (-52, -36, -20, -4, 12): strip(m, X, Z-3, -a if False else a+20, 15.5, 4.2, CR if a > -20 else 0xB3402A)
    circ(m, X, .4, Z-3, 14.6, WH, .3, 34, 215, 300); P_(m, 11, -6, 150); P_(m, 5.5, 2.5, 160, fr=(.9, -1.1), fl=(-.9, 1.1)); return m
def cage(m, x, z, k=1.):
    m.cy(x, .02, z, 7*k, .08, 0x161020); circ(m, x, .16, z, 3.5*k, CR, .26, 30)
    with m.at(x, 0, z, 0, k):
        for i in range(8): a = i*math.pi/4+.39; s, c = math.sin(a), math.cos(a); m.path([(3.0*s, -.2, 3.0*c), (3.5*s, 2.6, 3.5*c), (3.0*s, 5.2, 3.0*c), (1.6*s, 7.0, 1.6*c), (.2*s, 7.5, .2*c)], (.5, .46, .4, .32), BONE)
        circ(m, 0, 2.6, 0, 3.5, BONE, .3, 20); m.ball(0, 7.7, 0, .9, GN, 1.2)
def g4():   # กรงซี่โครง
    m = crypt(44); B3(m, 0, 9, 0, 1, L=(-2.4, 4.6, -1.2), pL=(-60, 20)); cage(m, 8, -2.5, 1.0); P_(m, 8, -2.5, 170, w=False, R=(1.6, 4.4, -.6), L=(-1.6, 4.4, -.6))
    P_(m, 1.6, -5.5, -120, fr=(.9, -1.1), fl=(-.9, 1.1), R=(1.6, 3.6, -1.3)); slash(m, 3.6, 3.4, -4.4, 2.2, WH, 30, 0, 60, 0, 160, .6)
    m.cy(-11, .02, -4, 7, .08, 0x161020); circ(m, -11, .16, -4, 3.5, CR, .3, 30); [limb(m, (-11+3*math.sin(a), -.2, -4+3*math.cos(a)), (-11+3.5*math.sin(a), 1.7, -4+3.5*math.cos(a)), .5, .5, BONE) for a in np.arange(.39, 6.6, .785)]; P_(m, -15.6, -7, 40, fr=(1.0, -1.2), fl=(-1.0, 1.2)); return m
def g5():   # กองทัพโครงกระดูก
    m = crypt(45); B3(m, 0, 9, 0, 1, R=(2.6, 5.2, -.6), pR=(8, -10)); r = random.Random(5)
    for x, z, y in ((-14, 3, 10), (-8, .5, 0), (8, .5, 0), (14, 3, -10), (-3.2, -2.5, 20), (3.4, -2.5, -10)): add(m, s3(plain=True, R=(2.3, 3.2+r.random()*1.6, -1.5), L=(-2.3, 2.6, -1.4), pR=(-30, -6)), x, z, y, .88); circ(m, x, .14, z, 1.9, GN, .16, 18); [m.b(x+r.uniform(-2, 2), 0, z+r.uniform(-2, 2), .6, .5, .6, 0x4A4038, (0, 40*i, 10)) for i in range(4)]
    P_(m, -9, -7.6, 190); P_(m, .6, -9, 180, fr=(.9, -1.1), fl=(-.9, 1.1)); P_(m, 9.5, -7.6, 170); return m
def pile(m, x, z, k=1., seed=0, top='skull'):
    r = random.Random(seed)
    with m.at(x, 0, z, 0, k):
        for i in range(26): a = r.uniform(0, 6.3); d = r.uniform(0, 2.2); y = .3+(2.2-d)*.8*r.random(); p = V(d*math.cos(a), y, d*math.sin(a)); q = V(r.uniform(-1, 1), r.uniform(-.3, .4), r.uniform(-1, 1)); q /= np.linalg.norm(q); limb(m, p-q*.8, p+q*.8, .3, .3, BONE, r.uniform(.85, 1)); m.ball(*(p+q*.8), .44, BONE)
        m.ball(0, 1.5, 0, 1.5, GN, 1.2)
        if top == 'crown': chadaT(m, GOLD, GN, 1.0, 1.0, 5)
        if top == 'sword':
            for q in (-1, 1):
                with m.at(q*.7, 4.6, 0, 0, .8, 180, q*16): soulblade(GN, 4)(m)
        if top == 'ribs': rib(m, 0, .3, 0, .9); rib(m, 0, -.8, 0, .7)
        if top == 'armor': m.b(0, 1.5, 0, 2.6, 1.6, 1.3, GOLD, (0, 20, 8)); m.bc(0, 2.4, -.8, .8, .8, .14, 0x6A2A2E, (0, 20, 45))
    circ(m, x, .16, z, 3.2*k, GN, .26, 30)
def g6():   # แตกร่างคืนชีพ
    m = crypt(46); C = V(0, 8.5, 6)
    with m.at(0, 7.6, 5.2, 0, 2.9): skull(m, GN, 0xBFF5DC, y=0)
    m.ball(0, 9.4, 9.6, 6.0, 0x1E5A48); [circ(m, 0, 8.9, 6.5, r, GN, .24, 40, pitch=90, a0=a, a1=a+230) for r, a in ((4.6, 20), (5.6, 160))]
    for i, (x, z, t) in enumerate(((13, 2.5, 'crown'), (6.6, -5.5, 'sword'), (-6.6, -5.5, 'ribs'), (-13, 2.5, 'armor'))): pile(m, x, z, 1.05, i, t); bolt(m, (x, 3.2, z), C+V(np.sign(x)*2, -2, 0), GN, 7, .5, .26, i)
    P_(m, 1.6, -8, -105, fr=(.9, -1.1), fl=(-.9, 1.1), R=(1.6, 4.2, -.8)); P_(m, -12, -3.2, 180); P_(m, 13.4, -3.4, 180); return m
if __name__ == '__main__':
    for a in sys.argv[1:]: shot(globals()['g'+a](), 1000, 720, -12, 20, (.62, .62, .84), 2, 1.45).save(os.path.join(os.path.dirname(os.path.abspath(__file__)), f'bone_{a}.png'))
