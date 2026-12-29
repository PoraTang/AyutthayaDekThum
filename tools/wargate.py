"""ประตูศึก: ประตูกรุงศรีที่ลานตลาด และสนามศึกที่ 1 ค่ายผาเสือดำ (กติกาอยู่ที่ src/server/WarGate.lua)
ด้านหน้าของประตูคือ -Z   ในสนาม ทางเข้าอยู่ +Z บอสอยู่ -Z   จุดที่ชื่อ At_... คือจุดที่เซิร์ฟเวอร์ใช้วางคนและศัตรู"""
import math, random
from rbx import *
import kit as K
Q = dict(solid=False, shadow=False); WOOD, DARK, TEAK, GOLD, STONE = 0x6B4A2C, 0x4A2E1A, 0x8A5A34, 0xD9A233, 0x9C968A
BRICK, PURPLE, RED, THATCH = 0xA8563A, 0x5C3468, 0xB3262E, 0xC9A55A
AT = (-125, 8)                                      # ลานตลาดกลางเมือง (สตัด)
def banner(b, x, z, h, c, y=0, name=None, k=1.):
    m = b.at(x, y, z).model(name or 'Banner'); m.cyl(0, 0, 0, .5*k, h, DARK, 'Wood'); m.ball(0, h, 0, 1.1*k, GOLD, 'Metal', shadow=False); m.box(-1.9*k, h-1, 0, 3.8*k, .3, .3, DARK, 'Wood', shadow=False)
    m.box(-2.1*k, h-1-5.6*k, 0, 3.2*k, 5.6*k, .18, c, 'Fabric', name='Cloth', **Q); m.box(-2.1*k, h-1.4-5.6*k, 0, 3.2*k, .5, .22, GOLD, 'Fabric', name='Cloth', **Q); m.part(-2.1*k, h-1-2.6*k, 0, 1.3*k, 1.3*k, .24, GOLD, 'Fabric', r=(0, 0, 45), name='Cloth', **Q); return m
def fire(b, x, y, z, s=1., lit=True):
    p = b.box(x, y, z, .6*s, .5*s, .6*s, 0xFF8A2A, 'Neon', name='Flame', **Q); Inst('Fire', 'Fire', p, size=4.0*s, heat=8.0); b.light(p, 0xFF9A3C, 26, 1.3, tag='WarLight') if lit else None; return p
def brazier(b, x, z, y=0): m = b.at(x, y, z); m.cyl(0, 0, 0, 2, .5, STONE, 'Slate'); m.cyl(0, .5, 0, .8, 3.4, STONE, 'Slate'); m.cyl(0, 3.9, 0, 2.6, .8, 0x3A3634, 'Metal'); fire(m, 0, 4.7, 0)
def drum(b, x, z, yaw=0):
    m = b.at(x, 0, z, yaw).model('WarDrum'); [m.part(q*1.9, 2.1, e*.9, .5, 4.6, .5, WOOD, 'Wood', r=(0, 0, q*8)) for q in (-1, 1) for e in (-1, 1)]; m.box(0, 4.4, 0, 4.6, .4, 2.2, WOOD, 'Wood')
    for l, d, c, mt in ((3.6, 3.4, 0x9C1F1B, 'Wood'), (3.8, 2.9, 0xE8DEC4, 'Fabric'), (3.9, .9, 0x2A1A12, 'Fabric')): m.part(0, 3.9, 0, l, d, d, c, mt, r=(0, 90, 0), shape=2)
def mark(b, name, x, y, z, yaw=0): return b.part(x, y, z, 1, 1, 1, 0xFF00FF, r=(0, yaw, 0), name='At_'+name, tr=1.0, **Q)
def gate(F, B_):
    """ประตูกรุงศรี: หอคู่ก่ออิฐ หลังคาวัด แสงทองในช่องประตู"""
    b = B_(F, AT[0], 0, AT[1], 180).model('WarGate'); b.o.tag('WarGate'); r = random.Random(5); lt = shade(BRICK, 1.1)
    b.box(0, -1, -1, 27, 1.35, 15, 0xB7A98C, 'Sandstone'); b.box(0, -1, -9.4, 13, 1.15, 2.4, 0xC4B798, 'Sandstone')
    for q in (-1, 1):
        x = q*9.4; b.box(x, -2, 0, 8, 16, 8.6, BRICK, 'Brick'); [b.box(x, y, 0, 8.7, .7, 9.3, STONE, 'Slate', shadow=False) for y in (.2, 7, 14)]
        [b.box(x+a*3.1, 14.7, c*3.4, 1.8, 2, 1.8, lt, 'Brick', shadow=False) for a in (-1, 0, 1) for c in (-1, 0, 1) if a or c]
        b.box(x, 9, -4.4, 1.5, 3, .3, 0x2A1D16, 'Slate', **Q); [b.box(x+r.uniform(-3, 3), r.uniform(1.4, 13), -4.34, 1.3, .5, .14, shade(BRICK, r.uniform(.78, 1.2)), 'Brick', **Q) for _ in range(9)]
        b.box(q*18.4, -2, .6, 10.2, 10.6, 4.4, shade(BRICK, .95), 'Brick'); b.box(q*18.4, 8.6, .6, 10.6, .6, 5, STONE, 'Slate', shadow=False); [b.box(q*(14.6+2.6*i), 9.2, .6, 1.5, 1.6, 1.8, lt, 'Brick', shadow=False) for i in range(4)]
        banner(b, q*9.4+2, -5.2, 13.4, RED); brazier(b, q*7.4, -8.2, .0)
        b.part(q*4.5, 10, 0, 2.6, 2.2, 7.6, BRICK, 'Brick', r=(0, 0, q*32))
        [b.box(q*4.8, 14.8, e*2.8, 1, 5, 1, 0x7E1F1A, 'Wood') for e in (-1, 1)]
    b.box(0, 11, 0, 11.4, 3.4, 7.6, BRICK, 'Brick'); b.box(0, 14.2, 0, 11.6, .7, 8.4, STONE, 'Slate')
    K.roof_thai(b.at(0, 0, 0, 90), 20.4, 15, 20, 7, 0xB8452A, 0x2F6B4A, tiers=2)
    b.box(0, 11.3, -4.1, 10, 2.8, .5, GOLD, 'Metal', shadow=False); b.sign(0, 12.7, -4.45, 9.4, 2.3, 'ประตูศึก', color=0x7E1F1A, tc=0xFFD98A, thick=.4)
    p = b.model('Portal'); p.o.tag('WarPortal'); g = p.box(0, .4, 1.4, 10.6, 10.6, .3, 0xFFA02E, 'Neon', name='Glow', tr=.5, **Q); b.light(g, 0xFFB24A, 30, 1.6, tag='WarLight')
    for i, (s, c) in enumerate(((7.4, 0xFF9A2E), (5.6, 0xFFB43C), (3.9, 0xFFD25A), (2.2, 0xFFF0B0))): p.part(0, 5.6, 1.1-.18*i, s, s, .14, c, 'Neon', r=(0, 0, 20+24*i), name='Ring', tr=.15, **Q)
    [b.box(0, .36+.0*i, -1.6-1.5*i, 9.4-i*.6, .06, .8, 0xFFC25A, 'Neon', tr=.2+.13*i, **Q) for i in range(5)]
    b.part(0, 3.4, -1.2, 9, 5, 2, 0xFFFFFF, name='Enter', tr=1.0, solid=False); drum(b, 19, -5.4, 20); drum(b, -19, -5.4, -20)
def tower(b, x, z, burn=None):
    m = b.at(x, 0, z).model('Tower'); [m.part(a*2.9, 5.8, c*2.9, .8, 12, .8, WOOD, 'Wood', r=(c*4, 0, -a*4)) for a in (-1, 1) for c in (-1, 1)]; m.box(0, 11.4, 0, 8, .6, 8, TEAK, 'WoodPlanks', name='Deck')
    for a in (-1, 1): m.box(a*3.8, 12, 0, .35, 1.7, 7.6, WOOD, 'Wood', shadow=False); m.box(0, 12, a*3.8, 7.6, 1.7, .35, WOOD, 'Wood', shadow=False); [m.box(a*3.5, 12, c*3.5, .5, 6.2, .5, WOOD, 'Wood', shadow=False) for c in (-1, 1)]; m.part(0, 5.4, a*3, 7.4, .5, .5, WOOD, 'Wood', r=(0, 0, 50*a), shadow=False)
    [m.box(0, 18+.8*i, 0, 10-1.9*i, .84, 10-1.9*i, shade(THATCH, 1-.08*(i % 2)), 'Fabric') for i in range(5)]
def logs(b, x0, z0, x1, z1, h=11, skip=()):
    n = int(math.hypot(x1-x0, z1-z0)/2.7); r = random.Random(int(x0*3+z1)); yw = -math.degrees(math.atan2(z1-z0, x1-x0))
    for i in range(n+1): x, z, H = x0+(x1-x0)*i/n, z0+(z1-z0)*i/n, h+r.uniform(-.7, .7); b.cyl(x, -1, z, 2.6, H+1, shade(WOOD, r.uniform(.86, 1.12)), 'Wood'); b.part(x, H+.7, z, 1.5, 1.5, 1.5, shade(TEAK, 1.1), 'Wood', r=(45, 0, 45), **Q)
    b.part((x0+x1)/2, h*.62, (z0+z1)/2, math.hypot(x1-x0, z1-z0), .7, 3, DARK, 'Wood', r=(0, yw, 0), shadow=False)
def battle1(parent):
    """ค่ายผาเสือดำ กว้าง 190 ลึก 250"""
    b = B(parent, 0, 0, 0).model('Battle1'); r = random.Random(11); W, D = 190, 250
    b.o.set('PrimaryPart', Raw('<Ref name="@">%s</Ref>' % mark(b, 'Origin', 0, 0, 0).id))
    b.box(0, -8, 0, W+60, 8, D+60, 0xB3A56C, 'Ground', name='Floor'); b.box(0, -.15, 8, 26, .2, 180, 0xA08A5C, 'Sand', shadow=False); b.cyl(0, -.12, -78, 86, .22, 0x9A8258, 'Sand', shadow=False)
    for _ in range(70):
        x, z = r.uniform(-88, 88), r.uniform(-118, 118); b.part(x, .02, z, r.uniform(4, 13), .1, r.uniform(3, 9), r.choice((0x93A552, 0xB09E60, 0x86994A, 0xBBA86C)), 'Grass' if r.random() < .6 else 'Ground', r=(0, r.uniform(0, 90), 0), shadow=False)
    # หน้าผาหินล้อมรอบ สูงจนมองไม่เห็นข้างนอก
    for i in range(46):
        a = i/46*2*math.pi; ex, ez = 101*math.copysign(abs(math.cos(a))**.55, math.cos(a)), 131*math.copysign(abs(math.sin(a))**.55, math.sin(a)); north = ez < -60; h = r.uniform(34, 46)+(18 if north else 0)
        b.part(ex, h*.38-3, ez, r.uniform(19, 26), h, r.uniform(19, 26), shade(0x8A9858 if i % 2 else 0x96905E, r.uniform(.88, 1.08)), 'Slate', r=(r.uniform(-7, 7), r.uniform(0, 90), r.uniform(-7, 7)), name='Cliff')
        b.part(ex*1.13, h*.8-2, ez*1.12, r.uniform(26, 34), h*1.25, r.uniform(26, 34), shade(0x7A7268, r.uniform(.86, 1.12)), 'Slate', r=(r.uniform(-6, 6), r.uniform(0, 90), r.uniform(-6, 6)), name='Cliff')
    for x, z, w, d in ((-93, 0, 4, 256), (93, 0, 4, 256), (0, 123, 190, 4), (0, -122, 190, 4)): b.box(x, 0, z, w, 90, d, 0, name='Wall', tr=1.0, shadow=False)          # กำแพงใสกันหลุดออกไป
    # ค่ายฝ่ายเรา
    K.tent(b.at(-24, 0, 106, 150), 0xB9402E, GOLD); K.tent(b.at(26, 0, 107, 205), 0x2F4F86, GOLD); K.campfire(b.at(-9, 0, 102)); drum(b, 12, 104, 15); [banner(b, x, 90, 15, RED) for x in (-15, 17)]; K.crates(b.at(38, 0, 96), 5)
    # หอธนูสองหอ
    for i, (x, z) in enumerate(((-40, 44), (48, 14))): tower(b, x, z); mark(b, 'Tower_%d' % (i+1), x, 12, z)
    # ธง 3 จุด: 1 หอธนู  2 กองหนุน  3 เสบียงยา
    for i, (x, z) in enumerate(((-62, 28), (62, 42), (-34, -16))):
        b.cyl(x, -.5, z, 9, 1.3, STONE, 'Slate'); b.cyl(x, .8, z, 5.4, .5, 0x7A746A, 'Slate', shadow=False); m = banner(b, x, z, 21, PURPLE, 1.2, 'Flag_%d' % (i+1), 1.5); m.o.attr(Flag=i+1); m.part(0, 2.6, 0, 3, 5, 3, 0xFFFFFF, name='Pole', tr=1.0, solid=False)
        mark(b, 'Flag_%d' % (i+1), x, 1, z)
    # ค่ายกองหนุนและกองเสบียง
    K.tent(b.at(76, 0, 58, -110), PURPLE, GOLD); K.tent(b.at(78, 0, 30, -80), 0xC98E2E, PURPLE); mark(b, 'Tent_1', 66, 3, 58); mark(b, 'Tent_2', 67, 3, 30); K.campfire(b.at(56, 0, 60))
    K.tent(b.at(-54, 0, -24, 60), 0x3F6B4A, 0xE8DEC4); K.crates(b.at(-44, 0, -28), 6); K.crates(b.at(-22, 0, -26), 5)
    for i in range(5): p = b.cyl(-46+i*3.4, 0, -10+(i % 2)*2, 2.2, 2.6, 0x7A4A2A, 'Wood'); b.cyl(-46+i*3.4, 2.6, -10+(i % 2)*2, 1.7, .3, 0x58C878, 'Neon', **Q)
    K.tent(b.at(-74, 0, 46, 100), PURPLE, GOLD); K.campfire(b.at(-58, 0, 46))
    for x, z, s, yw in ((-20, 66, 5, 10), (24, 58, 6, 40), (-72, 78, 7, 70), (74, 84, 7, 20), (14, 22, 5, 60), (-12, 30, 4.5, 15), (-80, 2, 6, 33), (78, -8, 7, 50), (34, -14, 5, 80)): b.part(x, s*.35, z, s*1.3, s, s, shade(0x6E6860, r.uniform(.9, 1.1)), 'Slate', r=(8, yw, 7), name='Rock')
    for x, z, yw in ((0, 48, 4), (-32, 72, 24), (36, 32, -30), (10, -8, 8)): m = b.at(x, 0, z, yw).model('Spikes'); m.box(0, 1.1, 0, 11, .8, .8, WOOD, 'Wood'); [m.part(-4.6+2.3*i, 1.6, .2, .5, 4.6, .5, TEAK, 'Wood', r=(48*(1 if i % 2 else -1), 0, 0), shadow=False) for i in range(5)]
    # กำแพงซุงและประตูค่ายใน
    logs(b, -92, -40, -8, -40); logs(b, 8, -40, 92, -40); [b.cyl(q*7, -1, -40, 3.4, 18, DARK, 'Wood') or b.ball(q*7, 17.6, -40, 3.6, 0xE9E0C8, 'Slate', shadow=False) for q in (-1, 1)]; b.box(0, 14, -40, 17, 2, 2, DARK, 'Wood'); b.sign(0, 11.4, -38.8, 11, 3, 'ผาเสือดำ', color=0x2A1D16, tc=0xE9C46A)
    d = b.model('Door'); [d.box(q*2.9, 0, -40, 5.7, 12, 1.2, shade(WOOD, .9), 'WoodPlanks', name='Leaf') for q in (-1, 1)]; [d.box(0, y, -39.2, 11.4, .9, .5, 0x3A3634, 'Metal', shadow=False) for y in (2.4, 8.6)]
    # ลานบอส
    for i in range(10): a = i/10*2*math.pi+.3; x, z = math.cos(a)*48, -80+math.sin(a)*37; brazier(b, x, z) if abs(x) > 12 or z < -80 else None
    K.tent(b.at(0, 0, -112, 0), 0x2A2226, GOLD); [banner(b, x, -106, 20, 0x2A2226, k=1.3) for x in (-20, 22)]; [K.crates(b.at(x, 0, -110), 5) for x in (-38, 36)]
    mark(b, 'Start', 0, 3, 94); mark(b, 'Inner', 0, 3, -30); mark(b, 'Boss', 0, 3, -84); mark(b, 'Yard', 0, 3, -78)
    for i, (x, z) in enumerate(((2, 34), (-6, 12), (4, -14), (22, 4))): mark(b, 'Field_%d' % (i+1), x, 3, z)
def chest(parent):
    b = B(parent, 0, 0, 0).model('Chest'); b.o.set('PrimaryPart', Raw('<Ref name="@">%s</Ref>' % b.part(0, .5, 0, 1, 1, 1, 0, name='Origin', tr=1.0, **Q).id)); b.cyl(0, 0, 0, 15, 1, STONE, 'Slate'); b.cyl(0, 1, 0, 12, .6, 0x7E1F1A, 'Wood')
    b.box(0, 1.6, 0, 7.4, 3.2, 4.8, 0x7A3A22, 'Wood'); [b.box(x, 1.6, 0, .6, 3.3, 5, GOLD, 'Metal') for x in (-3.5, 0, 3.5)]; g = b.box(0, 4.6, 0, 6.6, .6, 4, 0xFFD24A, 'Neon', **Q); b.light(g, 0xFFD76A, 40, 2.2, tag='WarLight'); r = random.Random(1)
    [b.part(r.uniform(-2.8, 2.8), 5.3+r.uniform(0, .6), r.uniform(-1.6, 1.6), .7, .7, .7, (0xFFD24A, 0x49E8A0, 0xE8413A, 0x5AC8F0)[i % 4], 'Neon' if i % 2 else 'Metal', r=(30*i, 20*i, 0), **Q) for i in range(14)]
    b.part(0, 6.2, 2.8, 7.4, 3.2, .7, 0x7A3A22, 'Wood', r=(20, 0, 0)); [b.part(x, 6.2, 2.7, .6, 3.3, .9, GOLD, 'Metal', r=(20, 0, 0)) for x in (-3.5, 0, 3.5)]
