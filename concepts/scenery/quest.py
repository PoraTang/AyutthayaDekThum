"""เควสพิเศษค่ายบางระจัน: 6 ตอน + หน้าสรุป   python quest.py [t]"""
from towns import *
SKN, MONK = 0xC68E63, 0xE08A2A
def base(W=46, D=34, c=0x96A85A, sand=True): m = M(); m.land(W, D, c); sand and m.b(0, 0, 0, W-6, .15, D-8, 0xC2A070); return m
def ajarn(m, x, z, yaw=0, y=0):
    with m.at(x, y, z, yaw): m.b(0, 0, 0, 2, 2.4, 1.3, MONK); m.b(0, 2, 0, 1.9, 1.8, 1, MONK); m.b(-1.1, 1.9, 0, .6, 1.8, .8, MONK); m.b(1.1, 1.9, 0, .6, 1.8, .8, SKN); m.b(0, 3.75, 0, 1.1, 1.2, 1.1, SKN); m.bar((-.8, 3.8, -.55), (.9, 2, -.6), .5, .12, 0xC4701E); m.bar((1.1, 2.5, 0), (1, 2.8, -1.4), .5, .5, SKN)
def q1():
    m = base(); logs(m, [(-21, 12), (-6, 12)], 10, 1.7); logs(m, [(6, 12), (21, 12)], 10, 1.7, seed=4); [m.cy(q*6.6, 0, 12, 2.4, 16, 0x7A4E30) for q in (-1, 1)]; m.b(0, 12.4, 12, 17, 1.4, 2, 0x7A4E30); m.b(0, 14, 11.6, 10, 2.4, .6, TEAK); m.b(0, 14.7, 11.2, 7, 1, .2, GOLD); tower(m, 16, 17, 0, 12, .9, THATCH, (0xE8B22E, RED)); tower(m, -16, 17, 0, 12, .9, THATCH)
    ajarn(m, 0, 2, 0, .1); fighter(m, 0, -5, 180, .1, 0x2D3F6B, 0xF1EBDC, None, 'none', 1, None); m.b(0, 3.95, -5, 1.3, .5, 1.3, 0xF1EBDC); fighter(m, -4.6, -4, 150, .1, 0x3A4A2A, None, None, 'spear'); fighter(m, 4.6, -4, 210, .1, 0x5A3A22, None, None, 'two'); m.b(1, 2.6, .2, 1.3, .15, 1, RED); [fire(m, q*9, 6, 3.4, 1.2) or m.b(q*9, 0, 6, .7, 3.4, .7, WOOD) for q in (-1, 1)]; m.b(0, .1, -1.6, 5, .2, 5, 0xB08A4E); return m
def q2():
    m = base()
    with m.at(-6, 0, 3, -78, .85): 
        for t, c, s, R_, col in p14()[2:]:
            if abs(c[2]) < 3.6 or c[0] > -6: m.p(t, c, s, 0, R_); m[-1] = m[-1][:4]+(col,)
    beast(m, beasts.b3, -6, -9, 8, .8, .1); fighter(m, 1, -8, 10, .1, 0x3A4A2A, None, 0xD0B070, 'sword'); fighter(m, -13, -6, -20, .1, 0x2D3F6B, 0xF1EBDC, 0xD0B070, 'spear')
    for i, (x, z) in enumerate(((10, 7), (13, 9), (10, 11), (14, 5))): m.b(x, .1, z, 2.6, 1.2, 1.4, (0xC08A3A, 0x8A6A35, 0x7A8088)[i % 3], (0, 40*i, 12)); m.cy(x+1.4, .1, z-1, 1.6, .5, 0xA9772F)
    [small.sack(m, x, z, y) for x, z, y in ((-17, 8, .1), (-15, 8.4, .1), (-16, 8, 1.4))]; [m.tree(x, z, 1.2) for x, z in ((-19, 14), (19, 13), (6, 15))]; [fighter(m, x, z, 90, .1, **BUR, w=w) for x, z, w in ((14, -6, 'sword'), (18, -10, 'spear'), (17, -2, 'sword'))]; return m
def q3():
    m = base(); logs(m, [(-21, 8), (4, 8)], 10, 1.7); logs(m, [(4, 8), (13, 8)], 4.4, 1.7, seed=9); logs(m, [(13, 8), (21, 8)], 10, 1.7, seed=5); m.rod((3, 1, 3), (13, 6.6, 6), 1.7, 0x9A6A42); fighter(m, 3, 1.4, 180, .1, 0x3A4A2A, None, None, 'none'); fighter(m, 13, 4, 180, .1, 0x5A3A22, None, None, 'none')
    for i in range(6): x = -18+i*4.4; [m.bar((x+q*1.6, 0, -8+q), (x-q*1.2, 4.6, -8-q), .55, .55, 0xA87A4A) for q in (-1, 1)]
    m.bar((-20, 2.2, -8), (6, 2.2, -8), .55, .55, 0x86583A); [m.b(12+a*1.6, -.02, -8+b*1.6, 1.5, .2, 1.5, 0x4A3A2A) for a in range(-2, 3) for b in range(-2, 3)]; [m.b(12+a, .1, -8+b, .3, 1.5, .3, 0xD9B07A) for a in (-2.4, -.8, .8, 2.4) for b in (-2.4, 0, 2.4)]; fighter(m, -8, -2.4, 0, .1, 0x2D3F6B, 0xF1EBDC, 0xD0B070, 'axe'); [m.rod((-19, .6+(k > 2)*1, 1+(k % 3)*1.3+(k > 2)*.6), (-10, .6+(k > 2)*1, 1+(k % 3)*1.3+(k > 2)*.6), 1.2, 0x9A6A42, .9+.05*(k % 3)) for k in range(5)]; tower(m, -14, 13, 0, 12, .9, THATCH, (0xE8B22E, RED)); return m
def q4():
    m = base(); logs(m, [(-21, 9), (21, 9)], 9.5, 1.7); m.b(0, 5, 11.4, 42, .4, 3.4, TEAK); [fighter(m, x, 11, 0, 5.4, c, None, None, w) for x, c, w in ((-14, 0x3A4A2A, 'bow'), (-6, 0x5A3A22, 'spear'), (3, 0x2D3F6B, 'gun'), (12, 0x3A4A2A, 'bow'))]
    [fighter(m, x, z, 180+a, .1, **BUR, w=w) for x, z, a, w in ((-16, -3, 10, 'sword'), (-10, -9, 0, 'spear'), (-3, -4, -10, 'two'), (4, -10, 0, 'gun'), (10, -4, 10, 'sword'), (17, -9, 0, 'spear'))]; [m.bar((x-1.3, 0, 3), (x-1.3, 9.6, 7.6), .4, .4, BAM) or m.bar((x+.7, 0, 3), (x+.7, 9.6, 7.6), .4, .4, BAM) or [m.b(x-.3, .8+i*1.1, 3.4+i*.53, 2.2, .3, .4, BAM) for i in range(8)] for x in (-9, 8)]; m.man(-9, 5, 4.6, 180, BUR['c'], BUR['top']); m.flag(20, 0, -11, 12, 0x7A3A5A, 0xE8D8A0, 1.4)
    for x, z in ((-19, -11), (13, 1)): fire(m, x, z, .1, 1.8); small.smoke(m, x, 3.6, z, 4, 0x8A847A)
    [m.bar((x, y, z), (x-.6, y-1, z+2.4), .16, .16, WHITE) for x, y, z in ((-12, 9, 2), (-4, 10, 0), (10, 9, 1), (14, 8, -3))]; return m
def q5():
    m = base(); m.b(10, 0, 6, 9, 9, 8, BRICK); m.b(10, 9, 6, 10, .8, 9, BRICK, f=.85); m.b(10, 1, 1.8, 4.4, 4, .6, 0xFF7A2A); m.b(10, 9.8, 7, 4, 8, 4, BRICK); small.smoke(m, 10, 18, 7, 5, 0x9A948A); fire(m, 10, 1.2, .8, 1.7); m.bar((8, 4.6, 1), (-3, 3, -3), 1.4, .7, WOOD); m.bar((8, 5, 1), (-3, 3.4, -3), .9, .3, 0xFF9A2A); m.b(-7, 0, -4, 8, 2.4, 14, 0x7A5A3A); m.b(-7, 2.2, -4, 3.4, .4, 12.6, 0xFFA02A); [m.b(-7, y, z, 8.6, .7, .9, WOOD) for y, z in ((1.4, -9), (1.4, 1))]
    fighter(m, 3, 5, 120, .1, 0x5A3A22, None, None, 'none'); fighter(m, -13, 2, -110, .1, 0x3A4A2A, None, None, 'none'); fighter(m, 0, -8, -50, .1, 0x2D3F6B, 0xF1EBDC, None, 'none', band=None); ajarn(m, -15, -7, -70, .1); [m.b(16+a, .1, -6+b, 1.4, .9, 1.4, c, (0, 30*a, 15)) for a, b, c in ((0, 0, 0xC08A3A), (1.6, .8, 0x7A8088), (.4, 1.8, 0x8A6A35), (-1.4, 1, 0xA9772F))]
    with m.at(-6, 0, 10): m.b(0, 0, 0, 3, 1.4, 9, WOOD); m.two(1.8, 0, 3, .6, 2.4, 2.4, WOOD); m.rod((0, 2.6, -6), (0, 2.6, 4), 2.1, 0x8A6A35); [m.rod((0, 2.6, z-.3), (0, 2.6, z+.3), 2.5, 0x8A6A35) for z in (-6, -1, 4)]; m.bar((.3, 3.75, -5), (-.2, 3.75, -1), .18, .12, DARK); m.bar((-.2, 3.75, -1), (.4, 3.75, 2), .18, .12, DARK)
    return m
def q6():
    m = base(50, 34, 0x8A9A58); beast(m, beasts.b5, -4, 1, 32, 1.1, .1); fighter(m, -4, 1.4, 32, 6.4, 0x7E1F1A, None, None, 'two')
    [fighter(m, x, z, y, .1, c, None, None, w) for x, z, y, c, w in ((-12, -3, 30, 0x3A4A2A, 'two'), (-14, 6, 30, 0x5A3A22, 'axe'), (-1, 9, 30, 0x2D3F6B, 'spear'))]; [fighter(m, x, z, 215+a, .1, **BUR, w=w) for x, z, a, w in ((6, -10, 0, 'sword'), (12, -6, 10, 'spear'), (3, -13, -10, 'two'), (17, -11, 0, 'gun'), (12, -13, 0, 'sword'), (19, -4, 20, 'spear'))]
    [m.tree(x, z, 1.4, c=0x7A8A3A) for x, z in ((-21, 13), (22, 13))]; [m.man(x, z, .1, 240, c, t, h) for x, z, c, t, h in ((13, 10, 0x7B3F61, 0xF1ECDF, None), (16, 12, 0x2F6B5E, None, 0xD0B070), (19, 9.6, 0x8C2F2A, 0xD9A441, None))]; [fire(m, x, z, .1, 1.7) or small.smoke(m, x, 3.4, z, 4, 0x7A746A) for x, z in ((-21, -11), (6, 13))]; m.flag(-9, 0, 9, 14, 0xE8B22E, RED, 1.6); m.flag(21, 0, -13, 12, 0x7A3A5A, 0xE8D8A0, 1.4); return m
Q = [('ผ้าปิดตาเข้าค่าย', 'ถูกปิดตาพาเข้าค่าย ตอบคำถามพิสูจน์ใจ', 'พระอาจารย์ธรรมโชติมอบผ้าประเจียดให้', q1), ('หาเสบียงกับทองเหลือง', 'คุมเกวียนควายผ่านด่านซุ่มโจมตี', 'ของที่เอากลับมาได้ มีผลกับตอนต่อไป', q2), ('เสริมค่าย', 'ตั้งซุง ปักขวาก ขุดหลุมพราง เลือกวางเอง', 'ของมีจำกัด ต้องเลือกว่าจะกันด้านไหน', q3), ('กันค่ายแปดศึก', 'ศัตรูมา 8 ระลอก แต่ละระลอกมาไม่เหมือนกัน', 'พักสั้น ๆ ระหว่างศึกเพื่อซ่อมรั้วและรักษาคนเจ็บ', q4), ('หล่อปืนใหญ่', 'มินิเกมคุมไฟและเททองเหลืองให้ตรงจังหวะ', 'ปืนร้าวเสมอ เทดีแค่ไหนก็ยิงได้ 1 ถึง 3 นัด', q5), ('ศึกสุดท้าย', 'ขี่ควายศึกฝ่าแนวศัตรู ถ่วงเวลาให้ชาวบ้านหนี', 'ยิ่งช่วยคนออกไปได้มาก ยิ่งได้ดาวมาก', q6)]
def item(m_, w, h, **k): return render(m_, w, h, **k)
def r1(): m = M(); m.b(0, 0, 0, 7, .3, 7, 0xB3201C, (0, 45, 0)); m.b(0, .3, 0, 5.4, .06, 5.4, 0xD8A52E, (0, 45, 0)); m.b(0, .34, 0, 5, .06, 5, 0xB3201C, (0, 45, 0)); [m.cy(0, .38+i*.03, 0, 3.4-i*.8, .05, (0xF1E6CC, 0xB3201C)[i % 2]) for i in range(4)]; [m.b(2.7*u, .4, 2.7*w_, .5, .05, .5, 0xF1E6CC, (0, 45, 0)) for u, w_ in (ang(i, 8) for i in range(8))]; return m
def r2():
    m = M()
    for q in (-1, 1): m.bar((q*3, 0, 0), (-q*2.4, 8.4, q*.5), .5, .5, 0x5A3820); [m.bar((q*3-q*5.4*t, 8.4*t, q*.5*t), (q*3-q*5.4*(t+.04), 8.4*(t+.04), q*.5*t), .75, .75, RED) for t in (.12, .22, .6)]; x, y = -q*2, 7.6; m.b(x-q*1.3, y-1.6, q*.5, 2.2, 2.8, .35, 0x4A5058); m.b(x-q*2.6, y-2, q*.5, .7, 3.6, .25, 0xE4E8EC); m.b(x+q*.6, y-.5, q*.5, .8, 1, .4, GOLD)
    return m
def r3(): m = M(); beast(m, beasts.b5, 0, 0, 0, 1); return m
def r4(): m = M(); m.b(0, 0, 0, 7, .8, 4, BRICK); m.b(0, .8, 0, 6, .6, 3.2, SAND); m.b(0, 1.4, 0, 5, 5.4, .8, STONE); m.b(0, 6.8, 0, 3.6, .8, .8, STONE); m.b(0, 7.6, 0, 1.6, .7, .8, STONE); m.b(0, 2.2, -.45, 3.8, 3.8, .1, 0x3A2415); [m.b(0, 2.8+i*.75, -.55, 2.8-.4*(i % 2), .28, .06, GOLD) for i in range(4)]; [m.b(x, 1.4, -1.3, .8, .8, .8, c) for x, c in ((-1.8, 0xE8541E), (0, 0xF3C030), (1.8, 0xE8541E))]; return m
RW = [('ผ้าประเจียดบางระจัน', 'ของแต่งตัว ผูกต้นแขน', r1, dict(yaw=20, el=50)), ('ขวานคู่บางระจัน', 'อาวุธพิเศษ ได้เมื่อครบ 3 ดาว', r2, dict(yaw=18, el=8)), ('สิทธิ์ขี่ควายศึก', 'ยืมขี่ได้ตามกติกาควายเดิม', r3, dict(yaw=35, el=16)), ('ชื่อบนแผ่นหินหน้าค่าย', 'จารึกชื่อคนที่ผ่านครบ 6 ตอน', r4, dict(yaw=22, el=14))]
def go(a): f, w, h, ss, kw = a; return render(f(), w, h, ss=ss, **kw)
if __name__ == '__main__':
    from multiprocessing import Pool
    os.chdir(os.path.dirname(os.path.abspath(__file__))); ss = 1 if 't' in sys.argv else 2; F = lambda s, b=0: ImageFont.truetype(r'C:\Windows\Fonts\%s.ttf' % ('LeelaUIb' if b else 'LeelawUI'), s); w, h, rw, rh = 820, 560, 612, 330
    with Pool(8) as p: out = p.map(go, [(f, w, h, ss, dict(yaw=28, el=24, pad=.98)) for *_, f in Q]+[(f, rw, rh, ss, {**k, 'pad': .84, 'ground': False}) for *_, f, k in RW], 1)
    W = w*3+40; S = Image.new('RGB', (W, 150+2*(h+160)+90+rh+120+20), '#3a2415'); d = ImageDraw.Draw(S); label(d, 24, 14, 'เควสพิเศษ: ค่ายบางระจัน', F(60, 1), '#ffe08a'); label(d, 26, 92, 'เสนอ: เลเวล 10 ขึ้นไป เล่น 1 ถึง 4 คน ทำทีละตอนได้ เกมจำให้ว่าถึงตอนไหน', F(32), '#f3ebd9')
    for i, (t, a, b, _) in enumerate(Q): x, y = 10+i % 3*(w+10), 150+i//3*(h+160); S.paste(out[i], (x, y)); d.rectangle((x, y+h, x+w-1, y+h+149), fill='#f3ebd9'); label(d, x+20, y+h+8, f'ตอน {i+1}. {t}', F(40, 1), '#8c1f1b'); label(d, x+20, y+h+62, a, F(29), '#3a2415'); label(d, x+20, y+h+102, b, F(29), '#6b513a')
    y = 150+2*(h+160); label(d, 24, y+14, 'รางวัล', F(46, 1), '#ffe08a')
    for i, (t, a, _, _) in enumerate(RW): x = 10+i*(rw+13); S.paste(out[6+i], (x, y+84)); d.rectangle((x, y+84+rh, x+rw-1, y+84+rh+109), fill='#f3ebd9'); label(d, x+18, y+92+rh, t, F(36, 1), '#3a2415'); label(d, x+18, y+144+rh, a, F(27), '#6b513a')
    S.save('tmp/quest.png' if ss == 1 else 'quest.png')
