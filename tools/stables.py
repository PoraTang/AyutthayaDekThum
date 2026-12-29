"""โรงม้านายม้า 2 แบบในแมพ ตามภาพ concepts/stable (แบบ 1 มุงแฝก, แบบ 2 เรือนไทย)  หน้าโรงหันไป -Z
เรียกจาก ground.py ท้ายการวางสิ่งก่อสร้าง: คืนจุดวางของนายม้าและม้าที่ตั้งโชว์"""
import math, random
import numpy as np
from rbx import *
import kit as K, grand as GR, animals
from grand import G, GOLD, RED, TEAK, WOOD, DARK, CLAY, THATCH
HAY, H2_, LTH, WATER = 0xD9B45A, 0xB98F3E, 0x5A3420, 0x4FA9A6
def bale(m, x, z, y=0, yaw=0):
    with m.at(x, y, z, yaw): m.use('Grass').b(0, 0, 0, 3, 1.6, 1.8, HAY); m.use(None); [m.b(q*.8, -.02, 0, .16, 1.66, 1.86, 0x8A6A32) for q in (-1, 1)]; [m.b(-1.2+.6*i, .5*(i % 3), -.95, .4, .12, .1, H2_) for i in range(5)]
def heap(m, x, z, k=1.):
    with m.at(x, 0, z, 0, k): m.use('Grass'); [m.b(0, .8*i, 0, 5-1.2*i, .85, 4.4-1.1*i, HAY, (0, 17*i, 0), .92+.06*(i % 2)) for i in range(4)]; m.use(None)
def trough(m, x, z, w=5, c=WOOD, fill=WATER, yaw=0):
    with m.at(x, 0, z, yaw): m.b(0, .5, 0, w, 1.3, 2, c); m.use('Grass' if fill == HAY else 'Glass').b(0, 1.5, 0, w-.5, .34, 1.5, fill); m.use(None); [m.b(q*(w/2-.6), 0, 0, .5, .6, 2.2, c, f=.8) for q in (-1, 1)]
def fence(m, a, b, c=WOOD, h=3.6):
    (x0, z0), (x1, z1) = a, b; n = max(1, round(math.hypot(x1-x0, z1-z0)/5)); [m.bar((x0, y, z0), (x1, y, z1), .35, .45, c, .95+.08*(y > 2)) for y in (1.5, 2.9)]; [m.b(x0+(x1-x0)*i/n, 0, z0+(z1-z0)*i/n, .7, h, .7, c, f=.86) for i in range(n+1)]
def shoe(m, x, y, z, k=1., c=GOLD): [m.bc(x+k*math.sin(a), y-k*1.05*math.cos(a), z, .55*k, .55*k, .3, c, (0, 0, math.degrees(a))) for a in np.arange(-2.4, 2.45, .4)]
def pony(m, x, y, z, g):
    """รูปม้าบนป้าย เดินไปทาง -X (ซ้ายของคนมอง คือ +X)"""
    with m.at(x, y, z, 0, .19):
        m.b(0, 3.6, 0, 6, 2.5, 1, g); m.bc(3.3, 6.6, 0, 1.7, 3.6, 1, g, (0, 0, -30)); m.bc(4.9, 7.9, 0, 2.9, 1.4, 1, g, (0, 0, -28)); m.b(3.7, 8.4, 0, .5, 1.1, 1, g); m.bc(-3.5, 4.6, 0, .8, 3.2, 1, g, (0, 0, -22))
        [m.bc(a, 1.9, 0, .95, 3.8, 1, g, (0, 0, r)) for a, r in ((2.5, 16), (1.5, -10), (-1.6, 12), (-2.5, -14))]
def board(m, x, y, z, w, c=0x7A3A22, g=GOLD):
    m.b(x, y, z, w, 2.7, .35, g); m.b(x, y+.25, z-.1, w-.5, 2.2, .35, c); shoe(m, x-w*.33, y+1.35, z-.35, .72, g); shoe(m, x+w*.33, y+1.35, z-.35, .72, g); pony(m, x, y+.42, z-.32, g)
def saddles(m, x, z, yaw=0):
    with m.at(x, 0, z, yaw):
        for i, c in enumerate((RED, 0x24405F, 0x2E5A3A)):
            X = -2.4+2.4*i; m.b(X, 0, 0, .35, 2.6, .35, WOOD); m.use('Fabric').b(X, 2.5, 0, 1.5, .3, 1.9, c); m.b(X-.65, 1.5, 0, .14, 1.1, 1.8, c); m.b(X+.65, 1.5, 0, .14, 1.1, 1.8, c); m.use(None); m.b(X, 2.8, 0, 1.0, .3, 1.6, LTH); m.b(X, 3.0, .75, 1, .6, .25, LTH, f=1.2)
def lampk(m, x, y, z): m.use('Neon').b(x, y, z, .7, .9, .7, 0xFFC46A); m.use(None); m.b(x, y+.9, z, 1, .2, 1, DARK); m.b(x, y-.18, z, .95, .18, .95, DARK)
def stalls(m, n, dep=13, w=6.6, post=WOOD, door=TEAK, back=TEAK, floor=0xA08050, h=11, trim=None):
    W = n*w; m.b(0, -.02, 0, W+1, .25, dep+1, floor); m.b(0, .2, dep/2, W, h-.2, .5, back); [m.b(-W/2+i*1.65, .2, dep/2-.3, .16, h-.2, .16, back, f=.8) for i in range(int(W/1.65)+1)]
    for i in range(n+1):
        x = -W/2+i*w; [m.b(x, 0, z, .95, h, .95, post) for z in (-dep/2, dep/2)]
        if trim: m.b(x, 0, -dep/2, 1.4, 1.2, 1.4, trim); m.b(x, h-1, -dep/2, 1.4, .5, 1.4, trim)
        m.b(x, .2, 0, .4, 5.2, dep-.6, back, f=.9)
        for s in (-1, 1):
            if 0 <= i+(s-1)/2 < n: m.bar((x+s*.3, h-2.4, -dep/2), (x+s*2, h-.3, -dep/2), .4, .45, post, .9)
    m.b(0, h-.4, -dep/2, W+1.6, .8, .8, post, f=.9); m.b(0, h-.4, dep/2, W+1.6, .8, .8, post, f=.9)
    for i in range(n):
        x = -W/2+(i+.5)*w; m.use('Grass').b(x, .25, 1, w-1, .22, dep-3, HAY, f=.95); m.use(None)
        m.b(x, .5, -dep/2, w-1.1, 3.1, .35, door); [m.b(x, y, -dep/2-.22, w-1.1, .35, .2, door, f=.75) for y in (.7, 3.1)]; m.bar((x-w/2+.8, .9, -dep/2-.24), (x+w/2-.8, 3.2, -dep/2-.24), .2, .35, door, .75); m.bc(x+w/2-1.2, 2.4, -dep/2-.35, .3, .3, .2, GOLD)
def yard(m, W, D, path, seed=2):
    r = random.Random(seed); m.use('Sand').b(0, -.05, -D*.18, W-10, .16, D*.52, path); [m.b(r.uniform(-W/2+7, W/2-7), .02, r.uniform(-D/2+4, 2), r.uniform(1, 3), .14, r.uniform(.8, 2), path, (0, r.uniform(0, 90), 0), r.uniform(.86, 1.1)) for _ in range(40)]; m.use(None)
def thatch():
    m = G(); yard(m, 66, 52, 0xBE9A66)
    with m.at(-4, 0, 9):
        stalls(m, 5, back=0x94683E, door=0x7A4E2C); m.roof(0, 10.6, -.5, 21, 38, 8, THATCH, 0x7A5A30, 0xA8874C, .9, 90, 5); m.use('Sand'); [m.b(-17.6+i*1.5, 9.7-.2*(i % 2), -11.1, 1.2, 1, .3, THATCH, f=.86+.1*(i % 2)) for i in range(24)]; m.use(None)
        board(m, 0, 11.3, -10.9, 12); [lampk(m, x, 8.2, -7.3) for x in (-16.4, 16.4)]
    fence(m, (17, -14), (30, -14)); fence(m, (30, -14), (30, 18)); fence(m, (17, 18), (30, 18)); heap(m, 27, 13, .9)
    trough(m, -14, -4); trough(m, -4, -4, 5, WOOD, HAY); saddles(m, -25, -4, 25); bale(m, -27, 6); bale(m, -27, 8.2); bale(m, -27, 7, 1.6, 10); m.pot(-20, -9, 1); return m
def tile():
    m = G(); yard(m, 72, 54, 0xC8A877)
    with m.at(-6, 0, 9): stalls(m, 5, h=11.5, trim=0x9C6A3A, back=TEAK, door=0x8C2F2A); m.b(0, -.05, 0, 36, .5, 16, 0xA8593C)
    with m.at(-6, 0, 9, 90): m.thai(11.5, 20, 39, 9, CLAY, DARK, TEAK)
    with m.at(-6, 0, 0): m.b(0, 11.2, -.2, 11, .5, 5, TEAK); [m.b(x, 0, -2.2, .8, 11, .8, TEAK) for x in (-5, 5)]; m.thai(11.6, 11, 8.5, 6, 0xC25A30, DARK, 0x8C2F2A); [m.bar((x, 11.3, -2.4), (x, 11.3, -4.9), .4, .5, TEAK) for x in (-4.2, 4.2)]; board(m, 0, 8.7, -4.8, 9.6, 0x8C2F2A); [lampk(m, x, 8.2, .2) for x in (-13.2, 13.2)]
    with m.at(22, 0, 10):
        m.b(0, 0, 0, 13, .6, 13, 0xA8593C); [m.b(x, .6, z, .8, 8.6, .8, TEAK) for x in (-5.6, 5.6) for z in (-5.6, 5.6)]; m.b(0, .6, 5.6, 11, 8.4, .5, TEAK); m.b(0, .6, -4.6, 9.6, 2.9, 1.8, 0x8A5230); m.b(0, 3.5, -4.6, 10.2, .35, 2.3, 0x6B4326); m.thai(9, 14, 15, 7, CLAY, DARK, TEAK)
        shoe(m, 3.4, 5.6, 5.2, .8); m.use('Fabric'); [m.b(-3+1.6*i, 5, 5.2, .9, 2.2, .3, (RED, 0x24405F, 0x2E5A3A)[i]) for i in range(3)]; m.use(None); m.pot(-3.6, -4.6, .7, 3.85); m.b(2.6, 3.85, -4.6, 1.4, .8, 1.1, GOLD)
    trough(m, -18, -4, 6, 0x7A4A2A); trough(m, -26, 6, 5, 0x7A4A2A, HAY, 90); saddles(m, 23, -5); bale(m, 32, -2, 0, 80); bale(m, 32, 2, 0, 90); [m.flag(x, 0, -8, 12, 0xB3261E, GOLD) for x in (-31, 31)]; [m.pot(x, -3.4, 1.1) for x in (-12, .4)]
    fence(m, (-34, -20), (-14, -20)); fence(m, (17, -20), (34, -20)); return m
# รหัสคนขาย: ชื่อแบบ, ตัวสร้าง, กว้าง, ลึก, กลางโรง x, ม้าในคอก, ม้าโชว์ (แบบ, x, z, หัน), นายม้า (x, z, หัน)
SITES = dict(
    stable=('โรงม้าเรือนไทย', tile, 72, 54, -6, ('Horse6', 'Horse5', 'Horse3', 'Horse7', 'Horse4'), ('Horse8', 1, -14, 58), (13, -5, 4)),
    stable2=('โรงม้ามุงแฝก', thatch, 66, 52, -4, ('Horse13', 'Horse6', 'Horse3', 'Horse9', 'Horse7'), ('Horse', 24, 2, 28), (7.5, -10, 6)))
def fill(b, id_, DATA):
    """ม้าในคอก ม้าโชว์ และนายม้า (คุยเพื่อเปิดหน้าซื้อม้า)"""
    title, _, W, D, cx, row, show, man = SITES[id_]
    def horse(kind, x, z, yaw=0, y=.45):
        q = b.at(x, y, z, yaw); K.horse(q, 0x6E3D25, name='StableHorse') if kind == 'Horse' else animals.build(q, kind, 'StableHorse')
    for i, k in enumerate(row): horse(k, cx-16.5+6.6*(i+.5), 6)
    horse(show[0], *show[1:], y=.12)
    q = b.at(man[0], .14, man[1], man[2]); m = K.person(q, id_, folk='stable', cloth=0x2E5A3A, top=0xD9A441); m.o.tag('NPC').attr(NpcId=id_, DisplayName='นายม้า', Title=title); DATA['npcs'].append((id_, 'นายม้า', title, *[round(v, 1) for v in q.p]))
