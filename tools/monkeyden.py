"""รังโจรลิงข้างถนนจากบ้านสีทาไปลพบุรี: ปรางค์ร้างศิลาแลง กองของที่ขโมยมา และพ่อค้าแช่มรออยู่ริมถนน   (หน้ารังหันไปหาถนน -z)"""
import math, random
import kit as K, decor as D, caves
from rbx import *
C, R = (30, -1585), 40; MAN = (8, -1692); RED, WOOD, LAT = 0xB3261E, 0x5A3A22, 0x9A5A3C
def banana(b, k=1.0):
    for i in range(3): b.part((i-1)*.5*k, .35*k, 0, .4*k, .42*k, 1.7*k, (0xF2C632, 0xE8B928, 0xF6D24A)[i], 'SmoothPlastic', r=(14, (i-1)*24, 0), solid=False, shadow=False)
    b.ball(0, .5*k, .85*k, .4*k, 0x5A4022, solid=False, shadow=False)
def peel(b): b.ball(0, .12, 0, .5, 0xD9AE2C, solid=False, shadow=False); [b.part(math.sin(a)*.55, .08, math.cos(a)*.55, .3, .08, .9, 0xF2C632, 'SmoothPlastic', r=(0, math.degrees(a), 0), solid=False, shadow=False) for a in (.3, 2.4, 4.5)]
def wheel(b, d=5):       # ล้อเกวียนนอนพื้น
    for i in range(12): a = i*math.pi/6; b.part(math.sin(a)*d*.44, .3, math.cos(a)*d*.44, d*.25, .5, .5, WOOD, 'Wood', r=(0, math.degrees(a), 0), shadow=False)
    for i in range(3): b.part(0, .3, 0, d*.84, .26, .3, 0x7A5434, 'Wood', r=(0, i*60, 0), shadow=False)
    b.cyl(0, .05, 0, 1.1, .6, 0x3F2716, 'Wood', shadow=False)
def flag(b, h=13): b.cyl(0, -1, 0, .5, h+1, WOOD, 'Wood'); b.part(1.7, h-1.9, 0, 3.2, 3, .16, RED, 'Fabric', solid=False); b.part(3.7, h-2.4, 0, 1.2, 1.6, .14, 0x8A1F1C, 'Fabric', r=(0, 0, -16), solid=False); banana(b.at(0, h-.2, 0, 30), .9)
def build(F, ground, npc, PX):
    rr = random.Random(29); g = lambda dx, dz, yaw=0, f='Outskirts': B(F[f], C[0]+dx, ground(C[0]+dx, C[1]+dz), C[1]+dz, yaw)
    K.prang(g(0, 31), .42, LAT, ruined=True)
    for x, z, a, L in ((-34, 14, 90, 24), (34, 16, 90, 24), (-36, -14, 82, 14), (35, -12, 96, 14), (-21, 37, 8, 16), (21, 37, -8, 16)): K.broken_wall(g(x, z, a), L, LAT)
    for x, z, h in ((-13, -33, 12), (13, -33, 7), (-24, -30, 5), (24, -30, 13)): b = g(x, z); b.box(0, -1, 0, 4.4, 2.2, 4.4, shade(LAT, .85), 'Brick'); b.cyl(0, 1, 0, 3, h, LAT, 'Brick')
    flag(g(-13.2, -37)); flag(g(24, -26, 180), 16)
    # กองของที่ขโมยมา
    p = g(-19, 17); K.crates(p, 6); [D.jar(p.at(x, 0, z), s) for x, z, s in ((7, 3, 1.1), (8.6, -.6, .8), (-7.4, 5, 1.0))]; [D.basket(p.at(x, 0, z), 2.6, 1.5, c, 6, .8) for x, z, c in ((4.5, 7.6, 0xE98A3A), (0, 8.4, 0xC8352B), (-4, 8, 0x8FBF4A))]; D.mat_goods(p.at(12, 0, 7, 20), 1)
    q = g(20, 15); wheel(q.at(0, 0, 0), 5.4); q.part(-3.4, 1.4, 5, 5.4, .5, 8.6, 0x7A5434, 'WoodPlanks', r=(0, 20, 14)); q.part(-1, 2.2, 5.6, .4, 2.6, 8.2, WOOD, 'Wood', r=(0, 20, 14)); q.part(-6.4, 1, -1.6, .5, .5, 9, WOOD, 'Wood', r=(5, 34, 0)); D.haystack(g(26, 27))
    [banana(g(rr.uniform(-6, 6)+x, rr.uniform(-3, 3)+z, rr.uniform(0, 360)), rr.uniform(1, 1.5)) for x, z in ((-8, 20), (-8, 20), (-6, 21), (9, 20), (10, 19), (8, 21), (0, 17))]
    [peel(g(rr.uniform(-26, 26), rr.uniform(-28, 12), rr.uniform(0, 360))) for _ in range(14)]
    for x, z, s in ((-30, 28, 1.25), (-34, 33, 1.0), (31, 32, 1.3), (37, 27, 1.05), (-38, 2, 1.1)): K.tree(g(x, z, rr.uniform(0, 360), 'Nature'), 'banana', s)
    K.tree(g(39, 3, 70, 'Nature'), 'bodhi', .95)
    # ทางเข้า: เปลือกกล้วยเรียงจากถนนไปหารัง กับป้ายเตือน
    for i in range(12): t = i/11; x, z = MAN[0]+10+(C[0]-MAN[0]-10)*t+rr.uniform(-3, 3), MAN[1]+8+(C[1]-38-MAN[1]-8)*t; (banana if i % 4 == 3 else peel)(B(F['Outskirts'], x, ground(x, z), z, rr.uniform(0, 360)))
    x, z = MAN[0]+17, MAN[1]-4; b = B(F['Labels'], x, ground(x, z), z, 0); b.box(0, -1, 0, .8, 6, .7, 0x4A2E1A, 'Wood'); b.sign(0, 5.4, 0, 12, 3, 'ระวังลิงขโมยของ')
    # พ่อค้าแช่มกับหาบที่ล้ม
    s = lambda dx, dz, yaw=0: B(F['Props'], MAN[0]+dx, ground(MAN[0]+dx, MAN[1]+dz), MAN[1]+dz, yaw)
    D.basket(s(-4, 1), 2.8, 1.6, 0xE98A3A, 3, .8); b = s(-5.4, -2.6); b.part(0, 1.3, 0, 2.6, 2, 2.6, 0x9A7238, 'WoodPlanks', r=(82, 30, 0), shape=2); [b.ball(1.8+rr.uniform(-1, 1.4), .4, -1+rr.uniform(-1.6, 1.2), .8, 0xE98A3A, solid=False) for _ in range(5)]; s(-2, -3.6, 64).part(0, .3, 0, .4, .4, 8, 0xB08A4A, 'Wood'); D.jar(s(4.4, 1.6), .8)
    npc('cham', 'ลุงแช่ม', 'พ่อค้าหาบของ', *PX(*MAN), 0, cloth=0x3E5F7A, top=0xD9C49A, hat='cone')
