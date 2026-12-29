"""4 อาชีพ ท่าละ 1 ภาพ   python classes.py [t]"""
from functools import partial
from fx import *
E1, E2 = foes.e1, foes.e2
GR = 0xB59F6C
def stage(c=GR, s=1): m = M(); disc(m, c, 11, None, s); return m
def foe(m, x, z, yaw=-65, f=None, k=1.): put(m, f or E1, x, z, k, yaw, 0, 2)
def pose_(f): m = M(); m.cy(0, -.3, 0, 5.4, .3, 0xB7A98C); m.cy(0, -.5, 0, 5.7, .22, 0xB7A98C, .8); m += f(); return m
def pose(f): return partial(pose_, f)
def a1(): m = stage(); add(m, tank(L=(-.5, 2.4, -1.7)), 3.4, 0, 78); [limb(m, (x, 2+.9*i, z), (x+4.2, 2.2+.7*i, z*.6), .1, .1, 0xD0B070) or m.bc(x+4.2, 2.2+.7*i, z*.6, .3, .3, .5, STEEL) for i, (x, z) in enumerate(((-4.6, -1), (-5, .6), (-4, 1.6)))]; circ(m, 1.0, 2.6, 0, 3.0, LG, .2, 18, 100, 260); circ(m, .6, 1.2, 0, 3.2, LG, .14, 18, 110, 250); circ(m, .6, 4.0, 0, 3.0, LG, .14, 18, 110, 250); foe(m, -7.6, 1); foe(m, -7, -4, -50, E2); return m
def a2(): m = stage(s=2); add(m, tank(L=(-.4, 2.7, -1.9), R=(1.8, 2.0, .4), pr=(30, 0)), 2.4, 0, 74); burst(m, -.6, 2.6, 0, 2.6, LG, 16, 1, .7, .26); m2 = E1()[2:]; lie(m, m2, -5.5, .5, 90, 1, -48, 1.5); [m.bc(-5+1.0*math.cos(i*2.1), 6.4, .4+1.0*math.sin(i*2.1), .5, .5, .14, LG, (0, 40*i, 45), 1.2) for i in range(3)]; [m.ball(3.6+i*1.2, .4, .4*(-1)**i, 1.1-.15*i, 0xD8C49A) for i in range(5)]; return m
def a3():
    m = stage(s=3); add(m, tank(R=(1.6, 4.6, -.4), L=(-1.5, 2.3, -.9), pr=(0, -10)), 0, 0, 14); [circ(m, 0, .12, 0, r, CR, .22, 26) for r in (3, 5.4, 7.8)]
    for x, z, y in ((-7, -4, -40), (-7.4, 3, -90), (7, -4.6, 52), (7.6, 3, 96)): foe(m, x, z, y, E1 if z < 0 else E2); m.b(x, 6.6, z, .36, 1.2, .36, CR, f=1.2); m.b(x, 6.0, z, .36, .36, .36, CR, f=1.2)
    return m
def a4():
    m = stage(s=4); add(m, tank(L=(-.6, 2.7, -1.6)), 1.6, 0, 74); [add(m, f, x, z, 74) for f, x, z in ((mage(), 6.0, 2.8), (gunner(), 6.4, -2.6), (blade(), 8.8, .4))]
    for i in range(7):
        a = math.radians(108+i*24); x, z = 2.2+5.2*math.cos(a)*1.0, 6.4*math.sin(a); m.b(x, 0, z, .3, 5.6, 2.1, LG, (0, -math.degrees(a), 0), .62); m.b(x-.05*0, 5.6, z, .34, .5, .8, LG, (0, -math.degrees(a), 0), 1.2); [m.b(x-.2*math.cos(a)*-1, y, z-.2*math.sin(a)*-1, .1, .16, 2.0, LG, (0, -math.degrees(a), 0), 1.2) for y in (.4, 2.6, 5.2)]; m.bc(x+.25*math.cos(a), 3.9, z+.25*math.sin(a), .1, .8, .8, WH, (0, -math.degrees(a), 0), 1.2)
    foe(m, -7.6, -3.6, -50, E2); foe(m, -8.4, .8); return m
def s_1(): m = stage(s=5); add(m, blade(R=(1.2, 2.6, -1.7), L=(-1.9, 2.2, .4), pr=(-80, 0), pl=(60, 10)), -1.4, 0, 82); [m.bar((1+i*.3, 1+i*.75, (-1)**i*.6), (8-i*.6, 1+i*.75, (-1)**i*.6), .12, .1, BL, 1.2) for i in range(6)]; slash(m, -3.4, 2.8, 0, 2.6, BL, 0, 0, 18, 110, 260, 1.0); foe(m, -6.6, 0); foe(m, -7.2, 4.2, -75, E2); return m
def s_2():
    m = stage(s=6); add(m, blade(R=(2.3, 2.7, -.2), L=(-2.3, 2.7, .2), pr=(0, -88), pl=(0, 88)), 0, 0, 20); slash(m, 0, 2.7, 0, 4.4, BL, 0, 6, 0, 10, 170, 1.3, 18); slash(m, 0, 2.5, 0, 4.4, BL, 0, 6, 0, 190, 350, 1.3, 18); circ(m, 0, .1, 0, 5, BL, .16, 28)
    for x, z, y in ((-6.8, -2.8, -50), (6.8, -3, 50), (0, 7, 180), (-5.6, 4.6, -120), (5.8, 4.4, 130)): foe(m, x, z, y)
    return m
def s_3(): m = stage(s=7); add(m, blade(R=(.6, 3.9, -1.4), L=(-1.2, 2.2, -1.5), pr=(-10, 70), pl=(-30, -20)), 2.4, 0, 72); foe(m, -3.2, 0, -72, None, 1.05); burst(m, -.2, 4.3, -.4, 2.0, WH, 16, 3, .4, .18); slash(m, -.6, 2.6, -.2, 2.6, LG, 0, 0, -55, 60, 230, .9); circ(m, 2.4, .1, 0, 2.4, LG, .2, 20); return m
def s_4():
    m = stage(s=8); add(m, blade(R=(1.9, 4.7, -.3), L=(-1.9, 4.7, -.3), pr=(-10, -25), pl=(-10, 25), glow=0xBFE6FF), 0, 0, 14, 1, 1.4); r = random.Random(2)
    for i in range(7): slash(m, 0, .8+i*1.05, 0, 2.6+.62*i, BL if i % 2 else LG, 57*i, r.uniform(-9, 9), r.uniform(-9, 9), 0, 215, .8, 14)
    for i in range(10): a = i*.628; x, z = 6.2*math.cos(a), 6.2*math.sin(a); y = 2+1.5*(i % 4); limb(m, (x, y, z), (x*.72, y+1.7, z*.72), .3, .08, BL, 1.2)
    foe(m, -7.6, -3.4, -50); foe(m, 7.8, -3, 50, E2); return m
def g_1():
    m = stage(s=9); add(m, gunner(R=(.7, 3.1, -.7), L=(-.25, 3.15, -1.9)), 6.4, 0, 84); m.bar((2.6, 3.3, -.4), (-9.6, 3.0, .2), .3, .3, OR, 1.2); m.bar((2.6, 3.3, -.4), (-9.6, 3.0, .2), .5, .14, LG, 1.2); burst(m, 2.4, 3.3, -.4, 1.6, OR, 12, 1, .2, .26); [foe(m, x, .2, -70, f) or circ(m, x+.7, 3.1, 0, .9, OR, .16, 12, roll=90) for x, f in ((-1.4, E2), (-4.9, E1), (-8.2, E2))]; return m
def g_2():
    m = stage(0x8E9A5E, 10); add(m, gunner(), 6.4, 1.6, 60); foe(m, -2.6, -.8, -70, None, 1.05); [m.bc(-2.6+1.5*math.cos(i*.785), .45, -.8+1.5*math.sin(i*.785), .2, .9, .3, STEEL, (0, -i*45, 18)) for i in range(8)]; circ(m, -2.6, .16, -.8, 1.6, IRON, .3, 16); circ(m, -2.6, .1, -.8, 3.0, OR, .16, 22)
    for x, z in ((2, -5), (-6.6, 4.6)): m.cy(x, 0, z, 2.6, .16, IRON); m.cy(x, .16, z, 1.2, .1, OR, 1.2); [m.bc(x+1.2*math.cos(i*.785), .35, z+1.2*math.sin(i*.785), .16, .6, .22, STEEL, (0, -i*45, 14)) for i in range(8)]
    [limb(m, (-2.6+q*2.4, 0, -.8), (-2.6+q*.6, 2, -.8), .12, .12, ROPE) for q in (-1, 1)]; return m
def g_3():
    m = stage(s=11); add(m, gunner(R=(.8, 2.8, -.9), L=(-.4, 3.0, -1.9)), 5.4, -.6, 80, 1, 1.5); [m.bc(2+i*.8, 1.0+.2*i, -.6, .7, .1, .1, WHITE) for i in range(3)]; burst(m, 1.2, 4.4, -.8, 1.4, OR, 10, 2, .2, .22); m.bar((1.2, 4.4, -.8), (-5, 3, -.2), .16, .16, OR, 1.2)
    for i in range(5): m.ball(.2+i*.7, .5, .8*(-1)**i, 1.4-.18*i, 0xD8C49A)
    foe(m, -6, 0, -70); circ(m, 5.4, .1, -.6, 1.9, OR, .16, 16); [m.b(-.6+i*1.3, .02, -3.2, .8, .06, .3, LG, (0, 0, 0), 1.2) for i in range(4)]; return m
def g_4():
    m = stage(s=12); add(m, gunner(R=(.6, 3.6, -.7), L=(-.2, 4.6, -1.3)), 7, 1, 76); r = random.Random(4); circ(m, -3, .1, 0, 6, CR, .24, 34)
    for i in range(9): x, z, y = -3+r.uniform(-4.6, 4.6), r.uniform(-4.4, 4.4), r.uniform(3, 11); m.ball(x, y, z, 1.0, 0x2A2A2E); [m.bc(x+.35*j, y+.9*j, z, .8-.17*j, .9, .8-.17*j, (OR, LG, CR)[j % 3], (0, 30*j, 0), 1.2) for j in range(1, 4)]
    for x, z in ((-5.6, -2.4), (-.6, 1.8), (-4.6, 3.4)): burst(m, x, .5, z, 2.0, OR, 12, int(x*3), .2, .34); fire(m, x, 0, z, 1.1)
    foe(m, -2.6, -2.8, -60); foe(m, -7.4, .6, -80, E2); foe(m, -2.4, 4.4, -90); return m
def m_1(): m = stage(0xA9A47E, 13); add(m, mage(L=(-1.0, 3.2, -1.8)), 5.6, 0, 78); [orb(m, x, y, z, d, LG) or [m.bc(x+.9*j+.4, y, z, .5-.1*j, .3-.06*j, .3-.06*j, WH, (45, 0, 0), 1.2) for j in range(1, 4)] for x, y, z, d in ((-1.6, 3.4, -1.4, 1.3), (-.4, 4.6, .8, 1.1), (-3.2, 2.4, .9, 1.1))]; foe(m, -7.4, 0); burst(m, -6.2, 3, 0, 1.8, LG, 12, 5, .3); return m
def m_2():
    m = stage(0x9CB062, 14); add(m, mage(R=(1.8, 3.2, -.6), L=(-1.7, 4.3, -.6)), 0, 1.2, 10); flat(m, YA.w3(), 0, .1, 0, .031, EM, 1.4, 1, 'floor', 5); [add(m, f, x, z, y) for f, x, z, y in ((tank(), -5, -2.6, -20), (blade(), 5, -2.8, 24), (gunner(), 5.4, 3.6, 60))]
    for x, z in ((-5, -2.6), (5, -2.8), (5.4, 3.6)): [m.bc(x+a, 6.2+b, z, w, h, .22, EM, f=1.2) for a, b, w, h in ((1.4, 0, .9, .28), (1.4, 0, .28, .9), (-1.4, .7, .7, .22), (-1.4, .7, .22, .7))]
    motes(m, 0, .4, 0, 6.5, 6, EM, 22, 3); return m
def m_3():
    m = stage(0xA9A47E, 15); add(m, mage(L=(-1.0, 3.6, -1.7)), 6.4, 0, 78)
    for x, z, s in ((-3.6, -2.6, 1), (-5.6, 2.6, 2)): foe(m, x, z, -66, E1 if s == 1 else E2); [m.bc(x+1.5*math.cos(i*1.257+s), 2.9+.6*math.sin(i*2), z+1.5*math.sin(i*1.257+s), .7, 1.3, .08, 0xFFE08A, (0, -math.degrees(i*1.257+s)+90, 8), 1.0) or m.bc(x+1.56*math.cos(i*1.257+s), 2.9+.6*math.sin(i*2), z+1.56*math.sin(i*1.257+s), .34, .8, .08, CR, (0, -math.degrees(i*1.257+s)+90, 8), 1.2) for i in range(5)]; circ(m, x, .12, z, 2.0, LG, .16, 18); circ(m, x, 2.0, z, 1.7, LG, .12, 16)
    [m.bc(3-i*1.6, 4+.3*i, -1.4-.2*i, .1, 1.2, .7, 0xFFE08A, (0, 15, 10*i)) for i in range(3)]; return m
def m_4():
    m = stage(0x6E6A78, 16); add(m, mage(R=(1.8, 4.2, -.4), L=(-1.7, 4.5, -.4)), 0, .6, 12, 1.05, 2.2); [circ(m, 0, y, .6, r, c, .2, 28) for y, r, c in ((.12, 7.6, LG), (.12, 5.6, VI), (1.6, 3, LG), (2.0, 2.2, VI))]
    for i in range(6): a = i*math.pi/3; beam(m, 6.6*math.cos(a), .6+6.6*math.sin(a), .5, 7.5, LG if i < 3 else VI, 5)
    orb(m, 0, 10.6, .6, 2.4, WH); burst(m, 0, 10.6, .6, 3.4, LG, 14, 2, 1.4, .24); burst(m, 0, 10.6, .6, 3.2, VI, 12, 7, 1.3, .24); add(m, tank(), 4.6, -4.2, 22, .9); foe(m, -5, -4.4, -36, E1, .9); foe(m, -8, 1.2, -70, E2, .9); return m
L = [('ขุนโล่', 'รับแทนเพื่อน ยืนหน้าสุด', 'ใช้ดาบ หอก ง้าว  ฝึกกับออกญาเสนา', pose(tank), [('ตั้งโล่', 'กันดาบกับลูกธนูจากด้านหน้า', a1), ('กระแทกโล่', 'พุ่งชน ศัตรูมึน 2 วินาที', a2), ('ท้ารบ', 'ศัตรูรอบตัวหันมาตีเราแทนเพื่อน', a3), ('กำแพงกรุงศรี', 'กำแพงแสงกันทั้งทีม 6 วินาที', a4)]),
     ('จอมดาบ', 'ตีเร็ว พุ่งเข้าออก', 'ใช้ดาบคู่ ขวานคู่ ดาบด้ามยาว  ฝึกกับเคน', pose(blade), [('พุ่งฟัน', 'พุ่งผ่านศัตรูแล้วฟัน', s_1), ('ฟันหมุน', 'หมุนฟันทุกตัวรอบตัว', s_2), ('ดาบสวน', 'ปัดให้ตรงจังหวะ แล้วสวนแรงสองเท่า', s_3), ('พายุพันดาบ', 'พายุคมดาบดูดศัตรูเข้ามา', s_4)]),
     ('พรานปืน', 'ยิงไกล วางกับดัก', 'ใช้ปืนทุกแบบ  ฝึกกับขุนศรปืนไฟ', pose(gunner), [('ยิงทะลุ', 'นัดเดียวทะลุทั้งแถว', g_1), ('กับดักเหล็ก', 'ศัตรูที่เหยียบขยับไม่ได้ 3 วินาที', g_2), ('ถอยยิง', 'กระโดดถอยแล้วยิงสวน', g_3), ('ฝนเพลิง', 'เรียกปืนใหญ่ยิงถล่มทั้งวง', g_4)]),
     ('หมออาคม', 'รักษาเพื่อน ปราบผี', 'ใช้ไม้เท้า  ฝึกกับพระอาจารย์คงหรือหมอผีดำ', pose(mage), [('ลูกแก้วอาคม', 'ลูกแสงลอยตามศัตรูเอง', m_1), ('วงบัวรักษา', 'เพื่อนในวงค่อย ๆ ฟื้นเลือด', m_2), ('แปะยันต์', 'ศัตรูช้าลงและโดนแรงขึ้น', m_3), ('มหาอาคม', 'สายขาวฟื้นเพื่อนล้ม สายดำระเบิดศัตรู', m_4)])]
def job(a): fn, W, H, yaw, el, ss = a; return shot(fn(), W, H, yaw, el, (.95, .93, .98) if el == 9 else (.72, .7, .84), ss, 1.08 if el == 9 else 1.3)
if __name__ == '__main__':
    from multiprocessing import Pool
    t = 't' in sys.argv; k = .5 if t else 1; w, h, cw = 620, 470, 430; F = lambda s, b=0: ImageFont.truetype(r'C:\Windows\Fonts\%s.ttf' % ('LeelaUIb' if b else 'LeelawUI'), s); J = []
    for _, _, _, f, K in L: J += [(f, int(cw*k), int(1050*k*.72), -26, 9, 1 if t else 2)]+[(g, int(w*k), int(h*k), -24, 17, 1 if t else 2) for _, _, g in K]
    with Pool(7) as p: out = iter(p.map(job, J, 1))
    for i, (n, u, wp, _, K) in enumerate(L):
        I = Image.new('RGB', (cw+2*w+40, 2*(h+90)+30), '#3a2415'); d = ImageDraw.Draw(I); im = next(out).resize((cw, 756)); I.paste(im, (10, 10)); d.rectangle((10, 766, 9+cw, 2*(h+90)+19), fill='#f3ebd9'); label(d, 30, 780, f'{i+1}. {n}', F(54, 1), '#3a2415'); label(d, 30, 868, u, F(30, 1), '#8c2a1c'); [label(d, 30, 934+j*44, s, F(26), '#6b513a') for j, s in enumerate(wp.split('  '))]
        for j, (a, b, _) in enumerate(K):
            x, y = cw+20+j % 2*(w+10), 10+j//2*(h+100); I.paste(next(out).resize((w, h)), (x, y)); d.rectangle((x, y+h, x+w-1, y+h+89), fill='#f7dc96' if j == 3 else '#f3ebd9'); label(d, x+16, y+h+5, ('ท่าไม้ตาย: ' if j == 3 else f'ท่า {j+1}. ')+a, F(32, 1), '#3a2415'); label(d, x+16, y+h+48, b, F(25), '#6b513a')
        I.save(('test_' if t else '')+f'class_{i+1}.png')
    if t: ims = [Image.open(f'test_class_{i+1}.png') for i in range(4)]; S = Image.new('RGB', (ims[0].width*2, ims[0].height*2)); [S.paste(m, (i % 2*m.width, i//2*m.height)) for i, m in enumerate(ims)]; S.resize((S.width*2//3, S.height*2//3)).save('test_classes.png')
