"""ประตูศึกและสนามรบแบบทีม 1-4 คน (ภาพให้ดู ยังไม่อยู่ในเกม)
python war.py [gates] [battles] = ภาพเต็ม   เติม t = ภาพทดสอบเล็ก"""
import os, sys
D_ = os.path.dirname(os.path.abspath(__file__)); [sys.path.insert(0, os.path.join(D_, '..', p)) for p in ('elephant_buffalo', 'world_models', 'npcs')]
from body import *
import body, quest, town, foes, ghosts, temples, cannons, beasts
from cities import put, hut, hill
from PIL import ImageFilter
CY, OR, EM, PU = 0x45CFF0, 0xFF9A2E, 0x49E8A0, 0xB060FF
def _p(s, k, c, size, col, r=(0, 0, 0), f=1, _o=M.p):     # ชิ้นที่เรืองแสง = เศษสีลงท้าย .5
    _o(s, k, c, size, col, r, f); q = s[-1]; v = np.floor(q[4]); g = f >= 1.15 and v.max() > 190 and v.max()-v.min() > 60; s[-1] = (*q[:4], v+(.5 if g else 0))
M.p = _p
HERO = (town.t13, town.t16, town.t14, town.t15)
def npc(m, fn, x, z, yaw=0, k=1., y=0): put(m, fn, x, z, k, yaw, y, 2)
def ring(m, x, z, c=CY, d=4.4, g=None): 
    for i in range(14): a = i*2*math.pi/14; m.bc(x+d/2*math.cos(a), .09, z+d/2*math.sin(a), .22, .12, d*.2, c, (0, -math.degrees(a), 0), 1.2)
def team(m, P, yaw=0, k=1.): [ring(m, x, z) or npc(m, HERO[i], x, z, yaw if not isinstance(yaw, (list, tuple)) else yaw[i], k) for i, (x, z) in enumerate(P)]
def drum(m, x, z, k=1., yaw=0):
    with m.at(x, 0, z, yaw, k): [limb(m, (q*2.2, 0, e*1.2), (q*1.6, 4.2, 0), .4, .4, WOOD) for q in (-1, 1) for e in (-1, 1)]; m.bar((-2, 4.6, 0), (2, 4.6, 0), .4, .4, WOOD); m.rod((0, 3.6, -1.7), (0, 3.6, 1.7), 3.2, 0x9C1F1B); m.rod((0, 3.6, -1.85), (0, 3.6, -1.6), 3.4, GOLD); m.rod((0, 3.6, -1.9), (0, 3.6, -1.7), 3.0, CREAM); m.rod((0, 3.6, -1.95), (0, 3.6, -1.7), .9, 0x2A1A12)
def banner(m, x, z, h=11, c=RED, y=0, k=1., g=GOLD):
    with m.at(x, y, z, 0, k): m.cy(0, 0, 0, .3, h, DARK); m.ball(0, h, 0, .7, g); m.bar((0, h-.8, 0), (-3, h-.8, 0), .2, .2, DARK); [m.b(-1.6, h-6.2+1.3*i, .05*(i % 2), 2.4, 1.32, .14, c, f=1-.07*(i % 2)) for i in range(4)]; m.b(-1.6, h-6.5, 0, 2.4, .35, .16, g); m.bc(-1.6, h-3.4, -.1, 1, 1, .12, g, (0, 0, 45))
def portal(m, W, H, c, y=0, z=0, seed=0):
    """แผ่นแสงในช่องประตู เป็นวงซ้อน"""
    m.b(0, y, z+.3, W, H, .2, c, f=.55); r = random.Random(seed); C = min(W, H)
    for i, s in enumerate((.92, .72, .52, .32)): m.bc(0, y+H*.48, z+.18-.08*i, C*s*.72, C*s*.72, .1, c, (0, 0, 20+24*i), (.75, .95, 1.15, 1.5)[i])
    m.bc(0, y+H*.48, z-.2, C*.13, C*.13, .1, 0xFFFFFF, (0, 0, 30), 1.2); [m.bc(r.uniform(-W*.44, W*.44), y+r.uniform(.5, H*.95), z-r.uniform(.3, 2.6), .28, .28, .28, c, (30*i, 40*i, 0), 1.35) for i in range(18)]
    for i in range(5): m.b(0, y+.03+.0*i, z-1-1.3*i, W*(1-.05*i), .06, .6, c, f=1.25-.12*i)
def fire(m, x, y, z, k=1.): 
    for i, (a, h, b, w, c) in enumerate(((0, 0, 0, 1.1, 0xFF5A1E), (.35, .3, .1, .8, 0xFF8A1E), (-.3, .5, -.1, .7, 0xFFA82E), (0, 1.0, 0, .55, 0xFFD24A))): m.b(x+a*k, y+h*k, z+b*k, w*k, w*1.5*k, w*k, c, (0, 35*i, 8*(i % 3-1)), 1.2)
def brazier(m, x, z, k=1., y=0): 
    with m.at(x, y, z, 0, k): m.cy(0, 0, 0, 1.3, .4, STONE); m.cy(0, .4, 0, .5, 3, STONE); m.cy(0, 3.4, 0, 1.8, .7, IRON); fire(m, 0, 3.9, 0, 1)
def sign(m, y, z, w=9, c=0x7E1F1A): m.b(0, y, z, w, 1.9, .3, GOLD); m.b(0, y+.2, z-.1, w-.5, 1.5, .3, c); [m.bc(-w*.32+w*.16*i, y+.95, z-.3, .7, .7, .1, GOLD, (0, 0, 45)) for i in range(5)]
def ground(m, W, D, c, dirt=0x7A5E42, seed=1, spots=None, z=0):
    m.b(0, -1, z, W, 1, D, c); m.b(0, -2.6, z, W-.6, 1.6, D-.6, dirt); r = random.Random(seed); [m.b(r.uniform(-W/2+2, W/2-2), -.02, z+r.uniform(-D/2+2, D/2-2), r.uniform(1.5, 5), .06, r.uniform(1, 3), spots or c, (0, r.uniform(0, 90), 0), r.uniform(.86, 1.12)) for _ in range(int(W*D/90))]
def wait(m, z=-13): team(m, ((4.6, z), (1.5, z-1.6), (-1.7, z-1.6), (-4.8, z)), (170, 178, 184, 190))
# ================= ประตู 4 แบบ =================
def g1():   # ประตูอิฐกรุงศรี
    m = M(); ground(m, 46, 38, 0xC9B58A, seed=2, z=-4); B = 0xA8563A
    for q in (-1, 1):
        m.b(q*8.6, 0, 3, 7.4, 13, 8, B); [m.b(q*8.6, y, 3, 7.9, .6, 8.5, STONE) for y in (0, 6.4, 13)]; [m.b(q*8.6+a*2.8, 13.6, 3+b*3.2, 1.5, 1.7, 1.5, B, f=1.08) for a in (-1, 0, 1) for b in (-1, 0, 1) if a or b]; m.b(q*8.6, 8.2, -1.1, 1.3, 2.6, .2, DARK); m.b(q*17, 0, 3.6, 10, 8, 4, B, f=.96); m.b(q*17, 8, 3.6, 10.2, .5, 4.6, STONE); [m.b(q*(13.4+2.4*i), 8.5, 3.6, 1.4, 1.4, 1.6, B, f=1.08) for i in range(4)]; banner(m, q*8.6+1.6, -1.6, 12.4); brazier(m, q*6.4, -4.6, .9); r = random.Random(q); [m.b(q*8.6+r.uniform(-3, 3), r.uniform(1, 12), -1.05, 1.1, .45, .1, B, f=r.uniform(.78, 1.2)) for _ in range(16)]
    m.b(0, 10.2, 3, 10, 3.4, 7, B); [m.b(q*4, 8.6, 3, 2, 1.8, 7, B, (0, 0, q*28)) for q in (-1, 1)]; m.b(0, 13.6, 3, 10.4, .6, 7.6, STONE); [m.b(q*4.6, 14.2, e*2.6+3, .9, 4.6, .9, 0x7E1F1A) for q in (-1, 1) for e in (-1, 1)]
    with m.at(0, 0, 3, 90): m.wat(18.8, 15, 13, 5.6, 0xB3401E, 0x2F6B4A, 2, RED)
    sign(m, 11, -.8, 8.4); portal(m, 9, 10.2, OR, 0, 2); drum(m, 13.6, -6, 1, 20); wait(m); return m
def g2():   # ประตูวังทอง
    m = M(); ground(m, 46, 38, 0xD9CBA6, seed=3, z=-4); W = 0xF4EEE0; m.b(0, 0, 1, 24, 1.2, 11, STONE); m.b(0, 0, -5.4, 11, .6, 2, STONE)
    for q in (-1, 1):
        for a, w, h in ((7.2, 5.2, 12.5), (7.2, 4.2, 15)): m.b(q*a, 1.2, 3, w, h, w+1, W)
        [m.b(q*7.2, y, 3, 5.7, .5, 6.7, GOLD) for y in (1.2, 7, 13.4)]; [m.b(q*7.2+e*2.1, 1.7, -.2, .7, 11.7, .5, GOLD) for e in (-1, 1)]; m.bc(q*7.2, 10, -.25, 2.2, 2.2, .3, GOLD, (0, 0, 45)); m.bc(q*7.2, 10, -.35, 1.3, 1.3, .3, RED, (0, 0, 45)); temples.prang(m, q*7.2, 3, .22, 0xE6C368, GOLD, 16.2, False); m.b(q*16.4, 0, 4, 13, 8.5, 2, W); m.b(q*16.4, 8.5, 4, 13.2, .8, 3, CLAY); [m.b(q*(11.6+2.5*i), 1.6, 2.95, 1.2, 4.6, .2, RED) for i in range(5)]; banner(m, q*11.8+1.6, -2.4, 11, 0x24407A); brazier(m, q*5.6, -5.4, .8)
    m.b(0, 11.4, 3, 10, 3.6, 5, W); m.b(0, 11.2, 3, 10.4, .5, 5.6, GOLD)
    with m.at(0, 0, 3): m.wat(15, 15, 9, 6, 0x2F6B4A, 0xD9812F, 3, RED)
    [m.b(0, 21.2+i*1.1, 3, 3.4-i*.5, 1.12, 3.4-i*.5, GOLD, f=1-.1*(i % 2)) for i in range(6)]; m.cy(0, 27.6, 3, .4, 3.4, GOLD); sign(m, 12.2, .2, 8.4, 0x24407A); portal(m, 9, 10, 0xFFC84A, 1.2, 2); wait(m, -13.4); return m
def nagaHead(m, c, s=1.):
    with m.at(0, 0, 0, 0, s):
        m.b(0, -.6, -1.2, 2.2, 1.7, 3.4, c); m.b(0, -1.5, -1.6, 1.9, .5, 2.8, c, (12, 0, 0), .85); m.b(0, -1.0, -1.7, 1.7, .4, 2.7, 0xB3262E); [m.b(q*.7, -1.1, -2.7+.7*i, .22, .5, .22, WHITE) for q in (-1, 1) for i in range(3)]; m.two(.95, .5, -1.7, .4, .6, .6, 0xFFD23C, f=1.25); m.two(1.05, .55, -1.9, .3, .3, .2, INK)
        for i, (y, h) in enumerate(((1, 2.4), (1.8, 3.4), (1.4, 2.6))): m.b(0, y, -.9+1.0*i, .5, h, .9, GOLD, (18, 0, 0), 1-.08*i)
        for q in (-1, 1): m.path([(q*1, .4, -.2), (q*2.0, 1.2, .5), (q*2.2, 2.4, 1.2)], (.6, .4), GOLD)
def g3():   # ประตูนาคคู่
    m = M(); ground(m, 46, 38, 0x6F8A6A, 0x4A4A40, 4, 0x5F7A5E, -4); C = 0x2F8A70; S = 0x8A9088; m.b(0, 0, 2, 26, 1.0, 11, S); m.b(0, 0, -4.6, 13, .5, 2.4, S)
    for q in (-1, 1):
        P = [(q*12.5, 1.4, -5.5), (q*13.2, 1.6, -1), (q*11, 2.0, 2.5), (q*7.5, 3.2, 3), (q*6.4, 6, 2.4), (q*7.2, 9.5, 2), (q*7.6, 13, 2), (q*6, 16.4, 1.6), (q*3.4, 18, .6)]
        m.path(P, (1.5, 2.0, 2.5, 2.9, 3.0, 2.9, 2.7, 2.5), C, (1, .9), over=.7)
        for a, b in zip(P, P[1:]): 
            for t in (.25, .75): x, y, z = lerp(a, b, t); m.bc(x, y, z, 3.2 if y > 2.5 else 2.4, .35, 3.2 if y > 2.5 else 2.4, GOLD, (0, 0, 0), .95)
        for i in range(8): t = 5+i*1.5; m.bc(q*(8.6+.1*(i % 2)), t, 2.2, .9, 1.4, .5, GOLD, (0, 0, -q*35))
        with m.at(q*2.6, 18, -.6, q*16, 1): nagaHead(m, C, 1.25)
        m.b(q*15.8, 0, 3, 4, 6, 4, S); m.b(q*15.8, 6, 3, 4.6, .6, 4.6, GOLD); brazier(m, q*15.8, 3, 1, 6.6); [m.bc(q*(17+1.2*i), 1.1+.4*i, -4+1.4*i, 1.0, 3+i, 1.0, EM, (12, 30*i, -q*14), 1.05) for i in range(3)]
    m.ball(0, 15.4, .2, 2.4, EM, 1.25); portal(m, 9.6, 12, EM, 1, 2.4); wait(m); return m
def g4():   # ประตูงาช้างศึก
    m = M(); ground(m, 46, 38, 0xB89A6A, seed=5, z=-4); m.b(0, 0, 3, 13, 1, 7, STONE)
    for q in (-1, 1):
        m.b(q*11, 0, 1.6, 8, 2.6, 13, 0x8A5A40); m.b(q*11, 2.6, 1.6, 8.5, .5, 13.4, GOLD); put(m, beasts.e5, q*11, 2.4, .72, -q*8, 3.1); P = [(q*6.2, 0, 1.6), (q*7, 5, .9), (q*6.4, 10, .9), (q*4.2, 14, 1.2), (q*.9, 16.4, 1.6)]; m.path(P, (2.0, 1.8, 1.45, 1.0), IV_, (1, .96), over=.5); [m.bc(*lerp(P[i], P[i+1], .3), 2.4-.3*i, .7, 2.4-.3*i, GOLD, (0, 0, 0)) for i in range(3)]
        banner(m, q*17.5+1.6, 0, 14, RED); banner(m, q*20.5+1.6, 2.6, 11, 0x24407A); [limb(m, (q*(15.6+i), 0, -5), (q*(16.6+i), 7.4, -4), .22, .22, WOOD) or limb(m, (q*(16.6+i), 7.4, -4), (q*(16.8+i), 8.6, -3.85), .5, .2, STEEL) for i in range(4)]
    m.rod((0, 16.4, .8), (0, 16.4, 2.4), 3.6, GOLD); m.rod((0, 16.4, .7), (0, 16.4, 2), 2.8, RED); m.bc(0, 16.4, .6, 1.3, 1.3, .3, GOLD, (0, 0, 45)); portal(m, 10, 12.4, 0xFF5A3A, 1, 2.6); drum(m, 0, 1.2, .01); wait(m); return m
IV_ = 0xF3EBD6
# ================= สนามรบ =================
def tent(m, x, z, c, k=1., yaw=0):
    with m.at(x, 0, z, yaw, k): m.roof(0, .2, 0, 9, 9, 6, c, CREAM, c, .3, 0, 0); m.b(0, 0, -4.5, 2.4, 3.6, .3, DARK); m.cy(0, 6, -4, .25, 2.4, WOOD); m.b(-.8, 7.4, -4, 1.5, .9, .1, RED)
def logs(m, a, b, h=6, c=0x7A5230):
    n = int(math.hypot(b[0]-a[0], b[1]-a[1])/1.25); r = random.Random(1)
    for i in range(n+1): x, z = a[0]+(b[0]-a[0])*i/n, a[1]+(b[1]-a[1])*i/n; H = h+r.uniform(-.5, .5); m.cy(x, 0, z, 1.2, H, c, r.uniform(.86, 1.08)); m.cy(x, H, z, .7, .7, c, 1.2)
def s1():   # ตีค่ายผาเสือดำ
    m = M(); ground(m, 74, 58, 0xA8955E, seed=7, spots=0x8E9A4E)
    for i, (x, z, k) in enumerate(((-31, 24, 1.0), (-17, 26, 1.25), (0, 27, 1.35), (16, 26, 1.2), (30, 24, 1.05), (-34, 10, .8))): hill(m, x, z, k, 0x6E7A48, 0x5A5450, i+3, 5)
    logs(m, (-34, 2), (-8, 6)); logs(m, (2, 7), (34, 9)); 
    for x, z in ((-7, 6), (1, 7)): m.cy(x, 0, z, 1.6, 9.5, 0x6B4326); m.ball(x, 10, z, 1.7, 0xE9E0C8); m.two(0, 0, 0, .01, .01, .01, DARK)
    m.bar((-7.5, 9, 6), (1.5, 9, 7), 1, 1, 0x6B4326)
    for x, z in ((-22, 9), (20, 14)): [limb(m, (x+a*2.6, 0, z+b*2.6), (x+a*1.9, 11, z+b*1.9), .6, .6, WOOD) for a in (-1, 1) for b in (-1, 1)]; m.b(x, 11, z, 5.6, .5, 5.6, TEAK); [m.b(x+a*2.6, 11.5, z, .3, 1.4, 5.4, WOOD) or m.b(x, 11.5, z+a*2.6, 5.4, 1.4, .3, WOOD) for a in (-1, 1)]; [m.b(x+a*2.4, 11.5, z+b*2.4, .4, 4, .4, WOOD) for a in (-1, 1) for b in (-1, 1)]; [m.b(x, 15.4+.6*i, z, 7.4-1.4*i, .62, 7.4-1.4*i, THATCH, f=1-.07*(i % 2)) for i in range(5)]; npc(m, foes.e8, x, z, 0, .8, 11.5) if x < 0 else None
    tent(m, -14, 15, 0x7A4A84, 1.0, 10); tent(m, 9, 16, 0xD9A233, .95, -12)
    for i, (x, z) in enumerate(((-28, -4), (-3, 13), (27, 2))): banner(m, x, z, 14, 0x54305A, 0, 1.1); (fire(m, x-1.8, 7.5, z, 2) or fire(m, x-1.6, 11, z, 1.5)) if i == 2 else None; m.cy(x, 0, z, 3.4, .8, STONE)
    ring(m, 27, 2, OR, 6); npc(m, foes.e9, -10, -3, -55, 1.7); ring(m, -10, -3, 0xFF3A2A, 7); [npc(m, (foes.e7, foes.e8)[i % 2], x, z, y) for i, (x, z, y) in enumerate(((-3, 0, -40), (-18, -10, -60), (-20, -1, -50), (-9, -13, -70), (2, -8, -80), (-26, -16, -60)))]
    team(m, ((12, -9), (8, -15), (19, -14), (17, -20)), (70, 60, 55, 45)); brazier(m, -10, 2, .8); [m.b(x, 0, z, 2.2, 1.8, 2.2, 0x9A6A3C, (0, 20*i, 0)) for i, (x, z) in enumerate(((30, 5), (32, 3), (-30, -1)))]; return m
def ladder(m, a, b): 
    a, b = V(*a), V(*b); [limb(m, a+V(0, 0, q*.9), b+V(0, 0, q*.9), .3, .3, WOOD) for q in (-1, 1)]; [m.bar(a+(b-a)*t-V(0, 0, .9), a+(b-a)*t+V(0, 0, .9), .22, .22, WOOD) for t in np.arange(.08, 1, .1)]
def s2():   # ป้องกันกรุงศรีฯ
    m = M(); ground(m, 82, 60, 0xB9A070, seed=8, spots=0xA38A58); B = 0xA8563A; X = 25
    for z0, z1 in ((-29, -8), (6, 29)): z = (z0+z1)/2; L = z1-z0; m.b(X, 0, z, 6, 11, L, B); m.b(X, 11, z, 6.6, .6, L, STONE); [m.b(X-2.7, 11.6, z0+1.3+i*2.6, 1, 1.9, 1.5, B, f=1.08) for i in range(int(L/2.6))]
    r = random.Random(2); [m.b(X-3.05, r.uniform(.5, 10), r.choice((r.uniform(-28, -9), r.uniform(7, 28))), .1, .5, 1.3, B, f=r.uniform(.78, 1.2)) for _ in range(50)]
    for z in (-10, 8): m.b(X, 0, z, 8.5, 15, 6.5, B); m.b(X, 15, z, 9.2, .7, 7.2, STONE); [m.b(X+a*3.4, 15.7, z+b*2.6, 1.5, 1.7, 1.5, B, f=1.08) for a in (-1, 0, 1) for b in (-1, 0, 1) if a or b]; banner(m, X, z, 9, RED, 15.7)
    m.b(X, 10.5, -1, 6, 4.5, 11.6, B); m.b(X, 15, -1, 6.6, .6, 11.6, STONE)
    with m.at(X, 0, -1): m.wat(15.6, 12, 12, 5.4, 0xB3401E, 0x2F6B4A, 2, RED)
    m.b(X-1.6, 0, -1, .9, 10.5, 11.4, 0x6B4326); [m.b(X-2.1, y, -1, .3, .8, 11.4, IRON) for y in (1.5, 5, 8.5)]; [m.ball(X-2.3, y+.4, -6+2*j, .5, GOLD) for y in (1.5, 5, 8.5) for j in range(6)]
    for i, z in enumerate((-22, -15.5, 13, 21)): put(m, cannons.c2, X+.4, z, .01, 90, 11) if False else None; [m.at]; 
    for z in (-23, 15, 23):
        with m.at(X, 11.6, z, 90, .62): cannons.barrel(m, 3.2, 0, 11, 2.2, IRON, 2, ring=GOLD); m.b(0, 0, .8, 3, 2.4, 5, 0x7A1F1C); [cannons.disk(m, q*1.9, .9, e*1.6+.8, 1.8, .6) for q in (-1, 1) for e in (-1, 1)]
        fire(m, X-5.6, 12.8, z, 1.1) if z != 15 else None; npc(m, town.t15, X+1.5, z+2.6, 90, .8, 11.6)
    ladder(m, (X-8.5, 0, 14), (X-2.8, 12.4, 14)); npc(m, foes.e1, X-7, 14, -90, .9, 3.6); npc(m, foes.e1, X-9.5, 17, -80, 1)
    put(m, beasts.e5, -20, 5, .8, -72); npc(m, foes.e3, -20.6, 4.7, -72, 1.25, 10.2); ring(m, -20, 5, 0xFF3A2A, 13)
    r = random.Random(5); [npc(m, (foes.e1, foes.e2)[i % 2], x, z, -80+r.uniform(-15, 15)) for i, (x, z) in enumerate(((1, 2), (-1, 8), (-5, -2), (-7, -10), (3, -15), (-1, -21), (-14, -14), (-12, -21), (-24, -12), (-22, -20), (-6, 14), (-14, 18), (-31, -4), (-32, 14), (-26, 20), (-34, -16)))]
    [banner(m, x, z, 12, 0xAA2D26, 0, 1, CREAM) for x, z in ((-29, 1), (-35, 8), (-31, -23))]; [m.ball(x, y, z, 1.3, 0x2A2A2E) or fire(m, x+1.2, y-.3, z, .6) for x, y, z in ((8, 17, -20), (-4, 16, 20))]; [fire(m, x, 0, z, k) for x, z, k in ((-16, -5, 1.6), (6, 21, 1.3))]
    team(m, ((10, 1), (9, -6), (14, -12), (11, 7)), (80, 75, 65, 85)); return m
def grave(m, x, z, k=1., yaw=0): 
    with m.at(x, 0, z, yaw, k): m.b(0, 0, 0, 2.4, .6, 2.4, 0x77736C); m.b(0, .6, 0, 1.6, 2.6, 1.4, 0x8A867E); m.b(0, 3.2, 0, 2, .5, 1.8, 0x77736C); m.b(0, 3.7, 0, 1, .9, 1, 0x8A867E)
def king(k=2.0):   # ร่างตัวอย่างผีหลวง (บอสตัวจริงเจ้าของเกมทำเอง)
    m = M(); m.b(0, 0, 0, .01, .01, .01, 0); m.b(0, 0, 0, .01, .01, .01, 0); sk = 0x9A8FC0; H = fig(m, sk, ('robe', 0x3A2560, GOLD), 0x3A2560, 2, (1.9, 3.3, -.9), (-1.9, 3.3, -.9), w=1.1, hr=(1, -.5, .3), hl=(-1, 0, .3)); coat(m, 0x54388A, GOLD, 1.12, .6); head(m, sk, 'long', 0xD8D4E8, 'sage', face='angry', hat=lomphok, eye=0xE0A0FF); beads(m, GOLD, .7, 11, .2, 3.8, .9, PU); arms(m, H, GOLD, (.75, .95), d=1.0); ghosts.hands(m, H, sk, 0xE0C8FF)
    for s in 'RL': x, y, z = H[s]; [m.bc(x+.3*math.cos(i*2), y+.6+.35*i, z-.3, .6-.1*i, .6-.1*i, .6-.1*i, PU, (30*i, 45*i, 0), 1.35) for i in range(4)]
    return m
def lamp(m, x, z, on=True):
    m.b(x, 0, z, 2.6, .8, 2.6, 0x8A867E); m.b(x, .8, z, 1.2, 3, 1.2, 0x77736C); m.b(x, 3.8, z, 2.4, .5, 2.4, 0x8A867E); m.b(x, 4.3, z, 1.6, 1.7, 1.6, 0xFFC04A if on else 0x3A3A40, f=1.3 if on else 1); m.b(x, 6, z, 2.8, .5, 2.8, 0x77736C); m.b(x, 6.5, z, 1.2, .8, 1.2, 0x8A867E); (ring(m, x, z, 0xFFB83A, 6.4) if on else None)
def s3():   # คืนผีแตกกรุ
    m = M(); ground(m, 74, 58, 0x6A7A58, 0x4A443C, 9, 0x5A6A4C); temples.prang(m, 0, 17, .62, 0x9A6A54, GOLD, 0, True, 2); m.b(0, 0, -.2, 9, .3, 9, 0x77736C)
    [grave(m, x, z, k, y) for x, z, k, y in ((-28, 12, 1, 10), (-22, 18, 1.2, -8), (26, 15, 1.1, 5), (31, 6, .9, 12), (-32, 2, .9, 0), (16, 22, 1.2, 0), (-14, 24, 1, 6))]
    for x, z, on in ((-14, -14, True), (15, -16, True), (17, 5, True), (-18, 4, False)): lamp(m, x, z, on)
    npc(m, king, 0, 5, 0, 2.0, 1.5); ring(m, 0, 5, PU, 9.5)
    for i, (f, x, z, y, k, h) in enumerate(((ghosts.x1, -9, -5, -30, 1, .5), (ghosts.x2, 25, -4, 50, 1, .8), (ghosts.x3, -25, -8, -40, 1, 4), (ghosts.x1, -22, -18, -60, 1, .2), (ghosts.x3, 27, 10, 40, 1, 5))): m2 = f(); n = 10 if f in (ghosts.x1, ghosts.x2) else 2; put(m, lambda: m2, x, z, k, y, h, n)
    m2 = ghosts.x7(); put(m, lambda: M.__new__(M) or m2[:-12], -27, 7, 1.35, -35, 0, 2)
    [m.b(x, 0, z, 1.2, 7, 1.2, 0x4A3A2C) or limb(m, (x, 5, z), (x+3, 9, z), .6, .6, 0x4A3A2C) or limb(m, (x, 6, z), (x-2.4, 10, z+1), .5, .5, 0x4A3A2C) or limb(m, (x+1.6, 7.2, z), (x+1.4, 10.4, z-1), .35, .35, 0x4A3A2C) for x, z in ((-34, 20), (33, 22), (34, -14))]
    team(m, ((4, -11), (-3, -12), (8, -17), (0, -19)), (0, 0, 10, 0)) if False else team(m, ((4.5, -10), (-3.5, -11), (9, -17), (1, -18)), (-10, 180, 20, 0)); return m
def chatra(m, x, y, z, k=1.): m.cy(x, y, z, .25*k, 7*k, GOLD); [m.cy(x, y+(4.2+1.1*i)*k, z, (3.4-.8*i)*k, .7*k, (0xB3261E, GOLD)[i % 2]) for i in range(4)]
def s4():   # ยุทธหัตถี
    m = M(); ground(m, 82, 56, 0xC2A468, 0x7A5E42, 10, 0xA98C54)
    put(m, beasts.e2, 11, 0, .92, 90); put(m, beasts.e5, -11, 0, .98, -90); npc(m, town.t16, 14.6, 0, 90, 1.25, 10.8); npc(m, foes.e3, -14.6, 0, -90, 1.35, 11.4); chatra(m, 19.8, 11, 0, 1.0); chatra(m, -20, 11.5, 0, 1.0)
    r = random.Random(4); [m.ball(r.uniform(-8, 8), r.uniform(.3, 1.6), r.uniform(-5, 5), r.uniform(1.6, 3.4), 0xDCC79A, r.uniform(.92, 1.06)) for _ in range(16)]; [m.bc(r.uniform(-1.6, 1.6), 8+r.uniform(-1.5, 2.5), r.uniform(-3, 1), .3, .3, 1.4, 0xFFD24A, (r.uniform(0, 180), r.uniform(0, 180), 0), 1.3) for _ in range(12)]
    ring(m, 13, 0, CY, 17); ring(m, -13, 0, 0xFF3A2A, 17)
    ring(m, 9, -14) or npc(m, HERO[0], 9, -14, 80); ring(m, 15, -18) or npc(m, HERO[2], 15, -18, 70); ring(m, 21, -13) or npc(m, HERO[3], 21, -13, 75)
    [npc(m, (foes.e1, foes.e2)[i % 2], x, z, -80) for i, (x, z) in enumerate(((-2, -16), (-8, -20), (-12, -14), (-20, -18), (-26, -13), (-6, 13), (-14, 16), (-24, 14), (-31, 4)))]; [npc(m, town.t13, x, z, 85) for x, z in ((7, 14), (15, 17), (24, 14), (31, 8))]
    [banner(m, x, z, 14, c) for x, z, c in ((34, -3, RED), (36, 12, RED), (28, 21, RED), (-34, -6, 0x5A2A6A), (-36, 12, 0x5A2A6A), (-28, 22, 0x5A2A6A))]; drum(m, 33, -14, 1.2, 40); [m.tree(x, z, 1) for x, z in ((-10, 25), (6, 25), (18, 25))]; return m
def crystal(m, x, z, k=1., c=EM, y=0): 
    r = random.Random(int(x*3+z)); [m.b(x+r.uniform(-1, 1)*k, y-.4, z+r.uniform(-1, 1)*k, (1.3-.2*i)*k, (5-1.0*i)*k, (1.3-.2*i)*k, c, (r.uniform(-24, 24), 30*i, r.uniform(-24, 24)), 1+.1*i) for i in range(4)]
def s5():   # บุกบัลลังก์นาคา
    m = M(); ground(m, 76, 60, 0x4E5E5C, 0x2E3436, 11, 0x445250); S = 0x5E706C; r = random.Random(3); [m.b(x, 0, 27+r.uniform(-1, 1), 8, r.uniform(16, 25), 6, 0x3E4848, (0, r.uniform(-14, 14), 0), r.uniform(.85, 1.1)) for x in range(-34, 36, 7)]; [m.b(35, 0, z, 6, r.uniform(9, 17), 8, 0x3E4848, (0, r.uniform(-14, 14), 0), r.uniform(.85, 1.1)) for z in (22, 15)]
    [m.b(0, 1.2*i, 17+.8*i, 26-4*i, 1.2, 14-1.6*i, S, f=1+.05*(i % 2)) for i in range(4)]; m.b(0, 4.8, 20, 9, 3, 6, 0x2F6A58); m.b(0, 4.8, 23, 9.6, 13, 1.6, 0x2F6A58); m.two(4.6, 7.8, 20, 1.2, 2, 6, GOLD); m.b(0, 7.8, 20, 7, .5, 5.6, GOLD)
    for i in range(5):
        q = i-2; m.path([(q*1.7, 15, 23), (q*2.8, 19-.5*abs(q), 21.6), (q*3.3, 21.4-abs(q), 19.8)], (1.9, 1.7), 0x2F8A70, over=.5)
        with m.at(q*3.4, 22-abs(q), 19.4, -q*12, .72): nagaHead(m, 0x2F8A70)
    m2 = foes.e16(); put(m, lambda: m2, 0, 3, 2.7, 0, 0, 2); ring(m, 0, 3, 0xFF3A2A, 13)
    for q in (-1, 1):       # กลไกสองฝั่ง
        x = q*27; m.cy(x, 0, -4, 8, .8, S); m.cy(x, .8, -4, 6, .3, EM, 1.15); m.b(x, .8, -4, 1.8, 3, 1.8, 0x3E4848); limb(m, (x, 3.6, -4), (x-q*1.4, 7, -4), .5, .5, GOLD); m.ball(x-q*1.5, 7.3, -4, 1.3, 0xFF4A3A if q < 0 else EM, 1.25); [m.b(x+(-q)*(5+2.6*i), .02, -4+1.6*i, 1.8, .1, .7, EM if q > 0 else 0x3E5A54, (0, q*30, 0), 1.2) for i in range(6)]
        for z in (-16, 9): m.b(q*20, 0, z, 4, 1, 4, S); m.cy(q*20, 1, z, 2.8, 12, S, .95); [m.cy(q*20, y, z, 3.2, .5, GOLD) for y in (2, 8)]; m.b(q*20, 13, z, 4, 1, 4, S); brazierG(m, q*20, 14, z)
    [crystal(m, x, z, k, c) for x, z, k, c in ((-32, 14, 1.5, EM), (32, 8, 1.4, EM), (-33, -18, 1.2, 0x5AC8F0), (30, -22, 1.3, EM), (-14, 20, 1, 0x5AC8F0), (15, 21, 1, EM), (-27, -24, .8, EM))]; [npc(m, (foes.e13, foes.e14, foes.e15)[i % 3], x, z, y) for i, (x, z, y) in enumerate(((-12, -5, -40), (12, -3, 40), (-18, 3, -40), (-9, 10, -20), (13, 9, 20)))]
    ring(m, 25, -9.4) or npc(m, HERO[2], 25, -9.4, 175); team(m, ((4, -14), (-4, -15)), (180, 180)); ring(m, -24, -9.6) or npc(m, HERO[3], -24, -9.6, 190); return m
def brazierG(m, x, y, z): [m.b(x, y+.7*i, z, 1.5-.35*i, 1.2, 1.5-.35*i, (EM, 0x8AFFD0)[i % 2], (0, 30*i, 0), 1.2) for i in range(3)]
def s6():   # ฉลองชัย
    m = M(); ground(m, 74, 54, 0x9CB062, seed=12, spots=0x86A050); m.cy(0, 0, 4, 30, 1, STONE); m.cy(0, 1, 4, 26, .8, 0xD9CBA6); m.b(0, 0, -11.5, 9, .6, 3, STONE); m.cy(0, 1.8, 8, 9, 1.6, 0x7E1F1A); m.cy(0, 3.4, 8, 8, .4, GOLD)
    with m.at(0, 3.8, 8, 0, 1.25): m.b(0, 0, 0, 6, 2.6, 4, 0x7A3A22); [m.b(x, 0, 0, .5, 2.7, 4.2, GOLD) for x in (-2.8, 0, 2.8)]; m.b(0, 2.4, 0, 5.4, .5, 3.4, 0xFFD24A, f=1.15); r = random.Random(1); [m.bc(r.uniform(-2.3, 2.3), 3+r.uniform(0, .5), r.uniform(-1.3, 1.3), .6, .6, .6, (0xFFD24A, EM, 0xE8413A, 0x5AC8F0)[i % 4], (30*i, 20*i, 0), 1.15) for i in range(16)]; m.b(0, 3.6, 2.4, 6, 2.6, .6, 0x7A3A22, (-20, 0, 0)); [m.b(x, 3.6, 2.2, .5, 2.7, .7, GOLD, (-20, 0, 0)) for x in (-2.8, 0, 2.8)]; m.bc(0, 1.6, -2.1, 1, 1, .3, GOLD)
    with m.at(0, 13.2, 8): m.rod((0, 0, -.4), (0, 0, .4), 5.4, GOLD); m.rod((0, 0, -.55), (0, 0, 0), 4.3, 0x9C1F1B); [m.bc(0, 0, -.62, .7, 3.6, .2, 0xFFE08A, (0, 0, a), 1.15) for a in (45, -45)]; [m.bc(3.3*math.cos(a), 3.3*math.sin(a), 0, .6, 1.4, .4, GOLD, (0, 0, math.degrees(a)-90), 1.1) for a in np.arange(0, 6.2, .785)]
    put(m, beasts.e8, 23, 7, .74, 25); put(m, beasts.b4, -21, 5, 1.15, -30); [m.b(x, -.0, z, 12, .5, 12, GOLD) or m.b(x, .02, z, 11.4, .6, 11.4, 0x7E1F1A) for x, z in ()]
    with m.at(0, 1.8, 0): team(m, ((8, -2), (3, -5), (-3, -5), (-8, -2)), (8, 2, -2, -8))
    [banner(m, x, z, 14, c) for x, z, c in ((17, 18, RED), (8, 21, GOLD), (-7, 21, GOLD), (-16, 18, RED), (33, -4, RED), (-31, -4, RED))]; r = random.Random(9); [m.bc(r.uniform(-28, 28), r.uniform(7, 19), r.uniform(-8, 16), .5, .5, .1, (0xE8413A, 0xFFD24A, 0x5AC8F0, 0xF2F2F2, 0x7ACB5A)[i % 5], (r.uniform(0, 180), r.uniform(0, 180), 0), 1.15) for i in range(70)]; drum(m, 15, -14, 1, 25); drum(m, -15, -14, 1, -25); return m
G = [('ประตูกรุงศรี', 'กำแพงอิฐ หอคู่ หลังคาวัด', g1, 12), ('ประตูวังทอง', 'ขาวทอง ยอดปรางค์', g2, 12), ('ประตูนาคคู่', 'นาคสองตัวเลื้อยโอบแสงมรกต', g3, 12), ('ประตูงาช้างศึก', 'งายักษ์ ช้างเกราะสองข้าง', g4, 12)]
S = [('ตีค่ายผาเสือดำ', 'เผาธงค่าย 3 จุด แล้วสู้หัวหน้าค่าย', s1, 27, None), ('ป้องกันกรุงศรีฯ', 'กันประตูเมือง 10 ระลอก ปืนใหญ่ช่วยยิง', s2, 27, None), ('คืนผีแตกกรุ', 'รักษาตะเกียง 4 ดวงไม่ให้ดับ', s3, 27, (.5, .54, .86)), ('ศึกยุทธหัตถี', 'ชนช้างตัวต่อตัว เพื่อนกันทหารให้', s4, 22, (1.0, .88, .74)), ('บุกบัลลังก์นาคา', 'แยกสองฝั่งเปิดกลไก แล้วรุมยักษ์', s5, 27, (.52, .72, .74)), ('ฉลองชัย รับรางวัล', 'หีบสมบัติ ตราศึก และสัตว์พิเศษ', s6, 22, None)]
def tint(im, P, T, W, H, yaw, el):
    lit = lambda q: q[4][1] % 1 == .5; w, h = W//2, H//2; A, B = (np.asarray(render([(*q[:4], V(255, 255, 255)*(u and lit(q))) for q in P], w, h, yaw, el, 1, .97)).astype(float).max(2) for u in (1, 0)); g = Image.fromarray(np.clip((A-B)*6, 0, 255).astype(np.uint8)).resize((W, H), Image.BILINEAR); g = np.asarray(g)[..., None]/255.
    a = np.asarray(im).astype(float); glow = Image.fromarray(np.clip(a*g, 0, 255).astype(np.uint8)); b = sum(np.asarray(glow.filter(ImageFilter.GaussianBlur(W*s))).astype(float)*k for s, k in ((.005, .45), (.018, .7), (.05, .8))); return Image.fromarray(np.clip(a*V(*T)*(1-g)+a*1.12*g+b, 0, 255).astype(np.uint8))
def job(a):
    fn, W, H, yaw, el, ss, T = a; m = fn(); im = render(m, W, H, yaw, el, ss, .97); return tint(im, m, T or (1, 1, 1), W, H, yaw, el), len(m)
def sheet_(L, name, pre, w, h, cols, test, el=None):
    from multiprocessing import Pool
    F = lambda s, b=0: ImageFont.truetype(r'C:\Windows\Fonts\%s.ttf' % ('LeelaUIb' if b else 'LeelawUI'), s)
    with Pool(6) as p: out = p.map(job, [(x[2], w, h, -24, x[3], 1 if test else 2, x[4] if len(x) > 4 else (.74, .71, .86)) for x in L], 1)
    I = Image.new('RGB', (w*cols+10*(cols+1), (h+104)*-(-len(L)//cols)+16), '#3a2415'); d = ImageDraw.Draw(I)
    for i, (x, (im, n)) in enumerate(zip(L, out)):
        X, Y = 10+i % cols*(w+10), 10+i//cols*(h+104); I.paste(im, (X, Y)); d.rectangle((X, Y+h, X+w-1, Y+h+93), fill='#f3ebd9'); t = f'{pre} {i+1}. {x[0]}' if x[2] is not s6 else x[0]; label(d, X+16, Y+h+6, t, F(34, 1), '#3a2415'); label(d, X+16, Y+h+52, x[1], F(25), '#6b513a'); print(name, i+1, n)
        if not test: I.crop((X, Y, X+w, Y+h+94)).save(f'{name}_{i+1}.png')
    I.save(('test_%s.png' if test else 'sheet_%s.png') % name)
if __name__ == '__main__':
    a = sys.argv[1:]; t = 't' in a
    if not a or 'gates' in a or a == ['t']: sheet_(G, 'gate', 'ประตู', 760, 620, 4, t)
    if not a or 'battles' in a or a == ['t']: sheet_(S, 'battle', 'ศึกที่', 1140, 680, 2, t)
