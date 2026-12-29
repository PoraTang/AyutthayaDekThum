"""สถานที่ใหม่บนผังเมือง 2: หมู่บ้านเลี้ยงช้าง วัดร้างกลางป่า ด่านทหาร ท่าสำเภา และลานหลังบ้าน (มีตัวสุ่มของตัวเอง)"""
import math, random
from rbx import *
import kit as K, decor as D, grand as GR, animals
r = random.Random(6021); Q = dict(solid=False, shadow=False); WOOD, DARK, TILE, THATCH = 0x6B4A2C, 0x4A2E1A, 0xB4532E, 0xA8894C
def post_sign(b, text, w=13, h=3.4, yaw=0):
    b = b.at(0, 0, 0, yaw); [b.box(x, -1, 0, .8, 8.4, .8, DARK, 'Wood') for x in (-w/2+.6, w/2-.6)]; b.sign(0, 5, 0, w, h, text); b.box(0, 8.6, 0, w+2, .5, 1.8, TILE, 'ClayRoofTiles', shadow=False)
def shed(b, W=18, L=14, h=9, roof=THATCH, mat='Grass'):
    """ศาลาโล่งหลังคาจั่ว"""
    b = b.model('Shed'); [b.box(x, -1, z, .9, h+1, .9, DARK, 'Wood') for x in (-W/2+1, W/2-1) for z in (-L/2+1, L/2-1)]; b.box(0, h-.5, -L/2+1, W, .6, .6, DARK, 'Wood', shadow=False); b.box(0, h-.5, L/2-1, W, .6, .6, DARK, 'Wood', shadow=False)
    b.slopes(0, h, 0, -.2, W+3, 5, L+3, .6, roof, mat); return b
def ring(b, rx, rz, n, h, gap):
    for i in range(n):
        a = i*2*math.pi/n
        if any(abs((a-g+math.pi) % (2*math.pi)-math.pi) < w for g, w in gap): continue
        b.cyl(math.cos(a)*rx, -1, math.sin(a)*rz, 2.2, h+r.uniform(-.5, .8), shade(WOOD, r.uniform(.88, 1.12)), 'Wood')
def elephants(F, B_):
    b = B_(F['Outskirts'], -1080, 0, -1330).model('ElephantVillage'); c = b.at(-26, 0, -10); ring(c, 44, 44, 46, 9, [(.25, .2)])
    for i in range(30):          # ราวคอกสองชั้น
        a = (i+.5)*2*math.pi/30; d = (a-.25+math.pi) % (2*math.pi)-math.pi
        if abs(d) < .3: continue
        for y in (3, 6): c.at(math.cos(a)*44, y, math.sin(a)*44, -math.degrees(a)).box(0, 0, 0, .7, .7, 9.6, WOOD, 'Wood', shadow=False)
    [c.at(math.cos(.25+k*.24)*44, 0, math.sin(.25+k*.24)*44).box(0, -1, 0, 3, 14, 3, DARK, 'Wood') for k in (-1, 1)]; g = c.at(math.cos(.25)*44, 0, math.sin(.25)*44, 90-math.degrees(.25)); g.box(0, 13, 0, 24, 1.4, 2, 0x7E1F1A, 'Wood'); g.sign(0, 9.4, 0, 17, 3.6, 'หมู่บ้านเลี้ยงช้าง', color=0x7E1F1A)
    for kind, x, z, yw in (('Elephant1', -16, -14, 30), ('Elephant1', 8, 12, 200), ('Elephant1', 60, 30, 70)): animals.build(c.at(x, -5.2 if x == 60 else 0, z, yw), kind, 'VillageElephant')
    for x, z in ((-22, 20), (20, -22), (-8, -30)): D.haystack(c.at(x, 0, z))
    t = c.at(-30, 0, -8, 90); t.box(0, 0, 0, 12, 2.6, 4, WOOD, 'WoodPlanks'); t.box(0, 2.3, 0, 11, .3, 3, 0x4F8FA8, 'Glass', **Q)
    s = b.at(34, 0, -34, 200); shed(s, 22, 14); D.bench(s.at(-4, 0, 2)); D.bench(s.at(5, 0, 2)); [D.jar(s.at(-9+i*2.2, 0, 5), 1) for i in range(3)]; D.drum(s.at(7, 0, -3)); [K.crates(b.at(48, 0, -20), 4)]
    K.lamp(b.at(22, 0, -14)); K.lamp(b.at(6, 0, 44)); K.lamp(b.at(-52, 0, 46)); D.well(b.at(4, 0, 52))
def ruin(F, B_):
    b = B_(F['Outskirts'], -1470, 0, -1800).model('ForestRuin'); G = GR.K
    p = b.at(-4, 0, -16); K.prang(p, .95, K.OLD, ruined=True)
    for x, z in ((-44, -36), (40, -38), (-44, 36)): q = b.at(x, 0, z); q.R = mm(q.R, rot(r.uniform(-5, 5), r.uniform(0, 90), r.uniform(-5, 5))); K.chedi(q, .42, 0x8E7B66, mat='Brick')
    for x, z, yw, L in ((-48, -56, 0, 34), (24, -56, 0, 84), (-66, -26, 90, 56), (-66, 42, 90, 26), (66, -42, 90, 26), (66, 8, 90, 48), (-22, 56, 0, 86)): K.broken_wall(b.at(x, 0, z, yw), L)
    h = b.at(20, 0, 32, 90); h.box(0, -1, 0, 24, 2.6, 52, 0x8E6B52, 'Brick'); K.broken_columns(h.at(0, 1.6, 2), 5); K.buddha(h.at(0, 1.6, 20, 0), .7)
    for i in range(26): b.part(r.uniform(-56, 56), .2, r.uniform(-48, 50), r.uniform(1.2, 3), r.uniform(.7, 1.6), r.uniform(1, 2), shade(K.OLD, r.uniform(.8, 1.1)), 'Brick', r=(r.uniform(-15, 15), r.uniform(0, 90), r.uniform(-15, 15)), solid=False, shadow=False)
    for x, z in ((-22, 14), (50, 4)): K.tree(B_(F['Nature'], -1470+x, 0, -1800+z), 'bodhi', 1.15)
    for x, z in ((-56, 20), (30, -20)): K.tree(B_(F['Nature'], -1470+x, 0, -1800+z), 'dead', 1)
    post_sign(b.at(38, 0, 80), 'วัดร้างกลางป่า', yaw=140)
def guard(F, B_):
    b = B_(F['Outskirts'], 925, 0, 930).model('GuardPost'); C = 0x35507E
    for x, z, yw in ((-42, -28, -90), (-46, 8, -90), (-24, 34, 200)): K.tent(b.at(x, 0, z, yw), C, 0xD9A233)
    K.campfire(b.at(36, 0, -4)); [D.bench(b.at(36+math.cos(a)*11, 0, -4+math.sin(a)*11, 90-math.degrees(a))) for a in (.6, 2.5, 4.2)]
    for x, z, yw, L in ((-57, -58, 0, 30), (28, -58, 0, 58), (-72, -14, 90, 64), (-34, 58, 0, 72), (66, -38, 90, 36), (70, 34, 90, 26)): K.palisade(b.at(x, 0, z, yw), L)
    t = b.at(42, 0, -40).model('WatchTower')             # หอยาม
    [t.box(x, -1, z, 1.3, 25, 1.3, DARK, 'Wood') for x in (-5, 5) for z in (-5, 5)]; t.box(0, 18, 0, 13, .8, 13, WOOD, 'WoodPlanks'); [t.box(x, 18.8, z, *s, WOOD, 'WoodPlanks') for x, z, s in ((-6, 0, (.5, 3, 12)), (6, 0, (.5, 3, 12)), (0, -6, (12, 3, .5)))]; t.pyramid(0, 24, 0, 17, 17, 7, TILE, 'ClayRoofTiles')
    for y in (6, 12): [t.box(x, y, 0, .6, .6, 10, WOOD, 'Wood', shadow=False) for x in (-5, 5)]; [t.box(0, y, z, 10, .6, .6, WOOD, 'Wood', shadow=False) for z in (-5, 5)]
    [t.box(0, i*1.5, 6.4+(12-i)*.9, 5, .5, 1.2, WOOD, 'WoodPlanks', shadow=False) for i in range(1, 13)]
    s = b.at(46, 0, 36, 90); shed(s, 24, 14, 10); s.box(0, 0, 4, 18, 2.4, 3, WOOD, 'WoodPlanks'); s.box(0, 2.1, 4, 17, .3, 2.2, 0x4F8FA8, 'Glass', **Q); D.haystack(s.at(-7, 0, -2))
    K.flag(b.at(24, 0, -50), 'siam', 28); D.rack(b.at(-26, 0, -34)); K.crates(b.at(-28, 0, 12), 5); [D.jar(b.at(-20+i*2.4, 0, 18), 1.1) for i in range(3)]; [K.lamp(b.at(x, 0, z)) for x, z in ((-2, -52), (44, 55), (-60, 30))]
    m = b.at(34, 0, 0); m.cyl(0, 0, 0, 15, .16, 0xCDB58C, 'Sandstone', **Q); i = m.box(0, 0, 0, 34, 14, 34, 0xFFFFFF, tr=1.0, solid=False, shadow=False, name='RestArea'); i.tag('RestPoint'); post_sign(b.at(16, 0, -32), 'ด่านทหาร จุดพักเติมเลือด', 19, yaw=20)
    for x, z, yw in ((-6, -48, 20), (6, 50, 200), (21, 8, 60)): K.person(B_(F['NPCs'], 925+x, 0, 930+z, yw), 'Guard', cloth=0x7E1F1A, top=0xB3261E, hat='wide', hatc=0x7E1F1A, prop='spear', folk='g%d' % r.choice((13, 14, 15, 16)))
def port(F, B_, edge):
    """edge = x ของขอบน้ำที่ท่า"""
    X, Z = edge, 1700; b = B_(F['Villages'], X-28, 0, Z).model('JunkPort'); n = 15
    [b.box(0, -.6, -42+(i+.5)*84/n, 56, 1.2, 84/n-.12, shade(0x9A6C40, r.uniform(.9, 1.08)), 'WoodPlanks', shadow=False) for i in range(n)]
    for z in (-30, 0, 30):       # สะพานท่าสามสะพาน
        for i in range(8): b.box(28+4+i*8, -.5, z, 7.9, 1, 10, shade(0x9A6C40, r.uniform(.92, 1.06)), 'WoodPlanks', shadow=False); [b.cyl(28+4+i*8, -14, z+k*4.7, 1.2, 16.5, DARK, 'Wood', shadow=False) for k in (-1, 1)] if i % 2 else None
        K.lamp(b.at(90, .5, z+3.6), 7)
    c = b.at(20, .6, 15); c.box(0, 0, 0, 2.4, 24, 2.4, DARK, 'Wood'); c.part(7, 23, 0, 24, 1.2, 1.2, DARK, 'Wood', r=(0, 0, 14)); c.box(17, 10, 0, .2, 15, .2, 0x2B2B2B, **Q); c.box(17, 6, 0, 4, 4, 4, 0x9A6E3E, 'WoodPlanks', shadow=False)      # คานยกของ
    for x, z in ((-14, -30), (-2, -34), (10, -22), (-16, 24), (4, 34), (14, -36)): K.crates(b.at(x, .6, z, r.uniform(0, 90)), 6)
    s = shed(b.at(-14, .6, -6, 90), 24, 16, 10, TILE, 'ClayRoofTiles'); D.goods(s.at(-5, 0, 0), 2); D.goods(s.at(6, 0, 0), 5); K.flag(b.at(24, .6, -38), 'siam', 26); post_sign(b.at(-30, 0, -46), 'ท่าสำเภา', yaw=60)
def backyard(b, k):
    if k == 'well': D.well(b); D.jar(b.at(4.6, 0, 2), 1); D.jar(b.at(4.8, 0, -1), .8); D.bench(b.at(0, 0, 5.6))
    elif k == 'garden':
        q = b.model('Garden'); [GR.veg(q, x, -7.6, 11, 7) for x in (-7, 7)]; GR.fence(q, -14, -10, 14, -10); GR.fence(q, -14, 10, -4, 10); GR.fence(q, 4, 10, 14, 10); GR.fence(q, -14, -10, -14, 10); GR.fence(q, 14, -10, 14, 10); q.box(12, 0, 8, .4, 6, .4, DARK, 'Wood', **Q); q.box(12, 4, 8, 4, .4, .4, DARK, 'Wood', **Q); q.ball(12, 6, 8, 1.5, 0xC9A76B, 'Fabric', **Q)
    else:
        q = b.model('Playground'); q.cyl(0, -.3, 0, 26, .42, 0xCDB07A, 'Sand', **Q)
        [q.box(-7, -1, z, .7, 10, .7, DARK, 'Wood') for z in (-4, 4)]; q.box(-7, 9, 0, .7, .7, 9.4, DARK, 'Wood'); [q.box(-7, 2, z, .12, 7, .12, 0xD8C39A, **Q) for z in (-1.5, 1.5)]; q.box(-7, 1.8, 0, 1.4, .3, 3.6, WOOD, 'WoodPlanks')          # ชิงช้า
        q.box(6, 0, 0, 1.2, 1.7, 1.6, DARK, 'Wood'); q.part(6, 1.9, 0, 1.4, .35, 13, 0xA8683E, 'WoodPlanks', r=(9, 0, 0)); [D.jar(q.at(x, 0, 9), .8) for x in (-1, 1.6)]; D.bench(q.at(0, 0, -9.4))      # ไม้กระดก
        K.tree(b.at(12, 0, 9), 'mango', .9)
# ---- แพข้ามฟาก: ท่าโปรตุเกส <-> ท่าบาทหลวง (ขยับด้วย src/client/Ferry.lua กับ src/server/Ferry.lua) ----
FA, FB, DOCK = (262, 1186), (560, 1120), (62.5, 176.5)      # แนวข้าม และระยะที่แพจอดสองฝั่ง
def ferry(F, B_):
    L = math.dist(FA, FB); u = ((FB[0]-FA[0])/L, (FB[1]-FA[1])/L); yaw = math.degrees(math.atan2(u[0], u[1])); P = lambda s: (FA[0]+u[0]*s, FA[1]+u[1]*s)      # +Z ของโมเดลชี้ไปฝั่งบาทหลวง
    for s0, s1, d, nm in ((8, 34, 1, 'ท่าแพ ฝั่งโปรตุเกส'), (231, 205, -1, 'ท่าแพ ฝั่งบาทหลวง')):
        c = P((s0+s1)/2); b = B_(F['Bridges'], c[0], 0, c[1], yaw+(0 if d > 0 else 180)).model('FerryPier'); l = abs(s1-s0); n = 9
        [b.box(0, 0, -l/2+(i+.5)*l/n, 22, 1, l/n-.08, shade(0x9A6C40, r.uniform(.92, 1.06)), 'WoodPlanks', shadow=False) for i in range(n)]; b.part(0, .1, -l/2-4, 22, .8, 8.6, 0x9A6C40, 'WoodPlanks', r=(-6.8, 0, 0), shadow=False)
        b.box(0, .72, l/2+.3, 21, .32, 1.7, shade(0x9A6C40, .85), 'WoodPlanks', shadow=False)      # แผ่นพาดปิดร่องระหว่างท่ากับแพ
        for x in (-10.4, 10.4):
            [b.cyl(x, -14, z, 1.3, 17.5, DARK, 'Wood') for z in (-l/2+2, 0, l/2-1.2)]; [b.box(x, y, .4, .4, .4, l-3, WOOD, 'Wood', shadow=False) for y in (2, 3.2)]
        K.lamp(b.at(13, 0, -l/2-3)); post_sign(b.at(-17, 0, -l/2-4, 180), nm, 12, 2.8); K.person(B_(F['NPCs'], *(lambda p: (p[0], 1, p[1]))(b.world(8.4, 0, -l/2+4)[::2]), yaw+(200 if d > 0 else 20)), 'Ferryman', cloth=0x3D5F88, folk='farmer') if d > 0 else None
    c = P(DOCK[0]); e = P(DOCK[1]); b = B_(F['Bridges'], c[0], 0, c[1], yaw).model('FerryRaft'); m = b.o; m.set('ModelStreamingMode', Tok(2)); m.tag('Ferry').attr(DX=round(e[0]-c[0], 3), DZ=round(e[1]-c[1], 3), Side=0, T0=0.0)
    deck = b.box(0, 0, 0, 24, 1, 56, 0x8A5E38, 'WoodPlanks', name='Deck'); m.set('PrimaryPart', Raw('<Ref name="@">%s</Ref>' % deck.id))
    [b.box(0, 1, -27+i*3.6, 23.6, .06, 3.3, shade(0xA8764A, r.uniform(.9, 1.08)), 'WoodPlanks', **Q) for i in range(16)]
    [b.cyl(x, -1.2, 0, 2.4, .1, DARK) if False else b.part(x, -1, 0, 3.4, 2, 55, shade(WOOD, .9), 'Wood', shadow=False) for x in (-10, -3.4, 3.4, 10)]
    for x in (-11.5, 11.5):
        [b.box(x, y, 0, .5, .5, 54, WOOD, 'Wood', shadow=False) for y in (2.6, 4.4)]; [b.box(x, 1, z, .8, 4.2, .8, DARK, 'Wood', shadow=False) for z in range(-27, 28, 9)]; b.box(x, 1, 0, .6, 9, 54, 0xFFFFFF, tr=1.0, shadow=False, name='Side')
        for z in (-26.6, 26.6): b.box(x, 1, z, 1, 11, 1, DARK, 'Wood'); p = b.ball(x, 12.6, z, 1.7, 0xFFA544, 'Neon', **Q); b.box(x, 13.4, z, 2.2, .5, 2.2, TILE, 'Wood', **Q); b.light(p, 0xFFA04A, 26, 1.3)
    for z, nm in ((-27.4, 'GateA'), (27.4, 'GateB')): b.box(0, 1, z, 22, 9, .6, 0xFFFFFF, tr=1.0, shadow=False, name=nm); b.box(0, 3.4, z, 22, .6, .5, 0xB3261E, 'Wood', solid=False, shadow=False, name=nm + 'Bar')
    b.box(12.9, 5.4, 0, 2.6, .4, .4, DARK, 'Wood', **Q); b.box(11.5, 1, 0, .9, 5.2, .9, DARK, 'Wood', shadow=False); b.cyl(13.8, 3.9, 0, 1.3, 1.3, 0xC9952E, 'Metal', **Q); b.ball(13.8, 3.8, 0, .5, 0x7A5A1C, 'Metal', **Q)      # ระฆังแขวนนอกราว
