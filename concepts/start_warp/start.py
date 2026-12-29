"""จุดเกิดหมู่บ้านเริ่มต้น 3 แบบ + เสาวาป 4 แบบ (ภาพให้เลือก ยังไม่อยู่ในเกม)   python start.py [t]  (t = ภาพทดสอบเล็ก)"""
import os, sys
HERE = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, os.path.join(HERE, '..', 'scenery'))
from towns import *
from temples import prang, bai, chedi
hill = C.hill
CY, CY2, OFF, OFF2 = 0x7FF3E6, 0xD6FFF8, 0x6F736F, 0x4E524F       # สีแสงตอนปลดแล้ว / หินมืดตอนยังไม่ปลด
LAO, HOLE = 0x9A7A62, 0x2A1A12

# ---------------- เสาวาป: on = ปลดล็อกแล้ว ----------------
def foot(m, on, r=5, c=STONE):
    m.cy(0, 0, 0, r*2, .7, c); m.cy(0, .7, 0, r*1.7, .5, c, 1.08); m.cy(0, 1.2, 0, r*1.5, .12, CY if on else OFF2)
    m.cy(0, 1.25, 0, r*1.32, .12, c, .95)
    for i in range(8): u, w = ang(i, 8); m.b(u*r*.93, .7, w*r*.93, .8, .35, .8, GOLD if on else OFF, (0, -math.degrees(math.atan2(w, u)), 0))
def motes(m, R, h, n=12, seed=1):
    r = random.Random(seed)
    for i in range(n): a = i*2.4; k = r.uniform(.22, .5); m.bc(math.cos(a)*R*r.uniform(.6, 1), 1.8+h*(i+.5)/n, math.sin(a)*R*r.uniform(.6, 1), k, k, k, (CY, CY2)[i % 2], (45, 30*i, 45))
def w1(m, on):      # เสาหงส์
    foot(m, on); R_, G_, B_ = (0x9C1F1B, GOLD, CY) if on else (0x5C4A44, 0x7A7466, OFF2)
    m.cy(0, 1.2, 0, 2.6, 1.6, G_); m.cy(0, 2.8, 0, 1.5, 12.4, R_); [m.cy(0, y, 0, 2, .5, G_) for y in (5, 8.4, 11.8)]
    [m.b(math.cos(a)*1.15, 2.8, math.sin(a)*1.15, .7, 1.4, .25, G_, (0, 90-math.degrees(a), 0)) for a in (i*math.pi/4 for i in range(8))]
    m.cy(0, 15.2, 0, 3.4, .6, G_); m.cy(0, 15.8, 0, 2.4, .5, R_)
    with m.at(0, 16.3, 0, 72, 1.15):      # หงส์ หันข้างให้เห็นชัด
        m.two(.4, 0, 0, .25, 1, .25, R_); m.b(0, .9, 0, 1.6, 1.5, 2.6, G_); m.b(0, 1.1, 1.4, 1.2, 1.1, 1, G_, f=.95); m.b(0, 1.2, -1.5, 1.2, 1.3, .8, G_, f=1.05)
        m.path([(0, 1.9, -1.6), (0, 2.9, -2.5), (0, 4, -2.3), (0, 5, -1.7), (0, 5.6, -2.1)], (.85, .7, .6, .65), G_, over=.35); m.b(0, 5.2, -2.3, .85, .85, 1.1, G_, f=1.08); m.bar((0, 5.6, -2.8), (0, 5.3, -4), .4, .3, R_); m.two(.44, 5.7, -2.5, .1, .22, .22, DARK); m.path([(0, 6, -1.9), (0, 6.9, -1.7), (0, 7.5, -1.1)], (.35, .22), G_)
        [m.bar((q*.85, 2.1, -.9), (q*1.05, 2.5+i*.25, 1.5+i*.3), .25, .75-i*.1, G_, .82+.1*i) for q in (-1, 1) for i in range(3)]
        for i, (h, d) in enumerate(((3, 3.4), (4.4, 3), (5.6, 2.3))): m.path([(0, 1.8, 1.6), (0, 1.8+h*.4, 1.6+d*.75), (0, 1.8+h, 1.6+d)], (.6, .4), G_, (1-.08*i, .95-.08*i))
    for q in (-1, 1): m.bar((0, 13.6, 0), (q*3, 14.2, 0), .35, .35, G_); m.rod((q*2.8, 14.1, 0), (q*2.8, 12.7, 0), .12, DARK); m.b(q*2.8, 10.9, 0, 1.4, 1.8, 1.4, B_); m.b(q*2.8, 12.6, 0, 1.8, .3, 1.8, R_); m.b(q*2.8, 10.6, 0, 1.7, .3, 1.7, R_); m.b(q*2.8, 9, 0, .7, 1.6, .15, R_)
    on and motes(m, 3.8, 9)
def w2(m, on):      # เสมาหินลงยันต์
    foot(m, on); S_ = 0xB9AE98 if on else OFF; m.b(0, 1.2, 0, 6, 1, 3.4, S_, f=.9); m.b(0, 2.2, 0, 5, .8, 2.6, S_)
    for y, w, h in ((3, 3.6, 1.4), (4.4, 4.6, 1.6), (6, 5.4, 2.4), (8.4, 5, 1.3), (9.7, 4, 1.2), (10.9, 2.8, 1.1), (12, 1.5, 1)): m.b(0, y, 0, w, h, 1.5, S_, f=1.03-.02*(y % 2))
    m.b(0, 13, 0, .7, 1, .7, GOLD if on else OFF2); c = CY if on else OFF2
    for a in (0, 45): m.b(0, 5.7, -.72, 2.9, 2.9, .2, c, (0, 0, a)); m.b(0, 6, -.8, 2.3, 2.3, .2, S_, (0, 0, a), .85)
    m.b(0, 6.75, -.92, .8, .8, .2, CY2 if on else OFF2, (0, 0, 45)); [m.b(x, 3.4, -.72, .4, 1, .2, c) for x in (-1, 0, 1)]; [m.b(0, 9.4+i*.9, -.72, 1.7-i*.6, .3, .2, c) for i in range(3)]
    for q in (-1, 1): m.b(q*3.6, 1.2, -1.5, .9, .8, .9, GOLD if on else OFF2); m.b(q*3.6, 2, -1.5, .45, 1, .45, 0xF1EBDC); on and m.b(q*3.6, 3, -1.5, .35, .7, .35, 0xFFB02A)
    m.b(0, 4.35, 0, 4.9, .5, 1.8, 0xC4312B if on else 0x6A5450); m.b(1.7, 2.8, -1, .6, 1.6, .2, 0xC4312B if on else 0x6A5450, (0, 0, 6)); on and motes(m, 3.9, 10, 14, 3)
def w3(m, on):      # ดอกบัวแก้ว
    foot(m, on); P_, G_ = (0xF08FB4, GOLD) if on else (0x7C7577, 0x7A7466); m.cy(0, 1.2, 0, 3.8, 1, STONE if on else OFF); m.cy(0, 2.2, 0, 2.2, 3, 0x2F8A6A if on else OFF2); [m.cy(0, y, 0, 2.7, .4, G_) for y in (2.4, 4.7)]
    for n, r0, r1, h, w in ((10, 1, 3.8, 1.5, 1.5), (8, .9, 2.9, 2.7, 1.4)) if on else ((8, .7, 1.3, 3.4, 1.2),):
        for i in range(n): u, v_ = ang(i, n, .5*(n == 8)); m.bar((u*r0, 5, v_*r0), (u*r1, 5+h, v_*r1), w, .35, P_, .92+.12*(i % 2)); m.bar((u*r1, 5+h, v_*r1), (u*r1*1.02, 5.9+h, v_*r1*1.02), w*.55, .3, P_, 1.1)
    if on: m.cy(0, 5.1, 0, 2, 1, GOLD); m.b(0, 7.6, 0, 1.7, 3.4, 1.7, CY, (0, 45, 0)); m.b(0, 11, 0, 1.1, 1, 1.1, CY2, (0, 45, 0)); m.b(0, 12, 0, .6, .8, .6, CY2, (0, 45, 0)); m.b(0, 6.9, 0, 1.1, .7, 1.1, CY2, (0, 45, 0)); [m.b(math.cos(a)*2.7, 9+.4*math.sin(3*a), math.sin(a)*2.7, 1.1, .22, .4, GOLD, (0, 90-math.degrees(a), 0)) for a in (i*math.pi/6 for i in range(12))]; motes(m, 4, 10, 10, 5)
def w4(m, on):      # ซุ้มประตูโขง
    foot(m, on, 6); C_, G_ = (0xE9DFC8, GOLD) if on else (OFF, 0x7A7466); T_ = 0xB3401E if on else OFF2
    for q in (-1, 1): m.b(q*3.4, 1.2, 0, 2.4, 1.2, 2.8, C_, f=.92); m.b(q*3.4, 2.4, 0, 1.7, 7.2, 2, C_); m.b(q*3.4, 5.4, 0, 2, .5, 2.3, G_); m.b(q*3.4, 9.6, 0, 2.3, .7, 2.6, G_); m.bar((q*2.6, 9.2, 0), (q*1.3, 10.6, 0), .7, 1.6, C_)
    m.b(0, 10.3, 0, 9.8, .9, 3, C_)
    for i, (w, h) in enumerate(((9, 1.2), (7, 1.2), (5.2, 1.2), (3.4, 1.2), (1.9, 1.1))): y = 11.2+i*1.5; m.b(0, y, 0, w, h, 3-i*.35, T_); m.b(0, y+h, 0, w+.5, .3, 3.3-i*.35, G_); [m.b(q*w/2, y+.8, 0, .4, 1.3, .4, G_, (0, 0, -q*18)) for q in (-1, 1)]
    m.cy(0, 18.7, 0, .7, 2.6, G_); m.b(0, 1.3, .1, 5, 8.9, .25, CY if on else 0x3A3E3C)
    if on: [m.b(0, 5.4-.0, -.12-.05*i, 3.3-i*1.1, 3.3-i*1.1, .15, (CY2, 0x4FD0C6, CY2)[i], (0, 0, 45)) if 0 else m.bc(0, 5.8, -.15-.08*i, 3.2-i*1, 3.2-i*1, .15, (CY2, 0x4FC8BE, CY2)[i], (0, 0, 45)) for i in range(3)]; motes(m, 4.6, 9, 10, 7)
    else: [m.bar((q*2.4, 2, -.4), (-q*2.4, 9, -.4), .25, .25, IRON) for q in (-1, 1)]
def pair(f):
    """ซ้ายในภาพ = ยังไม่ปลด ขวา = ปลดแล้ว (ภาพกลับด้านแกน x)"""
    m = M(); m.land(34, 16, 0x8DAF5C); m.b(0, 0, -5.4, 34, .15, 4, 0xD9BE8A)
    for x, on in ((8, 0), (-8, 1)):
        with m.at(x, 0, 1.4, 0, 1.25 if f is w3 else 1): f(m, on)
    m.man(1.6, -4.4, .15, -25, 0x2D3F6B, 0xF1EBDC); r = random.Random(5)
    for i in range(22):
        x, z = r.uniform(-16, 16), r.uniform(-2.5, 7); min(math.hypot(x-a, z-1.4) for a in (-8, 8)) > 6.6 and [m.b(x+(k-1)*.32, 0, z, .22, r.uniform(.8, 1.7), .22, 0x6F9E44, (0, 0, (k-1)*-12), r.uniform(.85, 1.15)) for k in range(3)]
    return m
def p1(): return pair(w1)
def p2(): return pair(w2)
def p3(): return pair(w3)
def p4(): return pair(w4)

# ---------------- ของในหมู่บ้านเริ่มต้น ----------------
def ring(m, x, z, R=11, c=STONE):
    """ลานเกิด: วงหินลายดอกบัว"""
    with m.at(x, 0, z):
        m.cy(0, 0, 0, R*2+3, .35, 0xC9B48A); m.cy(0, .1, 0, R*2, .5, c); m.cy(0, .3, 0, R*1.72, .4, BRICK); m.cy(0, .45, 0, R*1.5, .35, SAND)
        for n, r0, w, L, col, y in ((12, R*.55, 2.5, R*.32, 0xC9705A, .72), (8, R*.3, 2.2, R*.3, 0xE9A9A0, .78)):
            for i in range(n): u, v_ = ang(i, n); m.b(u*r0, y, v_*r0, w, .14, L, col, (0, 90-math.degrees(math.atan2(v_, u)), 0), .94+.1*(i % 2))
        m.cy(0, .8, 0, R*.32, .2, GOLD)
def newbie(m, x, z, yaw=0, k=1.):
    with m.at(x, .9, z, yaw, k): m.man(0, 0, 0, 0, 0x2D3F6B, 0xF1EBDC); m.b(.9, 1.7, .7, 1.4, 1.5, .8, 0x9A6A3C); m.bar((-1.2, 2.2, -.6), (-1.2, 2.6, -2.2), .22, .5, 0xC9CDD2)
def mark(m, x, z, y=8, c=0xFFC42A): m.b(x, y+1.4, z, .9, 2.4, .9, c); m.b(x, y, z, .9, .9, .9, c)       # เครื่องหมาย ! เหนือหัวคนให้เควส
def dummy(m, x, z, yaw=0):
    with m.at(x, 0, z, yaw): m.b(0, 0, 0, .7, 5.4, .7, WOOD); m.b(0, 3.6, 0, 4, .6, .6, WOOD); m.b(0, 1.9, 0, 2, 3, 1.5, 0xD9B45A); m.b(0, 3.2, 0, 2.2, .4, 1.7, RED); m.b(0, 5.2, 0, 1.4, 1.4, 1.4, 0xD9B45A)
def sala(m, x, z, yaw=0, k=1., r=CLAY):
    with m.at(x, 0, z, yaw, k): m.b(0, 0, 0, 15, 1.2, 12, BRICK); m.b(0, 1.2, 0, 14, .4, 11, TEAK); [m.b(a*6, 1.6, b*4.6, .8, 7, .8, 0x7E1F1A) for a in (-1, 0, 1) for b in (-1, 1)]; m.b(0, .2, -6.8, 4, .5, 1.6, STONE); m.b(0, 1.6, 2.5, 11, 1.2, 3, TEAK, f=.9)
    with m.at(x, 8.6*k, z, yaw+90, k): m.thai(0, 13, 17, 6, r, GOLD)
def forge(m, x, z, yaw=0):
    with m.at(x, 0, z, yaw): m.b(0, 0, 0, 15, .4, 12, 0x7A5A3A); [m.b(a*6.4, .4, b*4.8, .8, 7.6, .8, WOOD) for a in (-1, 1) for b in (-1, 1)]; m.roof(0, 8, 0, 15, 17, 4.6, THATCH, WOOD, None, .8, 90, 4); m.b(3.6, .4, 2.2, 5, 3, 4, BRICK); m.b(3.6, 3.2, 2.2, 3.6, .5, 2.8, 0xFF7A2A); fire(m, 3.6, 2.2, 3.5, 1.2); m.b(-2.6, .4, -1.6, 1.7, 1.7, 1.7, WOOD); m.b(-2.6, 2.1, -1.6, 2.8, .9, 1.2, IRON); m.b(-6, .4, 3, 1, 4.6, 3.6, WOOD); [m.bar((-5.3, 1.4, 1.8+i*1.1), (-5.3, 5.6, 1.8+i*1.1), .2, .5, 0xC98A4A if i else 0xD5DADE) for i in range(3)]; m.man(-4.4, .4, .4, -120, 0x5A3A22)
def herbs(m, x, z, n=5, k=3):
    for i in range(n):
        for j in range(k): a, b = x+i*2.6, z+j*2.8; m.b(a, 0, b, 1.9, .5, 1.9, 0x7A5A3A); [m.b(a+q*.4, .5, b, .3, 1.7, .9, 0x5E9440, (0, 40*q, q*-18)) for q in (-1, 0, 1)]; m.bc(a, 2.4, b, .8, .6, .8, (0xF1EBDC, 0x8A5AC0, 0xF3C030)[(i+j) % 3])
def signpost(m, x, z, yaw=0): 
    with m.at(x, 0, z, yaw): m.b(0, 0, 0, .7, 8, .7, WOOD); [m.b(q*1.7, y, -.4, 4.6, 1.2, .3, c, (0, 0, 0)) or m.b(q*4, y+.17, -.4, .85, .85, .3, c, (0, 0, 45)) for q, y, c in ((1, 6.2, 0xC9793A), (-1, 4.6, TEAK))]; m.cy(0, 8, 0, 1, .4, GOLD)
def monkey(m, x, z, y=0, a=0, k=.9):
    with m.at(x, y, z, a, k): m.b(0, 0, 0, 1, 1.5, 1.1, 0x8A7A66); m.b(0, 1.4, -.2, 1, 1, 1, 0x9A8A74); m.b(0, 1.6, -.75, .7, .6, .2, 0xD9A98C); m.bar((0, .3, .5), (.3, 1.8, 1.5), .2, .2, 0x8A7A66)
def arch(m, x, z, yaw=0, W=9, c=0x7E1F1A):
    with m.at(x, 0, z, yaw): [m.b(q*W/2, 0, 0, 1.4, 10.5, 1.4, c) or m.b(q*W/2, 0, 0, 2.4, 1.2, 2.4, STONE) for q in (-1, 1)]; m.b(0, 8.6, 0, W+3, 1, 1.2, c); m.b(0, 6.4, -.3, W-3, 1.9, .4, TEAK); m.b(0, 6.9, -.6, W-4.6, .9, .2, GOLD)
    with m.at(x, 10, z, yaw+90): m.thai(0, 5, W+5, 3, CLAY, GOLD)
def people(m, P): folk(m, P, .95)
def tree(m, x, z, k=1.4): m.tree(x, z, k)
def bodhi(m, x, z, k=1.):
    with m.at(x, 0, z, 0, k):
        for t, c, s, r, col in t1()[2:]:
            if math.hypot(c[0], c[2]) < 17 and not (c[1] < 2 and math.hypot(c[0], c[2]) > 11): m.p(t, c, s, 0, r); m[-1] = m[-1][:4]+(col,)

def v1():   # ลพบุรี: ลานปรางค์
    m = M(); m.land(132, 104, 0x9FB05E); m.b(4, 0, -4, 92, .15, 50, 0xD3BC8C); road(m, (4, -52), (4, -20), 9, 0xD3BC8C)
    for i, (x, z, k) in enumerate(((-52, 42, 1.3), (-26, 46, 1), (0, 47, 1.2), (28, 46, 1), (52, 42, 1.4))): hill(m, x, z, k, seed=i)
    with m.at(30, 0, 41, 0): m.b(0, 0, -9, 9, 8, 6, 0x8C857A); m.b(0, 0, -12.2, 5, 6, .5, HOLE); [m.b(q*2.9, 0, -12.6, .8, 6.6, .8, WOOD) for q in (-1, 1)]; m.b(0, 6.4, -12.6, 7.4, .9, .9, WOOD)     # ปากเหมือง
    [m.bc(24+i*2.1, .8, 24-(i % 2)*2, 1.7, 1.5, 1.6, (0xC8743A, 0x8C857A)[i % 2], (10*i, 35*i, 0)) for i in range(7)]
    m.b(-8, .1, 20, 50, 2.2, 17, LAO); [prang(m, -8+i*15, 20, k, LAO, LAO, 2.3, i == 0) for i, k in ((-1, .82), (0, 1.02), (1, .82))]
    for i in (-.5, .5): m.b(-8+i*15, 2.3, 20, 7, 7, 7, LAO); m.roof(-8+i*15, 9.3, 20, 8, 7, 3, LAO, LAO, LAO, .5, 90, 2)
    ring(m, 4, -8, 11); newbie(m, 4, -8, 0, 1.15); [monkey(m, x, z, y, a) for x, z, y, a in ((-22, 9, .1, 30), (-4, 8, .1, -40), (13, 8, .1, 10), (-30, 14, .1, 70), (10, 21, 9.6, 0), (22, 4, .1, 60))]
    sala(m, -34, -4, -90, 1.1); m.man(-24, -4, .2, -90, 0x7E1F1A, 0xF1EBDC); mark(m, -24, -4)
    forge(m, 40, 6, 35); [dummy(m, 27+i*6, -17, 0) for i in range(3)]; m.b(33, 0, -20, 20, .22, 11, 0xC2A070); newbie(m, 33, -23, 180, .95)
    herbs(m, -38, -38, 6, 3); fence(m, [(-41, -41), (-22, -41)], 2.4); 
    with m.at(-19, 0, -27): w1(m, 1)
    signpost(m, 14, -33, 10); [lamp(m, x, z, 6) for x, z in ((-9, -20), (19, -19), (-11, 4), (19, 4))]
    for i in range(9):
        for j in range(4): x, z = 38+i*2.9, -44+j*3.6; m.b(x, 0, z, .25, 2, .25, LEAF); m.b(x, 2, z-.2, 1.6, 1.6, .4, 0xF2C230); m.b(x, 2.4, z-.45, .75, .75, .2, 0x5A3A1E)
    [stilt(m, x, z, y, .85, r) for x, z, y, r in ((-55, 10, 90, CLAY), (-56, -14, 90, THATCH), (57, -8, -90, CLAY), (-52, -32, 60, CLAY))]
    [tree(m, x, z) for x, z in ((-46, 22), (50, 24), (-14, -44), (60, -26), (-60, -46), (-44, -22))]; people(m, ((-14, -13), (12, -26), (-20, -30), (44, -6))); grassy(m, 132, 104, 60, 3, lambda x, z: (abs(x-4) > 48 or z < -31) and abs(x-4) > 8 and z < 18); return m
def v2():   # หมู่บ้านเหนือ: ท่าเรือแรก
    m = M(); m.b(0, -3.4, 0, 132, 2.4, 104, 0x8A6A48); m.b(0, -1, 13, 132, 1, 78, 0xA3AE62); m.b(0, -1.3, -39, 132, .8, 26, WATER); m.b(0, -1, -25.4, 132, 1.3, 2, BRICK); m.b(4, 0, -4, 92, .15, 40, 0xD9B78A); [m.b(-60+i*9, -.5, -34-(i*7 % 14), 3.5, .1, .35, 0xA7DAD2) for i in range(14)]
    for x, z, k in ((-34, 34, 1.1), (-8, 38, 1.3), (20, 36, 1.1)):
        with m.at(x, 0, z, 0, k):
            for i in range(7): w = 15*math.sqrt(1-(i/7.4)**2); m.b(0, i*1.35, 0, w, 1.4, w*1.15, 0xA8593C, f=.9+.1*(i % 2)); m.b(0, i*1.35, 0, w*.72, 1.38, w*1.36, 0xA8593C, f=.94)
            m.b(0, 0, -9.6, 5, 4.4, 3, BRICK, f=.85); m.b(0, .3, -11.2, 3, 3, .3, HOLE); fire(m, 0, -11.2, .3, 1.5); m.b(0, 8, 5, 3.4, 8, 3.4, BRICK, f=.9); smoke(m, 0, 16.6, 5, 5)
    ring(m, 4, -3, 10); newbie(m, 4, -3, 180, 1.15); arch(m, 4, -21, 0, 10)
    m.b(4, .2, -35, 9, .6, 22, 0x9A6238); [m.b(4+i % 2*8-4, -2, -26-i//2*5, .9, 4, .9, WOOD) for i in range(10)]; m.b(4, .2, -46, 20, .6, 7, 0x9A6238); boat(m, 2, 28, -41, .62, 90); boat(m, 0, -20, -42, .75, 84)
    r = random.Random(4)
    for i in range(8):
        for j in range(3): m.pot(26+i*3.8, 11+j*3.8, 1.2+.3*((i+j) % 3 == 0), 0, (0xA5603A, 0x8A4A30, 0x2F6A72, 0xC98A4A)[(i*3+j) % 4])
    sala(m, -32, -2, -90, 1.1); m.man(-22, -2, .2, -90, 0x7E1F1A, 0xF1EBDC); mark(m, -22, -2); forge(m, 45, -4, -20); m.b(25, 0, -16, 19, .22, 11, 0xC2A070); [dummy(m, 19+i*6, -14, 0) for i in range(3)]; newbie(m, 25, -20, 180, .95)
    with m.at(-39, 0, -18): w1(m, 1)
    signpost(m, -10, -19, 10); herbs(m, -62, -18, 5, 2); [lamp(m, x, z, 6) for x, z in ((-9, 7), (17, 7), (13, -21))]
    [stilt(m, x, z, y, .85, r) for x, z, y, r in ((-57, 10, 90, CLAY), (-56, 34, 60, THATCH), (57, 24, -90, CLAY), (44, 42, 0, THATCH))]; [tree(m, x, z) for x, z in ((-44, 16), (60, 6), (-60, -8), (36, 28))]; [m.palm(x, z, 1.4) for x, z in ((-49, -21), (58, -20))]; people(m, ((8, -34), (-4, -46), (13, 12), (-14, 6))); return m
def v3():   # หมู่บ้านเลี้ยงช้าง: ใต้ต้นโพธิ์ใหญ่
    m = M(); m.land(132, 104, 0x8FAE5C); m.b(2, 0, -4, 90, .15, 48, 0xCDB07E); road(m, (4, -52), (4, -20), 9, 0xCDB07E); n = 26
    for i in range(n):
        a = 2*math.pi*i/n; x, z = 38+19*math.cos(a), 22+16*math.sin(a)
        if abs(x-38) < 5 and z < 22: continue
        m.b(x, 0, z, 1.7, 7, 1.7, 0x7A5030, (0, 9*i, 0), .9+.12*(i % 2)); m.b(x, 7, z, 1.1, .8, 1.1, 0xC4312B)
    beast(m, beasts.e2, 34, 24, -40, .75); beast(m, beasts.e1, 47, 27, 60, .7); beast(m, beasts.e1, 24, -6, -30, .8, .1); beast(m, beasts.e1, 31, 0, -20, .45, .1)
    bodhi(m, 4, 24, 1.35); ring(m, 4, -8, 11); newbie(m, 4, -8, 0, 1.15)
    sala(m, -34, -4, -90, 1.1); m.man(-24, -4, .2, -90, 0x7E1F1A, 0xF1EBDC); mark(m, -24, -4); forge(m, -32, 26, 20); m.b(35, 0, -26, 20, .22, 11, 0xC2A070); [dummy(m, 29+i*6, -23, 0) for i in range(3)]; newbie(m, 35, -29, 180, .95)
    with m.at(-19, 0, -27): w1(m, 1)
    signpost(m, 14, -33, 10); herbs(m, -38, -38, 6, 3); fence(m, [(-41, -41), (-22, -41)], 2.4); [lamp(m, x, z, 6) for x, z in ((-9, -20), (19, -20), (-11, 4))]
    [stilt(m, x, z, y, .9, r) for x, z, y, r in ((-56, 8, 90, THATCH), (-55, -16, 90, CLAY), (-54, 36, 60, CLAY), (58, -8, -90, THATCH), (-20, 44, 0, THATCH))]; [tree(m, x, z) for x, z in ((-44, 44), (58, 46), (-14, -44), (58, -40), (-58, -44), (28, 46))]
    people(m, ((-14, -13), (12, -26), (20, 4), (-18, 12))); grassy(m, 132, 104, 60, 3, lambda x, z: (abs(x-2) > 47 or z < -30) and abs(x-4) > 8); return m
def wheel(m, x, z, k=1.):
    """กังหันวิดน้ำ"""
    with m.at(x, 0, z, 0, k):
        [m.b(q*1.8, -2, e*1.6, .6, 8.4, .6, WOOD, (e*8, 0, 0)) for q in (-1, 1) for e in (-1, 1)]; m.rod((-2.6, 5, 0), (2.6, 5, 0), .8, DARK)
        for q in (-1, 1): P = [(q*1, 5+5.6*math.sin(i*math.pi/8), 5.6*math.cos(i*math.pi/8)) for i in range(17)]; m.path(P, (.45,)*16, TEAK); [m.bar((q, 5, 0), (q, 5+5.6*math.sin(i*math.pi/4), 5.6*math.cos(i*math.pi/4)), .3, .35, TEAK) for i in range(8)]
        for i in range(16): a = i*math.pi/8; m.p('b', (0, 5+5.6*math.sin(a), 5.6*math.cos(a)), (2.6, .25, 1.5), 0xA87A4A, (-math.degrees(a)+90, 0, 0), .9+.12*(i % 2))
def wreck(m, x, z, yaw=0):
    """แพไม้ไผ่แตกกับกรงเชลย ที่ผู้เล่นลอยน้ำมา"""
    with m.at(x, 0, z, yaw):
        [m.rod((-4+i*1.1, .1+.12*(i % 2), -5+(i*7 % 5)*.5), (-4+i*1.1, .5+.1*(i % 3), 4-(i*5 % 4)*.8), .9, BAM, .85+.05*(i % 4)) for i in range(7)]; m.bar((-4.4, .9, -2), (3, 1, -2), .4, .3, ROPE); m.bar((-4.4, 1.1, 2), (3, 1, 2), .4, .3, ROPE)
        [m.rod((-3.4+i*1.5, .8, 3), (-3.4+i*1.5, (5, 4.6, 2, 3.4, 1.2)[i], 3+(0, .2, .6, -.3, .4)[i]), .4, 0x8A7038) for i in range(5)]; m.rod((-3.8, 4.4, 3), (-.6, 3.6, 3.2), .4, 0x8A7038); [m.rod((4.6+i*1.2, .1, -2+i), (6.4+i, .3, -5+i*2), .5, BAM) for i in range(3)]
def v4(fig=True):   # หมู่บ้านใหม่ บ้านท้ายคุ้ง (ชื่อชั่วคราว)
    m = M(); m.b(0, -3.4, 0, 140, 2.4, 108, 0x8A6A48); m.b(0, -1, 13, 140, 1, 82, 0x93AE5A); m.b(0, -1.3, -41, 140, .8, 26, WATER); m.b(4, 0, -2, 96, .15, 46, 0xCDB07E); m.b(6, -.9, -29.5, 60, 1, 6, 0xE0CB96); r = random.Random(6)
    [m.b(-64+i*8, -.5, -36-(i*7 % 15), 3.8, .1, .35, 0xA7DAD2) for i in range(17)]; road(m, (20, 8), (70, 14), 9, 0xCDB07E); put = lambda f, x, z, k, R, hy=2: it(m, f, x, z, 0, k, 2, R)
    with m.at(4, 0, 29, 0, 1.25):       # ไทรใหญ่กลางหมู่บ้าน ผูกโคม
        for t, c, s, R, col in t2()[2:]:
            if math.hypot(c[0], c[2]) < 19 and c[1] > .2: m.p(t, c, s, 0, R); m[-1] = m[-1][:4]+(col,)
    for i, (x, y, z) in enumerate(((-9, 12, 15), (-2, 13.5, 13), (8, 12.6, 13), (16, 13, 16))): m.rod((x, y+3.4, z), (x, y, z), .14, ROPE); m.b(x, y-1.8, z, 1.5, 1.8, 1.5, 0xFFC458); m.b(x, y, z, 1.9, .3, 1.9, RED); m.b(x, y-2.1, z, 1.7, .3, 1.7, RED)
    ring(m, 4, -4, 11); fig and newbie(m, 4, -4, 0, 1.15); sala(m, -34, 0, -90, 1.1, THATCH); m.man(-24, 0, .2, -90, 0x5A3A6A, 0xF1EBDC); fig and mark(m, -24, 0)
    forge(m, 42, -8, 25); m.b(24, 0, -21, 20, .22, 9, 0xC2A070); [dummy(m, 18+i*6, -19, 0) for i in range(3)]; fig and newbie(m, 24, -24, 180, .95)
    with m.at(-37, 0, -19): w1(m, 1)
    fig and wreck(m, 4, -31, 20); wheel(m, -56, -29, 1.15); [pier(m, x, -27, 13, 0, 4) for x in (-22,)]; boat(m, 0, -31, -42, .62, 84); boat(m, 2, 40, -44, .55, 92); it(m, s11, 47, -23, 0, .95, 2, 9); herbs(m, -62, -12, 4, 3); signpost(m, 36, 3, -20)
    logs(m, [(-66, 50), (-24, 51)], 8, 1.7); logs(m, [(30, 51), (67, 48)], 8, 1.7, seed=3); logs(m, [(67, 48), (67, 24)], 8, 1.7, seed=4); tower(m, 60, 42, 0, 13, 1, THATCH, (RED, GOLD)); arch(m, 62, 13, 90, 12, 0x7A5030)
    [stilt(m, x, z, y, .9, THATCH, 0x9A6238) for x, z, y in ((-56, 10, 90), (-54, 34, 70), (-32, 38, 20), (40, 34, -10), (62, -14, -90))]
    [tree(m, x, z) for x, z in ((-40, 22), (52, 22), (-64, 46), (24, 44))]; [m.palm(x, z, 1.5) for x, z in ((-46, -24), (66, -27), (-66, -2))]; people(m, ((-20, -34), (13, 12), (-14, 10), (44, 8)) if fig else ((44, 8), (40, 2))); grassy(m, 140, 82, 50, 3, lambda x, z: abs(x-4) > 50 and z > -26); return m
SCN = dict(yaw=28, el=30, pad=.97); PST = dict(yaw=16, el=16, pad=.94)
JOBS = {'v4': (v4, dict(yaw=26, el=29, pad=.98), 2200, 1400), 'v1': (v1, SCN, 1800, 1180), 'v2': (v2, SCN, 1800, 1180), 'v3': (v3, SCN, 1800, 1180), 'p1': (p1, PST, 1100, 860), 'p2': (p2, PST, 1100, 860), 'p3': (p3, PST, 1100, 860), 'p4': (p4, PST, 1100, 860)}
def go(k):
    f, kw, w, h = JOBS[k]; t = 't' in sys.argv; m = f(); d = 2 if t else 1
    render(m, w//d, h//d, ss=1 if t else 2, **kw).save(('test_%s.png' if t else '%s.png') % k); return k, len(m)
if __name__ == '__main__':
    os.chdir(HERE); from multiprocessing import Pool
    with Pool(4) as p: [print(*r, 'parts') for r in p.imap_unordered(go, [a for a in sys.argv[1:] if a in JOBS] or list(JOBS), 1)]
