"""ด่านหน้ากรุง: จุดตั้งรับศึก "พม่าบุกกรุง" คร่อมถนนฝั่งตะวันตกก่อนถึงสะพาน   ตำแหน่งต้องตรงกับ src/shared/Siege.lua
ด้านหน้าคือ -Z หันไปทางทุ่งที่ทัพเดินมา   ไฟชื่อ Flame = ไฟสัญญาณ  Burn = ไฟไหม้ตอนด่านใกล้แตก (เซิร์ฟเวอร์เปิดปิด)"""
import random
from rbx import *
import kit as K
import wargate as G
Q = dict(solid=False, shadow=False); WOOD, DARK, TEAK, GOLD, STONE, THATCH, RED = G.WOOD, G.DARK, G.TEAK, G.GOLD, G.STONE, G.THATCH, G.RED
AT, YAW = (-862, -371), 42
def post(F, B_):
    b = B_(F, AT[0], 0, AT[1], YAW).model('SiegePost'); b.o.tag('SiegePost'); r = random.Random(9)
    def fire(x, y, z, name, size): p = b.box(x, y, z, .6, .5, .6, 0xFF8A2A, 'Neon', name=name, tr=1.0, **Q); Inst('Fire', 'Fire', p, size=size, heat=12.0)
    for q in (-1, 1):
        b.box(q*9, -1, 0, 6.6, 7.4, 7.6, STONE, 'Slate'); b.box(q*9, 6.4, 0, 7.2, .7, 8.2, 0x7A746A, 'Slate', shadow=False)              # ฐานหิน
        [b.box(q*9+r.uniform(-2.4, 2.4), r.uniform(.6, 5.4), -3.84, 1.8, .9, .16, shade(STONE, r.uniform(.8, 1.15)), 'Slate', **Q) for _ in range(6)]
        [b.box(q*9+a*2.3, 7, c*2.8, .9, 8, .9, WOOD, 'Wood') for a in (-1, 1) for c in (-1, 1)]
        for c in (-1, 1): b.part(q*9, 10.6, c*2.8, 6.4, .5, .4, TEAK, 'Wood', r=(0, 0, 50), shadow=False)
        G.banner(b, q*9+2, -4.5, 13, RED); G.logs(b, q*13.6, 4, q*21, 4, 9); G.logs(b, q*30, 8, q*48, 13, 9)
        c = b.at(q*17, 0, -11); K.cannon(c); b.box(q*17, -.6, -10, 8, .75, 10, 0x8A7A5A, 'WoodPlanks', shadow=False)
        [b.ball(q*22+(i % 3)*.9, .1+.75*(i//3), -7+(i % 2)*.5, 1, 0x2A2A2C, 'Metal', shadow=False) for i in range(5)]
        for i, (x, z) in enumerate(((9, -27), (23, -32), (37, -22))):                                                                     # ขวากหน้าด่าน เดินทะลุได้ ศัตรูจึงไม่ติด
            m = b.at(q*x, 0, z, q*(6+8*i)).model('Spikes'); m.box(0, 1.1, 0, 10, .8, .8, WOOD, 'Wood', **Q); [m.part(-4.2+2.1*k, 1.6, .2, .5, 4.6, .5, TEAK, 'Wood', r=(48*(1 if k % 2 else -1), 0, 0), **Q) for k in range(5)]
        [b.part(q*(5+3*i), 3.4+r.uniform(-1, 2), -3.7, .14, .14, 2.6, 0x4A2E1A, 'Wood', r=(r.uniform(-14, 14), r.uniform(-20, 20), 0), **Q) for i in range(3)]        # ลูกธนูปักฐาน
        for i in range(8): b.part(q*(24+(i % 4)*2.1), .7+1.1*(i//4), -4+(i//4)*.3, 2.2, 1.2, 1.5, shade(0xB79A64, r.uniform(.9, 1.08)), 'Fabric', r=(0, r.uniform(-9, 9), 0), shadow=False)   # กระสอบทราย
        fire(q*8, 7.4, -4, 'Burn', 13.0); fire(q*5, 16.4, 1, 'Burn', 10.0)
    b.box(0, 15, 0, 26, .8, 9.4, TEAK, 'WoodPlanks', name='Deck'); b.box(0, 13.6, -3.4, 12.4, 1.4, .9, DARK, 'Wood'); b.box(0, 13.6, 3.4, 12.4, 1.4, .9, DARK, 'Wood')
    for c in (-1, 1): b.box(0, 15.8, c*4.4, 26, 2.1, .4, WOOD, 'WoodPlanks'); b.box(c*12.8, 15.8, 0, .4, 2.1, 8.6, WOOD, 'WoodPlanks')
    [b.box(x, 15.8, c*3.9, .6, 6.6, .6, WOOD, 'Wood', shadow=False) for x in (-7, 7) for c in (-1, 1)]
    [b.box(0, 22.2+.85*i, 0, 18-3.1*i, .9, 11.4-2*i, shade(THATCH, 1-.08*(i % 2)), 'Fabric') for i in range(5)]
    b.box(0, 16, -4.8, 13, 2.6, .4, GOLD, 'Metal', shadow=False); b.sign(0, 17.3, -5.1, 12.4, 2.1, 'ด่านหน้ากรุง', color=0x7E1F1A, tc=0xFFD98A, thick=.3)
    K.flag(b.at(-11.5, 15.8, 2.6), 'siam', 17); K.flag(b.at(11.5, 15.8, 2.6), 'siam', 17)
    G.drum(b.at(0, 15.8, .6), 0, 0)
    for q in (-1, 1):
        s = b.at(q*13.5, 0, -17); s.cyl(0, 0, 0, 2, .5, STONE, 'Slate'); s.cyl(0, .5, 0, .8, 3.4, STONE, 'Slate'); s.cyl(0, 3.9, 0, 2.6, .8, 0x3A3634, 'Metal'); fire(q*13.5, 4.7, -17, 'Flame', 5.0)
    b.part(0, 3.4, 5.5, 5, 5, 2, 0xFFFFFF, name='Repair', tr=1.0, solid=False); G.drum(b, -13.5, 12, 20); K.crates(b.at(14, 0, 14), 5)
