"""ชาวเมืองและทหาร 16 แบบ"""
from body import *
OUT = dict(hr=(1, -.5, .3), hl=(-1, 0, .3))
def pole(m, y, z=0, L=3.0): limb(m, (-L, y-.25, z), (0, y, z), .2, .2, 0xB08E55, over=.1); limb(m, (0, y, z), (L, y-.25, z), .2, .2, 0xB08E55, over=.1)
def t1():   # แม่ค้าหาบ
    m = M(); base(m); H = fig(m, PALE, ('sarong', 0x33306B, 0xF0D27A), None, 0, (1.35, 3.6, -.75), (-1.75, 2.0, -.3), **OUT); tube(m, 0xA84A78, 0xE0A43A); sash(m, GOLD, None, 1, 0); head(m, PALE, 'bun', face='lady', hat=ngop); beads(m, GOLD, .5, 9, .12, 3.85, .45); arms(m, H, GOLD, (.85, .97))
    with m.at(.95, 0, -.05, 90): pole(m, 4.1, 0, 2.3)
    for z, F_ in ((-2.2, (0xF2B632, 0xE0732A)), (2.2, (0x7AA83A, 0xC8352B))): [limb(m, (.95, 3.85, z), (.95+a, 1.3, z+b), .06, .06, ROPE) for a, b in ((.6, 0), (-.6, 0), (0, .6), (0, -.6))]; basket(m, .95, .35, z, .85, F_)
    return m
def t2():   # คนขายปลา
    m = M(); base(m, 0x8FB3AE); H = fig(m, SK3, ('wrap', 0x3F5A40, 0xF0D27A), 0x8A9BA8, 1, (1.55, 2.9, -1.1), (-1.6, 1.9, -.5), w=1.1, belly=.5, **OUT); sash(m, 0xB23428, WHITE, 1.1); head(m, SK3, 'wrap', beard='stub', face='smile', wrap=(0x2B5F94, WHITE))
    x, y, z = H['R']; m.cy(x, y-.2, z, .05, .6, ROPE)
    for i, q in enumerate((-.32, .3)):
        with m.at(x+q, y-.95-.15*i, z-.1, 0, 1, 0, q*20): m.p('e', (0, 0, 0), (.42, 1.4, .3), 0x8FA6B2); m.p('e', (0, -.1, -.06), (.3, 1.1, .24), 0xD8E0E0); m.bc(0, .8, 0, .5, .3, .08, 0x6F8896); m.two(.12, -.5, -.1, .08, .1, .1, INK)
    basket(m, -1.7, 0, -1.0, .95); [m.p('e', (-1.7+.3*a, 1.05, -1.0+.2*b), (.35, .3, 1.2), 0x8FA6B2, (0, 40*a, 0), 1-.08*(a > 0)) for a, b in ((-1, 0), (0, 1), (1, 0))]; return m
def t3():   # พ่อค้าจีน
    m = M(); base(m, 0xB9907A); H = fig(m, FAIR, ('robe', 0x7A1F1C, GOLD), 0x7A1F1C, 2, (1.1, 2.6, -1.15), (-1.0, 2.4, -1.15), w=1.05, shoe=INK); m.bc(0, 3.0, -.54, .1, 1.7, .06, GOLD); [m.bc(.12, 2.4+.4*i, -.56, .3, .1, .08, GOLD) for i in range(4)]; m.cy(0, 3.85, 0, 1.1, .16, GOLD); [m.bc(q*.5, 2.9, -.54, .42, .42, .06, GOLD, (0, 0, 45)) for q in (-1, 1)]; head(m, FAIR, 'crew', beard='sage', hat=cap, face='calm'); m.path([(0, 4.4, .8), (0, 3.2, .82), (0, 2.2, .74)], (.26, .2), BLK); arms(m, H, CREAM, (.88, 1.02), d=1)
    x, y, z = H['L']
    with m.at(-.95, 2.55, -1.55, 0, 1, -30): m.bc(0, 0, 0, 1.3, .9, .16, 0x5A3420); [m.cy(-.45+.18*i, -.38, -.06, .04, .76, GOLD) for i in range(6)]; [m.ball(-.45+.18*i, -.25+.13*j+(.18 if j > 2 else 0), -.1, .15, 0x2A1A12) for i in range(6) for j in range(4)]
    with hold(m, H['R']): m.path([(0, 0, 0), (0, .5, -.1)], (.1,), 0xD9C08A, rod=True); m.b(0, .5, -.1, .16, .3, .16, INK)
    with m.at(1.75, 0, -.3): m.b(0, 0, 0, 1.1, .8, .9, 0x6B2A22); m.bc(0, .5, -.46, .3, .3, .06, GOLD); m.cy(0, .8, 0, .5, .7, 0xF1F1EC); m.cy(0, 1.0, 0, .53, .12, 0x2B5F94); m.cy(0, 1.5, 0, .3, .2, 0xF1F1EC)
    return m
def t4():   # แม่ค้าผ้า
    m = M(); base(m, 0xD9CBA6); H = fig(m, FAIR, ('sarong', 0xA84A78, GOLD), None, 0, (.95, 2.55, -1.25), (-.95, 2.55, -1.25), w=.95); sabai(m, 0x2FA08A, 0xF0D27A, .95); sash(m, GOLD, None, .97, 0); head(m, FAIR, 'bun', face='lady', hat=flower(0xE8517A)); arms(m, H, GOLD, (.8, .95)); [m.bc(q*.68, 4.3, 0, .1, .24, .1, GOLD) for q in (-1, 1)]
    for i, c in enumerate((0xB3261E, 0x24407A, 0xF2B632, 0x6B3A8A)): m.b(0, 2.75+.24*i, -1.6, 1.9-.12*i, .24, .8, c); m.b(.55, 2.75+.24*i, -1.6, .16, .25, .82, GOLD)
    for i, (x, c) in enumerate(((-1.95, 0x2B5F94), (-1.5, 0xC8553A), (1.75, 0x3F8A6A))): m.cy(x, 0, -.3-.5*(i % 2), .5, 1.5+.25*i, c); m.cy(x, 1.3, -.3-.5*(i % 2), .52, .12, GOLD)
    return m
def t5():   # หมอยา
    m = M(); base(m, 0x8FAE5C); H = fig(m, SK, ('chong', 0x8A5A36), None, 0, (1.0, 2.35, -1.2), (-1.0, 2.5, -1.15), w=.95); drape(m, WHITE, 0xD9CFB8, .95); sash(m, WHITE, None, .96, 0); head(m, SK, 'mahat', 0xE4E1DA, 'goat', face='old'); beads(m, 0x5A3420, .5, 9, .15, 3.85, .6)
    with m.at(-.95, 2.6, -1.5): m.cy(0, -.25, 0, .55, .3, STONE); m.cy(0, .0, 0, .8, .5, STONE, 1.1); m.cy(0, .46, 0, .62, .06, 0x5C8F43)
    limb(m, H['R'], (-.8, 3.1, -1.5), .2, .2, STONE)
    with m.at(1.75, 0, -.4): m.b(0, 0, 0, 1.2, 1.7, 1.0, 0x7A4A2A); [m.bc(x, .35+.5*j, -.52, .46, .4, .08, 0x9A6A3C) or m.ball(x, .35+.5*j, -.58, .1, GOLD) for x in (-.28, .28) for j in range(3)]; [m.p('e', (.3*x, 1.85, 0), (.4, .4, .6), (0x5C8F43, 0xD9A233, 0x7A5230)[i]) for i, x in enumerate((-1, 0, 1))]
    return m
def t6():   # ชาวนา
    m = M(); base(m, 0xA8915A); H = fig(m, SK3, ('wrap', 0xB23428, WHITE), 0x2D3F5A, 2, (1.6, 3.1, -1.0), (-1.05, 2.4, -1.1), **OUT); sash(m, 0xB23428, WHITE); m.bc(0, 3, -.52, .08, 1.7, .05, 0x1D2A3E); head(m, SK3, 'crew', face='smile', hat=ngop)
    with hold(m, H['R'], -10, -20): m.cy(0, -.5, 0, .2, 1.1, WOOD); m.path([(0, .55, 0), (.45, 1.1, 0), (.3, 1.7, 0), (-.3, 1.9, 0)], (.16, .2, .13), STEEL)
    x, y, z = H['L']; r = random.Random(3); [limb(m, (x+.1*i-.2, y-.9, z-.1), (x+.22*i-.5+r.uniform(-.1, .1), y+1.1, z-.2+.1*(i % 3)), .1, .1, 0xC9A23C, 1-.1*(i % 2)) or m.ball(x+.22*i-.5, y+1.15, z-.2+.1*(i % 3), .28, 0xE8C34A) for i in range(5)]; m.b(x, y-.05, z-.1, .7, .2, .5, 0x9A7A3C)
    [m.b(-1.9+.4*i, 0, 1.2-.2*(i % 2), .12, 1.6, .12, 0xC9A23C) or m.b(-1.9+.4*i, 1.5, 1.2-.2*(i % 2), .24, .5, .2, 0xE8C34A) for i in range(4)]; return m
def t7():   # นางรำ
    m = M(); base(m, 0xC9A0A8); H = fig(m, FAIR, ('sarong', 0x7A1F4A, GOLD), None, 0, (1.9, 3.75, -.7), (-1.55, 2.45, -.95), w=.9, hr=(.6, -1, .3), hl=(-1, 0, .3)); sabai(m, 0xC8352B, GOLD, .92); m.cy(0, 3.78, 0, 1.5, .16, GOLD); m.cy(0, 3.66, 0, 1.75, .12, GOLD, .85); m.b(0, 1.98, 0, 1.96, .34, 1.18, GOLD); m.bc(0, 2.15, -.62, .4, .4, .1, 0xC8352B, (0, 0, 45)); head(m, FAIR, 'crew', face='lady', hat=chada); arms(m, H, GOLD, (.6, .95), d=.86); [limb(m, lerp((q*1.32, 3.55, 0), H['e'+s][0], .5), lerp((q*1.32, 3.55, 0), H['e'+s][0], .75), .9, .94, GOLD) for q, s in ((1, 'R'), (-1, 'L'))]
    for s, q in (('R', 1), ('L', -1)):
        x, y, z = H[s]; [limb(m, (x+.1*(i-1.5), y+.1, z), (x+q*(.18+.05*i)+.12*(i-1.5), y+.75, z+.12), .1, .1, FAIR) or limb(m, (x+q*(.18+.05*i)+.12*(i-1.5), y+.7, z+.12), (x+q*(.42+.06*i)+.12*(i-1.5), y+1.0, z+.3), .07, .07, GOLD) for i in range(4)]
    return m
def t8():   # ครูมวย
    m = M(); base(m, 0xC9B07A); H = fig(m, SK2, ('wrap', 0xB3261E, WHITE), None, 0, (.75, 3.5, -1.25), (-.7, 3.3, -1.55), (.75, .35), (-.55, -.65), w=1.14, hr=(1, -.8, 0), hl=(-1, -.8, 0)); sash(m, WHITE, 0xB3261E, 1.12); m.b(0, 1.2, -.78, .6, 1.0, .12, 0xB3261E); tattoo(m); head(m, SK2, 'crew', face='angry', hat=lambda m: (m.cy(0, .86, 0, 1.5, .16, 0xB3261E), m.cy(0, 1.0, 0, 1.44, .1, GOLD), [limb(m, (0, .95, .7), (q*.15, 1.15, 1.5), .16, .12, 0xB3261E) for q in (-1, 1)])); arms(m, H, CREAM, (.3, 1.05), d=.92)
    for s in 'RL': x, y, z = H[s]; m.bc(x, y, z, .84, .8, .8, CREAM, (10, 0, 0)); [m.bc(x, y-.25+.25*i, z-.02, .88, .07, .84, ROPE, (10, 0, 0)) for i in range(3)]
    for q, s in ((1, 'R'), (-1, 'L')): e = H['e'+s][0]; a = (q*1.56, 3.55, 0); limb(m, lerp(a, e, .35), lerp(a, e, .55), .96, 1, 0xB3261E)
    return m
def kid(fn, k=.74): m = M(); base(m, 0x9BB062); m.F.append((np.eye(3), V(0, 0, 0), k)); fn(m); m.F.pop(); return m
def t9():   # เด็กผมจุก
    def f(m):
        H = fig(m, PALE, ('chong', 0xB23428, GOLD), None, 0, (1.7, 3.6, -1.0), (-1.7, 2.2, -.5), w=.9, hr=(1, -.8, .3), hl=(-1, 0, .3)); sash(m, 0xE0A43A, None, .92); head(m, PALE, 'juk', face='smile', hd=1.22); beads(m, GOLD, .45, 7, .14, 3.8, .5, GOLD); arms(m, H, GOLD, (.8, .95)); x, y, z = H['R']
        m.rod((x, y-.5, z), (x, y+1.8, z), .1, WOOD); [m.bc(x+.5*math.cos(a), y+1.8+.5*math.sin(a), z-.12, .5, .34, .06, c, (0, 0, math.degrees(a)+20)) for a, c in ((0, 0xF2B632), (1.57, 0xC8352B), (3.14, 0x2FA08A), (4.71, 0x2B5F94))]; m.ball(x, y+1.8, z-.16, .2, GOLD)
    return kid(f)
def t10():   # เด็กผมแกละ
    def f(m):
        H = fig(m, FAIR, ('chong', 0x6B3A8A, GOLD), None, 0, (.8, 2.6, -1.2), (-.8, 2.6, -1.2), w=.9); tube(m, 0xE0A43A, 0xB23428, .9); head(m, FAIR, 'klae', face='lady', hd=1.22); arms(m, H, GOLD, (.8, .95)); m.p('e', (0, 2.9, -1.5), (1.0, .9, 1.3), 0xE8A24A); m.ball(0, 3.4, -2.0, .75, 0xE8A24A, 1.06); m.two(.22, 3.7, -2.0, .2, .17, .14, 0xC87A2A); m.two(.16, 3.42, -2.34, .1, .12, .08, INK); m.b(0, 3.28, -2.38, .12, .08, .08, 0xE8517A); limb(m, (.4, 2.9, -1.2), (1.0, 3.4, -.95), .16, .16, 0xC87A2A)
        m.b(0, 2.95, -2.0, .5, .1, .5, 0xC8352B)
    return kid(f, .7)
def t11():   # เณร
    def f(m):
        H = fig(m, PALE, ('robe', SAF, 0xB8661A), SAF, 1, (.9, 2.5, -1.15), (-.5, 3.0, -1.2), w=.95, sc=SAF); m.b(.72, 3.1, 0, .66, .94, 1.06, PALE); limb(m, (1.37, 3.8, 0), H['eR'][0], .88, .92, PALE, over=.1); [m.bc(-.05, 3.05, z*.55, .5, 2.4, .08, 0xB8661A, (0, 0, -38)) for z in (-1, 1)]; m.b(-.55, 3.94, 0, .8, .14, 1.16, 0xB8661A); head(m, PALE, 'bald', face='smile', hd=1.18); limb(m, (.95, 1.2, -1.2), (-.95, 4.4, -1.45), .16, .16, 0xB08E55); [limb(m, (.95, 1.3, -1.2), (1.35+.18*i-.3, .1, -1.35+.12*(i % 3)), .16, .14, 0xBC9450, 1-.12*(i % 2)) for i in range(6)]; [m.bc(-1.6+.5*i, .06, -1.7+.3*(i % 3), .4, .06, .3, (0xD98A2A, 0xA8B04A)[i % 2], (0, 40*i, 0)) for i in range(7)]
    return kid(f, .78)
def t12():   # ตาเฒ่า
    m = M(); base(m, 0xB7A98C); H = fig(m, SK, ('chong', 0x5A5A62), None, 0, (1.2, 2.5, -1.35), (-1.6, 2.0, -.4), w=.92, **OUT); drape(m, 0x8FA6A0, 0xF1E6CE, .92); sash(m, 0x8A5A36, None, .94, 0); head(m, SK, 'mahat', 0xE4E1DA, 'sage', face='old', z=-.12, tilt=-6)
    with hold(m, H['R']): m.cy(0, -2.6, 0, .2, 3.1, WOOD); m.path([(0, .5, 0), (0, .85, .15), (0, .9, .5), (0, .65, .65)], (.24, .24, .2), WOOD)
    x, y, z = H['L']; m.cy(x-.15, y-.35, z, .05, .3, DARK); m.cy(x-.15, y-1.5, z, 1.0, .16, 0xB08E55); [m.cy(x-.15+.42*math.cos(a), y-1.45, z+.42*math.sin(a), .07, .95, 0xD0B070) for a in np.arange(0, 6.2, .7)]; [m.cy(x-.15, y-.55+.12*i, z, 1.0-.35*i, .13, 0xB08E55) for i in range(3)]; m.p('e', (x-.15, y-1.1, z), (.3, .3, .55), 0x6B5A44); m.ball(x-.15, y-.92, z-.2, .24, 0x4A3A2C); return m
def sol(top, c2, hatc, w=1.08, sk=SK2, bot=0x24405F, R=(1.7, 2.7, -.85), L=(-1.7, 2.0, -.4), pl=None, beard='curl', **kw): m = M(); base(m, 0xB0654A); H = fig(m, sk, ('chong', bot, c2), top, 1, R, L, w=w, **{**OUT, **kw}); sash(m, GOLD, 0xB23428, w); m.cy(0, 3.86, 0, 1.3, .14, c2); arms(m, H, LTH, (.35, .95), d=.94); head(m, sk, 'crew', beard=beard, face='angry', hat=warhat(hatc, pl)); return m, H
def t13():
    m, H = sol(0xB23428, GOLD, 0xB23428); plate(m, 0x7A4A2A, GOLD, 1.08, False, 3)
    with hold(m, H['R']): spear(m, 3.5, 2.6)
    x, y, z = H['L']
    with m.at(-1.75, 2.1, -.95): shield(m, 0xB23428, GOLD, 2.3)
    return m
def t14():
    m, H = sol(0x3F5A40, GOLD, 0x3F5A40, 1.0, L=(-1.35, 3.2, -1.35), R=(1.0, 3.0, -1.1), bot=0x5C2A20)
    with hold(m, H['L']): bow(m)
    a = V(*H['R']); b = V(*H['L'])+V(0, 0, -.5); limb(m, a, b, .08, .08, 0xD0B070); limb(m, b, b+(b-a)*.12, .16, .16, STEEL); limb(m, (-.5, 2.2, .75), (.6, 4.3, .8), .6, .5, LTH); [m.bc(.5+.17*i, 4.75+.07*i, .8+.1*(i % 2), .1, .7, .16, (WHITE, 0xC8352B)[i % 2], (0, 0, -26)) for i in range(4)]; strap(m, LTH, -1); return m
def t15():
    m, H = sol(0x24507A, GOLD, 0x24507A, R=(.8, 2.55, -1.1), L=(-.6, 3.1, -1.35), bot=0x7A1F1C); strap(m, LTH, 1); [m.cy(-.62+.42*i, 3.35-.38*i, -.68, .2, .4, 0xB08E55) for i in range(4)]; a, b = V(*H['R']), V(*H['L'])
    with m.at(*a, 0, 1, 0, 52): gun(m)
    x, y, z = H['R']; m.b(1.3, 1.2, -.2, .4, .7, .6, LTH); return m
def t16():
    m, H = sol(0x7A1F1C, GOLD, GOLD, 1.12, SK, 0x7A1F1C, (1.75, 2.2, -.95), (-1.75, 2.2, -.95), RED, 'thick', boot=0x4A2C1A); plate(m, 0xD9A233, 0xB23428, 1.12); arms(m, H, GOLD, (.3, .95), d=.98); m.b(0, .6, .72, 2.2, 3.2, .12, 0xB23428); m.b(0, .6, .74, 2.24, .2, .12, GOLD); m.bc(0, 3.2, -.64, .5, .5, .1, 0xB23428, (0, 0, 45))
    for s, q in (('R', -16), ('L', 16)):
        with hold(m, H[s], -30, q): sword(m, 2.9)
    return m
T = [('แม่ค้าหาบผลไม้', 'หาบสองตะกร้า สวมงอบ', t1), ('คนขายปลา', 'ปลาสดในมือ ตะกร้าปลา', t2), ('พ่อค้าจีน', 'เสื้อแดง ลูกคิด แจกันลายคราม', t3), ('แม่ค้าผ้า', 'สไบเขียว ผ้าพับหลายสี', t4), ('หมอยา', 'ครกบดยา ตู้สมุนไพร', t5), ('ชาวนา', 'เสื้อม่อฮ่อม เคียว รวงข้าว', t6), ('นางรำ', 'ชฎาทอง เล็บทอง', t7), ('ครูมวย', 'คาดเชือก มงคล ประเจียด', t8),
     ('เด็กผมจุก', 'ถือกังหันสี', t9), ('เด็กผมแกละ', 'อุ้มแมวส้ม', t10), ('เณรน้อย', 'กวาดใบไม้ในวัด', t11), ('ตาเฒ่า', 'ไม้เท้า กรงนก', t12), ('พลหอก', 'หอกกับโล่กลม', t13), ('พลธนู', 'ธนูกับกระบอกลูกศร', t14), ('พลปืนไฟ', 'ปืนคาบชุด สายกระสุน', t15), ('ขุนศึกรักษาวัง', 'เกราะทอง ดาบคู่ ผ้าคลุมแดง', t16)]
