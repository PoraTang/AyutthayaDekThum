"""คนให้เควส 14 คนในเกม + คนใหม่ 2 คน"""
from body import *
def q1():   # ยายจัน
    m = M(); base(m); H = fig(m, PALE, ('sarong', 0x2C7A6B, 0xE0A43A), None, 0, (1.05, 2.9, -1.35), (-1.5, 1.95, -.5), w=1.06); sabai(m, 0xD4603A, 0xE0A43A, 1.06); sash(m, 0xB23428, 0xE0A43A, 1.06, 0); head(m, PALE, 'bun', 0xA7A49F, face='granny', hat=flower(), hd=1.05); beads(m, GOLD, pend=RED); arms(m, H, GOLD, (.8, .95))
    with hold(m, H['R'], -20, -25, 20): m.cy(0, -.4, 0, .14, .9, WOOD); [m.bc(math.sin(a)*.85, .5+math.cos(a)*.75, 0, .42, 1.2, .07, (0xE8CF8E, 0xD4B36A)[i % 2], (0, 0, -math.degrees(a))) for i, a in enumerate((-.9, -.45, 0, .45, .9))]
    basket(m, 1.7, 0, -1.2, .8, (0xE0732A, 0xF2B632, 0xC8352B)); basket(m, -1.75, 0, -1.1, .75, (0x7AA83A, 0x9ABF4A)); return m
def q2():   # ช่างเหล็กมั่น
    m = M(); base(m, 0x8A7F74); H = fig(m, SK2, ('chong', 0x4A4A52), None, 0, (1.75, 3.3, -1.15), (-1.05, 2.15, -1.25), w=1.22, hr=(1, -.6, .4)); apron(m, 0x6B4226, 0x3A2418, 1.22); head(m, SK2, 'crew', beard='full', face='angry', hat=band(0xB23428)); arms(m, H, 0x3A2418, (.3, 1))
    with hold(m, H['R'], -10, -14): hammer(m)
    with m.at(-1.0, 0, -1.75): m.cy(0, 0, 0, 1.1, .9, WOOD); m.b(0, .9, 0, 1.0, .3, .6, IRON); m.b(0, 1.2, 0, 1.7, .4, .75, IRON, f=1.15); m.b(-1.0, 1.28, 0, .5, .24, .4, IRON)
    with hold(m, H['L'], 0, 78): sword(m, 2.0, IRON, DARK, 0, 0xFF8A2A, .3)
    return m
def q3():   # ออกญาเสนา
    m = M(); base(m, 0xD9CBA6); H = fig(m, PALE, ('chong', 0x8C1F1C, GOLD), 0xF1E6CE, 2, (1.35, 1.95, -1.05), (-1.0, 2.35, -1.2), shoe=0xB23428); coat(m, 0xFBF6EA, GOLD, 1.04, .75); sash(m, 0xB23428, GOLD, 1.02); [m.b(0, 2.5+.4*i, -.54, .5, .12, .06, GOLD) for i in range(4)]; m.cy(0, 3.9, 0, 1.3, .16, GOLD); head(m, PALE, 'crew', beard='curl', hat=lomphok); arms(m, H, GOLD, (.75, .95), d=1.0); beads(m, GOLD, .7, 13, .16, 3.9, 1.0, 0xB23428)
    with hold(m, H['R'], 0, 0): sword(m, .1, GOLD, 0x7A1F1C); m.b(0, -2.2, 0, .3, 2.0, .42, 0x7A1F1C); [m.b(0, y, 0, .34, .16, .46, GOLD) for y in (-2.25, -1.4, -.4)]
    with hold(m, H['L'], 0, 90): m.cy(0, -.9, 0, .34, 1.9, 0xEFE2BF); m.cy(0, -1.0, 0, .2, 2.1, GOLD); m.cy(0, -.1, 0, .4, .24, 0xB23428)
    return m
def q4():   # พระอาจารย์คง นั่งสมาธิ
    m = M(); base(m, 0xA9A294); o, d = SAF, 0xB8661A; m.cy(0, 0, .1, 4.0, .4, STONE); m.cy(0, .4, .1, 3.7, .18, 0xC8553A); 
    for i in range(16): a = i*math.pi/8; m.bc(2.3*math.cos(a), .06, 2.3*math.sin(a), .14, .08, .6, 0xFFC94A, (0, -math.degrees(a), 0), 1.35)
    with m.at(0, .58, .2):
        for q in (-1, 1): limb(m, (q*.4, .45, .1), (q*1.35, .4, -.7), .95, .85, o); limb(m, (q*1.3, .35, -.8), (-q*.4, .3, -1.05), .8, .6, o, .94); m.b(-q*.6, .12, -1.2, .7, .3, .5, SK)
        m.b(0, 0, .1, 2.1, .7, 1.2, o, f=.97); m.b(0, .6, .1, 2, 1.9, 1, o); m.b(.62, 1.75, .1, .78, .78, 1.04, SK); [m.bc(-.05, 1.62, .1+z*.55, .5, 2.1, .08, d, (0, 0, -38)) for z in (-1, 1)]; m.b(-.55, 2.42, .1, .8, .14, 1.16, d)
        for q in (-1, 1): a = (q*1.4, 2.1, .1); el, hn = ik(a, (q*.3, .82, -.85), .85, .85, (q, -.3, .5)); limb(m, V(*a)+V(0, .35, 0), el, .86, .9, SK if q > 0 else o, over=.1); limb(m, el, hn, .8, .8, SK if q > 0 else o, over=.12)
        m.b(0, .72, -.95, .8, .22, .5, SK); head(m, SK, 'bald', beard=None, face='old', y=2.55, z=.1); beads(m, 0x5A3420, .6, 11, .2, 2.4, .8, GOLD)
    with m.at(1.75, 0, .5): m.cy(0, 0, 0, .12, 4.6, WOOD); m.bc(0, 4.9, 0, 1.5, 1.7, .14, 0xD9A233, (0, 0, 45)); m.bc(0, 4.9, -.06, 1.1, 1.25, .14, 0x8C1F1C, (0, 0, 45)); m.bc(0, 4.9, -.12, .5, .5, .14, GOLD, (0, 0, 45))
    m.cy(-1.7, 0, -.9, .9, .3, DARK); m.cy(-1.7, .25, -.9, 1.1, .4, 0x3A2A22); return m
def q5():   # ขุนศรปืนไฟ
    m = M(); base(m, 0xB0654A); H = fig(m, SK2, ('chong', 0x24405F, GOLD), 0x8C1F1C, 2, (1.0, 2.9, -1.0), (-1.7, 2.0, -.4), w=1.1, hr=(1, -.8, .3), hl=(-1, 0, .3), boot=0x3A2418); sash(m, 0x2C7A6B, GOLD, 1.1); strap(m, LTH, 1, 1.05); [m.cy(-.62+.42*i, 3.4-.38*i, -.7, .22, .42, 0xB08E55) for i in range(4)]; head(m, SK2, 'crew', beard='thick', hat=warhat(0x8C1F1C, WHITE)); m.b(0, 3.84, 0, 1.4, .22, 1.16, GOLD); m.two(1.55, 3.86, 0, 1.0, .16, 1.0, GOLD)
    with hold(m, H['R'], 30, 0): gun(m)
    with m.at(-1.8, 0, -.9): cannon_ball(m)
    return m
def cannon_ball(m): [m.ball(a, .32, b, .64, 0x3A3F45) for a, b in ((-.33, -.2), (.33, -.2), (0, .38))]; m.ball(0, .86, 0, .64, 0x3A3F45)
def q6():   # มาซามูเนะ เคน
    m = M(); base(m, 0xA9A294); H = fig(m, FAIR, ('long', 0x3B3F4A), 0x33396B, 2, (.62, 2.35, -1.3), (.1, 2.1, -1.35), (.85, -.35), (-.75, .45), w=1.04, shoe=0xC9A86A); [m.b(q*.6, .55, 0, 1.12, 1.5, 1.36, 0x3B3F4A, (0, 0, q*5)) or [m.b(q*.6+x, .55, -.7, .06, 1.5, .06, 0x3B3F4A, (0, 0, q*5), .7) for x in (-.3, .1)] for q in (-1, 1)]; [m.bc(q*.28, 3.3, -.53, .24, 1.7, .08, CREAM, (0, 0, -q*22)) for q in (-1, 1)]; m.b(0, 2.0, 0, 2.18, .42, 1.18, 0x25211F); m.b(0, 2.1, -.62, .4, .34, .1, CREAM); [m.cy(q*.72, 3.2, -.55, .34, .02, WHITE) for q in ()]
    [limb(m, lerp(*H['e'+s], .1), lerp(*H['e'+s], .75), 1.12, 1.2, 0x33396B, 1.06) for s in 'RL']; m.two(1.42, 3.84, 0, 1.2, .22, 1.2, 0x33396B, f=1.1); head(m, FAIR, 'knot', beard='goat', face='angry', hat=band(WHITE, 0xC0342C))
    with hold(m, H['R'], -28, 8): katana(m)
    limb(m, (-1.0, 2.2, -.4), (-1.5, 1.4, 1.9), .2, .3, 0x25211F); limb(m, (-.9, 2.35, -.5), (-1.2, 1.9, 1.0), .16, .24, 0x7A1F1C); return m
def q7():   # ฟาน เดอร์ แมร์
    m = M(); base(m, 0x9A7A5A); H = fig(m, FAIR, ('short', 0x25211F), 0x25211F, 2, (1.15, 3.45, -1.15), (-1.3, 2.2, -.95), w=1.04, boot=0x4A2C1A, hr=(1, -.6, .2)); coat(m, 0x2B2B33, GOLD, 1.06, 1.0); m.b(0, 2.1, -.52, .7, 1.8, .08, CREAM); [m.ball(0, 2.4+.36*i, -.58, .12, GOLD) for i in range(4)]; m.b(0, 2.0, 0, 2.2, .26, 1.32, LTH); m.b(0, 2.0, -.66, .4, .32, .08, GOLD); m.cy(0, 3.84, 0, 2.0, .13, WHITE); m.cy(0, 3.95, 0, 1.75, .12, 0xDDD6C6); head(m, FAIR, 'wavy', 0xD2A35A, 'curl', 0xA8743C, hat=wide(0x1D1D22, 0xC8662A, 0xF1EBDC)); [m.b(0, 0, 0, .01, .01, .01, WHITE)]; arms(m, H, WHITE, (.85, 1.0), d=.98)
    with hold(m, H['R'], -72, 0): m.cy(0, -.7, 0, .3, .8, LTH); m.cy(0, .05, 0, .38, .8, GOLD); m.cy(0, .8, 0, .46, .7, LTH); m.cy(0, 1.45, 0, .52, .12, GOLD)
    with hold(m, H['L'], 0, 0, 20), m.at(0, 0, -.4): m.bc(0, .1, -.1, 1.1, 1.3, .24, 0x7B2F2A); m.bc(.04, .1, -.1, 1.1, 1.18, .18, CREAM); m.bc(0, .1, -.22, .5, .5, .04, GOLD, (0, 0, 45))
    with m.at(-1.75, 0, .5): m.b(0, 0, 0, 1.3, 1.1, 1.2, 0x9A6A3C); [m.b(0, y, 0, 1.36, .16, 1.26, 0x6B4326) for y in (0, .94)]
    return m
def q8():   # ดูอาร์เต
    m = M(); base(m, 0xB0654A); H = fig(m, FAIR, ('short', 0x5C2A20), CREAM, 2, (1.7, 2.9, -.95), (-1.5, 1.9, -.7), w=1.14, boot=0x3A2418, hr=(1, -.6, .3)); apron(m, 0x7A4A2A, 0x4A2C1A, 1.14); head(m, FAIR, 'crew', 0x33211A, 'full', hat=lambda m: (m.cy(.08, .92, .04, 1.62, .26, 0x9A2F28), m.cy(.2, 1.16, .06, 1.3, .16, 0x9A2F28, 1.1), m.ball(.24, 1.36, .06, .18, GOLD))); arms(m, H, LTH, (.35, 1.0), d=.98)
    with hold(m, H['R'], 0, 0): m.cy(0, -2.8, 0, .2, 5.6, WOOD); m.cy(0, 2.7, 0, .62, .9, 0xB79D68); m.cy(0, 3.6, 0, .66, .14, GOLD); m.cy(0, 2.6, 0, .66, .14, GOLD)
    with m.at(-1.65, 0, -.7, -35, .5): m.rod((0, .9, 1.4), (0, 1.35, -1.9), 1.05, 0xB98A3A); [m.rod((0, 1.1+.14*z, -z), (0, 1.12+.14*z, -z-.2), 1.25, GOLD) for z in (-1, 0, 1.6)]; m.rod((0, 1.33, -1.8), (0, 1.36, -1.95), .7, 0x15100E); [m.rod((q*.62, .75, 0), (q*.9, .75, 0), 1.5, 0x24507A) for q in (-1, 1)]
    return m
def q9():   # บาทหลวงมิเกล
    m = M(); base(m, 0xC9C0AE); c = 0x24222A; H = fig(m, FAIR, ('robe', c, 0x7A1F1C), c, 2, (.75, 2.75, -1.25), (-.75, 2.45, -1.2), shoe=0x15100E); m.b(0, 1.95, 0, 2.14, .34, 1.3, 0x7A1F1C); m.b(.62, .8, -.68, .36, 1.3, .1, 0x7A1F1C); [m.ball(0, 3.55-i*.24, -.54, .11, GOLD) for i in range(6)]; m.cy(0, 3.86, 0, 1.12, .16, WHITE); m.b(-.55, 1.0, -.7, .4, 2.9, .06, WHITE); m.b(.55, 1.9, -.62, .4, 2.0, .06, WHITE); [m.b(x, y, -.75, .24, .08, .05, GOLD) or m.b(x, y-.1, -.75, .08, .3, .05, GOLD) for x, y in ((-.55, 1.35),)]
    [m.bc(q*.8, 3.6, 0, 1.1, .7, 1.24, c, (0, 0, -q*16), 1.15) for q in (-1, 1)]; head(m, FAIR, 'crew', 0xA7A49F, 'goat', face='old', hat=lambda m: m.p('e', (0, 1.28, .08), (1.0, .34, 1.0), c))
    with hold(m, H['L'], -52, 0, -8): [m.bc(q*.42+.55, .2, 0, .82, 1.1, .14, CREAM, (0, q*10, 0)) or m.bc(q*.44+.55, .2, .1, .9, 1.2, .1, 0x7B2F2A, (0, q*10, 0)) for q in (-1, 1)]; [m.bc(q*.42+.55, .5-.2*i, -.1, .5, .04, .04, GREY, (0, q*10, 0)) for q in (-1, 1) for i in range(4)]
    with m.at(1.75, 0, .2): m.cy(0, 0, 0, .16, 5.4, GOLD); m.b(0, 5.2, 0, .24, 1.5, .24, GOLD); m.b(0, 6.0, 0, 1.0, .24, .24, GOLD); m.cy(0, 0, 0, .9, .2, GOLD)
    return m
def q10():   # ผู้ใหญ่ทอง
    m = M(); base(m, 0x9A8A74); H = fig(m, SK2, ('chong', 0x5C2A20), None, 0, (1.15, 2.95, -.95), (-1.75, 2.1, -.35), w=1.12, hr=(1, -.8, .3), hl=(-1, 0, .3)); vest(m, 0x6E7F3A, 0xE0A43A, 1.12); sash(m, 0xB23428, None, 1.12); beads(m, LTH, .5, 9, .1, 3.85, .7, GOLD); head(m, SK2, 'crew', 0x5F6066, 'walrus', face='old', hat=ngop)
    with hold(m, H['R'], 42, 0): m.cy(0, -1.2, 0, .22, 4.0, WOOD); [limb(m, (0, 2.6, 0), (q*1.1, 2.3, 0), .3, .3, IRON) for q in (-1, 1)]; [limb(m, (q*1.05, 2.35, 0), (q*1.6, 1.95, 0), .2, .2, STEEL) for q in (-1, 1)]
    r = random.Random(2); [m.bc(-1.7+.75*(i % 3)*.8-.3, .25+.4*(i//3), -1.0-.3*(i % 2), .6, .55, .6, (0x6F7378, 0xC77B3A, 0x8D9298)[i % 3], (r.uniform(0, 60), r.uniform(0, 90), 0)) for i in range(6)]; return m
def q11():   # นายพุ่ม
    m = M(); base(m, 0xC9B07A); m.cy(0, .0, -.5, 3.9, .06, 0x67BDB6); H = fig(m, SK3, ('wrap', 0x24405F, 0xF0D27A), 0x9A6A3E, 0, (.85, 2.15, -1.35), (-.85, 2.15, -1.35), w=.98); m.b(0, 1.98, 0, 2.06, .24, 1.14, ROPE); m.bar((.6, 2.0, -.62), (.8, 1.2, -.7), .14, .14, ROPE); head(m, SK3, 'wrap', BLK, 'curl', face='smile', wrap=(0xD4603A, 0xF0D27A)); strap(m, LTH, -1); m.b(1.05, 1.35, .1, .4, .8, .7, LTH)
    with m.at(0, 2.05, -1.75, 0, 1, -6): m.cy(0, 0, 0, 1.3, .12, 0x6E4526); m.cy(0, .1, 0, 1.8, .14, 0x8A5A36); m.cy(0, .2, 0, 2.1, .1, 0x8A5A36, .85); m.cy(0, .24, 0, 1.75, .08, 0x67BDB6); [m.bc(.5*math.cos(i*1.3), .36, .5*math.sin(i*1.3), .24, .2, .24, 0xF2B92E, (20*i, 30*i, 0), 1.15) for i in range(7)]
    [m.bc(1.6-.3*i, .15, -1.3-.15*i, .3, .24, .3, 0xF2B92E, (20, 40*i, 0)) for i in range(3)]; return m
def q12():   # ครูบาช้าง
    m = M(); base(m, 0xA8916A); H = fig(m, SK2, ('chong', 0x7A1F1C, GOLD), CREAM, 1, (1.55, 2.6, -1.0), (-1.75, 2.1, -.35), w=1.02, hr=(1, -.5, .3), hl=(-1, 0, .3)); cross(m, 0xB23428); sash(m, 0xE0A43A, 0x2C7A6B); [m.p('c', (-.05, 2.9, z*.0), (0, 0, 0), ROPE) for z in ()]
    for j in range(2): [limb(m, (1.15-.03*j, 2.0-.1*j, z*.62), (-1.0+.2*j, 4.0, z*.6), .22, .16, 0xB79D68, 1-.1*j) for z in (-1, 1)]
    with m.at(1.25, 1.35, 0): [m.bar((.1, .5*math.cos(a)+.2, .55*math.sin(a)), (.1, .5*math.cos(a+.8)+.2, .55*math.sin(a+.8)), .26, .18, 0xB79D68, 1-.1*(i % 2)) for i, a in enumerate(np.arange(0, 6.2, .785))]
    head(m, SK2, 'wrap', BLK, 'curl', GREY, 'calm', wrap=(0xB23428, GOLD)); arms(m, H, GOLD, (.8, .95))
    with hold(m, H['R'], -8, -16): m.cy(0, -1.9, 0, .22, 4.2, WOOD); m.cy(0, 2.2, 0, .34, .2, GOLD); m.b(0, 2.4, 0, .16, .7, .16, STEEL); m.path([(0, 2.4, 0), (0, 2.5, -.5), (0, 2.1, -.75)], (.18, .14), STEEL)
    with m.at(-1.8, 0, -.8, 0, .9): [limb(m, (a, 0, b), (a*1.3+.1, 2.0, b*1.3), .22, .22, 0x7F9A3A, 1-.1*(i % 2)) for i, (a, b) in enumerate(((0, 0), (.25, .1), (-.2, .15), (.1, -.25), (-.2, -.2)))]; m.b(0, .8, 0, .85, .2, .85, 0xB79D68)
    return m
def q13():   # กำนันสิน
    m = M(); base(m, 0x8FAE5C); H = fig(m, SK, ('chong', 0x2B5F94), CREAM, 1, (1.7, 2.6, -.85), (-1.25, 2.3, -.85), w=1.2, belly=.8, hr=(1, -.5, .3), hl=(-1, 0, .4)); [m.ball(0, 2.35+.36*i, -.79+.07*abs(i-1), .12, WOOD) for i in range(4)]; drape(m, 0xB23428, GOLD, 1.2, False); m.b(0, 1.95, 0, 2.5, .3, 1.2, 0xB23428); head(m, SK, 'mahat', 0x5F6066, 'walrus', face='smile', hd=1.05); beads(m, 0x5A3420, .55, 9, .16, 3.88, .6, GOLD)
    with hold(m, H['R'], 0, 0): staff(m, 2.2, 2.6); m.cy(0, 1.6, 0, .3, .2, GOLD)
    with m.at(-1.9, 0, .5, 20): m.ball(0, .75, 0, 1.0, WHITE); m.b(0, .9, -.5, .3, .7, .3, WHITE); m.b(0, 1.5, -.6, .36, .3, .4, WHITE); m.b(0, 1.78, -.6, .1, .2, .3, 0xC8352B); m.b(0, 1.58, -.86, .14, .1, .2, GOLD); [m.b(q*.16, 0, 0, .08, .35, .08, GOLD) for q in (-1, 1)]; m.bc(0, 1.15, .5, .2, .8, .3, 0x2F5A3E, (30, 0, 0))
    return m
def q14():   # หมอผีดำ
    m = M(); base(m, 0x4A4450); c, p = 0x25202B, 0x6B3A63; H = fig(m, SK2, ('robe', c, p), c, 2, (1.75, 2.75, -.95), (-1.25, 2.75, -1.3), w=.92, hr=(1, -.6, .2)); m.b(0, 1.98, 0, 2.05, .36, 1.3, 0x7A1F1C); m.b(-.4, .7, -.68, .36, 1.5, .1, 0x7A1F1C); [m.bc(q*.26, 3.2, -.53, .2, 1.8, .08, p, (0, 0, -q*20)) for q in (-1, 1)]; [m.bc(q*1.3, 3.75, 0, 1.0, .3, 1.24, p, (0, 0, -q*14)) for q in (-1, 1)]; [m.bc(q*(1.1+.3*j), 3.95-.1*j, 0, .16, .5, .16, 0xE9E0C8, (0, 0, -q*25)) for q in (-1, 1) for j in range(2)]
    head(m, SK2, 'long', 0xE4E1DA, 'sage', face='angry', hat=band(p, 0xC04CFF), eye=0xB04CFF); beads(m, 0xE9E0C8, .66, 9, .26, 3.8, 1.0, 0xC04CFF); arms(m, H, p, (.75, 1), d=1.02)
    with hold(m, H['R']): m.cy(0, -2.7, 0, .24, 5.4, 0x3A2A22); m.ball(0, 3.1, 0, .95, 0xE9E0C8); m.b(0, 2.45, -.12, .6, .4, .55, 0xE9E0C8); m.two(.2, 3.0, -.42, .24, .24, .14, 0xC04CFF, f=1.3); [limb(m, (q*.35, 3.4, 0), (q*.85, 4.1, 0), .16, .16, 0xCFC4A6) for q in (-1, 1)]; [m.b(.2*q, 1.5, -.14, .1, .8, .06, 0x7A1F1C) for q in (-1, 1)]
    hx, hy, hz = H['L']; [m.bc(hx+.24*math.cos(i*2.1), hy+.5+.28*i, hz+.2*math.sin(i*2.1), .42-.09*i, .42-.09*i, .42-.09*i, (0x8A3BE0, 0xB36BFF, 0xE0B8FF)[i % 3], (30*i, 45*i, 0), 1.25) for i in range(4)]
    for x, z in ((-1.8, -.9), (1.1, -1.9), (-.6, -2.1)): m.cy(x, 0, z, .3, .5, 0xE9E0C8); m.b(x, .5, z, .14, .3, .14, 0xC58AFF, f=1.2)
    return m
def q15():   # นายม้า (ใหม่)
    m = M(); base(m, 0xA8916A); H = fig(m, SK2, ('chong', 0x3F5A40), 0xC98A3A, 1, (1.65, 2.6, -.95), (-1.3, 2.35, -1.0), w=1.0, boot=0x5A3420, hr=(1, -.5, .3)); vest(m, LTH, 0xE0A43A); sash(m, 0x24405F, GOLD); head(m, SK2, 'tail', face='smile', hat=band(0xB23428)); arms(m, H, LTH, (.35, 1), d=.94)
    with hold(m, H['R']): m.cy(0, -2.6, 0, .2, 5.0, WOOD); m.b(0, 2.3, 0, 1.0, .16, .16, IRON); [m.b(x, 2.4, 0, .13, 1.1, .13, STEEL) for x in (-.43, 0, .43)]
    with hold(m, H['L']): [m.bar((0, .5*math.cos(a)-.5, .45*math.sin(a)), (0, .5*math.cos(a+.8)-.5, .45*math.sin(a+.8)), .16, .13, LTH) for a in np.arange(0, 6.2, .785)]; m.bar((0, -.9, 0), (.1, -1.9, .1), .13, .13, LTH)
    with m.at(-1.75, 0, .35): m.b(0, 0, 0, 1.5, 1.1, 1.3, 0xD9B45A); [m.b(x, 0, 0, .14, 1.14, 1.34, 0x9A7A42) for x in (-.4, .4)]; m.b(0, 1.1, 0, 1.0, .3, 1.5, 0x7A1F1C); m.b(0, 1.35, .6, .9, .45, .24, LTH); m.b(0, 1.35, -.6, .4, .4, .24, LTH)
    return m
def q16():   # นายท่าเรือ (ใหม่)
    m = M(); base(m, 0x67A9A6); [m.b(-1.8+.72*i, 0, 0, .68, .16, 3.4, 0x9A6238, f=1-.08*(i % 2)) for i in range(6)]
    with m.at(0, .16, 0):
        H = fig(m, SK3, ('wrap', 0xB23428, WHITE), None, 0, (1.7, 2.75, -.9), (-1.7, 2.1, -.4), w=1.12, hr=(1, -.5, .3), hl=(-1, 0, .3)); [m.b(0, 1.55+.0*i, 0, 2.32, .1, 1.18, WHITE) for i in range(1)]; sash(m, 0xB23428, WHITE, 1.12); drape(m, 0x2B5F94, WHITE, 1.1); tattoo(m); head(m, SK3, 'crew', beard='curl', face='smile', hat=ngop)
        with hold(m, H['R']): m.cy(0, -1.4, 0, .22, 4.6, 0x9A6238); m.b(0, -2.8, 0, .7, 1.5, .14, 0x9A6238); m.b(0, -2.82, 0, .74, .3, .16, 0xC8352B); m.b(0, 3.1, 0, .8, .2, .22, 0x9A6238)
    m.cy(-1.75, .1, -1.0, .6, 1.3, WOOD); [m.cy(-1.75, .6+.17*i, -1.0, .8, .15, ROPE, 1-.12*(i % 2)) for i in range(3)]; return m
Q = [('ยายจัน', 'แม่ค้าตลาด พัดใบตาล ตะกร้าผลไม้', q1), ('ช่างเหล็กมั่น', 'ผ้ากันเปื้อนหนัง ตีดาบแดงร้อน', q2), ('ออกญาเสนา', 'ลอมพอก เสื้อครุยขาวทอง', q3), ('พระอาจารย์คง', 'นั่งสมาธิ วงยันต์ทอง ตาลปัตร', q4), ('ขุนศรปืนไฟ', 'นายป้อมเพชร แบกปืนคาบชุด', q5), ('มาซามูเนะ เคน', 'ช่างดาบญี่ปุ่น ดาบสองเล่ม', q6), ('ฟาน เดอร์ แมร์', 'พ่อค้าฮอลันดา กล้องส่องทางไกล', q7), ('ดูอาร์เต', 'ช่างหล่อปืน ไม้กระทุ้งดิน', q8),
     ('บาทหลวงมิเกล', 'ชุดดำ ไม้กางเขนทอง คัมภีร์', q9), ('ผู้ใหญ่ทอง', 'หัวหน้าเหมือง อีเต้อ กองแร่', q10), ('นายพุ่ม', 'คนหาทอง เลียงร่อนทอง', q11), ('ครูบาช้าง', 'ตะขอช้าง เชือกปะกำ', q12), ('กำนันสิน', 'พุงพลุ้ย หนวดใหญ่ ไก่ขาว', q13), ('หมอผีดำ', 'ไม้เท้ากะโหลก ไฟวิญญาณ', q14), ('นายม้า (คนใหม่)', 'ไว้ขายหรือให้สัตว์ขี่', q15), ('นายท่าเรือ (คนใหม่)', 'ไว้ขายหรือให้เช่าเรือ', q16)]
