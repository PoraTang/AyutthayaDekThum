"""ธนู 8 แบบ และท่ายิง (ภาพให้เลือก ยังไม่อยู่ในเกม)   python bows.py [t]
คันธนู: ตั้งตามแกน Y จุดจับอยู่ที่ 0 ยิงไปทาง -Z สายอยู่ทาง +Z  1 หน่วย = 1 stud"""
import os, sys
_D = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, os.path.join(_D, '..', 'skill_masters'))
from people import *
STR = 0xEFE6D0; NG = 0x2F8A70; HORN = 0x2E2A2C
def limbs(m, P, W, c, c2=None, rings=(), g=GOLD, t=.8):
    """แขนธนูบนล่างสมมาตร P=[(y,z)] จากด้ามไปปลาย W=ความหนาแต่ละท่อน"""
    for q in (1, -1):
        for i, (a, b) in enumerate(zip(P, P[1:])): limb(m, (0, q*a[0], a[1]), (0, q*b[0], b[1]), W[i]*t, W[i], c if c2 is None or i % 2 == 0 else c2, 1-.05*(i % 2), .08)
        for i in rings: a, b = P[i], P[i+1]; p, r = lerp((0, a[0], a[1]), (0, b[0], b[1]), .42), lerp((0, a[0], a[1]), (0, b[0], b[1]), .58); p, r = (0, q*p[1], p[2]), (0, q*r[1], r[2]); limb(m, p, r, W[i]*t+.07, W[i]+.07, g)
def string(m, y, z, pull=0., c=STR, f=1):
    """สายธนู pull = ดึงถอยหลังกี่ stud"""
    if pull: [m.bar((0, q*y, z), (0, 0, z+pull), .05, .05, c, f) for q in (1, -1)]
    else: m.bar((0, -y, z), (0, y, z), .05, .05, c, f)
def grip(m, c=LTH, h=.7, w=.26, g=None):
    m.b(0, -h/2, 0, w, h, w+.06, c); [m.b(0, -h/2+h*(.12+.22*i), 0, w+.03, .05, w+.09, c, f=.72) for i in range(4)]
    if g is not None: m.two(0, 0, 0, .001, .001, .001, c); [m.b(0, q*h/2-.05, 0, w+.1, .1, w+.16, g) for q in (1, -1)]
def arrow(m, z0=.8, L=2.7, c=0xC9A56A, tip=STEEL, fe=0xB3262E, glow=1.):
    """ลูกธนู ท้ายอยู่ที่ z0 หัวชี้ -Z"""
    m.rod((0, 0, z0), (0, 0, z0-L), .07, c); m.bc(0, 0, z0-L-.12, .05, .2, .34, tip, f=glow); m.bc(0, 0, z0-L-.34, .05, .1, .16, tip, f=glow); [m.bc(0, 0, z0-.3, .04, .26, .46, fe, (0, 0, a)) for a in (0, 90)]
def w1(m, p=0):   # ธนูไม้ไผ่
    B = 0xC2B062; P = [(.2, 0), (.9, .04), (1.6, .24), (2.15, .58)]; limbs(m, P, (.2, .17, .13), B, 0xAFA050, (0, 1), 0x8A7A3A); grip(m, ROPE, .6, .22); string(m, 2.1, .56, p)
def w2(m, p=0):   # ธนูพราน
    P = [(.25, 0), (.9, -.06), (1.6, .12), (2.15, .5), (2.4, .56)]; limbs(m, P, (.26, .22, .17, .13), 0x7A4A28, 0x8A5832, (1,), LTH); grip(m, LTH, .7); string(m, 2.32, .56, p); [limb(m, (.12, 2.1, .5), (.3+.1*i, 1.55-.1*i, .55+.1*i), .04, .14, (WHITE, 0x8A5230)[i]) for i in range(2)]
def w3(m, p=0):   # ธนูเขาควาย
    P = [(.25, .05), (.75, -.18), (1.3, -.14), (1.75, .2), (2.05, .55), (2.4, .42)]; limbs(m, P, (.34, .32, .28, .22, .16), HORN, None, (0, 2), 0xE9DCC0); grip(m, 0x8A1F1C, .7, .28, 0xE9DCC0); string(m, 2.06, .6, p); [m.b(0, q*2.42-.08, .4, .16, .16, .16, 0xE9DCC0) for q in (1, -1)]
def w4(m, p=0):   # หน้าไม้
    m.bc(0, 0, .5, .26, .3, 3.0, 0x7A4A28); m.bc(0, -.2, 1.5, .24, .5, 1.0, 0x6B4326, (-12, 0, 0)); m.bc(0, -.34, .62, .1, .4, .12, IRON); m.bc(0, .17, .1, .1, .06, 2.0, 0x5A3820); m.bc(0, .2, .85, .22, .16, .24, IRON)
    P = [(.1, -.8), (.7, -.86), (1.25, -.7), (1.7, -.35)]
    for q in (1, -1): [limb(m, (q*a[0], .05, a[1]), (q*b[0], .05, b[1]), .2-.03*i, .28-.05*i, 0x4A2E1C, 1, .06) for i, (a, b) in enumerate(zip(P, P[1:]))]; m.bar((q*1.68, .1, -.36), (0, .2, .74), .05, .05, STR); m.bc(q*.45, .05, -.84, .1, .36, .3, GOLD)
    m.bc(0, .02, -.86, .36, .42, .3, GOLD)
    with m.at(0, .24, 0): arrow(m, .74, 1.7, 0xC9A56A)
def w5(m, p=0):   # ธนูทหารกรุงศรี
    P = [(.25, .05), (.8, -.16), (1.45, -.05), (1.95, .34), (2.25, .6), (2.62, .42)]; limbs(m, P, (.32, .29, .24, .19, .15), 0x9C1F1B, 0x86191A, (0, 1, 3)); grip(m, 0x4A2C1A, .74, .28, GOLD); string(m, 2.26, .66, p); [m.b(0, q*2.66-.14, .4, .2, .28, .2, GOLD) for q in (1, -1)]; [limb(m, (0, q*.5, -.1), (0, q*.72, -.42), .1, .16, GOLD) for q in (1, -1)]; [m.bar((.02, 2.5, .4), (.06, 1.9, .85+.1*i), .08, .08, 0xD9A233) for i in range(2)]
def w6(m, p=0):   # ธนูศรเพลิง
    P = [(.25, .05), (.8, -.2), (1.4, -.12), (1.9, .28), (2.3, .5), (2.75, .3)]; limbs(m, P, (.34, .3, .25, .2, .16), 0x3A2A28, 0x5A2A20, (0, 2), 0xFF7A1E); grip(m, 0x8A2A18, .74, .28, OR); string(m, 2.32, .56, p, OR, 1.2)
    for q in (1, -1): [m.bc(0, q*(1.0+.42*i), -.36+.13*i, .16, .34, .3, (0xFF5A1E, 0xFFA82E, 0xFFD24A)[i], (q*30, 0, 0), 1.2) for i in range(3)]; m.bc(0, q*2.86, .22, .22, .36, .26, 0xFFA82E, (q*20, 0, 0), 1.2)
def w7(m, p=0):   # ธนูนาคา
    P = [(.25, .05), (.75, -.24), (1.3, -.3), (1.8, .02), (2.15, .42), (2.6, .36)]; limbs(m, P, (.38, .36, .32, .27, .24), NG, 0x25735E, (0, 1, 2)); grip(m, 0x1F4A40, .74, .3, GOLD); string(m, 2.2, .62, p, EM, 1.2)
    for q in (1, -1):
        m.bc(0, q*2.72, .16, .34, .36, .6, NG); m.bc(0, q*2.6, -.2, .26, .16, .36, NG, f=.9); limb(m, (0, q*2.85, .3), (0, q*3.3, .5), .12, .22, GOLD); limb(m, (0, q*2.85, .1), (0, q*3.12, .16), .1, .18, GOLD); m.two(.18, q*2.78-.05, 0, .06, .1, .1, EM, f=1.2); [m.bc(0, q*(.6+.42*i), -.36-.06*(i == 1)+.2*(i == 2), .1, .24, .24, GOLD, (45, 0, 0)) for i in range(3)]
def w8(m, p=0):   # ธนูอัสนี ในตำนาน
    P = [(.25, .05), (.8, -.24), (1.45, -.2), (1.95, .2), (2.35, .58), (2.95, .3)]; limbs(m, P, (.36, .33, .28, .22, .16), 0xE8DFC8, 0xD9A233, (0, 1, 2, 3)); grip(m, 0x2A3A78, .78, .3, GOLD); string(m, 2.4, .64, p, BL, 1.2)
    for q in (1, -1): [limb(m, (0, q*y, z), (0, q*(y+.5), z-.34), .1, .24, GOLD) for y, z in ((.7, -.2), (1.3, -.3))]; m.bc(0, q*1.0, -.36, .2, .3, .3, BL, (45, 0, 0), 1.2); m.bc(0, q*3.0, .24, .2, .3, .3, BL, (45, 0, 0), 1.2)
W = [w1, w2, w3, w4, w5, w6, w7, w8]
AR = [dict(), dict(fe=WHITE), dict(fe=0x3A3A3E), None, dict(c=0x9C1F1B, tip=GOLD, fe=GOLD), dict(tip=0xFF8A1E, fe=OR, glow=1.2), dict(c=NG, tip=EM, fe=GOLD, glow=1.2), dict(c=0xE8DFC8, tip=BL, fe=BL, glow=1.2)]
N = [('ธนูไม้ไผ่', 1, 'เบา ยิงไว สำหรับมือใหม่'), ('ธนูพราน', 2, 'ไม้เนื้อแข็งหุ้มหนัง'), ('ธนูเขาควาย', 3, 'คันโค้งกลับ ยิงแรง'), ('หน้าไม้', 3, 'แรงมาก แต่ขึ้นสายช้า'), ('ธนูทหารกรุงศรี', 4, 'ยิงไกลที่สุด'), ('ธนูศรเพลิง', 4, 'ศัตรูติดไฟ'), ('ธนูนาคา', 5, 'ศัตรูช้าลง'), ('ธนูอัสนี', 5, 'สายฟ้าต่อตัว')]
TIER = ['ธรรมดา', 'ดี', 'หายาก', 'ยอดฝีมือ', 'วิเศษ', 'ตำนาน']
def show(i):
    m = M()
    if i == 3:
        with m.at(0, 2, 0, 52, 1.35, 0): m.F.append((m.F[-1][0]@rot(-24, 0, 0), *m.F[-1][1:])); w4(m); m.F.pop()
    else:
        with m.at(0, 3.4, 0, 82): W[i](m)
        with m.at(0, 3.3, 1.0, 82): m.F.append((m.F[-1][0], m.F[-1][1]+V(-1.9, .1, 0), m.F[-1][2])); m.F.append((m.F[-1][0]@rot(78, 0, 0), *m.F[-1][1:])); arrow(m, 1.35, 2.7, **AR[i]); m.F.pop(); m.F.pop()
    return m
# ---- ท่าทาง ----
def quiver(m):
    m.bar((.95, 1.9, .82), (-.35, 4.0, .92), .62, .62, LTH); m.bar((-.25, 3.85, .92), (-.35, 4.02, .92), .7, .7, GOLD); [m.bar((-.3+.16*i, 3.9, .9), (-.62+.17*i, 4.75, .92), .07, .07, 0xC9A56A) or m.bar((-.52+.17*i, 4.5, .92), (-.62+.17*i, 4.8, .92), .08, .22, (0xB3262E, WHITE)[i % 2]) for i in range(-1, 3)]; [m.bc(0, 3.05, -.58, .22, 2.4, .06, LTH, (0, 0, 40))]
def archer(kind, w=1):
    HD = dict(face='angry')
    if kind == 'carry':
        m = player(R=(1.65, 1.95, -.45), L=(-1.65, 1.95, .35), fr=(.55, .45), fl=(-.55, -.5)); quiver(m)
        with m.at(.1, 3.0, 1.35, 0, 1, 0, 40): m.F.append((m.F[-1][0]@rot(0, 90, 0), *m.F[-1][1:])); W[w](m); m.F.pop()
        return m
    P = dict(ready=((1.1, 2.6, -1.0), (-1.0, 2.7, -1.5)), draw=((1.35, 3.75, -.2), (-.75, 3.75, -1.75)), loose=((1.9, 3.9, .55), (-.75, 3.75, -1.75)))[kind]
    m = player(R=P[0], L=P[1], fr=(.7, .75), fl=(-.65, -.75), **HD); quiver(m); r, l = V(*P[0]), V(*P[1]); g = l+V(0, 0, -.35)
    if kind == 'ready': yaw, pit = 0, -28
    else: d = g-(r if kind == 'draw' else V(1.35, 3.75, -.2)); yaw, pit = -math.degrees(math.atan2(d[0], -d[2])), 0
    with m.at(*g, yaw, 1, pit):
        pull = {'ready': 0, 'draw': float(np.linalg.norm(g-r))-.62, 'loose': 0}[kind]; W[w](m, pull)
        if kind != 'loose': arrow(m, .56+pull, 2.7, **AR[w])
    return m
def scene(kind):
    m = M(); disc(m, 0x9CB062 if kind != 'hit' else 0x9CB062, 11 if kind in ('loose', 'draw3') else 3.3, None, 5)
    if kind == 'loose':
        add(m, archer('loose', 4), 6.4, 0, 64, 1.25); foe_ = lambda x, z, y: put(m, foes.e1, x, z, 1.1, y, 0, 2); foe_(-7.2, .6, -72)
        with m.at(-2.4, 4.5, .4, 86, 1.35): arrow(m, 1.3, 2.7, **AR[4]); [m.bar((x, y, 1.6), (x, y, 5.2), .05, .05, WHITE) for x, y in ((0, .22), (.2, -.1), (-.2, -.1))]
        circ(m, -7.2, .12, .6, 2.4, CR, .2, 20); return m
    add(m, archer(*{'carry': ('carry', 4), 'ready': ('ready', 4), 'draw': ('draw', 4)}[kind]), 0, 0, {'carry': 140, 'ready': 34, 'draw': 58}[kind], 1); return m
SC = [('carry', 'เดินปกติ', 'สะพายหลัง พร้อมกระบอกลูกธนู'), ('ready', 'เตรียมสู้', 'พาดลูกธนู ชี้ลงพื้น'), ('draw', 'กดค้าง = ง้างสาย', 'ง้างสุด แรงขึ้นและไกลขึ้น'), ('loose', 'ปล่อย = ยิง', 'ลูกธนูบินโค้งตามระยะ')]
def job(a):
    k, i, s = a; q = 1 if s < 1 else 2
    if k == 'b': return shot(show(i), int(480*s), int(560*s), -24, 6, (.93, .91, .97), q, .84)
    return shot(scene(SC[i][0]), int((480, 480, 480, 480)[i]*s), int(560*s), -24, 10 if i < 3 else 14, (.86, .84, .94), q, 1.09 if i < 3 else 1.5)
if __name__ == '__main__':
    from multiprocessing import Pool
    t = 't' in sys.argv; s = .6 if t else 1; J = [('b', i, s) for i in range(8)]+[('s', i, s) for i in range(4)]
    with Pool(8) as p: out = p.map(job, J, 1)
    F = lambda s, b=0: ImageFont.truetype(r'C:\Windows\Fonts\%s.ttf' % ('LeelaUIb' if b else 'LeelawUI'), s); w, h = 480, 560; I = Image.new('RGB', (w*4+50, (h+140)*3+10), '#3a2415'); d = ImageDraw.Draw(I)
    for n, im in enumerate(out):
        x, y = 10+n % 4*(w+10), 10+n//4*(h+140); I.paste(im.resize((w, h)), (x, y)); a = N[n] if n < 8 else None; d.rectangle((x, y+h, x+w-1, y+h+129), fill='#f3ebd9' if a else '#f7dc96')
        label(d, x+16, y+h+8, f'{n+1}. {a[0]}' if a else SC[n-8][1], F(38, 1), '#3a2415'); label(d, x+16, y+h+64, 'ระดับ'+TIER[a[1]-1] if a else SC[n-8][2], F(26), '#8c2a1c' if a else '#6b513a'); label(d, x+16, y+h+94, a[2] if a else '', F(26), '#6b513a')
    I.save('test_bows.png' if t else 'sheet_bows.png')
