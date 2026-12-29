"""ท่าโจมตี 3 ท่าของเสือคำบนลานผาเสือดำ   python scene.py 1..3"""
from boss import *
from scenes import rocks
def arena(seed):
    m = M(); ground(m, 40, 30, 0x8E9A4E, seed=seed, spots=0x7A8A46); r = random.Random(seed)
    [m.b(-17+5.8*j, 0, 13+r.uniform(-.6, .6), 6.2, r.uniform(9, 14), 6, 0x5C5450, (0, r.uniform(-7, 7), 0), r.uniform(.84, 1.08)) for j in range(7)]
    for x in (-15, 15): m.b(x, 0, 8, .9, 6.5, .9, 0x4A2C1E); [m.b(x, 1.2+1.4*i, 8, 1.0, .5, 1.0, OR_) for i in range(4)]; m.ball(x, 7.2, 8, 1.5, BONE); brazier(m, x*.78, 7.4, 1.1)
    rocks(m, [(-17, 0, -4, 3.4, 2.6, 3), (17.5, 0, -6, 3, 3.4, 3), (-18, 0, 3, 3, 4, 3)], 0x5C5450, seed); return m
def put_(m, f, x, z, yaw, y=0, **kw):
    PZ0 = dict(PZ); PZ.update(kw); n = f(); PZ.clear(); PZ.update(PZ0); add(m, n, x, z, yaw, 1.7, y)
def warn(m, x, z, r_): circ(m, x, .12, z, r_, CR, .24, 34)
def s1():   # ฟันขวานคู่
    m = arena(3); put_(m, v1, -1.5, 1, -82, R=(1.6, 4.6, -1.0), L=(-1.9, 2.6, -1.3), fr=(1.0, -1.1), fl=(-.9, .9)); slash(m, 2.6, 5.2, .6, 4.6, LG, 0, 0, 72, 20, 170, 1.1); add(m, player(R=(1.6, 3.2, -1.1), L=(-1.6, 3.0, -.9), fr=(.8, .5), fl=(-.8, -.6), wpn=sword, pr=(-20, 0)), 8.2, .2, 86, 1.3); return m
def s2():   # พุ่งชน
    m = arena(5); [m.b(-1.4+i*3.4, .06, 0, 2.6, .06, 6.4-.3*i, CR, f=1.2) for i in range(4)]; put_(m, v1, -5, 0, -82, .3, R=(1.9, 2.0, 1.2), L=(-1.9, 2.0, 1.2), fr=(.8, -1.5), fl=(-.8, 1.4)); [m.bar((-9.5-1.2*(i % 3), 1.2+1.1*i, -2.2+1.0*(i % 5)), (-15+.8*(i % 2), 1.2+1.1*i, -2.2+1.0*(i % 5)), .16, .16, WH, 1.2) for i in range(7)]; [m.ball(-9-1.5*i, .5, -1+1.6*(i % 2), 1.7-.2*i, 0xB8A888) for i in range(5)]
    add(m, player(R=(1.9, 3.0, -.6), L=(-1.9, 2.8, -.4), fr=(.9, -.9), fl=(-.8, .9)), 8, -5.4, 150, 1.3); return m
def s3():   # หมุนฟัน
    m = arena(7); warn(m, 0, 0, 9); put_(m, v1, 0, 0, -20, R=(3.2, 3.3, -.4), L=(-3.2, 3.3, .4), fr=(1.0, -.5), fl=(-1.0, .5)); [slash(m, 0, y, 0, r_, LG, a, 0, 0, 0, 170, 1.0, 16) for y, r_, a in ((5.0, 7, 10), (5.5, 7.4, 190))]
    add(m, player(R=(1.6, 3.2, -1.1), L=(-1.6, 3.0, -.9), wpn=sword, pr=(-20, 0)), 10.6, -6.6, 60, 1.3); return m
if __name__ == '__main__':
    i = sys.argv[1]; shot(globals()['s'+i](), 940, 640, -14, 17, (.9, .85, .86), 2, 1.3).save(f'part_s{i}.png')
