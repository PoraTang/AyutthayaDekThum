"""ฉากศึก 5 ด่าน ใช้บอสที่เจ้าของเกมเลือกไว้ (เสือดำแห่งผา แม่ทัพทองคำ จอมกระดูก ยักษ์ทวารบาล)   python arena.py [t] [1..5]  -> a1..a5.png พื้นโปร่ง"""
import os, sys, math, random
sys.dont_write_bytecode = True; H_ = os.path.dirname(os.path.abspath(__file__)); [sys.path.insert(0, os.path.join(H_, '..', d)) for d in ('war_gate', 'class_yant', 'boss_tiger', 'boss_general', 'boss_spirit', 'boss_giant')]
import giant as Y, spirit as SP, general as G, panther as PN, skills1 as A1, skills3 as B3, war as W
from fx import tank, blade, gunner, mage, circ, bolt, add, spear
from war import M, V, ground, hill, logs, tent, banner, brazier, fire, npc, put, foes, town, beasts, cannons, temples, grave, lamp, chatra, drum, ladder, limb, crystal, nagaHead, GOLD, RED, STONE, IRON, WOOD, TEAK, DARK, CREAM, THATCH, CY
from PIL import Image, ImageFilter
import numpy as np
AMB, HOT = 0xFFC02E, 0xFF3A2A
def team(m, P):
    for f, (x, z, y) in zip((tank, blade, gunner, mage), P): add(m, f(), x, z, y, 1.08); circ(m, x, .12, z, 2.2, CY, .16, 16)
def foe(m, f, x, z, y, k=1.05, h=0): npc(m, f, x, z, y, k, h)
def rock(m, x, y, z, w, h, d, c, yaw=0, f=1): m.b(x, y, z, w, h, d, c, (0, yaw, 0), f)
def tower(m, x, z, h=11, c=0x54305A):
    [limb(m, (x+a*2.6, 0, z+b*2.6), (x+a*1.9, h, z+b*1.9), .6, .6, WOOD) for a in (-1, 1) for b in (-1, 1)]; m.b(x, h, z, 5.6, .5, 5.6, TEAK); [m.b(x+a*2.6, h+.5, z, .3, 1.4, 5.4, WOOD) or m.b(x, h+.5, z+a*2.6, 5.4, 1.4, .3, WOOD) for a in (-1, 1)]; [m.b(x+a*2.4, h+.5, z+b*2.4, .4, 4, .4, WOOD) for a in (-1, 1) for b in (-1, 1)]; [m.b(x, h+4.4+.6*i, z, 7.4-1.4*i, .62, 7.4-1.4*i, THATCH, f=1-.07*(i % 2)) for i in range(5)]
def pantherCliff(m, z=25, K=0x57505F):
    """ผาหินแกะเป็นหน้าเสือดำ ปากคือทางเข้าลาน"""
    D2, D3 = 0x413A49, 0x6B6374; b = lambda x, y, dz, w, h, d, c, f=1: m.b(x, y, z+dz, w, h, d, c, f=f)
    b(0, 12, 2, 25, 13, 12, K); b(0, 25, 3, 19, 3, 10, K, 1.06); b(0, 9, 2, 22, 4, 11, D2)
    for q in (-1, 1):
        b(q*9.6, 25, 1, 6, 5.5, 5, K, 1.05); b(q*9.9, 30.5, 1, 3.6, 2.4, 4, D3); b(q*9.4, 25.4, -1.7, 3.2, 3.6, .8, 0x6B3A44)
        b(q*6.2, 21.6, -4.6, 8.4, 2.2, 2.4, D3); m.b(q*6.2, 18, z-4.5, 5.4, 2.7, 1.2, AMB, (0, 0, q*9), 1.25); b(q*5.2, 17.9, -5.3, 1.1, 3, .8, 0x15100D)
        b(q*10.4, 4, 1, 5.4, 9, 11, D2); b(q*10.6, 0, -2, 7, 5, 10, K, .94); b(q*4.6, 11.4, -8.6, 7.4, 4.6, 5.6, D3); [b(q*(5.6+1.3*i), 13.6-1.2*i, -11.6, .35, .35, .4, AMB) for i in range(3)]
        limb(m, (q*6.2, 11.6, z-10), (q*5.8, 4.8, z-10.6), 1.7, 1.7, 0xEFE6D2); limb(m, (q*2.9, 11.6, z-10.6), (q*2.8, 8.4, z-10.8), 1.0, 1.0, 0xEFE6D2); limb(m, (q*5.4, 1.0, z-9.4), (q*5.2, 4.2, z-9.8), 1.3, 1.3, 0xEFE6D2)
        bolt(m, (q*11.5, 24, z-4.2), (q*8.6, 14, z-4.2), AMB, 5, .8, .34, 3+q); brazier(m, q*13.2, z-10.5, 1.7)
    b(0, 14.8, -9.6, 4.6, 2.2, 5, 0x15100D); b(0, 0, -1, 13, 11.6, 4, 0x120D14); b(0, .2, -3.2, 9, 8.6, .4, 0xE07A1E, 1.2); b(0, 0, -7, 13.5, 1.2, 9, D2); [b(0, 0, -12-1.4*i, 9.5, .9-.3*i, 1.5, D3) for i in range(2)]
def a1():   # ผาเสือดำ
    m = M(); ground(m, 88, 66, 0x7A8450, 0x4A3A30, 7, 0x68744A); r = random.Random(4)
    for i, x in enumerate((-40, -31, -22, 22, 31, 40)): h = r.uniform(15, 23)-abs(x)*.12; rock(m, x, 0, 27+r.uniform(-2, 2), 10.5, h, 11, 0x6A6270, r.uniform(-12, 12), r.uniform(.86, 1.1)); rock(m, x+r.uniform(-1, 1), h, 28, 7, 3, 7, 0x5B6A40, r.uniform(-15, 15))
    pantherCliff(m); logs(m, (-42, 13), (-18, 15), 7); logs(m, (18, 15), (42, 13), 7); tower(m, -28, 9); tower(m, 29, 9); tent(m, -37, 5, 0x54305A, .95, 30); tent(m, 38, 3, 0x9A6A2A, .95, -30)
    for x, z in ((-17.5, 10), (17.5, 10), (-40, -9)): banner(m, x, z, 14, 0x54305A, 0, 1.15)
    [bolt(m, (-9+3*math.sin(a), .1, -3-3*math.cos(a)), (-9+15*math.sin(a), .1, -3-13*math.cos(a)), AMB, 6, .8, .34, i+5) for i, a in enumerate((-1.5, -.55, .45, 1.4))]
    add(m, PN.big(), -9, -2, -6, 2.6); circ(m, -9, .14, -2, 9, HOT, .26, 40)
    for f, x, z, y in ((foes.e7, -25, -7, 40), (foes.e8, -27, -16, 50), (foes.e7, 8, 5, -30), (foes.e8, 25, -4, -50), (foes.e7, 17, 2, -35)): foe(m, f, x, z, y, 1.05)
    team(m, ((2, -18, 150), (-14, -19, 195), (10, -23, 145), (-5, -27, 172))); [rock(m, x, -.2, z, s, s*.9, s, 0x4A434F, 30*x) for x, z, s in ((-38, -20, 4), (-34, -24, 2.6), (39, -14, 3.6), (36, -24, 2.4), (30, 1, 2.6))]; return m
def wallc(m, z, B=0xA8563A):
    r = random.Random(2)
    for x0, x1 in ((-46, -9), (9, 46)):
        x, L = (x0+x1)/2, x1-x0; m.b(x, 0, z, L, 13, 6, B); m.b(x, 13, z, L, .7, 6.8, STONE); [m.b(x0+1.4+i*2.65, 13.7, z-2.8, 1.6, 2.1, 1, B, f=1.08) for i in range(int(L/2.65))]; m.b(x, 0, z-3.3, L, 1.6, .8, STONE)
    [m.b(r.choice((r.uniform(-45, -14), r.uniform(14, 45))), r.uniform(1.8, 12), z-3.05, 1.4, .5, .12, B, f=r.uniform(.78, 1.22)) for _ in range(80)]
    for x in (-11.5, 11.5): m.b(x, 0, z, 8, 18, 9, B); m.b(x, 18, z, 8.8, .8, 9.8, STONE); [m.b(x+a*3.1, 18.8, z+b*3.8, 1.7, 2, 1.6, B, f=1.08) for a in (-1, 0, 1) for b in (-1, 1)]; m.b(x, 6, z-4.7, 3.4, 8, .3, 0x7E1F1A); m.bc(x, 10, z-4.9, 1.8, 1.8, .2, GOLD, (0, 0, 45))
    m.b(0, 12, z, 15.2, 6, 7, B); m.b(0, 18, z, 15.2, .8, 7.8, STONE); m.b(0, 0, z-2.4, 14.6, 12, 1, 0x6B3A22); [m.b(0, y, z-3, 14.6, .8, .3, IRON) for y in (2, 6, 10)]; [m.ball(-6+2*j, y+.4, z-3.2, .6, GOLD) for y in (2, 6, 10) for j in range(7)]; m.b(0, 0, z-3.1, .4, 12, .3, 0x3A2014)
    with m.at(0, 18.8, z, 0, 1): m.wat(0, 15, 8, 7, 0xB3401E, 0x2F6B4A, 2, RED)
def a2():   # ป้องกันกรุงศรี: ทัพอังวะบุกถึงคูเมือง
    m = M(); ground(m, 94, 70, 0xB9A070, 0x7A5E42, 8, 0xA38A58); Z = 27; wallc(m, Z)
    for x0, x1 in ((-47, -8), (8, 47)): m.b((x0+x1)/2, -.1, 15.5, x1-x0, .3, 9, 0x2F7F92); [m.b((x0+x1)/2, 0, z, x1-x0, .7, .8, STONE) for z in (10.8, 20.2)]; [m.b(x0+3+i*5.5, .22, 14+(i % 3)*1.6, 2.6, .06, .3, 0x9AD6DC) for i in range(7)]
    m.b(0, -.2, 15.5, 13, 1, 12, 0x8A6238); [m.b(0, .8, 10+i*1.3, 12.6, .12, 1.1, TEAK, f=1+.06*(i % 2)) for i in range(9)]
    for x in (-37, -24, 24, 37):
        with m.at(x, 13.7, Z, 0, .7): cannons.barrel(m, 3.2, 0, 11, 2.2, IRON, 2, ring=GOLD); m.b(0, 0, .8, 3, 2.4, 5, 0x7A1F1C)
        foe(m, town.t15, x+3.6, Z-.4, 0, .95, 13.7)
    fire(m, -24, 14.8, Z-6.4, 1.7); fire(m, 37, 14.8, Z-6.4, 1.7)
    ladder(m, (-31, 0, 11), (-31, 13.5, 23)); foe(m, foes.e1, -31, 15, 180, 1, 5.4); tower(m, 34, 5, 13); [fire(m, 34+a, 13.5, 3, 1.8) for a in (-1.8, 1.6)]; banner(m, 40, 2, 15, 0xAA2D26, 0, 1.1, CREAM)
    add(m, G.v1(), 0, 1, 0, 2.2); circ(m, 0, .14, 1, 8, HOT, .26, 38); [add(m, A1.sol('shield'), x, z, y, 1.12) for x, z, y in ((-9, -4, 15), (9, -4, -15), (-13, 3, 25), (13, 3, -25))]
    put(m, beasts.e5, -25, 0, .95, 10); foe(m, foes.e2, -25, -2.2, 10, 1.15, 12); [foe(m, (foes.e1, foes.e2)[i % 2], x, z, y) for i, (x, z, y) in enumerate(((22, -5, -30), (27, -12, -40), (18, -13, -30), (-18, -13, 30), (-32, -14, 30), (38, -9, -50), (25, 4, -10)))]
    [banner(m, x, z, 15, 0xAA2D26, 0, 1.1, CREAM) for x, z in ((-39, 3), (17, 6), (-13.5, 7))]; [fire(m, x, 0, z, k) for x, z, k in ((-40, -16, 2), (42, -18, 1.8))]
    team(m, ((3.5, -17, 172), (-6, -16, 192), (12, -24, 160), (-3, -27, 178))); r = random.Random(3); [m.path([(x, 0, z), (x+.5, 1.7, z+1)], (.14,), WOOD) for x, z in ((r.uniform(-40, 40), r.uniform(-30, -10)) for _ in range(14))]; return m
def a3():   # กรุแตก
    T = SP.GN2 if isinstance(SP.GN2, int) else 0x5AF0D0; m = M(); ground(m, 88, 66, 0x55624F, 0x3A363E, 9, 0x4A5648)
    S0, S1 = 0x6E6872, 0x5C5762; m.b(0, 0, 22, 40, 1.2, 18, S0); m.b(0, 1.2, 23, 34, 1.2, 15, S1); [m.b(0, 2.4+2.1*i, 25, 25-2.7*i, 2.1, 12.5-1.2*i, S0 if i % 2 else 0x7A6A66, f=1-.05*(i % 2)) for i in range(8)]; [m.cy(0, 19.2+1.7*i, 25, 5.4-.95*i, 1.7, 0x857868, f=1-.06*(i % 2)) for i in range(5)]; m.ball(0, 28.4, 25, 1.3, GOLD)
    m.b(0, 2.4, 17.6, 9, 10.5, 1.4, 0x2A2430); m.b(0, 2.4, 16.8, 6.4, 8.4, .3, T, f=1.25); [m.b(q*4.2, 2.4, 16.6, 1.6, 10, 1.6, S0) for q in (-1, 1)]; [m.b(0, 12.8+.9*i, 16.6, 10.5-2.6*i, .9, 2, S0) for i in range(4)]; [m.b(0, .1+.4*i, 11.4+.9*i, 9, .4, 1, S1) for i in range(5)]
    for x, z, s in ((-15, 18, .42), (15, 18, .42)): temples.prang(m, x, z+3, s, 0x6E6468, 0x8A7A5A, 0, True, 2)
    for i, z in enumerate((8, 1, -6)):        # ซี่โครงยักษ์โผล่จากดินสองข้างทาง
        for q in (-1, 1): m.path([(q*20, -.5, z), (q*22.5, 7, z+.4), (q*20, 13, z+.6), (q*14.5, 16-i*.6, z+.8)], (2.0, 1.7, 1.2), 0xCFC7B2, over=.5)
    for x, z, on in ((-31, -9, 1), (31, -9, 1), (-12, 11, 1), (12, 11, 1)): lamp(m, x, z, bool(on))
    [grave(m, x, z, k*1.25, y) for x, z, k, y in ((-35, 14, 1.2, 10), (-28, 19, 1.3, -8), (34, 16, 1.3, 5), (28, 20, 1, 12), (-39, 3, 1.1, 0), (39, 4, 1.1, 6), (-38, -20, 1, 20), (37, -22, 1, -14))]
    [m.b(x, 0, z, 1.5, 10, 1.5, 0x3A2E2A) or [limb(m, (x, 6+1.4*i, z), (x+a, 12+1.2*i, z+.6*i), .65, .65, 0x3A2E2A) for i, a in enumerate((4, -3.6, 2))] for x, z in ((-41, 24), (41, 25), (41, -10))]
    m.cy(0, .02, 2, 19, .2, 0x3E3A44); circ(m, 0, .26, 2, 9, T, .3, 40); circ(m, 0, .26, 2, 6.4, T, .2, 30); [bolt(m, (9*math.cos(a), .2, 2+9*math.sin(a)), (17*math.cos(a), .2, 2+15*math.sin(a)), T, 5, .8, .3, i) for i, a in enumerate((-.4, -1.1, -2.1, -2.8))]
    add(m, SP.s3(), 0, 2, 0, 2.5, .2); [add(m, SP.s3(plain=True), x, z, y, 1.12) for x, z, y in ((-13, -4, 25), (13, -4, -25), (-19, -14, 40), (21, -14, -40), (-26, 1, 40), (27, 2, -40))]
    team(m, ((4, -16, 172), (-6, -15, 195), (12, -23, 160), (-2, -26, 178))); return m
def palm(m, x, z, h=13):
    m.path([(x, 0, z), (x+.6, h*.5, z), (x+1.6, h, z)], (1.0, .8), 0x8A6A44); [limb(m, (x+1.6, h, z), (x+1.6+5*math.cos(a), h-1.4+.8*(i % 2), z+5*math.sin(a)), 1.3, .3, 0x4E8A3A if i % 2 else 0x5F9A46) for i, a in enumerate(np.arange(0, 6.2, .9))]
def a4():   # ยุทธหัตถี: แม่ทัพทองคำบนหลังช้างศึก
    m = M(); ground(m, 94, 66, 0xC2A468, 0x7A5E42, 10, 0xA98C54); m.b(0, -.1, 27, 94, .3, 11, 0x3F8FA0); m.b(0, 0, 21.2, 94, .5, 1.2, 0x9A8250); [m.b(-42+7*i, .22, 25+(i % 3)*2.2, 3.4, .06, .35, 0xA7DAD2) for i in range(13)]
    k = 1.2; put(m, beasts.e2, 13.5, 2, k, 78); put(m, beasts.e5, -13.5, 2, k*1.06, -78); add(m, tank(), 13.5+3.5, 2.6, 78, 1.35, 13.2) if False else foe(m, town.t16, 13.5-5.2, 1, 78, 1.55, 13.4)
    add(m, G.v1(R=(2.6, 3.8, -1.2), wpn=(-20, -14)), -13.5+5.4, 1, -78, 1.75, 14.6); chatra(m, 24, 12, 4, 1.25); chatra(m, -24, 13, 4, 1.25); r = random.Random(4)
    [m.ball(r.uniform(-10, 10), r.uniform(.3, 2.2), r.uniform(-6, 5), r.uniform(2, 4.4), 0xDCC79A, r.uniform(.92, 1.06)) for _ in range(22)]; [m.bc(r.uniform(-2, 2), 11+r.uniform(-2, 3.4), r.uniform(-5, 0), .4, .4, 2, 0xFFD24A, (r.uniform(0, 180), r.uniform(0, 180), 0), 1.3) for _ in range(18)]
    circ(m, 15, .14, 2, 11, CY, .26, 44); circ(m, -15, .14, 2, 11, HOT, .26, 44)
    [foe(m, (foes.e1, foes.e2)[i % 2], x, z, y) for i, (x, z, y) in enumerate(((-7, -14, -60), (-14, -19, -50), (-22, -14, -55), (-30, -20, -50), (-34, -9, -60), (-9, 15, -90), (-22, 16, -80), (-37, 12, -80)))]; [foe(m, town.t13, x, z, 85) for x, z in ((9, 15), (20, 16), (31, 14), (37, 4))]
    team(m, ((9, -16, 80), (17, -20, 80), (26, -17, 85), (25, -25, 85))); [banner(m, x, z, 16, c, 0, 1.15) for x, z, c in ((41, -6, RED), (43, 11, RED), (33, 19, RED), (-41, -8, 0xAA2D26), (-43, 9, 0x2A2A2E), (-33, 19, 0xAA2D26))]; drum(m, 38, -19, 1.4, 40); drum(m, -39, -20, 1.4, -40)
    [palm(m, x, z, h) for x, z, h in ((-17, 21, 13), (4, 20.6, 15), (24, 21, 12), (44, 22, 14), (-44, 21, 14))]; return m
def a5():   # บัลลังก์นาคา
    E = Y.EM; m = M(); ground(m, 90, 68, 0x4E5E5C, 0x26302E, 11, 0x425250); S_, R_ = 0x5E706C, 0x34403E; r = random.Random(3)
    [rock(m, x, 0, 30+r.uniform(-1, 1), 8.5, r.uniform(20, 31)-abs(x)*.12, 7, R_, r.uniform(-14, 14), r.uniform(.85, 1.15)) for x in range(-42, 44, 7)]; [rock(m, q*42, 0, z, 6, h, 9, R_, r.uniform(-14, 14), r.uniform(.85, 1.1)) for q in (-1, 1) for z, h in ((22, 20), (13, 13))]
    [m.b(0, 1.2*i, 20+.8*i, 30-4*i, 1.2, 15-1.6*i, S_, f=1+.05*(i % 2)) for i in range(4)]; m.b(0, 4.8, 23, 11, 3, 7, 0x2F6A58); m.b(0, 4.8, 26.4, 11.6, 15, 1.8, 0x2F6A58); [m.b(q*5.6, 7.8, 23, 1.4, 2.4, 7, GOLD) for q in (-1, 1)]; m.b(0, 7.8, 23, 8.6, .5, 6.4, GOLD); m.bc(0, 15, 25.3, 3, 3, .3, E, (0, 0, 45), 1.25)
    for i in range(7):
        q = i-3; m.path([(q*1.8, 17, 26), (q*3.0, 23-.6*abs(q), 24.6), (q*3.7, 26.5-1.1*abs(q), 22.4)], (2.2, 2.0), 0x2F8A70, over=.5)
        with m.at(q*3.8, 27.2-1.1*abs(q), 22, -q*10, .85): nagaHead(m, 0x2F8A70)
    for q in (-1, 1):
        m.b(q*28, -.1, 4, 17, .3, 40, 0x1F8A9A, f=1.05); [m.b(q*28+q*8.6, 0, 4, .9, .9, 40, S_), m.b(q*19.4, 0, 4, .9, .9, 40, S_)]; [m.b(q*(24+r.uniform(0, 9)), .22, z, 2.6, .06, .35, 0x9AF0E0, f=1.2) for z in range(-14, 24, 4)]
        put(m, lambda: Y._nag(14), q*18, 14, 1.25, 0, 0); x = q*28; m.cy(x, 0, -8, 9, 1.2, S_); m.cy(x, 1.2, -8, 6.6, .3, E, 1.2); m.b(x, 1.4, -8, 2, 3.4, 2, 0x3E4848); limb(m, (x, 4.4, -8), (x-q*1.6, 8.4, -8), .6, .6, GOLD); m.ball(x-q*1.7, 8.8, -8, 1.6, HOT if q < 0 else E, 1.25)
        for z in (-20, 3): m.b(q*39.5, 0, z, 4.4, 1, 4.4, S_); m.cy(q*39.5, 1, z, 3, 13, S_, .95); [m.cy(q*39.5, y, z, 3.5, .6, GOLD) for y in (2.4, 9)]; m.b(q*39.5, 14, z, 4.4, 1, 4.4, S_); W.brazierG(m, q*39.5, 15, z)
    [Y.crystal(m, x, z, h, E, k) for x, z, h, k in ((-34, 20, 9, 1.8), (35, 19, 10, 1.8), (-14, 14, 4, 1), (14, 14, 4.4, 1), (-41, -10, 5, 1.2), (41, -12, 5.6, 1.2), (12, -28, 3, .9))]; [bolt(m, (0, .12, -4), (9*math.sin(a), .12, -4-11*math.cos(a)), E, 5, .8, .32, i) for i, a in enumerate((-1.1, -.35, .4, 1.15))]
    add(m, Y.y1(), 0, 4, 0, 2.6); circ(m, 0, .16, 4, 9.6, HOT, .28, 42); [foe(m, (foes.e13, foes.e14, foes.e15)[i % 3], x, z, y, 1.1) for i, (x, z, y) in enumerate(((-13, -3, 25), (13.5, -4, -25), (-16, -14, 40), (17, -15, -40)))]
    team(m, ((4, -18, 172), (-6, -17, 195), (11, -25, 160), (-2, -28, 178))); return m
SC = (a1, a2, a3, a4, a5)
def cut(a):
    """วาดพื้นโปร่ง พร้อมแสงเรืองที่ล้นขอบวัตถุ"""
    i, w, h, ss = a; m = SC[i](); R = W.render; g = R.__globals__; o = []; yaw, el, pad = -22, 22, .97
    for v in (0., 255.): old = g['rgb']; g['rgb'] = lambda c, v=v: np.array([v]*3); o.append(np.asarray(R(m, w, h, yaw, el, ss, pad, False)).astype(float)); g['rgb'] = old
    al = np.clip(1-(o[1]-o[0]).mean(2)/255, 0, 1); lit = lambda q: q[4][1] % 1 == .5; w2, h2 = w//2, h//2; A, B = (np.asarray(R([(*q[:4], V(255, 255, 255)*(u and lit(q))) for q in m], w2, h2, yaw, el, 1, pad, False)).astype(float).max(2) for u in (1, 0))
    k = np.asarray(Image.fromarray(np.clip((A-B)*6, 0, 255).astype(np.uint8)).resize((w, h), Image.BILINEAR)).astype(float)[..., None]/255; c = o[0]*V(1.06, 1.04, 1.06); gl = Image.fromarray(np.clip(o[0]*k, 0, 255).astype(np.uint8)); b = sum(np.asarray(gl.filter(ImageFilter.GaussianBlur(w*s))).astype(float)*q for s, q in ((.004, .45), (.014, .6), (.036, .5)))
    p = np.clip(c*(1-k)+c*1.15*k+b, 0, 255); a_ = np.maximum(al, np.clip(b.max(2)/255, 0, 1)); Image.fromarray(np.dstack([np.clip(p/np.maximum(a_, .01)[..., None], 0, 255), a_*255]).astype(np.uint8), 'RGBA').save(os.path.join(H_, ('t' if ss == 1 else '')+f'a{i+1}.png')); return i+1, len(m)
if __name__ == '__main__':
    from multiprocessing import Pool
    t = 't' in sys.argv; L = [int(x)-1 for x in sys.argv[1:] if x.isdigit()] or range(5)
    with Pool(5) as p: print(p.map(cut, [(i, 700, 470, 1) if t else (i, 1500, 1000, 2) for i in L], 1))
