"""ต้นไม้ ถนน สะพาน ของตกแต่งเมือง แบบบล็อก (ภาพให้เลือก ยังไม่อยู่ในเกม)   python block.py [trees|roads|bridges|props] [t yaw]"""
import os, sys, math, random
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', 'world_models'))
from k3 import *
BARK, MOSS, LAT, SAND, BAM = 0x6A4A32, 0x6E8F3E, 0xA5573A, 0xD9C08E, 0xB9A04E
def ang(i, n, o=0): a = 2*math.pi*(i+o)/n; return math.cos(a), math.sin(a)
def leaves(m, x, y, z, R, H, c, n=26, s=3.4, seed=0, hang=0, fl=None, nf=0):
    """พุ่มใบ: ก้อนเล็กเรียงบนผิวทรงโดม บนสว่างล่างเข้ม"""
    r = random.Random(seed); m.b(x, y-H*.25, z, R*1.25, H*.85, R*1.25, c, (0, 45, 0), .78)
    for i in range(n):
        t = 1-(i+.5)/n*1.35; q = math.sqrt(max(0, 1-t*t)); a = i*2.39996; k = s*r.uniform(.8, 1.25); px, pz = x+math.cos(a)*q*R, z+math.sin(a)*q*R; py = y+t*H
        m.bc(px, py, pz, k, k*.8, k, c, (r.uniform(-14, 14), r.uniform(0, 90), r.uniform(-14, 14)), .86+.22*max(0, t)+r.uniform(-.05, .07))
        if hang and t < .1: m.b(px, py-hang, pz, .5, hang, .5, c, f=.8)
    for i in range(nf):
        t = r.uniform(-.2, 1); q = math.sqrt(1-t*t); a = r.uniform(0, 6.28); m.bc(x+math.cos(a)*q*R*1.17, y+t*H*1.15, z+math.sin(a)*q*R*1.17, 1.1, 1.1, 1.1, fl, (r.uniform(0, 90), r.uniform(0, 90), 0), r.uniform(.92, 1.1))
def trunk(m, P, W, c=BARK, roots=6, rr=3.6, rh=2.6):
    m.path(P, W, c)
    for i in range(roots): u, w = ang(i, roots, .3); m.bar((P[0][0]+u*W[0]*.3, rh, P[0][2]+w*W[0]*.3), (P[0][0]+u*rr, -.1, P[0][2]+w*rr), W[0]*.38, W[0]*.42, c, .9+.08*(i % 2))
def grass(m, W, D, n=26, seed=0, avoid=0, fl=None, y=0):
    r = random.Random(seed)
    for i in range(n):
        x, z = r.uniform(-W/2+1, W/2-1), r.uniform(-D/2+1, D/2-1)
        if math.hypot(x, z) < avoid: continue
        for k in range(3): m.b(x+(k-1)*.32, y, z+r.uniform(-.3, .3), .22, r.uniform(.8, 1.7), .22, 0x6F9E44, (r.uniform(-12, 12), 0, (k-1)*-12), r.uniform(.85, 1.15))
        if fl and i % 3 == 0: m.bc(x, y+1.5, z, .6, .4, .6, fl[i % len(fl)], (0, 45, 0))
def fallen(m, R, c, n=30, seed=1):
    r = random.Random(seed)
    for i in range(n): a, q = r.uniform(0, 6.28), R*math.sqrt(r.random()); m.b(math.cos(a)*q, 0, math.sin(a)*q, .8, .08, .6, c, (0, r.uniform(0, 90), 0), r.uniform(.9, 1.1))
def rock(m, x, z, k=1, c=STONE): m.b(x, -.3, z, 2.6*k, 1.7*k, 2*k, c, (6, 25, 8)); m.b(x+1.3*k, -.3, z+.6*k, 1.5*k, 1.1*k, 1.4*k, c, (0, 60, -8), .88)
def lamp(m, x, z, h=7, y=0):
    m.b(x, y, z, .5, h, .5, DARK); m.b(x, y, z, 1.1, .6, 1.1, STONE); m.b(x, y+h, z, 1.5, .25, 1.5, DARK); m.b(x, y+h+.25, z, 1.05, 1.4, 1.05, 0xFFC458)
    for a in (-1, 1): [m.b(x+a*.55, y+h+.25, z+b*.55, .16, 1.4, .16, DARK) for b in (-1, 1)]
    m.b(x, y+h+1.65, z, 1.9, .3, 1.9, CLAY); m.b(x, y+h+1.95, z, 1.2, .3, 1.2, CLAY, f=.9); m.b(x, y+h+2.25, z, .4, .5, .4, GOLD)
def rail(m, x0, x1, z, y=0, h=2.6, c=WOOD, gap=2.4, f=None):
    """ราวตามแกน x   f(x)=ความสูงพื้น"""
    f = f or (lambda x: y); n = max(1, round((x1-x0)/gap))
    for i in range(n+1): x = x0+(x1-x0)*i/n; m.b(x, f(x)-.1, z, .45, h+.3, .45, c); m.b(x, f(x)+h+.2, z, .6, .3, .6, c, f=1.15)
    for i in range(n):
        a, b = x0+(x1-x0)*i/n, x0+(x1-x0)*(i+1)/n; m.bar((a, f(a)+h, z), (b, f(b)+h, z), .4, .35, c, 1.1, .1); m.bar((a, f(a)+h*.5, z), (b, f(b)+h*.5, z), .25, .25, c, .95)
# ---------------- ต้นไม้ ----------------
def t1():   # โพธิ์
    m = M(); m.land(44, 40); C = 0x5E9440
    for i in range(12): u, w = ang(i, 12); m.b(u*8.6, 0, w*8.6, 4.9, 1.7, 1.3, BRICK, (0, -math.degrees(math.atan2(w, u))+90, 0), .94+.08*(i % 2)); m.b(u*8.6, 1.7, w*8.6, 5, .35, 1.8, SAND, (0, -math.degrees(math.atan2(w, u))+90, 0))
    m.cy(0, 0, 0, 16.4, 1.3, 0x8A6A48); trunk(m, [(0, 1, 0), (.4, 6, .2), (0, 12, 0)], (4.4, 3.8), 0x8A7058, 9, 5.6, 5)
    for a, b, x, y, z in ((0, 9, -8, 16, 2), (0, 9, 8, 16.5, -1), (0, 11, 1, 19, 6), (0, 11, -1, 19, -7)): m.path([(a, b, 0), (x*.5, y-3.5, z*.5), (x, y, z)], (1.7, 1.2), 0x8A7058)
    for y, c in ((4.2, 0xE8B22E), (5.5, 0xC4312B), (6.8, 0xF1EBDC)): m.b(.3, y, .1, 5, 1, 5, c, (0, 22, 0)); m.b(1.6, y-1.7, -2.6, .8, 2, .3, c, (0, 0, 6))
    for i, (x, y, z, R) in enumerate(((-8.5, 17, 2, 6), (8.5, 17.5, -1, 6), (1, 20, 6.5, 6), (-1, 20, -7, 6), (0, 24, 0, 7))): leaves(m, x, y, z, R, R*.62, C, 24, 3.6, i)
    for x in (-3, 0, 3): m.b(x, 1.7, -7.2, .9, .5, .9, GOLD); [m.b(x+d, 2.2, -7.2, .1, 1.5, .1, 0xC4312B) for d in (-.2, 0, .2)]
    m.b(0, 0, -11.5, 6, .6, 3, STONE); m.b(0, .6, -10.3, 6, .6, 1.6, STONE); grass(m, 44, 40, 34, 1, 12); m.man(-5, -14, 0, 180, 0x2D3F6B, 0xF1EBDC); return m
def t2():   # ไทร
    m = M(); m.land(46, 40); C = 0x4B7F3A; K = 0x7A6650; trunk(m, [(0, 0, 0), (-.6, 5, 0), (0, 10, 0)], (5.6, 5), K, 11, 7.5, 4.6); r = random.Random(3)
    for i in range(9): u, w = ang(i, 9); m.bar((u*2.4, 0, w*2.4), (u*1.4, 10, w*1.4), .9, .9, K, .85+.05*(i % 4))
    P = [(-11, 14, 1), (11, 14, 0), (0, 15, 9), (1, 15, -9), (0, 18, 0)]
    for i, (x, y, z) in enumerate(P): m.path([(0, 8, 0), (x*.6, y-2, z*.6), (x, y, z)], (2, 1.4), K); leaves(m, x, y+1.5, z, 6.6, 3.6, C, 24, 3.8, i+9, hang=0)
    for i in range(30): u, w = ang(i, 30); q = r.uniform(6, 14); L = r.uniform(5, 13.5); thick = i % 6 == 0; m.b(u*q, 0 if thick else 13.5-L, w*q*.8, .7 if thick else .25, 13.5 if thick else L, .7 if thick else .25, K, f=r.uniform(.8, 1.1))
    m.b(-6, 0, -10, 3, .5, 2.4, WOOD); m.b(-6, .5, -10, 2.2, 2, 1.8, RED); m.roof(-6, 2.5, -10, 3.6, 3, 1.5, CLAY, GOLD, RED, .3); [m.b(-6+d, .5, -12, .5, 1, .5, GOLD) for d in (-1, 1)]; rock(m, 13, -11, 1.4); grass(m, 46, 40, 30, 2, 9); return m
def t3():   # ตาล
    m = M(); m.land(44, 38); r = random.Random(5); m.b(-12, -.05, -8, 19, .3, 17, 0x6FA8A0)
    for i in range(9):
        for j in range(8): m.b(-20+i*2, .1, -15.4+j*2.1, .5, 1.7+.4*((i+j) % 2), .5, 0x9CBF4A)
    m.b(-12, 0, .8, 20, .8, 1.2, 0x8A6A44); m.b(-2, 0, -8, 1.2, .8, 18, 0x8A6A44)
    for x, z, h, s in ((6, 2, 21, 1), (13, 8, 17, 2), (-7, 9, 25, 3)):
        for i in range(int(h/1.2)): m.cy(x, i*1.2, z, 2.2-.7*i/(h/1.2)+(.8 if i == 0 else 0), 1.2, 0x5E5248, .9+.16*(i % 2))
        for i in range(17):
            t = r.uniform(-.35, 1); q = math.sqrt(1-t*t); a = i*2.4; u, w = math.cos(a)*q, math.sin(a)*q; e = (x+u*3.2, h+.6+t*3.2, z+w*3.2); m.bar((x, h, z), e, .3, .3, 0x8A9A4A); R = rot(0, -math.degrees(a)+90, 0)@rot(math.degrees(math.asin(-t)), 0, 0)
            for g in range(5): d = R@V((g-2)*.62, 0, 1.6-abs(g-2)*.22); m.p('b', (e[0]+d[0], e[1]+d[1], e[2]+d[2]), (.62, .16, 3-abs(g-2)*.45), 0x6E9E48 if t > -.1 else 0xA99556, R@rot(0, (g-2)*17, 0), .88+.06*(g % 2)+.1*max(0, t))
        for i in range(6): u, w = ang(i, 6); m.ball(x+u*1.4, h-.7, z+w*1.4, 1.35, 0x3E2A2A)
    grass(m, 40, 34, 24, 3); return m
def t4():   # ราชพฤกษ์
    m = M(); m.land(40, 36); trunk(m, [(0, 0, 0), (.6, 5, 0), (0, 9, 0)], (1.9, 1.5), 0x9A8468, 6, 2.6, 1.6); C = 0x7FA83E
    for i, (x, y, z, R) in enumerate(((-6, 13, 1, 4.6), (6, 13.5, -1, 4.8), (0, 14, 6, 4.4), (0, 14, -6, 4.4), (0, 17.5, 0, 5.4))):
        m.path([(0, 7.5, 0), (x*.6, y-2, z*.6), (x, y, z)], (.9, .7), 0x9A8468); leaves(m, x, y, z, R, R*.6, C, 14, 2.8, i); r = random.Random(i)
        for k in range(15):
            u, w = ang(k, 15, i*.3); q = R*r.uniform(.75, 1.25); L = r.randint(3, 6)
            for j in range(L): m.b(x+u*q, y-.4-j*.85, z+w*q, 1.15-.13*j, .8, 1.15-.13*j, 0xF6C62E, (0, k*20+j*30, 0), 1.06-.03*j)
    fallen(m, 11, 0xF3C030, 46); grass(m, 40, 36, 26, 5, 4); m.b(8, 1.2, -9, 6, .4, 1.8, TEAK); [m.b(8+d, 0, -9, .5, 1.2, 1.4, WOOD) for d in (-2.3, 2.3)]; return m
def t5():   # ทองกวาว
    m = M(); m.land(40, 36); K = 0x6E5A4A; trunk(m, [(0, 0, 0), (1.4, 4.5, 0), (-.4, 8.5, .4)], (2.4, 1.9), K, 7, 3.2, 2); r = random.Random(8)
    for i, (x, y, z) in enumerate(((-8, 13, 1), (8, 12.5, 2), (-3, 17, -3), (4, 17.5, 1), (0, 14, -8), (1, 14, 8))):
        m.path([(-.2, 8, .2), (x*.45+r.uniform(-1, 1), 10.5, z*.5), (x*.8, y-1.4, z*.7), (x, y, z)], (1.2, .9, .6), K)
        for k in range(17): a = k*2.4; q = 3.7*math.sqrt((k+.5)/17); h = r.uniform(-.8, 1.3)-q*.18; s = r.uniform(1.5, 2.4); m.bc(x+math.cos(a)*q, y+h+.6, z+math.sin(a)*q, s, s*.65, s, (0xE8541E, 0xF2701E, 0xD63E1C)[k % 3], (r.uniform(-20, 20), r.uniform(0, 90), 0)); (k % 6 == 0) and m.bc(x+math.cos(a)*q, y+h-.5, z+math.sin(a)*q, 1.5, .4, 1.5, 0x7C9A40, (0, 30, 12))
    fallen(m, 12, 0xE8541E, 50, 4); grass(m, 40, 36, 28, 6, 4); rock(m, -11, -9, 1.3); rock(m, 12, 9, 1); return m
def t6():   # ลีลาวดี
    m = M(); m.land(40, 34, 0xCDBB94); K = 0xA39A88; m.cy(0, 0, 0, 13, .9, STONE); m.cy(0, .9, 0, 11.6, .1, GRASS); m.path([(0, .5, 0), (.4, 4.5, 0)], (2,), K); r = random.Random(2)
    T = [((.4, 4.4, 0), (-3.4, 7.2, .8)), ((.4, 4.4, 0), (4, 7, -.6)), ((.4, 4.4, 0), (.4, 7.6, 3.2)), ((.4, 4.4, 0), (.2, 7.4, -3.4))]
    for i, (a, b) in enumerate(T):
        m.bar(a, b, 1.25, 1.25, K, over=.4)
        for k in (-1, 0, 1):
            d = V(b[0]*.75, 0, b[2]*.75); s = V(-d[2], 0, d[0])*.75*k; e = V(*b)+d*.8+s+V(0, 2.7+(k == 0)*.8, 0); m.bar(b, e, .8, .8, K, .95, .2)
            for g in range(8): u, w = ang(g, 8); m.bar(e+V(u*.3, 0, w*.3), e+V(u*2.6, .5-.5*(g % 2), w*2.6), .95, .16, 0x5C9440, .9+.09*(g % 3))
            for g in range(5): u, w = ang(g, 5); p = e+V(u*.8, .75, w*.8); m.bc(*p, 1, .3, 1, 0xFFFDF2, (0, g*40, 0)); m.bc(p[0], p[1]+.2, p[2], .38, .2, .38, 0xF5C542)
    fallen(m, 11, 0xFFFDF2, 34, 9)
    for x in range(-18, 19, 4): m.b(x, 0, 15, 3.7, 3.4, 1.4, WHITE, f=.97); m.b(x, 3.4, 15, 4, .5, 2, CLAY); m.b(x-2, 0, 15, .9, 4.6, 1.8, WHITE)
    m.pot(-12, -9, 1.5); [m.b(-12+u, 2.6, -9+w, .4, 2, .4, LEAF, (0, 0, -u*30)) for u, w in ((-.4, 0), (.4, .2), (0, -.4))]; return m
def t7():   # ไผ่
    m = M(); m.land(40, 34); r = random.Random(4)
    for i in range(30):
        a, q = i*2.4, 3.9*math.sqrt(i/30); x, z = math.cos(a)*q, math.sin(a)*q; h = r.uniform(14, 23); lx, lz = x*r.uniform(1.3, 2.2), z*r.uniform(1.3, 2.2); f = r.uniform(.85, 1.15); P = [(x+lx*t*t, h*t, z+lz*t*t) for t in (0, .33, .66, 1)]
        m.path(P, (.75, .65, .5), (0x7FA03E, 0xA9A548)[i % 4 == 0], (f, f*.95), rod=True)
        for j in range(1, 7): t = j/7; m.cy(x+lx*t*t, h*t, z+lz*t*t, .95, .22, 0xD5CF88)
        for j in range(8): t = .5+.5*j/8; p = (x+lx*t*t, h*t, z+lz*t*t); u, w = ang(j, 8, r.random()); L = r.uniform(1.8, 3.2); m.bar(p, (p[0]+u*L, p[1]-r.uniform(.2, 1.3), p[2]+w*L), .8, .14, 0x7FB044, r.uniform(.85, 1.15))
    for i in range(6): u, w = ang(i, 6, .2); m.b(u*6.4, 0, w*6.4, .9, 1.9, .9, 0x8A6A44); m.b(u*6.4, 1.9, w*6.4, .5, .8, .5, 0xB99A5B)
    [m.rod((8, .5+(k > 2)*.8, -8+(k % 3)*.9+(k > 2)*.4), (17, .5+(k > 2)*.8, -8+(k % 3)*.9+(k > 2)*.4), .8, BAM, .95+.05*(k % 2)) for k in range(5)]; fallen(m, 14, 0xC8B45C, 40); grass(m, 40, 34, 18, 9, 8); return m
def t8():   # มะขาม
    m = M(); m.land(48, 38); K = 0x5E4A3A; trunk(m, [(0, 0, 0), (-.6, 4, 0), (.2, 7.5, 0)], (3.6, 3), K, 8, 4.8, 2.8); C = 0x6E9A48
    for i, (x, y, z, R) in enumerate(((-12, 12.5, 0, 6), (12, 12.5, 1, 6), (-5.5, 15.5, 5, 6), (6, 15.5, -5, 6), (-3, 13, -8, 5.4), (4, 13, 8, 5.4), (0, 17.5, 0, 6.6))): m.path([(0, 6.5, 0), (x*.5, y-3, z*.5), (x, y-.6, z)], (1.7, 1.1), K); leaves(m, x, y, z, R, 2.5, C, 20, 3, i+30)
    m.b(-8, 2, -5, 9, .5, 5, BAM); [m.b(-8+a*4, 0, -5+b*2, .6, 2, .6, WOOD) for a in (-1, 1) for b in (-1, 1)]; [m.b(-12+i*1.1, 2.5, -5, .95, .1, 5, BAM, f=.9+.15*(i % 2)) for i in range(8)]; m.pot(-5, -5, .8, 2.6); m.man(-9.5, -9, 0, 20, 0x7E1F1A, 0xD9C08E); m.pot(9, -8, 1.7); m.pot(12, -7, 1.3, c=0x8A4A30); grass(m, 48, 38, 30, 12, 7); return m
# ---------------- ถนน: ยาวตามแกน x ----------------
def base(W=44, D=34): m = M(); m.land(W, D); return m
def verge(m, w, seed=0, n=30, fl=(0xF3C030, 0xF1EBDC, 0xE07A9A)):
    r = random.Random(seed)
    for i in range(n):
        x = r.uniform(-20.5, 20.5); q = r.choice((-1, 1)); z = q*(w+r.uniform(.5, 1)**2*(16-w)*.96)
        for k in range(3): m.b(x+(k-1)*.32, 0, z, .24, r.uniform(.8, 1.8), .24, 0x6F9E44, (0, 0, (k-1)*-14), r.uniform(.85, 1.15))
        if i % 3 == 0: m.bc(x, 1.7, z, .6, .4, .6, fl[i//3 % 3], (0, 45, 0))
def bricks(m, w, c=BRICK, seed=0, y=.25, herring=True):
    r = random.Random(seed); m.b(0, 0, 0, 44, y, w*2, 0x6E4A36)
    if herring:
        a = 1.25; s2 = math.sqrt(.5); done = set()
        for i in range(-40, 41):
            for j in range(-14, 15):
                for q in (0, 1):
                    gx, gz = (i+4*j+1., i+.5) if q == 0 else (i+4*j-.5, i+1.)
                    x, z = (gx-gz)*s2*a, (gx+gz)*s2*a
                    if abs(x) < 21.3 and abs(z) < w-.9: m.b(x, y-.05, z, (2 if q == 0 else 1)*a-.12, .2+r.uniform(0, .08), (1 if q == 0 else 2)*a-.12, c, (0, -45, 0), r.uniform(.84, 1.14))
    else:
        for j in range(int(w*2/1.2)):
            for i in range(19): x = -21.4+i*2.4+(j % 2)*1.2; x < 21.2 and m.b(x, y-.05, -w+.6+j*1.2, 2.26, .2+r.uniform(0, .08), 1.06, c, f=r.uniform(.84, 1.14))
def curb(m, w, c=STONE, h=.8, t=1.1, L=3.6):
    for q in (-1, 1): [m.b(-20.2+i*L, 0, q*w, L-.14, h+.1*(i % 3 == 1), t, c, f=.94+.06*(i % 3)) for i in range(int(44/L))]
def r1():
    m = base(); bricks(m, 7.5); curb(m, 7.6); verge(m, 8.6, 1); [lamp(m, x, q*10, 6.6) for x, q in ((-12, 1), (8, 1), (-2, -1))]; m.man(3, -1, .4, 110, 0x2D3F6B, 0xF1EBDC, 0xD0B070); return m
def r2():
    m = base(); bricks(m, 7.2, 0xB8694A, 2, herring=False); r = random.Random(3)
    for i in range(12): [m.b(-20+i*3.6, 0, q*7.4, 1.05, .7, 1.05, BRICK, (0, 45, 0), .9+.1*(i % 2)) for q in (-1, 1)]; [m.b(-18.2+i*3.6, 0, q*7.4, 2.3, .55, .9, WHITE) for q in (-1, 1) if i < 11]
    for i in range(8): x, z = r.uniform(-19, 19), r.uniform(-6, 6); m.b(x, .3, z, 2, .14, 1.4, MOSS, (0, r.uniform(0, 90), 0))
    m.tree(-13, 12, .9); m.tree(12, 12, 1); [m.pot(x, -10, 1.3) for x in (-14, 0, 14)]; [m.ball(x, 3.6, -10, 2.6, LEAF) for x in (-14, 0, 14)]; [m.bc(x+a, 4.5, -10+b, .6, .5, .6, 0xE07A9A) for x in (-14, 0, 14) for a, b in ((-.7, -.6), (.6, -.8), (0, .3))]; verge(m, 8.6, 2, 24); return m
def r3():
    m = base(); r = random.Random(6); D = 0xB08254; m.b(0, 0, 0, 44, .22, 15, D)
    for i in range(24): x = r.uniform(-21, 21); q = r.choice((-1, 1)); m.b(x, 0, q*7.4, r.uniform(2, 4), .2, r.uniform(1, 2.6), D, (0, r.uniform(-20, 20), 0), r.uniform(.94, 1.04))
    for z in (-3, 2.6): [m.b(-20+i*4, .2, z+.25*math.sin(i*.8), 4.2, .06, 1, 0x7E5836, (0, r.uniform(-4, 4), 0), .96+.06*(i % 2)) for i in range(11)]
    for i in range(40): m.b(r.uniform(-21, 21), .15, r.uniform(-7, 7), r.uniform(.4, 1), .35, r.uniform(.4, .8), 0x9A8468, (0, r.uniform(0, 90), 0), r.uniform(.85, 1.15))
    [m.b(-20+i*2.8+r.uniform(-.6, .6), .2, -.2+r.uniform(-.4, .4), 1.1, .5, .4, 0x86A84A, (0, 30*i, 0)) for i in range(15)]; m.b(8, .22, -.4, 5, .05, 2.6, 0x7FB4AE); m.b(6.6, .22, -.8, 3, .05, 2, 0x7FB4AE)
    for q in (9.6, -9.6):
        for i in range(12): m.rod((-20+i*3.6, 0, q), (-20+i*3.6, 3, q), .5, BAM, .9)
        [m.rod((-21, y, q), (21, y, q), .35, BAM) for y in (1.2, 2.4)]
    verge(m, 10.4, 3, 34); return m
def r4():
    m = base(); r = random.Random(7); m.b(0, 0, 0, 44, .2, 16, 0x6A4030)
    z = -7.8
    while z < 7:
        d = r.uniform(2.2, 3); x = -21.8
        while x < 20.5: w = min(r.uniform(2.6, 5), 21.8-x); m.b(x+w/2, .1, z+d/2, w-.2, .4+r.uniform(0, .16), min(d, 7.9-z)-.2, LAT, f=r.uniform(.82, 1.14)); [m.b(x+r.uniform(.4, max(.5, w-.5)), .52, z+r.uniform(.5, d-.4), .28, .08, .28, 0x6A3422) for _ in range(3)]; x += w
        z += d
    for i in range(14): m.b(r.uniform(-20, 20), .3, r.uniform(-7.4, 7.4), 1.2, .32, .7, MOSS, (0, r.uniform(0, 90), 0))
    for x in (-15, -5, 5, 15): [(m.b(x, 0, q*10, 1.7, 1, 1.7, LAT, f=.85), m.b(x, 1, q*10, 1.1, 3.4, 1.1, LAT), m.b(x, 4.4, q*10, 1.6, .5, 1.6, LAT, f=1.1), m.b(x, 4.9, q*10, 1, 1.1, 1, LAT, (0, 45, 0)), m.b(x, 6, q*10, .5, .5, .5, LAT)) for q in (-1, 1)]
    verge(m, 8.6, 4); return m
def r5():
    m = M(); m.sea(44, 34, seed=2, n=12); m.b(0, -2, 13, 44, 2.6, 8, 0x8A6A48); m.b(0, .6, 13, 44, .3, 8, GRASS); r = random.Random(8)
    for i in range(27): m.b(-21.2+i*1.62, 1.6, 0, 1.5, .4, 11+r.uniform(-.7, .7), (TEAK, WOOD, 0x9A6A40)[i % 3], f=r.uniform(.88, 1.12))
    [m.b(x, -1, z, .9, 3 if z > 0 else 5.4, .9, DARK) for x in range(-20, 21, 8) for z in (-4.8, 4.8)]; [m.bar((-21, 1.4, z), (21, 1.4, z), .5, .5, WOOD, .9) for z in (-4, 4)]
    for x in range(-20, 20, 8): m.path([(x, 3.9, -4.8), (x+4, 3.1, -4.8), (x+8, 3.9, -4.8)], (.3, .3), ROPE, rod=True)
    for x, z in ((-14, -10), (-9, -12.5), (4, -11), (10, -13), (16, -9.5)): m.cy(x, 0, z, 3, .14, 0x5E9A4A); m.cy(x+1.9, 0, z+1.3, 2.1, .14, 0x6EA852); m.b(x, .1, z, .2, 1.4, .2, LEAF); [m.bc(x+.45*u, 1.8, z+.45*w, .7, .8, .3, 0xE888A8, (20, 0, 0)) for u, w in (ang(k, 4) for k in range(4))]
    lamp(m, -16, 4.4, 6, 2); lamp(m, 8, 4.4, 6, 2); m.pot(14, 2.6, 1.2, 2); m.b(1, 2, 3.4, 3, 1.6, 2, 0x9A6A3C); m.man(-5, 0, 2, 200, 0x7E1F1A, 0xD9C08E); [m.b(-20+i*3+r.uniform(-1, 1), .9, 11+r.uniform(-1, 4), .3, 1.6, .3, 0x6F9E44) for i in range(14)]; return m
def r6():
    m = M(); m.land(44, 34, 0xDCCDA6); r = random.Random(9)
    for i in range(11):
        for j in range(3): e = j != 1; m.b(-20+i*4, 0, (j-1)*4.6, 3.8, .4, 4.4, 0xC9BEA6 if e else 0xB9705A, f=.95+.07*((i+j) % 2)); e or m.b(-20+i*4, .4, 0, 1.6, .06, 1.6, 0xE4D9BE, (0, 45, 0))
    for q in (-1, 1):
        for i in range(9): m.b(-20+i*5, 0, q*10, 1.2, 3.2, 1.2, WHITE); m.b(-20+i*5, 3.2, q*10, 1.5, .35, 1.5, CLAY); m.b(-20+i*5, 3.5, q*10, .7, .8, .7, WHITE, (0, 45, 0)); i < 8 and (m.b(-17.5+i*5, 0, q*10, 3.9, 2, .8, WHITE, f=.97), m.b(-17.5+i*5, 2, q*10, 3.9, .3, 1.2, CLAY), [m.b(-18.6+i*5+k*1.1, .7, q*10-.45, .45, .8, .1, 0x8A7A60) for k in range(3)])
    for x in (-12, 0, 12): m.b(x, 0, 13.6, 3.4, 1, 2.4, STONE); m.ball(x, 2.6, 13.6, 3.6, LEAF); m.ball(x, 4.6, 13.6, 2.4, LEAF, 1.08)
    for i in range(50): m.b(r.uniform(-21, 21), 0, r.choice((-1, 1))*r.uniform(7.2, 9), .5, .15, .4, 0xB9A982, (0, r.uniform(0, 90), 0))
    m.man(-4, 0, .4, 90, 0xE08A2A, 0xE08A2A); return m
def r7():
    m = base(50, 40); bricks(m, 8.4, 0xB0603F, 5); curb(m, 8.6, WHITE, 1, 1)
    for q in (-1, 1):
        m.b(0, -.05, q*11, 44, .2, 2.6, 0x5FA6A2); [m.b(0, 0, q*(11+k*1.7), 44, .6, .8, BRICK, f=.88) for k in (-1, 1)]; [m.b(x, .5, q*11, 3.4, .3, 4.4, TEAK) for x in (-13, 5)]
        for x in (-18, -4, 14): m.b(x, 0, q*15.6, 1.1, 5, 1.1, WOOD); leaves(m, x, 8, q*15.6, 3.1, 2.7, LEAF, 13, 2.5, x)
        for x in (-11, 9): m.b(x, 0, q*14.2, .5, 11, .5, RED); m.b(x, 11, q*14.2, .8, .6, .8, GOLD); [m.b(x+.8+.9*k, 6.6+.3*k, q*14.2, .95, 4-.6*k, .16, (RED, GOLD, RED)[k]) for k in range(3)]
    m.man(-7, 2, .4, 100, 0x7E1F1A, 0xC9793A, 0xD0B070); m.man(7, -2, .4, -80, 0x1F4C7E, 0xF1EBDC); return m
def r8():
    m = base(); r = random.Random(10)
    for i in range(13): x = -20+i*3.35; z = 2.4*math.sin(i*.6); m.b(x, 0, z, r.uniform(2.6, 3.4), .45, r.uniform(3, 4.4), STONE, (0, r.uniform(-20, 20), 0), r.uniform(.88, 1.08)); m.b(x, 0, z+2.7, 1.2, .3, 1, STONE, (0, r.uniform(0, 60), 0), .85); i % 3 == 0 and m.b(x+.5, .4, z-1, 1.4, .12, 1, MOSS)
    m.tree(-14, 11, 1.1); m.palm(13, 11, 1.1); rock(m, -9, -9, 1.5); rock(m, 15, -8, 1.1); m.b(4, 0, 9, .6, 4.6, .6, WOOD); m.b(5, 3.4, 9, 4, 1.2, .4, TEAK, (0, 0, 4)); m.b(3.2, 2, 9, 3.4, 1.1, .4, TEAK, (0, 0, -5)); verge(m, 5.4, 5, 56); return m
# ---------------- สะพาน: ยาวตามแกน x ----------------
def water(m, W=56, D=30, bank=11, brickbank=True):
    m.sea(W-bank*2+4, D-.6, -2, seed=W, n=10); r = random.Random(3)
    for q in (-1, 1):
        x = q*(W/2-bank/2); m.b(x, -4, 0, bank, 4, D, 0x8A6A48); m.b(x, -.02, 0, bank, .3, D, GRASS)
        if brickbank: [m.b(q*(W/2-bank), -4, -D/2+1.5+i*3, 1.2, 4.6, 2.9, BRICK, f=.92+.08*(i % 2)) for i in range(D//3)]
        [m.b(x+r.uniform(-4, 4), .2, r.choice((-1, 1))*r.uniform(8, 14), .3, r.uniform(1, 1.8), .3, 0x6F9E44, (0, 0, r.uniform(-15, 15))) for _ in range(14)]
def deck(m, x0, x1, w, f, c, step=1.2, t=.5, cs=(1, .92, 1.07)):
    n = round((x1-x0)/step)
    for i in range(n): x = x0+(x1-x0)*(i+.5)/n; d = (x1-x0)/n/2; m.bar((x-d+.05, f(x-d), 0), (x+d-.05, f(x+d), 0), w, t, c, cs[i % len(cs)])
def b1():   # อิฐโค้งแหลม
    m = M(); water(m); H = lambda x: 6.6*(.5+.5*math.cos(math.pi*max(-1, min(1, x/22))))+.4
    for i in range(44):
        x = -21.5+i; y = H(x); o = -4
        for c in (-9, 0, 9):
            R = 5 if c == 0 else 2.9; top = 4.6 if c == 0 else 1.6; u = abs(x-c)/R
            if u < 1: o = max(o, -2+(top+2)*math.sqrt(1-u)*(1-.15*u))
        if o > y-.9: o = y-.9
        m.b(x, o, 0, 1.02, y-o, 12, BRICK, f=.95+.05*(i % 2)); o > -4 and [m.b(x, o, q*6.05, 1.02, .7, .3, SAND) for q in (-1, 1)]
        [m.b(x, y, q*5.6, 1.02, 1.9, .9, BRICK, f=1.03) for q in (-1, 1)]; [m.b(x, y+1.9, q*5.6, 1.04, .35, 1.4, SAND) for q in (-1, 1)]; m.b(x, y, 0, .9, .1, 10, 0xB8694A, f=.9+.1*(i % 2))
    for x in (-21.5, -7, 7, 21.5): [(m.b(x, H(x)-1, q*5.7, 1.8, 4.2, 1.8, BRICK), m.b(x, H(x)+3.2, q*5.7, 2.2, .4, 2.2, SAND), m.b(x, H(x)+3.6, q*5.7, 1.2, 1.2, 1.2, SAND, (0, 45, 0)), m.b(x, H(x)+4.8, q*5.7, .5, .7, .5, SAND)) for q in (-1, 1)]
    m.man(1, 0, 7, 100, 0x2D3F6B, 0xF1EBDC, 0xD0B070); return m
def arc(h, L, y=.6): return lambda x: y+h*(1-min(1, (x/L)**2))
def b2():   # ไม้โค้งราวแดง
    m = M(); water(m); f = arc(5.4, 20); deck(m, -20, 20, 9, f, TEAK)
    for q in (-1, 1):
        for i in range(16): x = -20+i*2.5; m.bar((x, f(x)-.6, q*3.9), (x+2.5, f(x+2.5)-.6, q*3.9), .8, .8, 0x7E1F1A, .95, .1)
        rail(m, -20, 20, q*4.4, h=2.6, c=0xB02A22, f=f, gap=2.5); [m.b(x, f(x)+2.8, q*4.4, .9, .5, .9, GOLD) for x in (-20, -10, 0, 10, 20)]
        [m.b(x, -4, q*3.8, 1, f(x)+3.6, 1, 0x7E1F1A) for x in (-9, 9)]
    [m.b(x, 1, 0, .7, .7, 8.4, 0x7E1F1A) for x in (-9, 9)]; [lamp(m, x, q*5.6, 5) for x in (-22.5, 22.5) for q in (-1, 1)]; return m
def b3():   # มีหลังคา
    m = M(); water(m); f = lambda x: 3.4 if abs(x) < 15 else 3.4-(abs(x)-15)*.5; deck(m, -21, 21, 11, f, TEAK)
    for x in (-14, -7, 0, 7, 14):
        for q in (-1, 1): m.b(x, -4, q*4.8, 1, 14.6, 1, 0x7E1F1A); m.b(x, 9.4, q*4.8, 1.4, .6, 1.4, GOLD); m.b(x, 3.5, q*4.8, 1.4, .8, 1.4, GOLD)
    for q in (-1, 1): rail(m, -14, 14, q*4.8, 3.4, 2.4, TEAK, 1.75); m.b(0, 10.4, q*4.8, 30, .7, .8, WOOD); m.b(0, 4.6, q*3.6, 26, .3, 1.5, TEAK)
    with m.at(0, 11, 0, 90): m.wat(0, 14, 32, 6, CLAY, 0x3E6B3A, 2)
    m.man(-3, 0, 3.6, 90, 0x7E1F1A, 0xD9C08E); return m
def b4():   # แขวนเชือกไม้ไผ่
    m = M(); water(m, brickbank=False); f = lambda x: 5-3.6*(1-(x/17)**2) if abs(x) < 17 else 5
    for q in (-1, 1): m.b(q*20, 0, 0, 7, 3, 9, 0x8A7A62, f=.95); m.b(q*20, 3, 0, 6.2, 1.8, 8, 0x8A7A62); [m.b(q*(24+k*1.2), 0, 0, 1.3, 3.8-k*1.1, 6, STONE) for k in range(3)]; [m.rod((q*17.6, 2, w*4), (q*17.6, 13, w*3.4), 1, WOOD) for w in (-1, 1)]; m.rod((q*17.6, 11.6, -4.6), (q*17.6, 11.6, 4.6), .7, WOOD); m.b(q*17.6, 10.8, -3.5, 1.4, .8, 1.4, ROPE); m.b(q*17.6, 10.8, 3.5, 1.4, .8, 1.4, ROPE)
    deck(m, -17, 17, 6, f, BAM, .95, .35, (1, .86, 1.08, .94)); g = lambda x: 5.6+5.4*(x/17)**2
    for q in (-1, 1):
        for i in range(17): x = -17+i*2; m.rod((x, g(x), q*3.4), (x+2, g(x+2), q*3.4), .4, ROPE, over=.1); m.rod((x+1, g(x+1), q*3.4), (x+1, f(x+1), q*3), .2, ROPE, .9); m.rod((x, f(x)-.2, q*2.9), (x+2, f(x+2)-.2, q*2.9), .35, ROPE, .85)
    m.palm(-24, 10, .8, .2); m.palm(23, -11, .7, .2); rock(m, -21, -9, 1.4); return m
def b5():   # ยกแบบฮอลันดา
    m = M(); water(m); 
    for q in (-1, 1): deck(m, min(q*7, q*22), max(q*7, q*22), 10, lambda x: 3.4 if abs(x) < 17 else 3.4-(abs(x)-17)*.62, 0x8A6A4A); [rail(m, min(q*8.6, q*21), max(q*8.6, q*21), w*4.7, h=2.4, c=WHITE, f=lambda x: 3.4 if abs(x) < 17 else 3.4-(abs(x)-17)*.62) for w in (-1, 1)]; [m.b(q*x, -4, w*4, 1.2, 7.2, 1.2, DARK) for x in (8, 15) for w in (-1, 1)]
    a = math.radians(28)
    for q in (-1, 1):
        [m.bar((q*(7-(i+.05)*1.1*math.cos(a)), 3.6+i*1.1*math.sin(a), 0), (q*(7-(i+.95)*1.1*math.cos(a)), 3.6+(i+.9)*1.1*math.sin(a), 0), 9, .5, TEAK, (1, .92)[i % 2]) for i in range(6)]
        for w in (-1, 1): m.b(q*8, 3, w*4.6, 1.1, 12, 1.1, 0x2F5A48); m.bar((q*13.5, 13.4, w*4.6), (q*2.6, 17.6, w*4.6), .7, .8, 0x2F5A48); m.rod((q*2.8, 17.4, w*4.6), (q*1.4, 6.6, w*4.3), .22, IRON)
        m.b(q*8, 14.4, 0, 1.2, .9, 10.2, 0x2F5A48); m.b(q*13.3, 12.4, 0, 2.4, 2, 9.6, 0x2F5A48, f=.85)
    m.p('b', (0, -.9, 0), (4, 1.2, 9), 0x8A5230); m.b(0, -.4, 1, .3, 7, .3, DARK); m.b(0, 2.4, -.4, .15, 3.6, 3, 0xF1EBDC); return m
def b6():   # นาค
    m = M(); water(m); f = arc(3.6, 20, .8); [m.b(-19.5+i, -4 if abs(abs(-19.5+i)-8) < 1.6 or abs(-19.5+i) > 14 else f(-19.5+i)-1.4, 0, 1.03, f(-19.5+i)+4 if abs(abs(-19.5+i)-8) < 1.6 or abs(-19.5+i) > 14 else 1.4, 12, 0xD8CDB0, f=.97+.04*(i % 2)) for i in range(40)]
    G = 0x2F8A6A
    for q in (-1, 1):
        for i in range(20): x = -20+i*2; m.bar((x, f(x)+2+.35*math.sin(i*1.3), q*5.3), (x+2, f(x+2)+2+.35*math.sin(i*1.3+1.3), q*5.3), 1.3, 1.3, G, 1 if i % 2 else .88, .25); m.b(x+1, f(x+1)+2.6, q*5.3, .9, .7, .3, GOLD, (0, 0, 45)); i % 2 or m.b(x+1, f(x+1)-.1, q*5.3, .8, 1.7, .9, 0xD8CDB0)
        for e in (-1, 1):
            m.path([(e*20, 2.6, q*5.3), (e*22.4, 2.4, q*5.3), (e*23.6, 5, q*5.3), (e*23.2, 7.4, q*5.3)], (1.6, 1.6, 1.4), G); 
            for k in (-2, -1, 0, 1, 2): h = 8.6-abs(k)*.9; m.bar((e*23.2, 6.4, q*5.3+k*.5), (e*23.6, h, q*5.3+k*1.05), .9, 1, G, .95); m.b(e*24.3, h-.2, q*5.3+k*1.05, 1.9, .8, .85, G); m.b(e*24.4, h-.5, q*5.3+k*1.05, 1.5, .3, .7, 0xC4312B); m.b(e*23.4, h+.6, q*5.3+k*1.05, .5, 1.5, .4, GOLD, (0, 0, e*10)); m.b(e*24.6, h+.35, q*5.3+k*1.05, .3, .3, .95, 0xFFE9A0)
    return m
def b7():   # แผงค้า
    m = M(); water(m, D=34); f = lambda x: 2.6 if abs(x) < 16 else 2.6-(abs(x)-16)*.4; deck(m, -21, 21, 17, f, TEAK); [m.b(x, -4, z, 1.1, 6.4, 1.1, DARK) for x in (-14, -5, 5, 14) for z in (-7.6, 0, 7.6)]
    Cc = (0xC4312B, 0xE8B22E, 0x2F8A8A, 0xD9702A, 0x6A4A9A, 0x5C8F43)
    for i, (x, q) in enumerate((x, q) for x in (-10.5, 0, 10.5) for q in (-1, 1)):
        with m.at(x, 2.9, q*6.2, 0 if q < 0 else 180):
            m.b(0, 0, -.4, 7.6, 2.2, 3, WOOD); m.b(0, 2.2, -.4, 8, .3, 3.4, TEAK); [m.b(a*3.7, 0, b, .4, 8.2 if b > 0 else 7, .4, BAM) for a in (-1, 1) for b in (-2, 2.2)]
            for k in range(8): m.bar((-3.9+k*1.12, 8.4, 2.8), (-3.9+k*1.12, 6.9, -3), 1.12, .25, Cc[i] if k % 2 else 0xF1E6CC)
            g = random.Random(i)
            for k in range(3): cx = -2.5+k*2.5; m.cy(cx, 2.5, -.5, 2, .5, 0xB08A4E); [m.ball(cx+.5*math.cos(j*1.26), 3.2, -.5+.5*math.sin(j*1.26), .8, (0xE8541E, 0xF3C030, 0x8AB040, 0xC4312B)[(k+i) % 4]) for j in range(5)]
    m.man(-5, 0, 2.9, 90, 0x7E1F1A, 0xD9C08E); m.man(5, 1, 2.9, -70, 0x1F4C7E, 0xE0A0A0, 0xD0B070); return m
def b8():   # ไม้หน้าประตูเมือง
    m = M(); water(m); f = lambda x: 2.4; deck(m, -21, 17, 13, f, 0x7A5230, 1.4, .8); [m.b(x, -4, z, 1.3, 6.2, 1.3, DARK) for x in (-15, -5, 5) for z in (-5.6, 5.6)]; [m.bar((x, -3, -5.6), (x, 2, 5.6), .5, .6, WOOD, .85) for x in (-15, -5, 5)]
    for q in (-1, 1): rail(m, -21, 14, q*6, 2.6, 2.8, 0x5A3820, 3.5); [(m.b(x, 2.6, q*6.4, .4, 9, .4, RED), m.b(x, 11.6, q*6.4, .7, .6, .7, GOLD), [m.b(x+.7+.9*k, 7+.3*k, q*6.4, .95, 4-.6*k, .16, (RED, GOLD, RED)[k]) for k in range(3)]) for x in (-14, 0)]
    for q in (-1, 1): m.b(20, 0, q*9.4, 7, 14, 7, BRICK); m.b(20, 14, q*9.4, 7.8, .7, 7.8, SAND); [m.b(20+a*2.9, 14.7, q*9.4+b*2.9, 1.5, 1.7, 1.5, BRICK) for a in (-1, 0, 1) for b in (-1, 0, 1) if a or b]; [m.b(20+0, 3+k*5, q*9.4-0, 7.1, .5, 7.1, BRICK, f=.85) for k in (0, 1)]
    m.b(20, 10.4, 0, 6, 3.6, 12.4, BRICK, f=1.04); m.b(20, 14, 0, 7, .6, 13, SAND); 
    with m.at(20, 14.6, 0, 90): m.b(0, 0, 0, 9, 3.4, 5, TEAK); m.thai(3.2, 13, 7, 4.6, CLAY, GOLD)
    m.b(17.4, 2.4, -4.6, .5, 7.8, 3.4, TEAK, (0, 25, 0)); m.b(17.4, 2.4, 4.6, .5, 7.8, 3.4, TEAK, (0, -25, 0)); [m.man(13, z, 2.8, 90, 0x7E1F1A, 0x9C1F1B, 0xD0B070) for z in (-4.4, 4.4)]; [m.rod((12.2, 2.8, z), (12.2, 11, z), .25, DARK) for z in (-6, 6)]; return m
# ---------------- ของตกแต่ง ----------------
def pad(W=16, D=14, c=GRASS): m = M(); m.land(W, D, c); return m
def p1():
    m = pad(14, 12); m.b(0, 0, 0, 2.4, .8, 2.4, BRICK); lamp(m, 0, 0, 7.5, .6); [m.bar((0, 5.6, 0), (q*2.6, 7, 0), .3, .3, DARK) for q in (-1, 1)]; [(m.b(q*2.6, 5, 0, .9, 1.2, .9, 0xFFC458), m.b(q*2.6, 6.2, 0, 1.3, .25, 1.3, RED), m.b(q*2.6, 4.8, 0, 1.2, .2, 1.2, RED), m.b(q*2.6, 3.9, 0, .25, .9, .25, GOLD)) for q in (-1, 1)]; grass(m, 13, 11, 12, 1, 2.5, (0xF3C030, 0xE07A9A)); return m
def p2():
    m = pad(16, 12); m.b(0, 0, 0, 3, .7, 3, BRICK); m.b(0, .7, 0, 2.2, .6, 2.2, SAND); m.b(0, 1.3, 0, .8, 14, .8, 0xB02A22); [m.b(0, y, 0, 1.1, .4, 1.1, GOLD) for y in (3, 7, 11, 15)]
    m.b(-.2, 15.6, 0, 3, 1.4, 1.2, GOLD); m.path([(-1.6, 16.4, 0), (-2.4, 18, 0), (-2, 19.4, 0)], (.7, .6), GOLD); m.b(-2.6, 19.2, 0, 1.4, .7, .7, GOLD); m.b(-3.6, 19.2, 0, .8, .35, .4, RED); [m.bar((.6, 16.2, 0), (2.8+k*.3, 17.4+k*.9, 0), .3, .7, GOLD, .9+.08*k) for k in range(3)]; [m.bar((0, 16.4, q*.6), (1.4, 17.6, q*1.7), .9, .25, GOLD, 1.06) for q in (-1, 1)]
    m.rod((-3.6, 19, 0), (-3.6, 15.4, 0), .14, DARK); m.b(-3.6, 13.6, 0, 1.4, 1.8, 1.4, 0xFFC458); m.b(-3.6, 15.4, 0, 1.8, .3, 1.8, RED); m.b(-3.6, 13.4, 0, 1.8, .3, 1.8, RED); m.b(-3.6, 11.8, 0, .4, 1.6, .4, GOLD); grass(m, 15, 11, 12, 2, 2.6); return m
def p3():
    m = pad(22, 18); m.b(0, 0, 0, 15, 1, 11, BRICK); m.b(0, 1, 0, 14.4, .4, 10.4, TEAK); [m.b(a*6.4, 1.4, b*4.4, .8, 8.4, .8, 0x7E1F1A) for a in (-1, 0, 1) for b in (-1, 1)]; m.b(0, 3, 3.6, 12, .4, 1.9, TEAK); [m.b(a*5.6, 3, .4, 1.6, .4, 6, TEAK) for a in (-1, 1)]; rail(m, -6.4, 6.4, 4.5, 1.4, 3.6, TEAK, 1.6); m.b(0, 9.6, 0, 14.4, .6, 10.2, WOOD)
    with m.at(0, 10.2, 0, 90): m.thai(0, 14, 17, 6, CLAY, GOLD)
    m.b(0, 0, -6.4, 5, .5, 2, STONE); m.pot(8.8, -6, 1.2); m.pot(-3.4, 2, .7, 3.4); m.man(3, 1, 1.4, 0, 0x2D3F6B, 0xF1EBDC); grass(m, 21, 17, 16, 3, 9); return m
def p4():
    m = pad(16, 14); [m.b(0, i*.7, 0, 5.6-i*.9, .7, 5-i*.9, SAND if i % 2 else BRICK) for i in range(3)]; [m.b(a*1.3, 2.1, b*1.1, .4, 3, .4, RED) for a in (-1, 1) for b in (-1, 1)]; m.b(0, 2.1, .4, 2.4, 2.8, 1.8, TEAK); m.b(0, 2.4, -.6, 1.4, 2, .2, GOLD); m.b(0, 2.5, -.75, .7, 1.3, .3, 0x7E1F1A)
    with m.at(0, 5.1, 0): m.wat(0, 5.4, 5, 2.6, CLAY, 0x3E6B3A, 2, k=.45)
    m.b(0, 0, -4.4, 4.4, 1.7, 1.6, TEAK); m.b(0, 1.7, -4.4, 4.8, .25, 2, RED); [m.b(x, 1.95, -4.4, .5, .8, .5, 0xFFF3C0) for x in (-1.8, 1.8)]; m.cy(0, 1.95, -4.4, 1.1, .4, GOLD); [m.ball(.3*u, 2.6, -4.4+.3*w, .55, c) for (u, w), c in zip((ang(k, 3) for k in range(3)), (0xE8541E, 0xF3C030, 0x8AB040))]
    for q in (-1, 1): m.path([(q*2.4, 5, -2), (q*1.2, 4.4, -2.4), (0, 4.2, -2.5)], (.35, .35), 0xF3C030); m.pot(q*5.4, -1, 1); m.ball(q*5.4, 2.8, -1, 2, LEAF); [m.bc(q*5.4+a, 3.6, -1.4+b, .5, .5, .5, 0xE07A9A) for a, b in ((-.5, 0), (.5, .2), (0, -.4))]
    return m
def p5():
    m = pad(16, 14, 0xC9A878)
    for j in range(4): [m.b(math.cos(a)*2.9, j*.75, math.sin(a)*2.9, 1.65, .7, .9, BRICK, (0, -math.degrees(a)+90, 0), .86+.12*((i+j) % 3)) for i in range(11) for a in [2*math.pi*(i+.5*(j % 2))/11]]
    m.cy(0, 0, 0, 5, 2.2, WATER); [m.b(math.cos(a)*2.9, 3, math.sin(a)*2.9, 1.9, .35, 1.3, SAND, (0, -math.degrees(a)+90, 0)) for i in range(11) for a in [2*math.pi*i/11]]
    m.two(3.4, 0, 0, .6, 8.4, .6, WOOD); m.rod((-4, 6.6, 0), (4, 6.6, 0), .6, TEAK); m.b(4.4, 5.6, 0, .3, 1.4, .3, DARK); m.rod((0, 6.6, 0), (0, 4.6, 0), .18, ROPE); m.cy(0, 3.4, 0, 1.2, 1.2, 0x9A6A3C); m.cy(0, 3.9, 0, 1.3, .2, IRON); m.rod((-.6, 6.6, 0), (.6, 6.6, 0), .95, ROPE)
    with m.at(0, 8.2, 0, 90): m.thai(0, 6, 9, 3, THATCH, WOOD, tip=False)
    m.pot(-5.4, -3.4, 1.1); m.pot(-3.6, -5, .8, c=0x8A4A30); m.cy(5, 0, -3.6, 1.6, 1.5, 0x9A6A3C); m.cy(5, 1.2, -3.6, 1.35, .25, WATER); m.b(1.5, 0, -5, 3, .2, 1.8, STONE); return m
def p6():   # ร้านน้ำ
    m = pad(16, 13); [m.b(a*3.6, 0, b*1.7, .45, 7.4, .45, BAM) for a in (-1, 1) for b in (-1, 1)]; m.b(0, 2, 0, 8, .4, 4, TEAK); m.b(0, .7, 0, 7.4, .3, 3.4, WOOD)
    with m.at(0, 7, 0, 90): m.thai(0, 6.4, 9.4, 2.8, THATCH, WOOD, tip=False)
    for x in (-2.4, 0, 2.4): m.pot(x, 0, 1, 2.4, 0xB0663F); m.cy(x, 4.4, 0, 1.4, .2, WOOD); m.ball(x, 4.7, 0, .4, WOOD)
    for x in (-3, -1.2, 1.2, 3): m.rod((x, 6.4, -1.8), (x, 4.9, -1.8), .1, ROPE); m.ball(x, 4.7, -1.8, .7, 0x6A4326)
    m.b(0, 5.8, -2, 5, 1, .2, TEAK); m.b(0, 6.1, -2.15, 3.8, .3, .1, GOLD); m.b(5.8, 1.2, -3, 3.6, .4, 1.4, TEAK); [m.b(5.8+q*1.3, 0, -3, .4, 1.2, 1.2, WOOD) for q in (-1, 1)]; grass(m, 15, 12, 12, 4, 5); return m
def p7():
    m = pad(13, 11); m.b(0, 0, 0, .9, 10, .9, WOOD); m.b(0, 10, 0, 1.3, .4, 1.3, GOLD); m.b(0, 10.4, 0, .7, .9, .7, GOLD, (0, 45, 0))
    for y, q, a, c in ((8, 1, 12, TEAK), (6.2, -1, -14, 0x9A6A40), (4.4, 1, -10, TEAK)):
        with m.at(0, y, 0, a): m.b(q*2.4, 0, -.5, 5, 1.3, .35, c); m.p('b', (q*4.9, .65, -.5), (.92, .92, .34), c, (0, 0, 45)); m.b(q*2.4, .25, -.72, 3.4, .22, .08, 0xF1E6CC); m.b(q*2.1, .72, -.72, 2.6, .22, .08, 0xF1E6CC)
    [m.b(u*1.2, 0, w*1.2, 1.2, .8, 1.1, STONE, (0, k*50, 0), .9+.05*(k % 3)) for k, (u, w) in enumerate(ang(i, 6) for i in range(6))]; grass(m, 12, 10, 12, 5, 2, (0xF3C030, 0xF1EBDC)); return m
def p8():
    m = pad(24, 12)
    for i in range(12): x = -11+i*1.1; m.rod((x, 0, 2.4), (x, 4.4+.5*(i % 2), 2.4), .55, BAM, .88+.12*(i % 3)/2)
    [m.rod((-11.6, y, 2), (1.8, y, 2), .4, 0x9A8440) for y in (1.4, 3.4)]; [m.b(-11+i*1.1, y-.25, 2, .3, .5, .7, ROPE) for i in range(0, 12, 2) for y in (1.4, 3.4)]
    [m.b(x, 0, 2.4, 1, 6, 1, WOOD) for x in (2.8, 8.6)]; m.b(5.7, 6, 2.4, 9, .7, 1.2, WOOD)
    with m.at(5.7, 6.7, 2.4, 90): m.thai(0, 5, 9, 2.4, CLAY, WOOD)
    m.b(4.2, .3, 1.4, .3, 4.4, 2.6, TEAK, (0, 12, 0)); m.b(7.2, .3, 2.4, 2.6, 4.4, .3, TEAK); 
    for i in range(6): x = -10+i*2.1; m.ball(x, 1, -.2, 2, LEAF, .9+.1*(i % 2)); [m.bc(x+a, 1.7, -.7+b, .5, .5, .5, (0xE07A9A, 0xC4312B, 0xF3C030)[i % 3]) for a, b in ((-.5, 0), (.4, -.2), (0, .5))]
    [m.b(5.7, 0, -4+i*2, 2.6, .3, 1.6, STONE, (0, i*8, 0)) for i in range(3)]; return m
def p9():   # กำแพงแก้ว + ซุ้มประตู
    m = pad(28, 12, 0xD9CBA4)
    for q in (-1, 1): m.b(q*9, 0, 2, 9.6, 4, 1.6, WHITE); m.b(q*9, 0, 2, 9.8, .8, 2.2, WHITE, f=.93); m.b(q*9, 4, 2, 9.8, .4, 2.2, CLAY); m.b(q*9, 4.4, 2, 9.6, .4, 1.2, CLAY, f=.9); [(m.b(q*(5.6+i*2.3), 1.4, 1.15, 1.2, 1.7, .2, 0x4E8A72), m.b(q*(5.6+i*2.3), 1.9, 1.05, .7, .7, .2, GOLD, (0, 0, 45))) for i in range(4)]; m.b(q*13.4, 0, 2, 1.8, 5.4, 2.4, WHITE); m.b(q*13.4, 5.4, 2, 2.2, .4, 2.8, CLAY); m.b(q*13.4, 5.8, 2, 1.2, 1.2, 1.2, GOLD, (0, 45, 0)); m.b(q*3.4, 0, 2, 1.7, 8, 2.6, WHITE); m.b(q*3.4, 7.4, 2, 2.1, .6, 3, GOLD); m.b(q*2, 0, 1, .3, 6, 2.2, RED, (0, q*20, 0)); m.b(q*5.6, 0, -2, 2, 1.2, 2, STONE); m.b(q*5.6, 1.2, -2, 1.4, 1.6, 1.8, WHITE); m.b(q*5.6, 2.6, -2.5, 1.5, 1.4, 1.4, WHITE); m.b(q*5.6, 3, -3.25, 1, .4, .2, RED)
    m.b(0, 7.4, 2, 5.4, 1, 2.2, WHITE)
    for i in range(4): m.b(0, 8.4+i*1.3, 2, 8.4-i*1.9, .5, 3.6-i*.6, GOLD if i % 2 else CLAY); m.b(0, 8.9+i*1.3, 2, 7-i*1.8, .8, 2.8-i*.5, WHITE)
    m.b(0, 13.6, 2, .9, 1.6, .9, GOLD); m.b(0, 15.2, 2, .4, 1.6, .4, GOLD); m.b(0, 0, 0, 5, .4, 6, 0xB9705A); return m
def p10():  # ท่าน้ำ
    m = M(); m.sea(26, 12, -2, 0, -6, seed=5, n=6); m.b(0, -4, 6, 26, 4, 12, 0x8A6A48); m.b(0, -.02, 6, 26, .3, 12, GRASS); [m.b(0, -3.4+i*.75, -4+i*1.1, 9, .78, 1.15, BRICK if i % 2 else SAND) for i in range(5)]; [m.b(q*5.2, -4, -1.6, 1.4, 5.4, 6.4, BRICK) for q in (-1, 1)]; [m.b(q*5.2, 1.4, -1.6, 1.8, .35, 6.8, SAND) for q in (-1, 1)]
    for q in (-1, 1): m.b(q*5.2, 1.7, -4.2, 1.2, 2, 1.2, SAND); m.b(q*5.2, 3.7, -4.2, 1, 1.2, 1, 0xFFC458); m.b(q*5.2, 4.9, -4.2, 1.6, .4, 1.6, CLAY); m.b(q*5.2, 5.3, -4.2, .5, .6, .5, GOLD); [m.b(q*5, .2, z, .7, 8, .7, 0x7E1F1A) for z in (3, 8)]
    with m.at(0, 8.2, 5.5, 0): m.thai(0, 13, 9, 5, CLAY, GOLD)
    m.b(0, 8, 5.5, 11, .4, 6, WOOD); m.path([(9, -2, -6), (9, -1.6, -9), (9, -.8, -11.4)], (2.4, 1.6), 0x8A5230); m.bar((9, -2, -4), (9, -2, -9), 2.6, .8, 0x8A5230); m.bar((9, -1.5, -4), (9, -1.5, -8.6), 1.8, .2, DARK); m.rod((9, -1.4, -4), (5.6, 1.4, -3), .15, ROPE); m.pot(-8, 3, 1.3, .2); return m
def p11():  # ตุงกับโคมแขวน
    m = pad(26, 12)
    for q in (-1, 1): m.rod((q*10.6, 0, 0), (q*10.6, 12, 0), .6, BAM); m.path([(q*10.6, 12, 0), (q*10, 14.4, 0), (q*8.6, 15.4, 0)], (.4, .3), BAM, rod=True); m.rod((q*8.6, 15.4, 0), (q*8.6, 14.6, 0), .12, ROPE); [m.b(q*8.6, 13.4-k*1.25, .1*(k % 2), 1.7, 1.15, .14, (RED, GOLD, WHITE)[k % 3]) for k in range(8)]; m.b(q*8.6, 3.9, 0, .5, 1, .14, GOLD); m.b(q*10.6, 0, 0, 2, .7, 2, STONE)
    P = [(-10.6+21.2*i/14, 11-3.4*(1-((i-7)/7)**2), 0) for i in range(15)]; m.path(P, (.16,)*14, ROPE, rod=True)
    for i in range(1, 14): x, y, _ = P[i]; m.b(x, y-1.4, 0, 1.1, 1.1, .12, (0xC4312B, 0xF3C030, 0x2F8A8A, 0xF1EBDC)[i % 4], (0, 0, 45)) if i % 3 else (m.b(x, y-1.9, 0, 1.2, 1.5, 1.2, 0xFFC458), m.b(x, y-.4, 0, 1.5, .25, 1.5, RED), m.b(x, y-2.1, 0, 1.5, .25, 1.5, RED))
    grass(m, 24, 10, 16, 7, 0, (0xF3C030, 0xE07A9A)); return m
def p12():  # อ่างบัว
    m = pad(18, 13, 0xD9CBA4)
    for x, z, k, c in ((-4, 0, 1.5, 0x2F6A72), (2.4, 1.6, 1.15, CLAY), (5.6, -1.6, .85, 0x8A4A30)):
        with m.at(x, 0, z, 0, k): m.cy(0, 0, 0, 2.4, .5, c, .85); m.cy(0, .5, 0, 3.6, 1, c); m.cy(0, 1.5, 0, 4.2, .9, c, 1.05); m.cy(0, 2.4, 0, 4.6, .35, c, 1.15); m.cy(0, 2.5, 0, 3.9, .3, WATER); [m.cy(a, 2.8, b, 1.5, .08, 0x5E9A4A) for a, b in ((-.9, -.6), (.8, -.8), (.2, 1))]; [m.b(math.cos(j)*2.14, 1.7, math.sin(j)*2.14, .5, .5, .14, GOLD, (0, 90-math.degrees(j), 45)) for j in [i*math.pi/4 for i in range(8)]]
        with m.at(x, 0, z, 0, k):
            for a, b, h in ((-.3, .1, 5), (.9, .3, 4.3)): m.b(a, 2.8, b, .16, h-2.8, .16, LEAF); [m.bar((a, h, b), (a+.65*u, h+.75, b+.65*w), .5, .16, 0xE888A8 if x < 3 else 0xFFF6F0) for u, w in (ang(i, 6) for i in range(6))]; m.b(a, h, b, .4, .5, .4, GOLD)
    m.b(0, 0, -5, 5, 1.1, 1.6, STONE); m.b(0, 1.1, -5, 5.6, .3, 2, SAND); return m
def p13():  # หอกลอง
    m = pad(18, 16); m.b(0, 0, 0, 11, 1, 11, BRICK); m.b(0, 1, 0, 10, .5, 10, SAND); [m.bar((a*4, 1.4, b*4), (a*3, 17, b*3), .9, .9, 0x7E1F1A) for a in (-1, 1) for b in (-1, 1)]; m.b(0, 9, 0, 9, .5, 9, TEAK)
    for q in (-1, 1): rail(m, -4.2, 4.2, q*4.2, 9.5, 1.8, TEAK, 1.4)
    with m.at(0, 0, 0, 90): [rail(m, -4.2, 4.2, q*4.2, 9.5, 1.8, TEAK, 1.4) for q in (-1, 1)]
    m.rod((0, 13, -2), (0, 13, 2), 3.4, 0x9C1F1B); [m.rod((0, 13, z-.12), (0, 13, z+.12), 3.6, GOLD) for z in (-1.8, 1.8)]; m.rod((0, 13, -2.15), (0, 13, 2.15), 2.9, 0xEADDBE); m.b(0, 16.8, 0, 8, .5, 8, WOOD)
    m.hip(17.3, 11, 11, 3, CLAY, 4); m.hip(20.3, 6.4, 6.4, 3.4, CLAY, 4); m.b(0, 23.6, 0, .6, 1.8, .6, GOLD); [m.bar((a*5.4, 17.4, b*5.4), (a*6.4, 18.8, b*6.4), .4, .4, GOLD) for a in (-1, 1) for b in (-1, 1)]
    [m.bar((q*.8, 1.4, -6.4), (q*.8, 9.4, -4.4), .3, .4, WOOD) for q in (-1, 1)]; [m.b(0, 2+i*1.1, -6.3+i*.27, 1.8, .25, .35, WOOD) for i in range(7)]; return m
def p14():  # เกวียนของ
    m = pad(22, 13, 0xC9A878)
    for q in (-1, 1): m.rod((-1, 3, q*2.9), (-1, 3, q*3.3), 1.1, DARK); [m.bar((-1, 3, q*3.1), (-1+2.7*u, 3+2.7*w, q*3.1), .35, .3, WOOD) for u, w in (ang(i, 10) for i in range(10))]; [m.bar((-1+2.75*math.cos(a), 3+2.75*math.sin(a), q*3.1), (-1+2.75*math.cos(b), 3+2.75*math.sin(b), q*3.1), .55, .55, TEAK, over=.25) for a, b in ((i*math.pi/7, (i+1)*math.pi/7) for i in range(14))]
    m.b(-1, 3.4, 0, 9, .5, 5, TEAK); m.path([(3.4, 3.6, 0), (7, 3.2, 0), (10, 4.4, 0)], (.6, .5), WOOD); m.b(9.8, 4, 0, .5, .5, 5, WOOD); [m.bar((-5.4, 3.8, q*2.4), (3.4, 3.8, q*2.4), .3, .3, WOOD) for q in (-1, 1)]; [m.b(x, 3.8, q*2.4, .3, 2.4, .3, WOOD) for x in (-5.2, -2.4, .4, 3.2) for q in (-1, 1)]; [m.bar((-5.4, 6, q*2.4), (3.4, 6, q*2.4), .35, .35, WOOD) for q in (-1, 1)]
    for x, z, c in ((-4, -1, 0xD9C08E), (-4, 1.2, 0xCDB27A), (-2, 0, 0xD9C08E), (-3.2, .2, 0xE0CB98)): m.b(x, 3.9 if c != 0xE0CB98 else 5.4, z, 2, 1.6, 1.9, c, (0, 14*z, 5)); m.b(x, 5.4 if c != 0xE0CB98 else 6.9, z, .6, .5, .6, ROPE)
    for a, b in ((.6, -1), (2, .4), (.7, 1.2)): m.cy(a, 3.9, b, 1.7, 1, 0xB08A4E); [m.ball(a+.4*u, 5.1, b+.4*w, .8, (0xE8541E, 0x8AB040, 0xF3C030)[int(a*3) % 3]) for u, w in (ang(i, 4) for i in range(4))]
    m.cy(-8, 0, 3, 2.2, 2.8, 0x9A6A3C); m.cy(-8, .6, 3, 2.35, .25, IRON); m.cy(-8, 2, 3, 2.35, .25, IRON); m.b(-7.8, 0, -3.4, 2.6, 2, 2.4, 0x9A6A3C, (0, 15, 0)); return m
def p15():  # ซุ้มดอกไม้ + ม้านั่ง
    m = pad(18, 12); r = random.Random(3); P = [(-4.6, 0, 1), (-4.6, 6, 1), (-3.2, 8.6, 1), (0, 9.8, 1), (3.2, 8.6, 1), (4.6, 6, 1), (4.6, 0, 1)]
    for z in (0, 3): m.path([(x, y, z) for x, y, _ in P], (.5,)*6, WOOD)
    [m.b(a, b, 1.5, .3, .3, 3, WOOD) for a, b, _ in lines_(P)]
    for a, b, _ in lines_(P):
        for k in range(5): m.bc(a+r.uniform(-.7, .7), b+r.uniform(-.4, .8), r.uniform(-.5, 3.6), 1.5, .9, 1.5, LEAF, (r.uniform(-20, 20), r.uniform(0, 90), 0), r.uniform(.8, 1.15))
        for k in range(4): m.bc(a+r.uniform(-1, 1), b+r.uniform(-.7, 1.1), r.uniform(-1, 0), .85, .85, .5, (0xD8468A, 0xE86AA6, 0xF3A6C8)[k % 3], (0, 0, r.uniform(0, 90)))
    m.b(0, 1.8, 2, 6.4, .4, 2, TEAK); [m.b(q*2.6, 0, 2, .5, 1.8, 1.8, WOOD) for q in (-1, 1)]; m.b(0, 3.2, 3, 6.4, .9, .3, TEAK); [m.b(q*2.6, 2.2, 3, .4, 1.6, .3, WOOD) for q in (-1, 1)]; [m.b(0, 0, -5+i*1.8, 3, .25, 1.4, STONE, (0, 7*i, 0)) for i in range(3)]; grass(m, 17, 11, 14, 8, 5, (0xE07A9A, 0xF1EBDC)); return m
def lines_(P):
    o = []
    for a, b in zip(P, P[1:]): n = max(1, int(math.dist(a, b)/1.3)); o += [lerp(a, b, i/n) for i in range(n)]
    return o
def p16():  # มุมเจดีย์อิฐเก่า
    m = pad(22, 18); r = random.Random(5)
    for i in range(3): m.b(0, i*1.3, 1, 11-i*2, 1.3, 11-i*2, BRICK, f=.92+.06*(i % 2)); m.b(0, i*1.3+1.05, 1, 11.4-i*2, .3, 11.4-i*2, SAND, f=.9)
    for i in range(6): d = 6.2-.18*i*i; m.cy(0, 3.9+i*.9, 1, d, .92, 0xB58A6A if i % 2 else BRICK)
    m.b(0, 9.2, 1, 2.4, 1.1, 2.4, BRICK); [m.cy(0, 10.3+i*.75, 1, 2-.27*i, .78, 0xB58A6A if i % 2 else BRICK) for i in range(6)]; m.cy(.1, 14.8, 1, .4, 1.6, SAND)
    for i in range(20): a = r.uniform(0, 6.28); q = r.uniform(5.4, 8.6); m.b(math.cos(a)*q, 0, 1+math.sin(a)*q*.85, 1.4, .7, .8, BRICK, (0, r.uniform(0, 90), r.uniform(-15, 15)), r.uniform(.8, 1.1))
    for i in range(22): a = r.uniform(0, 6.28); y = r.choice((1.35, 2.65, 3.95)); q = 5.2-y*.75; m.b(math.cos(a)*q, y, 1+math.sin(a)*q, 1.3, .35, 1, MOSS, (0, r.uniform(0, 90), 0), r.uniform(.85, 1.15))
    m.path([(2, 4, -1.8), (3.4, 6.4, -2.4), (3.2, 8.6, -2.2)], (.6, .4), BARK); leaves(m, 3.2, 9.4, -2.2, 1.9, 1.3, LEAF, 10, 1.4, 4); m.b(0, 3.4, -3.4, 3, 2.6, .5, DARK); m.b(0, .0, -6.6, 3.4, .7, 1.6, STONE); m.b(0, .7, -6.6, 1.6, 1.6, 1.2, 0x9A9284); m.b(0, 2.2, -6.6, 1, 1, 1, 0x9A9284); m.b(0, .9, -7, 1.8, .7, .8, 0xE08A2A); grass(m, 21, 17, 30, 9, 8, (0xF3C030, 0xF1EBDC)); return m
v = dict(yaw=32, el=20)
SETS = dict(
 trees=('ต้นไม้', [('โพธิ์ใหญ่ผูกผ้า', 'แท่นอิฐกลม ใช้กลางตลาดและวัด', t1, v), ('ไทรรากย้อย', 'มีศาลไม้ใต้ต้น ใช้ทางเข้าป่า', t2, v), ('ตาลโตนดริมนา', 'ใบพัดกลม มีลูกตาล ใช้ขอบนาข้าว', t3, dict(yaw=28, el=16)), ('ราชพฤกษ์', 'พวงดอกเหลืองห้อย ใช้สองข้างถนนหลวง', t4, v), ('ทองกวาว', 'กิ่งคด ดอกส้มไฟเต็มต้น', t5, v), ('ลั่นทม', 'กิ่งป้อม ดอกขาว ใช้ในลานวัด', t6, v), ('กอไผ่', 'ลำมีข้อ ปลายโค้ง ใช้ริมน้ำและหมู่บ้าน', t7, v), ('มะขามแผ่กว้าง', 'ร่มเงาใหญ่ มีแคร่นั่งพัก', t8, v)]),
 roads=('ถนน', [('อิฐก้างปลา', 'ขอบหิน โคมสองข้าง ถนนหลักในเมือง', r1, v), ('อิฐเรียงขอบขาว', 'มีกระถางดอกไม้ ย่านขุนนาง', r2, v), ('ดินรอยเกวียน', 'แอ่งน้ำ รั้วไม้ไผ่ นอกเมือง', r3, v), ('ศิลาแลง', 'ก้อนใหญ่มีตะไคร่ วัดเก่า', r4, v), ('ทางไม้ริมน้ำ', 'เชือกกั้น บัวข้างทาง ริมแม่น้ำ', r5, v), ('ลานวัด', 'แผ่นหินสลับอิฐ กำแพงขาว', r6, v), ('ทางหลวงมีคูน้ำ', 'ธง ต้นไม้ สะพานเล็กข้ามคู', r7, v), ('แผ่นหินในสวน', 'ทางโค้ง ดอกไม้ ป้ายไม้', r8, v)]),
 bridges=('สะพาน', [('อิฐโค้งสามช่อง', 'ช่องโค้งแหลม แข็งแรง ถนนหลัก', b1, v), ('ไม้โค้งราวแดง', 'หัวเสาทอง โคมหัวท้าย', b2, v), ('มีหลังคาทรงไทย', 'มีที่นั่งพักกลางสะพาน', b3, v), ('แขวนเชือกไม้ไผ่', 'แอ่นกลาง เข้าป่าและภูเขา', b4, v), ('ยกได้แบบฮอลันดา', 'เรือใบลอดผ่าน ย่านฮอลันดา', b5, v), ('ราวพญานาค', 'นาคห้าเศียรสองข้าง ทางเข้าวัด', b6, v), ('ตลาดบนสะพาน', 'แผงค้าหกแผง เดินซื้อของได้', b7, v), ('หน้าประตูเมือง', 'ธงแดงทอง มีทหารเฝ้า', b8, v)]),
 props=('ของ', [('โคมสามดวง', 'ริมถนนหลัก', p1, v), ('เสาหงส์โคมแขวน', 'หน้าวัดและลานงาน', p2, dict(yaw=25, el=12)), ('ศาลาพักริมทาง', 'เข้าไปนั่งพักได้', p3, v), ('ศาลไม้มีเครื่องไหว้', 'ปากทางหมู่บ้าน', p4, v), ('บ่อน้ำมีหลังคา', 'กลางหมู่บ้าน', p5, v), ('ร้านน้ำดื่ม', 'ตุ่มน้ำกับกระบวย', p6, v), ('ป้ายบอกทาง', 'ทุกสามแยก', p7, dict(yaw=12, el=14)), ('รั้วไผ่กับซุ้มบ้าน', 'หน้าบ้านชาวบ้าน', p8, dict(yaw=24, el=18)), ('ซุ้มประตูวัด', 'กำแพงแก้ว สิงห์คู่', p9, dict(yaw=24, el=16)), ('ท่าน้ำมีบันได', 'ริมคลองทุกย่าน', p10, v), ('ตุงกับโคมราว', 'ขึงข้ามถนนวันงาน', p11, dict(yaw=15, el=12)), ('อ่างบัว', 'หน้าบ้านและวัด', p12, v), ('หอกลอง', 'มุมเมือง บอกเวลา', p13, v), ('เกวียนบรรทุกของ', 'จอดข้างตลาด', p14, v), ('ซุ้มดอกไม้มีม้านั่ง', 'สวนและริมน้ำ', p15, dict(yaw=22, el=16)), ('เจดีย์อิฐเก่า', 'ซอกป่าและทุ่งนา', p16, v)]))
if __name__ == '__main__':
    k = sys.argv.pop(1); os.chdir(os.path.dirname(os.path.abspath(__file__))); sheet(SETS[k][1], k, k+'_one', SETS[k][0], 450 if k in ('roads', 'bridges') else 620)
