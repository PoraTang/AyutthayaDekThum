"""ของจิปาถะเติมเมือง ชุดที่ 3 อีก 24 แบบ + ถนนในเมืองก่อน/หลังใส่ของ -> json ให้ ../start_warp/story_shoot.js ถ่าย   python misc.py <items.json> <street.json>"""
import os, sys
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', 'start_warp'))
from story import *
import block as B
FR = (0xE8541E, 0xF3C030, 0x8DB63C, 0xC4212B, 0xE07A9A); LV = 0x4F8A3A; PINK = 0xF09AB8
FK = [dict(c=0x7E1F1A, top=0xF1EBDC), dict(c=0x2D3F6B, top=0xD9A0A0), dict(c=0x2D6B5E, top=0xE8D8B0), dict(c=0x5A3A6A, top=0x9AC0B0), dict(c=0x8A5A1E), dict(c=0x3A3A48)]
P_ = lambda i: dict(FK[i % 6], mouth='smile')
def sit(m, x, z, yaw=0, y=0, i=0, k=1., **a): act(m, x, y-1.35*k, z, yaw, k, **{**dict(lf=(-.75, -.75, -1.8), rf=(.75, -.75, -1.8), lh=(-.8, .3, -1.4), rh=(.8, .3, -1.4)), **P_(i), **a})
def brolly(m, x, z, h, R, c1=RED, c2=GOLD, y=0): m.rod((x, y, z), (x, y+h+1.6, z), .28, WOOD); [m.cy(x, y+h+i*.3, z, 2*R*(1-i*.19), .34, (c1, c2)[i % 2]) for i in range(5)]; m.ball(x, y+h+1.9, z, .5, GOLD); [m.b(x+u*R*.97, y+h-.45, z+w*R*.97, .5, .5, .16, c2, (0, -math.degrees(math.atan2(w, u))+90, 0)) for u, w in (ang(i, 14) for i in range(14))]
def pile(m, x, y, z, c, k=.8, r=.62): [m.ball(x+u*r, y+k*.4, z+w*r, k, c, .93+.05*(i % 3)) for i, (u, w) in enumerate(ang(i, 5) for i in range(5))]; m.ball(x, y+k*.5, z, k, c); m.ball(x+.1, y+k*1.05, z, k, c, 1.08)
def basket(m, x, z, d=2, h=.9, y=0): m.cy(x, y, z, d*.85, h*.6, 0xC09A58); m.cy(x, y+h*.5, z, d, h*.5, 0xD2AC68); m.cy(x, y+h*.92, z, d*1.06, .16, 0x9A7238)
def table(m, x, z, w, d, h=2, c=TEAK, y=0): m.b(x, y+h, z, w, .35, d, c); [m.b(x+a*(w/2-.4), y, z+b*(d/2-.4), .4, h, .4, WOOD) for a in (-1, 1) for b in (-1, 1)]
def lotus(m, x, z, h=2.2, k=1., c=PINK, y=0): m.b(x, y, z, .18, h, .18, LV); [m.bar((x+u*.12*k, y+h, z+w*.12*k), (x+u*.62*k, y+h+.95*k, z+w*.62*k), .5*k, .14, c, .92+.08*(i % 2)) for i, (u, w) in enumerate(ang(i, 8) for i in range(8))]; m.b(x, y+h, z, .45*k, .6*k, .45*k, 0xF6D860)
def padl(m, x, z, d=1.8, y=0): m.cy(x, y, z, d, .1, 0x5E9A44, .9+.1*(int(x*7) % 3)); m.b(x+d*.3, y+.04, z, d*.34, .09, .12, WATER)
def P0(W=18, D=14, c=GRASS): return pad(W, D, c)
DIRT, PAVE = 0xC9A878, 0xD9CBA4
def pond(m, W, D, y=-.5): m.b(0, -3.4, 0, W, 2.9, D, 0x3F8A88); m.b(0, y-.5, 0, W, .5, D, WATER); r = random.Random(4); [m.b(r.uniform(-W/2+1.5, W/2-1.5), y-.02, r.uniform(-D/2+1, D/2-1), r.uniform(1, 2.4), .05, .16, 0xA7DAD2) for _ in range(12)]
# ---------- ตลาด ----------
def a1():
    m = P0(18, 14, DIRT); table(m, 0, 0, 10, 4, 1.7); brolly(m, 0, 1, 7.4, 5.6)
    for i, x in enumerate((-3.7, -1.25, 1.25, 3.7)): basket(m, x, -.2, 2.2, .7, 2.05); pile(m, x, 2.6, -.2, FR[i])
    for i, x in enumerate((-5.4, 5.6)): basket(m, x, -3.6, 2.6, 1.1); pile(m, x, .9, -3.6, FR[(i*2+2) % 5], 1, .75)
    act(m, 1.4, 0, 3.4, 0, 1, rh=(1, .8, -1.5), hat=0xD0B070, **P_(1)); return m
def a2():
    m = P0(15, 12, DIRT); [m.cy(0, i*.5, 0, 3.4-.2*i, .52, CLAY, 1-.08*(i % 2)) for i in range(4)]; m.b(0, .2, -1.6, 1.2, .9, .4, 0x2A1A12); m.b(0, .3, -1.72, .8, .5, .3, EMB); m.cy(0, 2, 0, 3.6, .35, 0x2E2E30)
    for x, z in [(0, 0)]+[(u*1.15, w*1.15) for u, w in (ang(i, 7) for i in range(7))]: m.cy(x, 2.32, z, .8, .14, 0xFFF6E0); m.b(x, 2.44, z, .22, .08, .22, 0x6FA044)
    small.smoke(m, -.9, 3.2, 1, 4); table(m, -4, .4, 3.4, 3, 1.5); [m.b(-4.6+i*1.1, 1.85, -.2+(i % 2), 1.2, .1, 1.1, LV, (0, 20*i, 0)) for i in range(3)]; [m.cy(-4.6+i*1.1, 1.95, -.2+(i % 2), .6, .16, 0xFFF6E0) for i in range(3)]; m.pot(4.4, 1.6, 1.1); sit(m, 2.6, 2.4, 40, .6, 3, rh=(.5, 1.2, -1.9), band=0xE8E0D0); m.b(2.8, 0, 2.6, 2, .7, 1.6, TEAK, (0, 40, 0)); return m
def a3():
    m = P0(18, 13, DIRT); C6 = (0xB3201C, 0x2D3F8B, 0xD9A233, 0x2D7B5E, 0x7A3A8A, 0xE07A9A, 0xE8D8B0)
    for x in (-7, 7): m.b(x, 0, 2, .5, 8, .5, WOOD)
    m.rod((-7.6, 7.8, 2), (7.6, 7.8, 2), .35, BAM); [(m.b(-5.8+i*1.93, 2.4+.5*(i % 2), 2, 1.6, 5.3-.5*(i % 2), .18, c), m.b(-5.8+i*1.93, 2.7+.5*(i % 2), 1.9, 1.62, .4, .1, GOLD), m.b(-5.8+i*1.93, 3.4+.5*(i % 2), 1.9, 1.62, .14, .1, GOLD)) for i, c in enumerate(C6)]
    table(m, 0, -2, 11, 3.6, 1.6); [m.rod((-4.6+(i % 6)*1.75, 2.35+(i//6)*.75, -3.6), (-4.6+(i % 6)*1.75, 2.35+(i//6)*.75, -.5), .85, C6[(i*3) % 7]) for i in range(6)]; [m.rod((-3.7+i*1.75, 3.1, -3.5), (-3.7+i*1.75, 3.1, -.6), .85, C6[(i*2+1) % 7]) for i in range(5)]; act(m, 6.9, 0, -1.6, 30, 1, **P_(0)); return m
def a4():
    m = P0(17, 12, DIRT); r = random.Random(3); K = (0xA5603A, 0x8A4A2E, 0x2E7A80, 0xC98A5A, 0xE8E0D0, 0x4A3226)
    for i in range(3): z, y = 2.6-i*1.7, 3.6-i*1.6; m.b(0, y, z, 11, .3, 1.8, TEAK); [m.b(x, 0, z, .35, y, 1.4, WOOD) for x in (-5.2, 0, 5.2)]; [m.pot(-4.6+j*1.55, z, .62+.12*((i+j) % 3), y+.3, K[(i*2+j) % 6]) for j in range(7)]
    m.pot(-7, -3, 1.5, 0, K[2]); m.pot(7, -2.4, 1.3, 0, K[0]); m.pot(5, -4, .9, 0, K[3]); [m.b(x, y, -2.55, .5, .5, .06, GOLD, (0, 0, 45)) for x, y in ((-7, 0),)]; return m
def cage(m, x, y, z, k=1., c=0x5AA0E0):
    m.cy(x, y, z, 1.9*k, .16, WOOD); [m.rod((x+u*.86*k, y, z+w*.86*k), (x+u*.86*k, y+1.6*k, z+w*.86*k), .08, BAM) for u, w in (ang(i, 12) for i in range(12))]; [m.bar((x+u*.86*k, y+1.6*k, z+w*.86*k), (x, y+2.5*k, z), .1, .1, BAM) for u, w in (ang(i, 12) for i in range(12))]; m.ball(x, y+2.55*k, z, .3, GOLD); m.rod((x-.8*k, y+.6*k, z), (x+.8*k, y+.6*k, z), .1, WOOD); m.b(x, y+.65*k, z, .42*k, .5*k, .75*k, c); m.b(x, y+1.05*k, z-.3*k, .36*k, .34*k, .36*k, c, f=1.1); m.b(x, y+1.12*k, z-.56*k, .12, .12, .2, 0xF0A030); m.b(x, y+.7*k, z+.55*k, .2, .16, .6*k, c, (-25, 0, 0), .8)
def a5():
    m = P0(15, 12); [m.b(x, 0, 0, .5, 9, .5, WOOD) for x in (-5, 5)]; m.rod((-6.4, 8.8, 0), (6.4, 8.8, 0), .4, WOOD)
    for x, h, c in ((-3.4, 5, 0x5AA0E0), (0, 4.2, 0xF3C030), (3.4, 5.2, 0x6FB04A)): m.rod((x, 8.8, 0), (x, h+2.5, 0), .1, ROPE); cage(m, x, h, 0, 1.15, c)
    m.b(0, 0, -1.4, 5, 1, 1.8, TEAK); sit(m, 0, -1.3, 0, 1, 4, hair=0xC8C4BC); act(m, 6.2, 0, -3.4, 50, .75, **P_(5)); grass(m, 14, 11, 14, 3, 3, (0xF3C030, PINK)); return m
def garland(m, x, y, z, k=1., c=0xFFF8EC): [m.ball(x+.62*k*math.sin(a), y-.9*k+.9*k*math.cos(a), z, .36*k, c if i % 4 else 0xF3A020) for i, a in enumerate(i*6.283/12 for i in range(12))]; m.b(x, y-2.5*k, z, .2*k, .7*k, .2*k, 0xC4212B); m.ball(x, y-2.6*k, z, .42*k, 0xE8541E)
def a6():
    m = P0(17, 12, PAVE); [m.b(x, 0, 1.4, .45, 7.4, .45, 0x7E1F1A) for x in (-5.6, 5.6)]; m.b(0, 7.2, 1.4, 12.6, .45, .5, 0x7E1F1A); [garland(m, -4.6+i*1.53, 6.9, 1.1, 1.1, (0xFFF8EC, 0xF6B8C8)[i % 2]) for i in range(7)]
    table(m, 0, -1.4, 10, 3, 1.6); [basket(m, -3.6+i*2.4, -1.4, 2, .6, 1.95) or [m.ball(-3.6+i*2.4+.55*u, 2.65, -1.4+.55*w, .6, c, .95+.08*(j % 2)) for j, (u, w) in enumerate(ang(j, 6) for j in range(6))] for i, c in enumerate((0xF39A1E, 0xFFF8EC, PINK, 0xC4212B))]; act(m, -7, 0, -1.6, -25, 1, rh=(.6, 1.2, -1.4), lh=(-.6, 1.2, -1.4), **P_(3)); [lotus(m, 7+.5*u, -3+.5*w, 2.4, .9) for u, w in (ang(i, 5) for i in range(5))]; m.pot(7, -3, 1.2, 0, 0x2E7A80); return m
# ---------- บ้าน ----------
def a7():
    m = P0(17, 12)
    for x in (-6.4, 6.4): m.rod((x, 0, -1.4), (x, 7, .5), .3, BAM); m.rod((x, 0, 1.4), (x, 7, -.5), .3, BAM)
    m.rod((-7.6, 6.2, 0), (7.6, 6.2, 0), .32, BAM); [(m.b(x, 6.1-h, 0, w, h, .16, c), s and [m.b(x, 6.1-h+.4+j*.9, -.1, w+.02, .28, .08, s) for j in range(int(h/.9))]) for x, w, h, c, s in ((-4.6, 2.4, 3.4, 0x8C2F2A, GOLD), (-1.7, 2.2, 2.6, 0xF1EBDC, 0), (1, 2.4, 3.6, 0x2D3F6B, 0xE8E0D0), (3.9, 2.3, 3, 0x2D7B5E, GOLD))]
    basket(m, -3.4, -3.4, 2.4, 1); m.b(-3.4, .9, -3.4, 1.3, .5, 1.2, 0xE8D8B0, (6, 20, 0)); act(m, 5.6, 0, -1.8, 115, 1, lh=(-1, 2.6, -1.3), rh=(1, 2.6, -1.3), **P_(3)); small.cat(m, .6, 0, -3.8, 30, 0xE0893A); grass(m, 16, 11, 14, 5, 4); return m
def a8():
    m = P0(20, 15, 0x9A7A50); r = random.Random(5)
    for i, z in enumerate((-4.4, -.6)): m.b(0, 0, z, 15, .7, 2.6, 0x5A3E28); [m.b(0, 0, z+q*1.35, 15.4, .9, .25, BAM) for q in (-1, 1)]
    for i in range(6): x = -6.2+i*2.5; m.ball(x, 1.2, -4.4, 1.4, 0x8FC04A); [m.bar((x, .8, -4.4), (x+u*1, 1.5, -4.4+w), .8, .14, 0x6FA83E, .9+.1*(j % 2)) for j, (u, w) in enumerate(ang(j, 6) for j in range(6))]
    for i in range(7): x = -6.4+i*2.1; m.b(x, .7, -.6, .2, 1.8, .2, LV); m.bc(x, 2.6, -.6, 1.4, 1, 1.4, 0x5E9A44, (10, 30*i, 0)); [m.b(x+u*.7, 1.6, -.6+w*.7, .16, .6, .16, 0xD8281E) for u, w in (ang(j, 4) for j in range(4))]
    [m.rod((x, 0, 4), (x, 5, 4), .22, BAM) for x in (-7, -3.5, 0, 3.5, 7)]; [m.rod((-7.3, y, 4), (7.3, y, 4), .18, BAM) for y in (2, 3.5, 4.9)]; [m.bc(r.uniform(-7, 7), r.uniform(1.5, 5.4), 4+r.uniform(-.4, .2), 1.4, .9, .5, LV, (r.uniform(-20, 20), r.uniform(-30, 30), 0), r.uniform(.85, 1.15)) for _ in range(34)]; [m.ball(x, 2.6, 3.4, .75, 0xB8D070, 1, 1.5) for x in (-5.4, -1.8, 1.9, 5.2)]; act(m, 8.4, 0, -2.2, 70, 1, hat=0xD0B070, lean=-18, rh=(.6, -.4, -1.8), lh=(-.6, -.4, -1.8), **P_(4)); return m
def a9():
    m = P0(18, 12, DIRT); m.cy(-4.6, 0, 0, 2.6, 1.9, WOOD); m.cy(-4.6, 1.75, 0, 2.1, .2, 0xF0E4C0); [m.b(1.4, 0, q*1, .6, 2.4, .5, WOOD) for q in (-1, 1)]; m.rod((1.4, 2, -1.4), (1.4, 2, 1.4), .3, IRON); m.bar((-5, 3.6, 0), (6.4, .5, 0), .7, .7, 0x8A5A34); m.bar((-4.7, 3.7, 0), (-4.7, 1.9, 0), .8, .8, WOOD)
    act(m, 5.6, .5, 0, 90, 1, lf=(-.5, -2.3, .2), rf=(.5, -1.9, -.6), lh=(-1, .8, -1.1), rh=(1, .8, -1.1), **P_(0)); [m.rod((3.6, 0, q*2.2), (3.6, 3.8, q*2.2), .25, BAM) for q in (-1, 1)]; m.rod((3.6, 3.7, -2.4), (3.6, 3.7, 2.4), .25, BAM); m.cy(-2, 0, -3.8, 3.4, .25, 0xD2AC68); m.cy(-2, .2, -3.8, 2.6, .3, 0xF6E8B8); small.sack(m, -7, 3); small.sack(m, -5, 3.4, 0, 20); small.hen(m, 1.6, -4, 60); small.hen(m, 3.4, -4.4, -40, 0xF1EBDC); return m
def a10():
    m = P0(17, 13); m.rod((0, 0, 1), (0, 9.6, 1), .35, WOOD); [m.cy(0, i*.8, 1, (6.6, 7.4, 7.8, 7.8, 7.2, 6.2, 5, 3.6, 2.2, 1)[i], .84, 0xDDB85A, .9+.12*(i % 2)) for i in range(10)]; r = random.Random(8); [m.b(r.uniform(-7, 7), 0, r.uniform(-5, 0), 1.2, .08, .16, 0xE8CB74, (0, r.uniform(0, 180), 0)) for _ in range(40)]
    m.bar((4.6, 0, -1.4), (3.2, 5.6, .4), .2, .2, WOOD); [m.bar((3.2+q*.4, 5.4, .4), (3.1+q*.4, 6.8, .7), .12, .12, WOOD) for q in (-1, 0, 1)]; [small.hen(m, x, z, a, c) for x, z, a, c in ((-4, -3.6, 40, 0xB5521E), (-1.4, -4.6, -30, 0xF1EBDC), (2, -4, 100, 0x3A2A24))]; [m.b(-2.8+i*.7, 0, -5.3+(i % 2)*.4, .4, .5, .5, 0xF6D860) for i in range(3)]; return m
def a11():
    m = P0(16, 12, DIRT); [m.rod((-6+j*1.02+(i % 2)*.5, .5+i*.88, .4), (-6+j*1.02+(i % 2)*.5, .5+i*.88, 4.6), 1, (0x8A5A34, 0x9A6A40, 0x7A4A2A)[(i+j) % 3]) for i in range(5) for j in range(8-i % 2)]; [m.rod((-6+j*1.02+(i % 2)*.5, .5+i*.88, .36), (-6+j*1.02+(i % 2)*.5, .5+i*.88, .3), .8, 0xD9B07A) for i in range(5) for j in range(8-i % 2)]; [m.b(x, 0, 2.5, .4, 5, .4, WOOD) for x in (-6.8, 2)]
    m.cy(4.8, 0, -1.6, 2.6, 1.6, WOOD); m.cy(4.8, 1.6, -1.6, 2.3, .06, 0xD9B07A); m.bar((4.6, 1.9, -1.6), (6.6, 4, -2.2), .24, .3, 0x9A6A40); m.b(4.5, 1.3, -1.6, .35, 1, 1.1, 0xB8C0C8); [m.bar((x, .3, z), (x+1.2, .3, z+.6), .5, .5, 0xC98A5A) for x, z in ((1, -3), (2.4, -4), (-.6, -3.8))]; small.dog(m, -4, -3, 60, 0xE8DCC8, True); return m
def a12():
    m = P0(19, 14); trunk(m, [(4.4, 0, 1.5), (4.2, 5, 1.4), (3.6, 9, 1.2)], (1.8, 1.5)); m.bar((3.9, 7.6, 1.2), (-5, 9, .4), .9, .8, BARK); leaves(m, 3.6, 10.6, 1.4, 5, 4, LEAF, 30, 3.4, 3); leaves(m, -4.6, 10, .4, 3, 2.2, LEAF, 14, 2.6, 5)
    [m.rod((x, 8.6, .6), (x-.2, 2.5, -1.2), .1, ROPE) for x in (-2.4, -.4)]; m.b(-1.6, 2.2, -1.2, 2.7, .25, 1, TEAK); act(m, -1.6, 1.3, -1.2, 0, .72, lf=(-.5, -.5, -2), rf=(.5, -.5, -2), lh=(-1.25, 1.9, -.1), rh=(1.25, 1.9, -.1), lean=12, **P_(1)); act(m, -5.6, 0, -3.4, -110, .72, lh=(-1, 2.6, -.6), rh=(1, 2.6, -.6), **P_(4)); grass(m, 18, 13, 20, 7, 3, (0xF3C030, 0xF1EBDC)); return m
# ---------- ริมน้ำ ----------
def a13():
    m = M(); pond(m, 24, 20); m.b(8.53, -3.4, 0, 7.06, 3.6, 20.12, GRASS); [m.b(x, -3, z, .5, 5, .5, WOOD) for x in (3.4, 7) for z in (-2, 2)]; m.b(5, 1.8, 0, 5.4, .35, 5, TEAK)
    m.bar((7.4, 1.6, 0), (-4.4, 12.4, 0), .4, .4, BAM); m.rod((4.4, 2, -1.8), (3.4, 6, 0), .3, BAM); m.rod((4.4, 2, 1.8), (3.4, 6, 0), .3, BAM); m.rod((-4.4, 12.4, 0), (8, 5, 0), .1, ROPE); C4 = [(-4.4+a*5.4, 4.6, b*5.4) for a, b in ((-1, -1), (1, -1), (1, 1), (-1, 1))]
    [m.path([(-4.4, 11.4, 0), (-4.4+(x+4.4)*.65, 9.4, z*.65), (x, y, z)], (.24, .2), BAM) for x, y, z in C4]; g = lambda i, j: (-9.8+i*1.35, 4.6-1.9*(1-((i-4)/4)**2)*(1-((j-4)/4)**2), -5.4+j*1.35); [m.rod(g(i, j), g(i+1, j), .07, 0xE8E0C8) for i in range(8) for j in range(9)]; [m.rod(g(i, j), g(i, j+1), .07, 0xE8E0C8) for i in range(9) for j in range(8)]; [m.b(x, 2.9, z, .5, .3, 1.1, 0xB8C8D0, (0, a, 0)) for x, z, a in ((-4.8, .3, 30), (-3.8, -.8, -40), (-4.6, 1.2, 80))]
    act(m, 5.4, 2.1, 0, 90, .95, lh=(-.6, 1.9, -1.6), rh=(.6, 1.9, -1.6), hat=0xD0B070, **P_(4)); return m
def trap(m, x, z, yaw=0, y=0, k=1.):
    with m.at(x, y, z, yaw, k): [m.bar((-2.2, 1+u*.95, w*.95), (1.6, 1+u*.8, w*.8), .14, .14, BAM, .9+.1*(i % 2)) or m.bar((1.6, 1+u*.8, w*.8), (3, 1, 0), .14, .14, BAM) for i, (u, w) in enumerate(ang(i, 14) for i in range(14))]; [m.path([(a, 1+u*R_, w*R_) for u, w in (ang(i, 12) for i in range(13))], [.12]*12, 0x8A7030) for a, R_ in ((-2.2, .98), (-.6, .92), (1.2, .85))]
def a14():
    m = P0(18, 13, 0xE0CB96); [m.rod((x, 0, 3), (x, 7, 3), .32, WOOD) for x in (-7, 0, 7)]; g = lambda i, j: (-7+i*1, 6.8-j*.95-.9*math.sin(math.pi*((i % 7)/7))*(1-j/8), 3); [m.rod(g(i, j), g(i+1, j), .07, 0x5A8A8A) for i in range(14) for j in range(6)]; [m.rod(g(i, j), g(i, j+1), .07, 0x5A8A8A) for i in range(15) for j in range(5)]; [m.ball(-6.5+i*1.45, 6.5, 2.9, .55, (0xE8541E, 0xF1EBDC)[i % 2]) for i in range(10)]
    trap(m, -3.6, -1, 10); trap(m, -2.6, -3.8, -14); trap(m, -3, -2.2, 0, 1.8, .85); basket(m, 4, -2.4, 2.8, 1.2); [m.b(3.4+i*.5, 1.1, -2.6+(i % 2)*.5, .4, .3, 1.3, 0xB8C8D0, (0, 25*i, 8)) for i in range(4)]; small.cat(m, 6.6, 0, -3.4, 60); return m
def rowboat(m, x, z, yaw=0, c=0x8A5230, y=-.5, k=1.):
    with m.at(x, y, z, yaw, k): m.b(0, -.3, 0, 2.6, .5, 9, c, f=.8); m.two(1.35, 0, 0, .3, 1, 9, c, (0, 0, -10)); [(m.bar((0, .1, q*4.4), (0, 1.3, q*7), 2, .4, c), m.two(.95, .3, q*5.3, .25, 1, 2.6, c, (q*-20, q*-14, 0))) for q in (-1, 1)]; [m.b(0, .6, a, 2.5, .2, .8, TEAK) for a in (-2.4, 2.6)]
def a15():
    m = M(); pond(m, 20, 14); rowboat(m, 0, 0, 62)
    with m.at(0, -.5, 0, 62):
        for i in range(16): a = -1.2+(i % 4)*.42; m.bar((a*.6, .7, -1.6+(i//4)*.35), (a*1.3, 1.6+(i % 3)*.2, 1+(i//4)*.35), .12, .12, LV); m.ball(a*1.3, 1.8+(i % 3)*.2, 1.2+(i//4)*.35, .6, (PINK, 0xFFF0F4)[i % 3 == 0], 1, .85)
        sit(m, 0, 3.6, 0, .9, 0, hat=0xD0B070, rh=(1.4, .6, -.9), lh=(1.1, 1.4, -.8)); m.bar((1.3, 4.6, 2.6), (2.6, -.4, 2.2), .16, .16, WOOD); m.b(2.7, -.9, 2.2, .2, 1.4, .8, TEAK)
    [padl(m, x, z, d, -.48) for x, z, d in ((-7, -4, 2), (-5, -5, 1.6), (7, 4, 2.2), (8, 1.6, 1.6), (-8, 3.6, 1.8))]; [lotus(m, x, z, 1.4, .8, y=-.5) for x, z in ((-6, -4.4), (7.4, 3))]; return m
def egret(m, x, z, yaw=0, y=0, k=1.):
    with m.at(x, y, z, yaw, k): m.two(.22, 0, 0, .12, 2.2, .12, 0x2A2A2A); m.b(0, 2.1, .2, .9, .9, 1.9, 0xD8D6CC, (-12, 0, 0)); m.path([(0, 2.8, -.6), (0, 3.7, -1.1), (0, 4.5, -.7), (0, 5, -1)], (.36, .32, .34), 0xD8D6CC); m.b(0, 4.9, -1.2, .45, .4, .7, 0xD8D6CC); m.b(0, 5, -1.9, .14, .14, 1, 0xF0B030)
def a16():
    m = M(); pond(m, 20, 15); r = random.Random(9); [padl(m, r.uniform(-8.5, 8.5), r.uniform(-6, 6), r.uniform(1.3, 2.6), -.48) for _ in range(20)]; [lotus(m, x, z, h, k, c, -.5) for x, z, h, k, c in ((-5, -2, 2, 1.1, PINK), (-3.6, 1.6, 2.8, 1.2, PINK), (-6.4, 2.4, 1.7, .9, 0xFFF4F6), (1.4, 3, 2.4, 1.1, PINK), (4.8, -3.4, 1.6, 1, 0xFFF4F6), (6.4, 1.6, 2.6, 1.15, PINK), (-.6, -4, 1.5, .9, PINK))]; egret(m, 2, -.6, 40, -.5, 1.05); egret(m, -8, -4, -30, -.5, .85); m.bar((1, -.4, -6.4), (6, .2, -5.4), .6, .5, WOOD); m.b(3.4, .2, -5.9, 1.1, .5, 1.4, 0x5A7A3A, (0, 30, 0)); m.b(3.1, .3, -6.7, .4, .4, .5, 0x8AA04A); return m
# ---------- วัดและงานเมือง ----------
def sandc(m, x, z, k=1., fl=RED):
    with m.at(x, 0, z, 0, k): [m.cy(0, i*.75, 0, (6, 5.2, 4.2, 3.4, 2.5, 1.7, .9)[i], .78, 0xE6CB8E, .93+.08*(i % 2)) for i in range(7)]; m.rod((0, 5, 0), (0, 8, 0), .16, WOOD); m.b(.8, 6.7, 0, 1.6, 1.1, .1, fl); [(m.rod((u*2.4, 1, w*2.4), (u*2.4, 3, w*2.4), .1, WOOD), m.b(u*2.4+.45, 2.2, w*2.4, .9, .7, .08, (RED, GOLD, 0x2D7B5E, 0xF1EBDC, 0x2D3F8B, PINK)[i])) for i, (u, w) in enumerate(ang(i, 6) for i in range(6))]
def a17(): m = P0(20, 15, 0xDCC48E); sandc(m, 1.5, 1.6, 1.25); sandc(m, -6, -1.6, .75, GOLD); sandc(m, 7, -3.4, .6, 0x2D7B5E); act(m, -1.6, 0, -4.4, 160, .72, lean=-16, rh=(.6, .4, -1.6), lh=(-.6, .4, -1.6), **P_(5)); act(m, 3.6, 0, -4.8, 190, .72, **P_(1)); m.cy(-.4, 0, -5.6, 1.2, .7, 0xC09A58); return m
def yak(m, x, z, yaw=0, c=0x2E7A5A, k=1.):
    with m.at(x, 0, z, yaw, k):
        m.b(0, 0, 0, 5, 1, 4, BRICK); m.b(0, 1, 0, 4.4, .5, 3.4, WHITE); m.two(.9, 1.5, 0, 1.2, 2.4, 1.4, 0x8C2F2A); m.two(.95, 1.5, -.3, 1.4, .7, 1.8, GOLD); m.b(0, 3.7, 0, 3.4, 1.2, 1.8, 0x8C2F2A); m.b(0, 3.4, -.95, 1.1, 1.6, .2, GOLD); m.b(0, 4.7, 0, 3, 2.6, 1.7, c); m.b(0, 5.4, -.9, 1.8, 1.2, .2, GOLD); m.b(0, 4.6, 0, 3.2, .45, 1.9, GOLD); m.two(1.95, 6.3, 0, 1.3, 1, 1.5, GOLD); [m.bar((q*2, 6.6, 0), (q*2.2, 4.9, -.4), .9, .9, c) or m.bar((q*2.2, 4.9, -.4), (q*.45, 4.6, -1.5), .8, .8, c) for q in (-1, 1)]
        m.rod((0, 1.5, -1.7), (0, 6, -1.7), .6, GOLD); m.b(0, 5.8, -1.7, .9, .5, .9, RED); m.b(0, 7.3, 0, 2, 1.9, 1.8, c); m.two(.48, 8.25, -.92, .55, .5, .1, WHITE); m.two(.48, 8.3, -.98, .24, .3, .1, 0x15100D); m.two(.5, 8.85, -.95, .7, .18, .12, GOLD, (0, 0, 14)); m.b(0, 7.6, -.95, 1.2, .3, .12, 0xB3201C); m.two(.45, 7.65, -1.05, .18, .55, .14, WHITE); m.b(0, 7.95, -1, .5, .35, .3, c, f=1.15); m.two(1.1, 7.9, 0, .2, 1, .8, GOLD); [m.cy(0, 9.2+i*.5, 0, 2.1-i*.4, .52, (GOLD, 0xB3201C)[i % 2]) for i in range(5)]; m.b(0, 11.6, 0, .25, 1.2, .25, GOLD)
def a18(): m = P0(18, 11, PAVE); yak(m, 4.4, 0, 8, 0x2E7A5A); yak(m, -4.4, 0, -8, 0xB04A3A); return m
def turtle(m, x, z, yaw=0, y=0, k=1.):
    with m.at(x, y, z, yaw, k): m.b(0, .15, 0, 1.5, .5, 1.8, 0x5A6A34); m.b(0, .6, 0, 1.05, .28, 1.3, 0x748A42); m.b(0, .25, -1.15, .5, .45, .6, 0x9AA85A); m.two(.8, .1, -.6, .5, .22, .5, 0x9AA85A); m.two(.8, .1, .6, .5, .22, .5, 0x9AA85A)
def a19():
    m = P0(18, 15, PAVE); [m.bar((u*6, .6, w*6), (u2*6, .6, w2*6), 1.2, 1.3, (BRICK, WHITE)[0], .94+.08*(i % 2)) or m.bar((u*6, 1.35, w*6), (u2*6, 1.35, w2*6), 1.5, .3, 0xE8DCC0) for i in range(16) for (u, w), (u2, w2) in ((ang(i, 16), ang(i+1, 16)),)]; m.cy(0, 0, 0, 11, .7, WATER); m.b(0, .5, .6, 3, .8, 2.4, STONE, (0, 20, 0)); turtle(m, 0, .4, 25, 1.3, 1); turtle(m, -2.6, -2.8, -60, .55, .8); turtle(m, 3, -1.8, 110, .55, .7); turtle(m, -5.6, -5, 150, 0, .75); [padl(m, x, z, 1.4, .7) for x, z in ((-3.6, 1.8), (3.2, 2.4), (-1, 3.6))]; lotus(m, -3.6, 1.8, 1.4, .8, y=.7); lotus(m, 3.2, 2.4, 1.8, .9, y=.7); act(m, 6.8, 0, -4.6, 50, .72, rh=(.8, .9, -1.6), **P_(1)); return m
def chat(m, x, z, h=5, n=5, c=GOLD): m.rod((x, 0, z), (x, h+n*1.25, z), .28, GOLD); m.b(x, 0, z, 1.6, .8, 1.6, STONE); [(m.cy(x, h+i*1.25, z, 3.4-i*.55, .5, c, 1-.06*(i % 2)), m.cy(x, h+i*1.25-.35, z, 3.5-i*.55, .36, (RED, WHITE)[c == GOLD])) for i in range(n)]; m.ball(x, h+n*1.25+.2, z, .4, GOLD)
def a20():
    m = P0(19, 11, PAVE); chat(m, -6.4, 1); chat(m, 6.4, 1); chat(m, 0, 2.2, 6.6, 5, WHITE); [m.b(x, 0, -1.6, .35, 3.2, .35, GOLD) for x in (-7.4, -2.6, 2.6, 7.4)]; [m.b((a+b)/2, y, -1.6, b-a, .25, .25, RED) for a, b in ((-7.4, -2.6), (2.6, 7.4)) for y in (.6, 2.8)]; [m.bar((a+j*.96, .8, -1.6), (a+j*.96+q*.96*1.6, 2.8, -1.6), .14, .12, GOLD) for a in (-7.4, 2.6) for j in range(1, 5) for q in (-.5, .5)]; [B.lamp(m, x, -4, 2.2) for x in (-2.6, 2.6)]; [m.pot(x, -3.6, .9, 0, 0x2E7A80) or m.ball(x, 2.4, -3.6, 1.6, LEAF) for x in (-5, 5)]; return m
def a21():
    m = P0(22, 15, DIRT); m.b(0, 0, 3, 17, .8, 4, TEAK); [m.b(x, 0, 2.4, .5, 10, .5, 0x7E1F1A) for x in (-7.6, 7.6)]; m.b(0, 2, 2.6, 14.8, 7, .15, 0xFFE9BE); m.b(0, 9, 2.5, 16, .7, .4, RED); m.b(0, 1.5, 2.5, 16, .6, .4, RED); [m.b(x, 2, 2.5, .5, 7, .3, RED) for x in (-7.2, 7.2)]; S_ = 0x2A1810
    for q, x in ((1, 3.4), (-1, -3.4)):
        b = lambda u, y, w, h, a=0: m.b(x+q*u, y, 2.45, w, h, .08, S_, (0, 0, q*a)); b(0, 4.3, 1.1, 1.9); b(0, 6.2, .9, .9); [b(0, 7+i*.3, .8-i*.2, .32) for i in range(4)]; b(.5, 2.5, .5, 2, 16); b(-.7, 2.5, .5, 2, -20); b(-1, 5, 1.4, .4, -30); b(-2, 5.4, .22, 3, -40); b(.9, 4.9, 1.3, .4, 30)
    [(m.b(x, 0, -.2, .4, 3, .4, WOOD), small.fire(m, x, -.2, 3, .9)) for x in (-9, 9)]; [sit(m, x, z, 180, 0, i, k) for i, (x, z, k) in enumerate(((-3.4, -3.4, 1), (0, -4, 1), (3.2, -3.2, 1), (-1.6, -5.4, .72), (5.4, -5, .72)))]; return m
def a22():
    m = P0(20, 15, PAVE); m.b(0, 0, .4, 16, .7, 10.6, TEAK); m.b(0, .7, .4, 14.6, .12, 9.4, 0x9A2A2A); [m.b(0, .74, .4+q*4.3, 14.6, .12, .4, GOLD) for q in (-1, 1)]
    with m.at(3.8, .8, -1.8): [m.b(-2.6+i*.44, 1.25+.05*(i-6)**2*.35, 0, .38, .16, 1.5-.05*i, 0x9A5A2E, f=.9+.12*(i % 2)) for i in range(13)]; m.b(0, 0, 0, 1.2, .5, 1.2, GOLD); m.bar((-2.8, 1.3, -.5), (0, .5, -.5), .2, .5, 0x7E1F1A); m.bar((2.8, 1.3, -.5), (0, .5, -.5), .2, .5, 0x7E1F1A); m.bar((-2.8, 1.3, .5), (0, .5, .5), .2, .5, 0x7E1F1A); m.bar((2.8, 1.3, .5), (0, .5, .5), .2, .5, 0x7E1F1A)
    sit(m, 3.8, .6, 0, .8, 0, rh=(.9, .9, -1.8), lh=(-.9, .9, -1.8)); sit(m, -3.4, 1.6, 0, .8, 2)
    [(m.cy(-3.4+u*2.5, 1.7, 1+w*2.5, .95, .35, 0xC8982E), m.ball(-3.4+u*2.5, 2.1, 1+w*2.5, .3, GOLD)) for u, w in (ang(i, 14, .5) for i in range(14)) if w < .8]; [m.path([(-3.4+u*2.5, y, 1+w*2.5) for u, w in (ang(i, 14) for i in range(-3, 11)) if w < .9][:12], [.18]*11, 0x7E1F1A) for y in (.95, 1.6)]
    m.rod((6.6, 1.9, 3), (3.9, 1.9, 3), 1.7, 0x9A5A2E); m.rod((6.7, 1.9, 3), (6.6, 1.9, 3), 1.5, 0xF1E6CC); m.rod((3.9, 1.9, 3), (3.8, 1.9, 3), 1.5, 0xF1E6CC); sit(m, 5.2, 4.4, 0, .8, 3, rh=(1.4, .7, -1.2), lh=(-1.4, .7, -1.2)); [B.lamp(m, x, -4.4, 2.6, .7) for x in (-7, 7)]; return m
def sky(m, x, y, z, k=1.): m.b(x, y, z, 1.5*k, 2*k, 1.5*k, 0xFFC458); m.b(x, y+2*k, z, 1.1*k, .4*k, 1.1*k, 0xFFD45A); m.b(x, y-.15*k, z, 1.2*k, .16*k, 1.2*k, WOOD)
def a23(): m = P0(18, 13); [sky(m, *q) for q in ((-1.6, 4.4, -1.6, 1), (5, 9, 2, .9), (-6, 10.6, 3, .85), (1, 13, 4, .8), (-3, 15.6, 5, .7), (6.4, 15, 6, .65))]; act(m, -3.4, 0, -1.6, -90, 1, lh=(-.6, 2.8, -1.2), rh=(.6, 2.8, -1.2), **P_(0)); act(m, .4, 0, -1.6, 90, 1, lh=(-.6, 2.8, -1.2), rh=(.6, 2.8, -1.2), **P_(2)); act(m, 5, 0, -2.4, 40, .72, nod=16, **P_(1)); grass(m, 17, 12, 22, 9, 3, (0xF3C030, PINK)); return m
def lolamp(m, x, z, h=4, k=1.): m.b(x, 0, z, 1.8*k, .7, 1.8*k, STONE); m.b(x, .7, z, .7*k, h, .7*k, 0xE8DCC0); m.cy(x, h+.5, z, 1.3*k, .3, GOLD); [m.bar((x+u*.3*k, h+.7, z+w*.3*k), (x+u*1.15*k, h+2.1*k, z+w*1.15*k), .85*k, .18, PINK, .9+.1*(i % 2)) for i, (u, w) in enumerate(ang(i, 8) for i in range(8))]; m.b(x, h+.8, z, .9*k, 1.4*k, .9*k, 0xFFC458)
def a24(): m = P0(16, 11, PAVE); lolamp(m, 4, 1, 4.4, 1.1); lolamp(m, -.6, -.4, 3, .95); lolamp(m, -4.6, .8, 5, 1.2); [m.b(x, 0, 3.6, 2.4, 1.2, 1.2, 0x5E9440, f=.95+.06*(i % 2)) or m.bc(x, 1.4, 3.4, .5, .4, .5, (PINK, 0xF3C030)[i % 2]) for i, x in enumerate((-6, -3.6, -1.2, 1.2, 3.6, 6))]; return m
IT = [('แผงผลไม้ร่มใหญ่', 'ตลาดทุกแห่ง', a1), ('เตาขนมครก', 'มีควัน กินเพิ่มเลือดได้', a2), ('แผงผ้าแพร', 'ผ้าพลิ้วตามลม', a3), ('ชั้นเครื่องปั้น', 'หมู่บ้านเหนือและตลาด', a4), ('กรงนกแขวน', 'หน้าร้าน มีเสียงนก', a5), ('แผงพวงมาลัย', 'หน้าวัด', a6),
      ('ราวตากผ้า', 'ข้างบ้าน', a7), ('สวนครัว', 'หลังบ้าน เก็บผักได้', a8), ('ครกกระเดื่อง', 'ตำข้าว ขยับได้', a9), ('ลอมฟาง', 'ข้างนา มีไก่คุ้ยเขี่ย', a10), ('กองฟืน', 'ใต้ถุนและโรงตีเหล็ก', a11), ('ชิงช้าใต้ต้นไม้', 'นั่งแกว่งได้', a12),
      ('ยอยักษ์', 'ริมแม่น้ำ ยกขึ้นลงได้', a13), ('ลอบกับอวน', 'บ้านชาวประมง', a14), ('เรือเก็บบัว', 'พายในคลอง', a15), ('บึงบัวกับนกยาง', 'นกบินหนีเมื่อเดินเข้าใกล้', a16),
      ('เจดีย์ทราย', 'ลานวัดวันสงกรานต์', a17), ('ยักษ์เฝ้าประตู', 'คู่หน้าวัดใหญ่', a18), ('บ่อเต่า', 'ในวัด', a19), ('ฉัตรกับราชวัติ', 'หน้าวังและวันงาน', a20), ('จอหนังใหญ่', 'เล่นตอนกลางคืน', a21), ('วงมโหรี', 'มีดนตรีเบา ๆ กลางตลาด', a22), ('โคมลอย', 'ปล่อยคืนวันงาน', a23), ('โคมดอกบัว', 'ริมทาง ติดไฟตอนค่ำ', a24)]
def fit(m, yaw, el, fov=33, asp=460/360, pad_=1.07):
    """หาระยะกล้องให้เห็นทั้งชิ้นพอดีกรอบ"""
    Q = np.array([np.asarray(c)+R@(np.array(e)*np.asarray(s)/2) for _, c, s, R, _ in m for e in ((a, b, d) for a in (-1, 1) for b in (-1, 1) for d in (-1, 1))]); f = np.array([-math.sin(yaw)*math.cos(el), -math.sin(el), math.cos(yaw)*math.cos(el)]); r_ = np.cross(f, (0, 1, 0)); r_ /= np.linalg.norm(r_); u_ = np.cross(r_, f); t = math.tan(math.radians(fov/2)); at = (Q.min(0)+Q.max(0))/2; d = 40.
    for _ in range(40):
        V_ = Q-(at-f*d); z = V_@f; X, Y = V_@r_/z/t/asp, V_@u_/z/t; at = at+r_*(X.max()+X.min())/2*d*t*asp*.7+u_*(Y.max()+Y.min())/2*d*t*.7; d *= (max(np.ptp(X), np.ptp(Y))/2*pad_)**.7
    return [float(v) for v in at-f*d], [float(v) for v in at]
GLOW = {EMB, FLA, 0xFFE08A, 0xFFF4C8, 0xFFD45A, 0xFFC458, 0xFF6A1E, CY, CY2}
def dump(L, path):
    out = []
    for m, E in L:
        g = GLOW | set(E.pop('glow', ())); P = []
        for k, c, s, R, col in m: h = int(col[0]) << 16 | int(col[1]) << 8 | int(col[2]); P.append([k, *(round(float(v), 3) for v in (*c, *s, *R.flatten())), h, int(h in g)])
        E['parts'] = P; out.append(E)
    json.dump(out, open(path, 'w'))
NIGHTS = {20: [0, 7, -2, 0xFFC880, 130, 30], 22: [-1.5, 6, -7, 0xFFB060, 60, 26], 23: [0, 7, -7, 0xFFB070, 150, 26]}
def items(L=IT, nights=NIGHTS, front=(17, 19)):
    for i, (n, d, f) in enumerate(L):
        m = f()
        for j, (q, c, s, R, col) in enumerate(m):      # ฐานบางลง ของจะได้ใหญ่เต็มกรอบ
            if max(s[0], s[2]) > 6.5 and c[1]-s[1]/2 < -2: t = c[1]+s[1]/2; m[j] = (q, (c[0], (t-2)/2, c[2]), (s[0], t+2, s[2]), R, col)
        B_ = np.array([p[1] for p in m if p[1][1] > -2]); h = B_[:, 1].max(); w = max(np.ptp(B_[:, 0]), 12); night = i in nights; d_ = max(w*1.18, h*1.75)*1.32+4; yaw = math.radians(24 if i not in front else 14)
        E = dict(fx=[], pts=[]); cam, at = fit(m, yaw, .36); E.update(cam=cam, at=at, fov=33, sun=[40, 60, -46], sc=0xFFF0D0, si=3.3, amb=[0xE8F0FF, 0x8A7A5A, 1.7], fog=[0xF2EAD6, 400, 900], sky=[0xF2EAD6, 0xEADFC4], roll=0)
        if night: E.update(sc=0x8AA0D8, si=1.1, amb=[0x5A6A9A, 0x2A2430, 1.5], sky=[0x141A34, 0x3A3A5E], fog=[0x2A2E4A, 400, 900], pl=[nights[i]], stars=1)
        print(i+1, n, len(m)); yield m, E
# ---------- ถนนในเมือง ก่อน/หลัง ----------
def place(m, f, x, z, yaw=0, k=1., y=.1, drop=2, keep=None):
    n = len(m)
    with m.at(x, y, z, yaw, k): R, t, q = m.F[-1]; m.extend((a, R@c*q+t, s*q, R@r, col) for a, c, s, r, col in f()[drop:] if keep is None or keep(c))
def street(full, night=0):
    m, E = new(); r = random.Random(2); m.b(38, -1, 40, 96, 1, 260, 0x93AE5A); m.b(0, 0, 40, 17, .08, 260, 0xC9A070); m.b(-13, -2.95, 40, 9, 3, 260, 0xB98F62); m.b(-36, -2.4, 40, 40, .5, 260, WATER); m.b(-96, -1, 40, 80, 1, 260, 0x93AE5A); [m.b(-17.6, -3, -80+i*4, 1, 3.3, 3.8, BRICK, f=.9+.12*(i % 2)) for i in range(60)]
    [m.b(r.uniform(-54, -19), -1.92, r.uniform(-50, 150), .4, .06, r.uniform(2, 5), 0xA7DAD2) for _ in range(70)]
    for i in range(6): stilt(m, 25, -22+i*25, 90, .95+.06*(i % 3), (CLAY, THATCH, 0xA8522E)[i % 3], (TEAK, 0x9A6238)[i % 2])
    for i in range(6): stilt(m, -68, -10+i*25, -90, 1, (THATCH, CLAY)[i % 2], (0x9A6238, TEAK)[i % 2])
    [m.tree(x, z, k) for x, z, k in ((46, 0, 2.2), (52, 40, 2.4), (44, 84, 2.2), (-92, 20, 2.4), (-88, 70, 2.4), (-94, 110, 2.6), (40, 130, 2.4), (-84, -14, 2))]; prang(m, -4, 176, 2.1, 0xB07A5A); chedi(m, 40, 190, 2.4); chedi(m, -52, 196, 2.2); [act(m, x, 0, z, a, 1, **RUN(i), **P_(i)) for i, (x, z, a) in enumerate(((3, 10, 180), (-4, 44, 0)))]
    if full:
        rd = lambda c: True
        [m.b(r.uniform(-8, 8), .06, -60+i*1.1, r.uniform(1.6, 2.8), .08, .9, (0xB8785A, 0xC48A68, 0xA86A4E)[i % 3]) for i in range(180) for _ in range(3)]; [m.b(q*8.7, 0, -60+i*3, .7, .5, 2.9, 0xD9CBA4, f=.92+.08*(i % 2)) for q in (-1, 1) for i in range(66)]
        place(m, a1, 13.5, -23, -72, .82); place(m, a3, 14, -4, -86, .74); place(m, a6, -12.4, -10, 78, .72); place(m, a4, 13.6, 14, -86, .74); place(m, a2, -12.6, 6, 80, .8); place(m, a5, 13.4, 30, -86, .74); place(m, a22, 14, 50, -84, .7); place(m, small.s10, -12.6, 22, 90, .8); place(m, B.p5, 14, 72, -80, .7); place(m, B.p6, -12.6, 54, 90, .7); place(m, a9, 14, 90, -90, .7)
        for i in range(6): lolamp(m, (9.9, -9.9)[i % 2], -12+i*17, 4, .8)
        for z in (2, 38, 78):       # ธงราวกับโคมข้ามถนน
            [m.rod((q*10.6, 0, z), (q*10.6, 13, z), .36, 0x7E1F1A) for q in (-1, 1)]; [m.ball(q*10.6, 13.1, z, .8, GOLD) for q in (-1, 1)]; G_ = [(-10.6+21.2*i/14, 12.6-2.6*(1-((i-7)/7)**2), z) for i in range(15)]; m.path(G_, [.1]*14, ROPE)
            for i, (x, y, z_) in enumerate(G_[1:-1]): (m.b(x, y-1.7, z_, 1.1, 1.4, 1.1, 0xFFC458), m.b(x, y-.35, z_, 1.4, .25, 1.4, RED), m.b(x, y-1.95, z_, 1.3, .25, 1.3, RED)) if i % 4 == 2 else m.b(x, y-1.2, z_, .9, 1.1, .08, (RED, GOLD, 0x2D7B5E, PINK, 0xF1EBDC)[i % 5])
        for i in range(6): z = -34+i*25; m.b(16.4, 0, z, 1.6, 1, 6, 0x5E9440); [m.bc(16.2+r.uniform(-.7, .3), 1.2, z+r.uniform(-2.8, 2.8), .6, .5, .6, (PINK, 0xF3C030, 0xE8541E, 0xE6DCD0)[j % 4], (20*j, 30*j, 0)) for j in range(12)]
        for z in (-32, 34, 70, 100): m.pot(-15.6, z, 1.2, 0, 0x2E7A80); lotus(m, -15.6, z, 3.4, 1); lotus(m, -15.1, z+.5, 2.8, .8, 0xFFF4F6)
        n = len(m); place(m, a13, -31, 34, 180, 1.05, -2+.1, 0, lambda c: not (c[1] < -.4) and not (c[0] > 5.2 and c[1] < 1)); place(m, a15, -27, -6, 20, 1, -1.5, 2, lambda c: c[1] > -1); rowboat(m, -40, 8, 160, y=-2); rowboat(m, -25, 62, 10, 0x6A4226, -2); [small.duck(m, -22-i*1.7, 16+i*1.2, 60) for i in range(0)]
        with m.at(0, -2, 0): [(padl(m, x, z, d), i % 3 == 0 and lotus(m, x, z, 1.8, 1)) for i, (x, z, d) in enumerate((r.uniform(-34, -20), r.uniform(-34, 24), r.uniform(1.6, 3)) for _ in range(26))]; egret(m, -21, 10, 40, 0, 1.1); [small.duck(m, -31+(i % 2)*2.6, -22+i*3.4, 50+10*i, 0xDCD8CC) for i in range(4)]
        [act(m, x, .1, z, a, k, **(RUN(i) if i % 2 else {}), **P_(i), **({'hat': 0xD0B070} if i % 3 == 0 else {})) for i, (x, z, a, k) in enumerate(((5.6, -20, -100, 1), (-6, -8, 90, 1), (6.4, 0, -90, 1), (-2.4, 20, 170, 1), (0, 21, 185, .72), (5, 30, -90, 1), (-5, 62, 10, 1), (3, 58, 190, 1), (6.6, 47, -80, .72), (1.4, 76, 0, 1), (-7, 3, 100, .72)))]; small.dog(m, 3.4, -25, 200, 0xE8DCC8); small.cat(m, -9.6, 0, -24, -60); small.hen(m, 7.4, -31, 60)
        place(m, small.s9, -3.4, -14, 200, .95); place(m, B.p14, -5, 34, 8, .55); [m.palm(-15.4, z, 1.7) for z in (18, 46, 86)]; [m.b(20, 5.2, z, .2, 2.4, 1.6, c) for z, c in ()]
    if night:
        [sky(m, r.uniform(-60, 40), r.uniform(18, 52), r.uniform(40, 150), r.uniform(.9, 1.7)) for _ in range(34)]; E['pl'] = [[x, y, z, 0xFFA850, p, 34] for x, y, z, p in ((9, 7, -14, 260), (-9, 7, 4, 260), (0, 10, 2, 320), (9, 7, 22, 260), (0, 10, 38, 340), (-9, 7, 40, 260), (0, 10, 78, 340), (12, 6, -4, 160), (12, 6, 50, 200))]
        E.update(sun=[-50, 60, -40], sc=0x8AA0E0, si=1.2, amb=[0x5A6AA8, 0x3A2A2A, 1.7], fog=[0x3A3A62, 60, 260], sky=[0x0E1430, 0x6A4A6E], stars=1)
    else: E.update(sun=[-50, 70, -50], sc=0xFFEBC4, si=3.6, amb=[0xDCE8FF, 0x8A7A5A, 1.6], fog=[0xE8E6D8, 90, 330], sky=[0x6FB0E4, 0xE8EEE8])
    dust(E, [(r.uniform(-30, 20), r.uniform(2, 8), r.uniform(60, 150), r.uniform(20, 40)) for _ in range(12)], 0xFFF0D8 if not night else 0x8A7AA0, .06); E.update(cam=[3.5, 10.5, -52], at=[-6, 6.5, 14], fov=56, roll=0); print('ถนน', full, night, len(m)); return m, E
if __name__ == '__main__': dump(list(items()), sys.argv[1]); dump([street(0), street(1), street(1, 1)], sys.argv[2])
