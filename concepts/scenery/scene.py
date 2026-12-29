"""มุมเมืองรวม: เอาแบบต่าง ๆ มาวางด้วยกัน"""
from block import *
def put(m, f, x, z, yaw=0, k=1., y=0, land=2, keep=None):
    with m.at(x, y, z, yaw, k):
        for q, c, s, R, col in f()[land:]:
            if keep and not keep(c) or max(s) > 25 or q != 'e' and col[1] > 160 and s[1] < .4 and max(s) > 20: continue
            m.p(q, c, s, 0, R); m[-1] = m[-1][:4]+(col,)
            w = m[-1][1]
            if w[1] < 3 and (abs(w[0]) > 65.6 or abs(w[2]) > 35.6): m.pop()
def scene():
    m = M(); m.b(-39, -3, 0, 54, 3, 72, GRASS); m.b(39, -3, 0, 54, 3, 72, GRASS); m.b(0, -4, 0, 26, 2, 71.6, WATER); r = random.Random(2)
    for q in (-1, 1): [m.b(q*12.4, -4, -34.5+i*3, 1.4, 4.5, 2.9, BRICK, f=.92+.08*(i % 2)) for i in range(24)]; [m.b(q*(24+i*6.98), 0, 0, 0, 0, 0, GRASS) for i in range(0)]
    for _ in range(26): m.b(r.uniform(-9, 9), -2.05, r.uniform(-34, 34), r.uniform(1.5, 4), .1, .3, 0xA7DAD2)
    [m.b(q*44, 0, 0, 44, .3, 26, SAND) for q in ()]
    road = lambda c: abs(c[2]) < 8.4
    put(m, r1, -44, 0, 0, keep=road); put(m, r1, 44, 0, 180, keep=road); put(m, b1, 0, 0, land=0, keep=lambda c: abs(c[2]) < 7.4 and c[1] > -3.4)
    for x, f in ((-60, t4), (-22, t4), (62, t5)): put(m, f, x, 19, x, .92)
    put(m, t1, -41, 22, 0, .82, keep=lambda c: math.hypot(c[0], c[2]) < 15); put(m, p9, 42, 20, 0, 1.2); put(m, t6, 27, 21, 0, .9, keep=lambda c: math.hypot(c[0], c[2]) < 9.5 and c[1] > .1); put(m, p10, -20, -21, -90, .01)
    put(m, p3, -52, -19, 180, 1); put(m, p5, -32, -19, 160, .95); put(m, p7, -20, -11.4, 0, .9); put(m, p14, 26, -14, 0, .95); put(m, p6, 46, -17, 180, 1); put(m, p12, 60, -14, 200, .9); put(m, t7, 40, -29, 0, .62, keep=lambda c: math.hypot(c[0], c[2]) < 9); put(m, t8, -44, -31, 0, .6, keep=lambda c: math.hypot(c[0], c[2]) < 17)
    for x in (-62, -48, -34, 28, 46, 62): put(m, p1, x, 10.4, 0, .85); 
    for x in (-55, -27, 37, 55): put(m, p2, x, -9.9, 0, .8)
    for q in (-1, 1): put(m, p12, q*18, 11, 40, .6)
    for i in range(130):
        x, z = r.uniform(-65, 65), r.choice((-1, 1))*r.uniform(11, 35)
        if abs(x) < 14: continue
        [m.b(x+(k-1)*.32, 0, z, .24, r.uniform(.8, 1.7), .24, 0x6F9E44, (0, 0, (k-1)*-14), r.uniform(.85, 1.15)) for k in range(3)]; i % 3 == 0 and m.bc(x, 1.7, z, .6, .4, .6, (0xF3C030, 0xF1EBDC, 0xE07A9A)[i//3 % 3], (0, 45, 0))
    for x, z, y, a, c, t in ((-30, -3, .4, -90, 0x7E1F1A, 0xD9C08E), (34, 3, .4, 80, 0x1F4C7E, 0xE0A0A0), (52, -2, .4, 100, 0x7E1F1A, 0xC9793A)  ): m.man(x, z, y, a, c, t, 0xD0B070)
    with m.at(3, -2, -20, 25): m.bar((0, .4, -5), (0, .4, 5), 2.8, .9, 0x8A5230); m.bar((0, .5, 5), (0, 1.6, 8), 2, .7, 0x8A5230); m.bar((0, .5, -5), (0, 1.6, -8), 2, .7, 0x8A5230); m.man(0, 2, .8, 0, 0x7E1F1A, None, 0xD0B070); [m.ball(.6*(-1)**i, 1.3, -4+i*.8, 1, (0xE8541E, 0xF3C030, 0x8AB040)[i % 3]) for i in range(6)]
    return m
if __name__ == '__main__':
    ss = 1 if len(sys.argv) > 1 else 2; m = scene(); os.chdir(os.path.dirname(os.path.abspath(__file__))); print(len(m)); render(m, 2000, 1080, 24, 30, ss=ss, pad=.98).save('scene.png')
