"""สกิลแม่ทัพทองคำ (แม่ทัพอังวะแบบ 1 ขนาด ข.)   python skills1.py 1..6"""
from general import *
import general
AU, AL = 0xFFC530, 0xFFF0B0
def A_(m, x, z, yaw, y=0, k=2.2, **kw): add(m, v1(**kw), x, z, yaw, k, y)
def strip(m, x, z, yaw, L, w, c=CR):
    with m.at(x, 0, z, yaw): m.b(0, .04, -L/2, w, .06, L, c, f=1.2)
def bow(m): m.path([(0, 2.0, .7), (0, 1.3, .05), (0, .3, -.15), (0, -.3, -.15), (0, -1.3, .05), (0, -2.0, .7)], (.2,)*5, 0x5A2E1C); m.rod((0, 2, .7), (0, -2, .7), .06, WHITE)
def shield(m, big=False):
    for r_, d, c in ((3.6, .3, GOLD), (3.1, .38, 0x9C1F1B), (1.7, .5, GOLD)): m.rod((0, 0, d/2), (0, 0, -d/2), r_, c)
    m.bc(0, 0, -.32, .8, .8, .16, AL, (0, 0, 45), 1.2)
def sol(kind):
    m = M(); a = dict(bow=dict(R=(.7, 3.7, .2), L=(-.9, 4.0, -1.9)), shield=dict(R=(2.0, 2.8, -.9), L=(-1.2, 2.6, -1.6)))[kind]
    H = fig(m, SK2, ('chong', 0x3A2A24, GOLD), 0x9C1F1B, 1, fr=(.8, -.5), fl=(-.8, .5), hr=(1, -.4, .4), hl=(-1, -.4, .4), **a); m.b(0, 2.3, 0, 2.2, 1.3, 1.16, 0x9A6A2A); head(m, SK2, 'crew', BLK, face='angry'); m.cy(0, 5.0, 0, 1.8, .3, 0x9A6A2A); m.cy(0, 5.3, 0, 1.2, .3, 0x9C1F1B); m.cy(0, 5.6, 0, .5, .5, GOLD)
    if kind == 'bow':
        with hold(m, H['L'], -20): bow(m)
    else:
        with hold(m, H['R'], -6, -6): spear(m, 3.4, 2.4)
        x, y, z = H['L']
        with m.at(x, y, z-.5, 0): shield(m)
    return m
def wave(m, x, z, yaw, k):
    """คลื่นคมง้าวสีทองตั้งฉากพื้น"""
    with m.at(x, 0, z, yaw, k):
        for r_, w, c in ((3.2, .8, AU), (2.75, .3, AL)): P = [(0, r_*math.sin(a)+.2, -r_*math.cos(a)*.85+1) for a in np.linspace(-.05, 2.1, 10)]; [limb(m, p, q, .34, w*math.sin(math.pi*(i+1.2)/10.4)+.15, c, 1.2, .1) for i, (p, q) in enumerate(zip(P, P[1:]))]
def g1():   # ง้าวทองผ่าแผ่นดิน
    m = camp(51); A_(m, 0, 9, 0, R=(1.5, 2.2, -2.2), L=(-.6, 2.6, -2.2), fr=(1.2, -1.3), fl=(-1.2, .9), wpn=(-98, 0))
    for a in (-44, 0, 44):
        s, c = math.sin(math.radians(a)), math.cos(math.radians(a)); strip(m, 3*s, 5-3*c-2, -a, 16, 5); bolt(m, (3*s, .14, 3-3*c), (18*s, .14, 3-17*c), AU, 9, .5, .5, a+50); [wave(m, d*s, 3-d*c, -a, k) for d, k in ((9, 1.25), (15, 1.7))]
    P_(m, 5.4, -8, 160); P_(m, -5.4, -8, 200); return m
def g2():   # พุ่งง้าวสามจังหวะ
    m = camp(52); Q = [(18, 9), (-13, 5.5), (14, -1.5), (-8, -6)]
    for i, (a, b) in enumerate(zip(Q, Q[1:])):
        m.bar((a[0], .06+.02*i, a[1]), (b[0], .06+.02*i, b[1]), 4.4, .06, CR, 1.2); [m.bar((a[0], y, a[1]+o), (a[0]+(b[0]-a[0])*t, y, a[1]+(b[1]-a[1])*t+o), .2, .2, AU, 1.2) for y, o, t in (((2.2, .5, .8), (4.6, -.4, .9), (7, .2, .7)) if i == 2 else ((.6, .8, .95), (.6, -.8, .95)))]
        [m.ball(a[0]+(b[0]-a[0])*t, .7, a[1]+(b[1]-a[1])*t+o, 1.7-.8*t, 0xC8B088) for t, o in ((.02, 1), (.1, -1), (.2, .8), (.3, -.6))]
    A_(m, -1.5, -3.6, 78, k=2.2, R=(1.4, 2.8, -2.4), L=(-1.0, 2.7, -2.2), fr=(1.0, -1.7), fl=(-1.0, 1.7), wpn=(-90, 0)); P_(m, -13, 0, -100, fr=(.9, -1.1), fl=(-.9, 1.1)); P_(m, 9, -9.5, 120); return m
def g3():   # ฝนธนูทัพหลวง
    m = camp(53); A_(m, 0, 10, 0, R=(2.4, 4.8, -.6), wpn=(6, -10)); [add(m, sol('bow'), x, 9.6, 0, 1.05) for x in (-20, -15.5, -11, 11, 15.5, 20)]; r = random.Random(8); m.b(0, .03, -4, 50, .05, 18, 0xB3402A, f=.95); safe = ((10, -6), (-11, -2.5))
    for x, z in safe: m.cy(x, .08, z, 6.6, .08, 0x9A8258, 1.1); circ(m, x, .2, z, 3.3, CY, .34, 28)
    for _ in range(40):
        x, z = r.uniform(-23, 23), r.uniform(-12, 3.6)
        if min(math.hypot(x-a, z-b) for a, b in safe) > 4.4: arrow_(m, x, r.choice((.4, .4, 4, 7, 10))+r.uniform(0, 1.5), z)
    P_(m, 10, -6, 180); P_(m, -11, -2.5, 170); P_(m, 1, -8.6, -90, R=(1.9, 3.4, -.6), fr=(.9, -1.1), fl=(-.9, 1.1)); return m
def g4():   # โล่ทองคุ้มทัพ
    m = camp(54); A_(m, 0, 5.5, 0, L=(-2.8, 3.4, -1.2)); [circ(m, 0, y, 5.5, r_, AU, .22, 46) for y, r_ in ((.2, 7.6), (4, 8.0), (8.5, 7.2), (12.4, 5.2))]; [circ(m, 0, 7, 5.5, 7.8, AU, .16, 46, pitch=90, yaw=y, a0=-62, a1=242) for y in (0, 60, 120)]
    for x, z, y in ((10.5, -1.5, 25), (3.8, -5, 8), (-3.8, -5, -8), (-10.5, -1.5, -25)): add(m, sol('shield'), x, z, -y, 1.15); m.path([(x, 5.5, z), (x*.8, 7, z*.5+1.5)], (.2,), AU, (1.2, 1.2))
    P_(m, 6.6, -10, 170, R=(1.6, 4.0, -1.1)); P_(m, -8.6, -9, 190); P_(m, -16, -5, -120, fr=(.9, -1.1), fl=(-.9, 1.1)); return m
def g5():   # ช้างศึกเหยียบค่าย
    m = camp(55); [m.b(-24+7*i, .04, 0, 5.8, .06, 10, CR, f=1.2) for i in range(4)]; put(m, beasts.e5, 9, 0, 1.25, 90, 0, 2); add(m, v1(R=(2.6, 3.8, -1.2), wpn=(-20, -14)), 3.2, 0, 90, 1.7, 14.4)
    [m.ball(20+1.5*i, .7, -3+2*(i % 4), 2.6-.2*i, 0xC8B088) for i in range(5)]; P_(m, -12, -9.4, 140, fr=(.9, -1.1), fl=(-.9, 1.1)); P_(m, -18, 1, -90, R=(1.9, 3.4, -.6)); return m
def wall(m, x, z):
    with m.at(x, 0, z): [m.b(-2.4+.96*i, 0, 0, .9, 5.4+.3*(i % 2), .5, 0x6A4630, f=1-.08*(i % 2)) for i in range(6)]; [m.b(0, y, .3, 6, .5, .3, 0x4A3024) for y in (1, 4)]; [limb(m, (q*2, 4, -.2), (q*2, 0, -2.6), .4, .4, 0x4A3024) for q in (-1, 1)]
    m.b(x, .1, z-4.4, 6.2, .06, 8, 0x4E5A78); [m.bar(a, b, .26, .12, CY, 1.2) for a, b in (((x-3.1, .2, z-.6), (x-3.1, .2, z-8.4)), ((x+3.1, .2, z-.6), (x+3.1, .2, z-8.4)), ((x-3.1, .2, z-8.4), (x+3.1, .2, z-8.4)))]
def g6():   # แสงทองล้างทัพ
    m = camp(56); m.b(0, .03, -4.5, 50, .05, 21, 0xE0A838, f=1.15); A_(m, 0, 9.5, 0, R=(2.2, 5.0, -.6), L=(-2.4, 4.8, -.6), wpn=(4, -8)); Y = 8.4; circ(m, 0, Y, 11.6, 7.0, AU, .5, 50, pitch=90); circ(m, 0, Y, 11.6, 8.2, AL, .2, 60, pitch=90)
    for i in range(20): a = 2*math.pi*i/20; r1 = 12.5 if i % 2 else 10.5; limb(m, (8.8*math.cos(a), Y+8.8*math.sin(a), 11.6), (r1*math.cos(a), Y+r1*math.sin(a), 11.6), .6, .3, AU, 1.2) if Y+r1*math.sin(a) > .5 else None
    [m.bar((x*.25, 7, 6), (x, .3, -13), .3, .1, AL, 1.2) for x in (-21, -2.5, 2.5, 21)]
    wall(m, 11, -1.5); wall(m, -11, -1.5); P_(m, 12, -5, 180); P_(m, 9.6, -7.4, 170); P_(m, -11, -5, 180); P_(m, -3.4, -10, 80, fr=(1.0, -1.2), fl=(-1.0, 1.2)); return m
if __name__ == '__main__':
    for a in sys.argv[1:]: shot(globals()['g'+a](), 1000, 720, -12, 20, (.86, .78, .82), 2, 1.42).save(os.path.join(os.path.dirname(os.path.abspath(__file__)), f'gold_{a}.png'))
