"""โรงขายม้าของนายม้า 3 แบบ และตัวอย่างหน้าซื้อม้า (ภาพให้เลือก ยังไม่อยู่ในเกม)   python stable.py [t]  หน้าโรงหันไป -Z"""
import os, sys
D_ = os.path.dirname(os.path.abspath(__file__)); [sys.path.insert(0, os.path.join(D_, '..', p)) for p in ('horse_models', 'war_gate')]
from war import *
import block_horses as bh, moves
from horses import h2 as _war, h1 as _brown
HAY, H2_, LTH_ = 0xD9B45A, 0xB98F3E, 0x5A3420
def horse(m, fn, x, z, yaw=0, y=0): put(m, fn, x, z, 1, yaw, y+.45, 0)
def seller(m, x, z, yaw=0): put(m, quest.q15, x, z, 1, yaw, 0, 2)
def bale(m, x, z, y=0, yaw=0, k=1.):
    with m.at(x, y, z, yaw, k): m.b(0, 0, 0, 3, 1.6, 1.8, HAY); [m.b(q*.8, -.02, 0, .16, 1.66, 1.86, 0x8A6A32) for q in (-1, 1)]; [m.b(-1.2+.6*i, .5*(i % 3), -.95, .4, .12, .1, H2_) for i in range(5)]
def heap(m, x, z, k=1.):
    with m.at(x, 0, z, 0, k): [m.b(0, .8*i, 0, 5-1.2*i, .85, 4.4-1.1*i, HAY, (0, 17*i, 0), .92+.06*(i % 2)) for i in range(4)]
def trough(m, x, z, w=5, c=WOOD, fill=WATER, yaw=0):
    with m.at(x, 0, z, yaw): m.b(0, .5, 0, w, 1.3, 2, c); m.b(0, 1.5, 0, w-.5, .34, 1.5, fill); [m.b(q*(w/2-.6), 0, 0, .5, .6, 2.2, c, f=.8) for q in (-1, 1)]
def fence(m, a, b, c=WOOD, h=3.6):
    (x0, z0), (x1, z1) = a, b; n = max(1, round(math.hypot(x1-x0, z1-z0)/5)); [m.bar((x0, y, z0), (x1, y, z1), .35, .45, c, .95+.08*(y > 2)) for y in (1.5, 2.9)]; [m.b(x0+(x1-x0)*i/n, 0, z0+(z1-z0)*i/n, .7, h, .7, c, f=.86) for i in range(n+1)]
def shoe(m, x, y, z, k=1., c=GOLD): [m.bc(x+k*1.0*math.sin(a), y-k*1.05*math.cos(a), z, .55*k, .55*k, .3, c, (0, 0, math.degrees(a))) for a in np.arange(-2.4, 2.45, .4)]
def board(m, x, y, z, w, c=0x7A3A22, g=GOLD):
    m.b(x, y, z, w, 2.7, .35, g); m.b(x, y+.25, z-.1, w-.5, 2.2, .35, c); shoe(m, x-w*.33, y+1.35, z-.35, .72, g); shoe(m, x+w*.33, y+1.35, z-.35, .72, g)
    with m.at(x, y+.45, z-.32, 90, .17): m.extend([(k, m.F[-1][0]@(cc*.17)+m.F[-1][1], s*.17, m.F[-1][0]@R, rgb(g)) for k, cc, s, R, _ in bh.base(0, 0, 0)])   # รูปม้าบนป้าย
def saddles(m, x, z, yaw=0):
    with m.at(x, 0, z, yaw):
        for i, c in enumerate((RED, 0x24405F, 0x2E5A3A)): m.b(-2.4+2.4*i, 0, 0, .35, 2.6, .35, WOOD); m.b(-2.4+2.4*i, 2.5, 0, 1.5, .3, 1.9, c); m.b(-2.4+2.4*i, 2.8, 0, 1.0, .3, 1.6, LTH_); m.b(-2.4+2.4*i, 3.0, .75, 1, .6, .25, LTH_, f=1.2); m.b(-3.05+2.4*i, 1.5, 0, .14, 1.1, 1.8, c); m.b(-1.75+2.4*i, 1.5, 0, .14, 1.1, 1.8, c)
def lampk(m, x, y, z): m.b(x, y, z, .7, .9, .7, 0xFFC46A, f=1.2); m.b(x, y+.9, z, 1, .2, 1, DARK); m.b(x, y-.18, z, .95, .18, .95, DARK)
def stalls(m, X, H, dep=13, w=6.6, post=WOOD, door=TEAK, back=TEAK, floor=0xA08050, h=11, trim=None):
    n = len(X); W = n*w; m.b(0, -.02, 0, W+1, .25, dep+1, floor); m.b(0, .2, dep/2, W, h-.2, .5, back); [m.b(-W/2+i*1.65, .2, dep/2-.3, .16, h-.2, .16, back, f=.8) for i in range(int(W/1.65)+1)]
    for i in range(n+1):
        x = -W/2+i*w; [m.b(x, 0, z, .95, h, .95, post) for z in (-dep/2, dep/2)]
        if trim: m.b(x, 0, -dep/2, 1.4, 1.2, 1.4, trim); m.b(x, h-1, -dep/2, 1.4, .5, 1.4, trim)
        m.b(x, .2, 0, .4, 5.2, dep-.6, back, f=.9)
        for s in (-1, 1):
            if 0 <= i*1+(s-1)/2 < n: m.bar((x+s*.3, h-2.4, -dep/2), (x+s*2, h-.3, -dep/2), .4, .45, post, .9)
    m.b(0, h-.4, -dep/2, W+1.6, .8, .8, post, f=.9); m.b(0, h-.4, dep/2, W+1.6, .8, .8, post, f=.9)
    for i, fn in enumerate(X):
        x = -W/2+(i+.5)*w; m.b(x, .25, 1, w-1, .22, dep-3, HAY, f=.95)
        if fn is None: continue
        m.b(x, .5, -dep/2, w-1.1, 3.1, .35, door); [m.b(x, y, -dep/2-.22, w-1.1, .35, .2, door, f=.75) for y in (.7, 3.1)]; m.bar((x-w/2+.8, .9, -dep/2-.24), (x+w/2-.8, 3.2, -dep/2-.24), .2, .35, door, .75); m.bc(x+w/2-1.2, 2.4, -dep/2-.35, .3, .3, .2, GOLD); horse(m, fn, x, -3.0)
def yard(m, W, D, path=0xC2A06E, seed=2):
    r = random.Random(seed); m.land(W, D); m.b(0, 0, -D*.18, W-10, .08, D*.52, path); [m.b(r.uniform(-W/2+7, W/2-7), .02, r.uniform(-D/2+4, 2), r.uniform(1, 3), .1, r.uniform(.8, 2), path, (0, r.uniform(0, 90), 0), r.uniform(.86, 1.1)) for _ in range(60)]
    for _ in range(50): x, z = r.uniform(-W/2+1, W/2-1), r.choice((-D/2+1.2, D/2-r.uniform(1, 6))); m.b(x, 0, z, .3, r.uniform(.6, 1.3), .3, 0x5C8A3A, (0, 30, r.uniform(-10, 10)))
def s_thatch():   # โรงไม้มุงแฝก
    m = M(); yard(m, 66, 52, 0xBE9A66)
    with m.at(-4, 0, 9): stalls(m, (bh.b13, bh.b6, bh.b3, bh.b9, bh.b7), 5, back=0x94683E, door=0x7A4E2C); m.roof(0, 10.6, -.5, 21, 38, 8, THATCH, 0x7A5A30, 0xA8874C, .9, 90, 5); [m.b(-17.6+i*1.5, 9.7-.2*(i % 2), -11.1, 1.2, 1, .3, THATCH, f=.86+.1*(i % 2)) for i in range(24)]; board(m, 0, 11.3, -10.9, 12); [lampk(m, x, 8.2, -7.3) for x in (-16.4, 16.4)]
    fence(m, (17, -14), (30, -14)); fence(m, (30, -14), (30, 18)); fence(m, (17, 18), (30, 18)); horse(m, _brown, 24, 2, 28); heap(m, 27, 13, .9)
    trough(m, -14, -4); trough(m, -4, -4, 5, WOOD, HAY); saddles(m, -25, -4, 25); bale(m, -27, 6); bale(m, -27, 8.2); bale(m, -27, 7, 1.6, 10); seller(m, 7.5, -10, 6); m.man(13.5, -15, 0, 215, 0x2D3F6B, 0xF1ECDF); m.tree(-28, 20, 1.2); m.palm(29, 23, 1.2); m.pot(-20, -9, 1); return m
def s_tile():   # โรงม้าเรือนไทย
    m = M(); yard(m, 72, 54, 0xC8A877)
    with m.at(-6, 0, 9): stalls(m, (bh.b6, bh.b5, bh.b3, bh.b7, bh.b4), 5, h=11.5, trim=0x9C6A3A, back=TEAK, door=0x8C2F2A); m.b(0, -.05, 0, 36, .5, 16, 0xA8593C); 
    with m.at(-6, 0, 9, 90): m.thai(11.5, 20, 39, 9, CLAY, DARK, TEAK)
    with m.at(-6, 0, 0): m.b(0, 11.2, -.2, 11, .5, 5, TEAK); [m.b(x, 0, -2.2, .8, 11, .8, TEAK) for x in (-5, 5)]; m.thai(11.6, 11, 8.5, 6, 0xC25A30, DARK, 0x8C2F2A); board(m, 0, 8.4, -2.7, 9.6, 0x8C2F2A)
    with m.at(22, 0, 10): m.b(0, 0, 0, 13, .6, 13, 0xA8593C); [m.b(x, .6, z, .8, 8.6, .8, TEAK) for x in (-5.6, 5.6) for z in (-5.6, 5.6)]; m.b(0, .6, 5.6, 11, 8.4, .5, TEAK); m.b(0, .6, -4.6, 9.6, 2.9, 1.8, 0x8A5230); m.b(0, 3.5, -4.6, 10.2, .35, 2.3, 0x6B4326); m.thai(9, 14, 15, 7, CLAY, DARK, TEAK); shoe(m, 3.4, 5.6, 5.2, .8); [m.b(-3+1.6*i, 5, 5.2, .9, 2.2, .3, (RED, 0x24405F, 0x2E5A3A)[i]) for i in range(3)]; m.pot(-3.6, -4.6, .7, 3.85); m.b(2.6, 3.85, -4.6, 1.4, .8, 1.1, GOLD)
    seller(m, 13, -5, 4); horse(m, bh.b8, 6, -12, 58); trough(m, -18, -4, 6, 0x7A4A2A); trough(m, -26, 6, 5, 0x7A4A2A, HAY, 90); saddles(m, 23, -5); bale(m, 32, -2, 0, 80); bale(m, 32, 2, 0, 90); m.man(-13, -13, 0, 160, 0x5A6B2F, 0xE9C7B0); [m.flag(x, 0, -8, 12, 0xB3261E, GOLD) for x in (-31, 31)]; m.tree(-31, 22, 1.2); m.tree(32, 23, 1.1); [m.pot(x, -3.4, 1.1) for x in (-12, .4)]
    fence(m, (-34, -20), (-14, -20)); fence(m, (17, -20), (34, -20)); return m
def s_royal():   # โรงม้าหลวง
    m = M(); m.land(82, 58); m.b(0, 0, -8, 74, .1, 38, 0xB87A5A); r = random.Random(4); [m.b(-36+3*i+1.5*(j % 2), .06, -26+2*j, 2.8, .08, 1.8, 0xB87A5A, f=r.uniform(.88, 1.1)) for i in range(25) for j in range(18)]
    with m.at(0, 0, 11): m.b(0, 0, 0, 52, .9, 18, WHITE); m.b(0, .9, 0, 51, .2, 17, 0xA8593C); 
    with m.at(0, 1, 11): stalls(m, (bh.b10, bh.b5, bh.b12, None, bh.b4, bh.b8, bh.b14), 7, h=12, post=0x9C1F1B, door=0x7E1F1A, back=0xE9E0CC, trim=GOLD, floor=0xB87A5A)
    with m.at(0, 1, 11, 90): m.wat(12, 24, 54, 9, CLAY, 0x2F6B4E, 2)
    with m.at(1.0*0, 1, 2): [m.b(x, -1, -1.6, 1.2, 14, 1.2, 0x9C1F1B) or m.b(x, 12.4, -1.6, 1.8, .7, 1.8, GOLD) or m.b(x, -1, -1.6, 2, 1.6, 2, GOLD) for x in (-5.2, 5.2)]; m.wat(13, 15, 11, 8, CLAY, 0x2F6B4E, 2); board(m, 0, 10, -2.2, 9.8, 0x7E1F1A); [m.b(0, -.25-.35*i, -3.2-1.1*i, 9, .4, 1.3, WHITE, f=1-.05*i) for i in range(3)]
    seller(m, 5, -9, 6); horse(m, _war, -8, -13, -38); [m.flag(x, 0, -9, 15, 0x9C1F1B, GOLD, 1.2) for x in (-30, -20, 20, 30)]; trough(m, 25, -3, 7, WHITE); trough(m, -25, -3, 7, WHITE, HAY); saddles(m, 16, -9); [m.pot(x, -1.6, 1.5, 0, 0x2F6B6B) for x in (-13.5, 13.5)]
    for x in (-36, 36): m.tree(x, 22, 1.2); put(m, foes.f1 if hasattr(foes, 'f1') and False else town.t13, x*.93, -14, 1, 0, 0, 2)
    [m.wall((s*39, -24), (s*39, 27), 5, 1.6, WHITE, cap=0xA8593C) for s in (-1, 1)]; return m
S3 = [('โรงไม้มุงแฝก', 'บ้าน ๆ มีลานม้าข้างโรง 5 คอก', s_thatch, 12), ('โรงม้าเรือนไทย', 'หลังคากระเบื้อง มีซุ้มขายอาน 5 คอก', s_tile, 12), ('โรงม้าหลวง', 'ช่อฟ้าทอง เสาแดง กำแพงขาว 6 คอก', s_royal, 12)]
if __name__ == '__main__':
    os.chdir(os.path.dirname(os.path.abspath(__file__))); t = 't' in sys.argv; sheet_([(*x, (1, .98, .95)) for x in S3], 'stable', 'แบบที่', *(760, 430) if t else (1140, 640), 3, t)
