"""ภาพหน้าจอตัวอย่าง: มินิเกมลงยันต์ 4 ช่วง  ตีบวกอาวุธ  บ้านเก็บของ   python screens2.py [mini] [forge] [house]"""
from fx import *
import screens
from PIL import ImageEnhance
from screens import UI, BG, BG2, GO, TX, DIM, RD, GN, INK_, Z, F
import houses
PV, CY_ = (190, 100, 255), (120, 225, 255)
def paste(u, im, x, y): u.I.paste(im.convert('RGB'), (int(x*Z), int(y*Z)), im.getchannel('A') if im.mode == 'RGBA' else None); u.d = ImageDraw.Draw(u.I, 'RGBA')
def skin(W, H, dark):
    """แผ่นหลังระยะใกล้"""
    c = np.array((150, 102, 68) if dark else (206, 152, 110), float); yy, xx = np.mgrid[0:H, 0:W]; u = (xx/W-.5)*2; v = (yy/H-.5)*2; s = 1.06-.34*u*u-.10*v*v-.13*np.exp(-(u/.05)**2)/(1+np.exp(-(v+.45)/.09))+.10*(np.exp(-((abs(u)-.42)/.2)**2-((v+.35)/.4)**2)); return Image.fromarray(np.clip(c*s[..., None], 0, 255).astype(np.uint8))
def back(u, dark):
    bg = Image.new('RGB', (1600*Z, 900*Z), (34, 24, 42) if dark else (70, 50, 34)); g = np.asarray(bg).astype(float); yy, xx = np.mgrid[0:900*Z, 0:1600*Z]; d = np.hypot((xx/Z-800)/900, (yy/Z-450)/560); u.I.paste(Image.fromarray(np.clip(g*(1.6-d*1.1)[..., None], 0, 255).astype(np.uint8))); s = skin(820*Z, 900*Z, dark); M_ = Image.new('L', s.size, 0); ImageDraw.Draw(M_).polygon([(x*Z, y*Z) for x, y in ((130, 0), (690, 0), (806, 90), (820, 260), (760, 900), (60, 900), (0, 260), (14, 90))], fill=255); u.I.paste(s, (390*Z, 0), M_.filter(ImageFilter.GaussianBlur(3))); u.d = ImageDraw.Draw(u.I, 'RGBA')
def head_(u, n, t, sub, dark): u.box(24, 22, 560, 92, BG, 225, 14, PV if dark else GO, 2); u.t(46, 28, f'ช่วงที่ {n}: {t}', 32, (225, 170, 255) if dark else GO, 1); u.t(46, 72, sub, 21, TX)
def glow(u, xy, r, c, a=200):
    x, y = xy; g = Image.new('RGBA', (int(r*4*Z), int(r*4*Z)), (*c, 0)); ImageDraw.Draw(g).ellipse((r*Z, r*Z, r*3*Z, r*3*Z), fill=(*c, a)); g = g.filter(ImageFilter.GaussianBlur(r*Z*.45)); u.I.paste(g, (int((x-2*r)*Z), int((y-2*r)*Z)), g.getchannel('A')); u.d = ImageDraw.Draw(u.I, 'RGBA')
def dot(u, x, y, r, c, o=None, w=3): u.d.ellipse([v*Z for v in (x-r, y-r, x+r, y+r)], fill=c, outline=o, width=w*Z if o else 0)
def meter(u, dark, v=.82): u.box(1290, 22, 286, 92, BG, 225, 14); u.t(1308, 28, 'ความขลัง', 21, DIM); u.t(1560, 26, f'{int(v*100)}', 26, GO, 1, 'r'); u.bar(1308, 72, 250, 22, v, PV if dark else (255, 196, 70))
def mg1():   # ลากตามเส้น
    u = UI(Image.new('RGB', (16, 9))); back(u, 0); art = YA.w1(); s = 640; pr = .56; paste(u, YA.draw(art, s*Z, (132, 24, 18, 255), 1.05, pr, 2, off=(120, 70, 40, 95)), 480, 150)
    tot = sum(len(p) for p, _, _ in art); lim = tot*pr; seen = 0; K = s/430
    for P, _, _ in art:
        if seen+len(P) > lim: i = int(lim-seen); Q = [(480+s/2+x*K, 150+s/2+y*K) for x, y in P]; break
        seen += len(P)
    x, y = Q[i]; nx = Q[min(i+1, len(Q)-1)]; L = [(Q[i][0]+(Q[-1][0]-Q[i][0])*t if len(Q)-i < 3 else None) for t in (0,)]
    P2 = [(x, y)]+Q[i+1:]; far = P2[-1] if math.dist(P2[-1], (x, y)) > 40 else (x+170, y)
    for j in range(1, 5): px, py = x+(far[0]-x)*j/4, y+(far[1]-y)*j/4; dot(u, px, py, 9, (255, 240, 190, 235), (150, 90, 30), 2)
    glow(u, (x, y), 26, (255, 190, 70)); dot(u, x, y, 15, (255, 214, 110, 90), (255, 224, 130), 3); u.d.line([v*Z for v in (x, y, x+150, y-210)], fill=(92, 62, 34), width=16*Z); u.d.line([v*Z for v in (x, y, x+34, y-48)], fill=(255, 208, 96), width=7*Z); u.d.line([v*Z for v in (x+30, y-42, x+150, y-210)], fill=(176, 142, 85), width=11*Z)
    head_(u, 1, 'ลงเส้น', 'ลากนิ้วตามจุดให้ตรงเส้น', 0); meter(u, 0, .84); u.box(24, 780, 330, 92, BG, 225, 14); u.t(44, 788, 'แม่นมาก', 28, GN, 1); u.t(44, 830, 'หลุดเส้น 1 ครั้ง', 20, DIM); u.box(1290, 780, 286, 92, BG, 225, 14); u.t(1433, 790, 'เหลือ 14 วินาที', 26, TX, 1, 'c'); u.bar(1310, 836, 246, 18, .56, (120, 200, 255)); return u
def mg2():   # จังหวะเข็ม
    u = UI(Image.new('RGB', (16, 9))); back(u, 1); paste(u, YA.draw(YA.b6(), 560*Z, (240, 80, 60, 255), 1.4, .72, 2, off=(60, 34, 30, 110)), 520, 110); glow(u, (800, 330), 60, (255, 110, 50), 90); cx = 520; u.box(230, 704, 1140, 124, (14, 10, 18), 235, 62, PV, 2)
    glow(u, (cx, 766), 50, (255, 120, 60)); dot(u, cx, 766, 50, (255, 120, 60, 60), (255, 200, 120), 5); dot(u, cx, 766, 34, (255, 150, 80, 230)); u.t(cx, 744, 'แตะ', 25, INK_, 1, 'c')
    for i, (x, big) in enumerate(((700, 0), (820, 0), (980, 1), (1130, 0), (1210, 0), (1310, 0))): dot(u, x, 766, 40 if big else 28, (190, 60, 50, 255) if not big else (150, 60, 220, 255), (255, 210, 170), 3); u.t(x, 748, 'ค้าง' if big else '', 21, TX, 1, 'c')
    for a in range(10): r0, r1 = 62, 84+10*(a % 2); g = a*.628; u.d.line([v*Z for v in (cx+r0*math.cos(g), 766+r0*math.sin(g), cx+r1*math.cos(g), 766+r1*math.sin(g))], fill=(255, 210, 120), width=5*Z)
    u.t(cx, 630, 'ตรงจังหวะ!', 34, (255, 214, 120), 1, 'c'); head_(u, 2, 'จังหวะเข็ม', 'แตะตอนวงกลมถึงขอบ ตามเสียงกลอง', 1); meter(u, 1, .78); u.box(24, 780, 180, 92, BG, 225, 14); u.t(114, 784, '12', 40, GO, 1, 'c'); u.t(114, 836, 'ต่อเนื่อง', 20, DIM, 0, 'c'); return u
def mg3(dark):
    u = UI(Image.new('RGB', (16, 9))); back(u, dark)
    if not dark:       # ประคองแสงในดอกบัว
        a = YA.draw(YA.w3(), 600*Z, (150, 40, 60, 255), 1.3, 1, 2); paste(u, a, 500, 150); c = (800, 450); [dot(u, *c, r, (255, 230, 150, 26), (255, 220, 120), 3) for r in (210, 120)]; b = (846, 410); [dot(u, 846-(i+1)*20, 410+(i+1)*i*5+8, 16-3*i, (255, 236, 170, 130-30*i)) for i in range(4)]; glow(u, b, 44, (255, 224, 120)); dot(u, *b, 24, (255, 250, 225)); head_(u, 3, 'ตั้งจิต (สายขาว)', 'ประคองแสงให้อยู่กลางดอกบัว', 0); meter(u, 0, .9)
        for q in (-1, 1): x = 800+q*690; dot(u, x, 640, 74, (20, 26, 30, 220), GO, 3); u.d.polygon([v*Z for v in (x+q*34, 640, x-q*20, 606, x-q*20, 674)], fill=GO)
        u.box(560, 806, 480, 68, BG, 225, 14); u.t(800, 818, 'นิ่งไว้อีก 5 วินาที', 28, TX, 1, 'c')
    else:              # ต้านแรงผี
        paste(u, YA.draw(YA.b1(), 600*Z, (236, 80, 200, 255), 1.4, 1, 2), 500, 100); r = random.Random(4)
        for x, y, k in ((300, 300, 1.2), (1300, 260, 1.4), (220, 560, .9), (1390, 560, 1.0)):
            glow(u, (x, y), 70*k, (150, 60, 220), 210); dot(u, x, y, 54*k, (196, 140, 255, 235)); u.d.polygon([v*Z for v in (x-50*k, y+18*k, x-34*k, y+120*k, x-14*k, y+74*k, x+4*k, y+130*k, x+20*k, y+74*k, x+38*k, y+112*k, x+50*k, y+18*k)], fill=(196, 140, 255, 200)); [dot(u, x+q*20*k, y-6*k, 11*k, (24, 8, 34)) for q in (-1, 1)]; dot(u, x, y+24*k, 10*k, (24, 8, 34))
        head_(u, 3, 'คุมผี (สายดำ)', 'แตะรัว ๆ ดันเส้นกลับมาฝั่งเรา', 1); meter(u, 1, .66); u.box(300, 716, 1000, 60, (14, 10, 18), 240, 30, PV, 3); u.box(306, 722, 600, 48, (240, 150, 70), 255, 24); u.box(906, 722, 388, 48, (130, 50, 200), 255, 24); u.box(894, 704, 24, 84, (255, 240, 200), 255, 8); u.t(330, 726, 'ใจเรา', 24, INK_, 1); u.t(1270, 726, 'แรงผี', 24, TX, 1, 'r'); dot(u, 800, 838, 0.1, (0, 0, 0)); u.box(640, 796, 320, 80, (240, 150, 70), 255, 40, (255, 230, 180), 3); u.t(800, 810, 'แตะรัว ๆ', 32, INK_, 1, 'c')
    return u
def mg4():
    im = Image.open('ritual_1.png').convert('RGB'); w = 600; bg = im.crop((8+4*608, 70, 8+4*608+600, 570)).resize((1600, 1334), Image.LANCZOS).crop((0, 230, 1600, 1130)); u = UI(bg); u.box(840, 90, 690, 720, BG, 238, 18, GO, 2); u.t(1185, 112, 'ได้ยันต์เก้ายอดแล้ว', 40, GO, 1, 'c'); u.I.paste(YA.cloth(YA.w1, 230*Z, 230*Z, 0, 1), (880*Z, 190*Z)); u.d = ImageDraw.Draw(u.I, 'RGBA'); u.t(1144, 196, 'ความขลัง 91', 34, TX, 1); u.bar(1144, 248, 340, 24, .91, (255, 196, 70)); u.t(1144, 292, 'รับแรงตีน้อยลง 8%', 24, TX); u.t(1144, 330, 'ร่าย: เกราะเก้าชั้น', 24, TX); u.t(1144, 376, 'ลายคมชัด เรืองแสงตอนสู้', 22, (255, 220, 130))
    for i, (a, b, c, on) in enumerate((('เส้นจาง', '0 ถึง 59', 'พลัง 80%', 0), ('เส้นคม', '60 ถึง 89', 'พลัง 100%', 0), ('ขลัง', '90 ขึ้นไป', 'พลัง 110% และลายเรืองแสง', 1))): y = 450+i*76; u.box(880, y, 610, 66, (74, 62, 34) if on else BG2, 255, 12, GO if on else None, 2); u.t(900, y+15, a, 26, GO if on else TX, 1); u.t(1040, y+18, b, 22, DIM); u.t(1470, y+18, c, 22, GO if on else TX, 0, 'r')
    u.box(880, 704, 290, 76, BG2, 255, 14); u.t(1025, 720, 'ลงซ้ำให้คมขึ้น', 27, TX, 1, 'c'); u.box(1200, 704, 290, 76, GO, 255, 14); u.t(1345, 718, 'ใช้ยันต์นี้', 30, INK_, 1, 'c'); return u
def mg5():   # เลือกยันต์ติดตัว
    import cards; u = UI(Image.new('RGB', (16, 9), (30, 26, 24))); u.box(40, 40, 1520, 820, BG, 255, 18, GO, 2); u.t(80, 56, 'ยันต์ของฉัน', 40, GO, 1); u.t(330, 74, 'ศิษย์สายขาว  แต้มบุญ 34', 23, DIM); u.box(1488, 64, 44, 44, RD, 255, 10); u.t(1510, 67, '×', 28, TX, 1, 'c'); have = (0, 1, 2, 3, 7, 8)
    import yantreal as Y15
    for i in range(15):
        x, y = 80+i % 5*176, 126+i//5*232; ok = i in have; on = i in (0, 2, 7); u.box(x, y, 164, 222, (74, 62, 34) if on else BG2, 255, 12, GO if on else None, 3); im = YA.cloth(Y15.WHITE_[i], 124*Z, 124*Z, 0, i); im = im if ok else ImageEnhance.Brightness(im.convert('L').convert('RGB')).enhance(.42); u.I.paste(im, ((x+20)*Z, (y+8)*Z)); u.d = ImageDraw.Draw(u.I, 'RGBA'); u.t(x+82, y+136, cards.WL[i][0], 20, GO if on else TX if ok else DIM, 1, 'c')
        if ok: v = (91, 74, 88, 62, 0, 0, 0, 95, 70)[i]; u.bar(x+16, y+170, 132, 12, v/100, (255, 196, 70)); u.t(x+82, y+186, 'ติดตัวอยู่' if on else f'ความขลัง {v}', 18, GO if on else TX, 1 if on else 0, 'c')
        else: u.box(x+20, y+172, 124, 40, (60, 72, 80), 255, 10); u.t(x+82, y+178, 'ดูวิธีรับ', 18, TX, 1, 'c')
    X = 980; u.box(X, 130, 540, 680, (20, 28, 33), 255, 14); u.t(X+270, 146, 'ติดตัวได้ 3 ลาย', 28, GO, 1, 'c')
    for j, i in enumerate((0, 2, 7)): y = 200+j*142; u.box(X+20, y, 500, 130, BG2, 255, 12); u.I.paste(YA.cloth(Y15.WHITE_[i], 110*Z, 110*Z, 0, i), ((X+30)*Z, (y+10)*Z)); u.d = ImageDraw.Draw(u.I, 'RGBA'); u.t(X+156, y+12, cards.WL[i][0], 26, TX, 1); u.t(X+156, y+52, cards.WL[i][1], 20, DIM); u.t(X+156, y+84, ('ปุ่มร่าย 1', 'ปุ่มร่าย 2', 'ปุ่มร่าย 3')[j], 20, GO, 1)
    u.box(X+20, 634, 500, 88, BG2, 255, 12, (*DIM, 110), 2); u.t(X+270, 642, 'ช่องท่าใหญ่', 25, TX, 1, 'c'); u.t(X+270, 680, 'รับยันต์ท่าใหญ่ก่อน', 20, DIM, 0, 'c'); u.t(X+270, 744, 'เปลี่ยนลายได้ที่สำนักทุกเมื่อ', 22, DIM, 0, 'c'); return u
def grid(U_, T, n, cols=2):
    w, h = 1200, 675; I = Image.new('RGB', (cols*(w+10)+10, -(-len(U_)//cols)*(h+80)+10), '#3a2415'); d = ImageDraw.Draw(I); f = ImageFont.truetype(r'C:\Windows\Fonts\LeelaUIb.ttf', 34)
    for i, (u, t) in enumerate(zip(U_, T)): x, y = 10+i % cols*(w+10), 10+i//cols*(h+80); I.paste(u.I.resize((w, h), Image.LANCZOS), (x, y)); d.rectangle((x, y+h, x+w-1, y+h+69), fill='#f3ebd9'); label(d, x+18, y+h+12, t, f, '#3a2415')
    I.save(n)
# ---------------- ตีบวก ----------------
def upsword(lv):
    m = M(); disc(m, 0x8A7F74, 4.2, None, lv); m.b(0, 0, 0, 2.6, 1.1, 2.0, WOOD); m.b(0, 1.1, 0, 1.6, .7, 1.2, IRON); m.b(0, 1.8, 0, 3.4, .8, 1.5, IRON, f=1.15); c = {0: None, 3: None, 5: BL, 7: VI, 10: LG}[lv]; g = {0: DARK, 3: 0x7A1F1C, 5: 0x24405F, 7: 0x4A2060, 10: 0x7E1F1A}[lv]
    with m.at(0, 4.4, -.1, 0, 1.5, 0, -14):
        with hold(m, (0, 0, 0), 0, 0): sword(m, 3.3, GOLD if lv else IRON, g, .3, STEEL, .34+.012*lv)
        m.b(0, .3, 0, .9+.05*lv, .16, .5, GOLD if lv else IRON); m.ball(0, -.82, 0, .34, (IRON, RED, BL, VI, CR)[(0, 3, 5, 7, 10).index(lv)], 1.2 if lv > 4 else 1)
        if lv >= 3: [m.bc(0, .8+.55*i, -.09-.04*i, .13, .16, .16, GOLD, (45, 0, 0), 1.1) for i in range(5)]
        if lv >= 5: P = [(0, .5+3.3*t, -.42*t*t) for t in (0, .3, .6, .85, 1)]; [limb(m, V(*p)+V(0, 0, -.24), V(*q)+V(0, 0, -.24), .1, .1, c, 1.2, .05) or limb(m, V(*p)+V(0, 0, .24), V(*q)+V(0, 0, .24), .1, .1, c, 1.2, .05) for p, q in zip(P, P[1:])]
        if lv >= 7: circ(m, 0, 1.4, 0, .8, c, .08, 14, roll=14); circ(m, 0, 2.6, -.2, .65, c, .07, 14, roll=-12)
        if lv == 10: [m.bc(q*(.5+.13*i), .55+.24*i, 0, .5, .12, .12, LG, (0, 0, q*(30+8*i)), 1.2) for q in (-1, 1) for i in range(4)]; bolt(m, (.2, .4, -.4), (.1, 4.0, -.9), WH, 9, .2, .07, 3)
    if lv >= 5: motes(m, 0, 3, 0, 1.8+.1*lv, 5.5, c, (0, 10, 18, 30)[(lv > 4)+(lv > 6)+(lv > 9)], lv, .16)
    if lv >= 7: circ(m, 0, .1, 0, 3.4, c, .16, 24)
    if lv == 10: beam(m, 0, 0, 3.4, 5, LG, 8)
    [m.append(('b', V(*p), V(1, 1, 1)*1e-5, np.eye(3), rgb(0))) for p in ((-4.4, -1.6, 0), (4.4, -1.6, 0), (0, 11.4, 0))]; return m
def j_sw(lv): return tint(render(upsword(lv), 440, 560, -30, 9, 2, 1.12), upsword(lv), (.62, .6, .74), 440, 560, -30, 9, 1.12)
def forge_scene(): 
    m = houses.h7(); [m.append(('b', V(*p), V(1, 1, 1)*1e-5, np.eye(3), rgb(0))) for p in ((0, 0, 0),)]; return m
def j_fg(_): return tint(render(forge_scene(), 1600, 900, -22, 9, 1, 2.0), forge_scene(), (.6, .56, .6), 1600, 900, -22, 9, 2.0)
def forge(p):
    a = p.map_async(j_sw, (0, 3, 5, 7, 10), 1); b = p.map_async(j_fg, (0,)); S_ = a.get(); bg = b.get()[0]; f = lambda s, b=0: ImageFont.truetype(r'C:\Windows\Fonts\%s.ttf' % ('LeelaUIb' if b else 'LeelawUI'), s); I = Image.new('RGB', (5*450+10, 690), '#3a2415'); d = ImageDraw.Draw(I)
    for i, (im, t, s) in enumerate(zip(S_, ('+0 ดาบเหล็กธรรมดา', '+3 ลายทอง', '+5 คมสีฟ้า', '+7 วงอาคมม่วง', '+10 สายฟ้าทอง'), ('แรงตี 34', 'แรงตี 41', 'แรงตี 46', 'แรงตี 52', 'แรงตี 61'))): x = 10+i*450; I.paste(im, (x, 10)); d.rectangle((x, 570, x+439, 679), fill='#f3ebd9'); label(d, x+16, 576, t, f(33, 1), '#3a2415'); label(d, x+16, 626, s, f(28), '#6b513a')
    I.save('forge_levels.png'); u = UI(bg.filter(ImageFilter.GaussianBlur(3))); u.box(90, 60, 1420, 780, BG, 236, 18, GO, 2); u.t(130, 78, 'ตีบวกอาวุธ', 40, GO, 1); u.t(1410, 94, 'ช่างเหล็กมั่น', 23, DIM, 0, 'r'); u.box(1438, 84, 44, 44, RD, 255, 10); u.t(1460, 87, '×', 28, TX, 1, 'c')
    for x, im, t, c in ((130, S_[1], 'ดาบเหล็ก +4', TX), (590, S_[2], 'ดาบเหล็ก +5', CY_)): u.pic(im, x, 160, 330, 400, 14); u.box(x, 500, 330, 60, BG, 225, 0); u.t(x+165, 508, t, 28, c, 1, 'c')
    u.d.polygon([v*Z for v in (482, 340, 530, 340, 530, 314, 574, 360, 530, 406, 530, 380, 482, 380)], fill=GO)
    u.t(130, 584, 'แรงตี', 24, DIM); u.t(330, 580, '44', 30, TX, 1); u.t(400, 580, 'เป็น 46', 30, GN, 1); u.t(590, 584, 'ผลใหม่', 24, DIM); u.t(700, 584, 'คมดาบเรืองแสงสีฟ้า', 24, CY_, 1); X = 970; u.t(X, 160, 'ของที่ใช้', 26, GO, 1)
    for i, (n, h, w, c) in enumerate((('แร่เหล็ก', 14, 8, (160, 118, 96)), ('ถ่านหิน', 9, 5, (78, 76, 82)), ('แร่เงิน', 3, 2, (226, 232, 240)), ('พดด้วง', 640, 180, (255, 207, 90)))): y = 204+i*74; u.box(X, y, 500, 64, BG2, 255, 12); u.box(X+12, y+10, 44, 44, c, 255, 10); u.t(X+74, y+14, n, 25, TX, 1); u.t(X+480, y+15, f'{h} / {w}', 24, GN, 1, 'r')
    u.t(X, 512, 'โอกาสสำเร็จ', 24, DIM); u.t(X+500, 506, '70%', 34, GO, 1, 'r'); u.bar(X, 556, 500, 24, .70, (255, 196, 70)); u.t(X, 594, 'พลาดแล้วดาบไม่พัง ระดับไม่ลด', 23, GN, 1); u.t(X, 628, 'พลาดหนึ่งครั้ง โอกาสครั้งต่อไปเพิ่ม 10%', 21, DIM); u.box(130, 668, 790, 134, BG2, 255, 14); u.t(152, 676, 'ตีให้ตรงจังหวะ ได้โอกาสเพิ่มสูงสุด 10%', 23, TX, 1); u.box(152, 726, 746, 44, (20, 26, 30), 255, 22); u.box(470, 726, 150, 44, (226, 160, 66), 255, 0); u.box(520, 726, 50, 44, (255, 226, 120), 255, 0); u.box(556, 714, 10, 68, (255, 255, 255), 255, 4); u.box(X, 684, 500, 104, GO, 255, 16); u.t(X+250, 706, 'ตีเลย', 42, INK_, 1, 'c'); u.save('screen_forge.png')
# ---------------- บ้าน ----------------
def chest(m, x, y, z, k=1., yaw=0, c=0x8A3A22, op=False):
    with m.at(x, y, z, yaw, k): m.b(0, 0, 0, 3, 1.5, 1.9, c); [m.b(q*1.3, 0, 0, .3, 1.55, 2.0, GOLD) for q in (-1, 1)]; m.b(0, 1.5, 0 if not op else .9, 3.05, .7 if not op else 1.6, 2.0 if not op else .4, c, (0, 0, 0) if not op else (-12, 0, 0), 1.12); m.bc(0, 1.3, -1.0, .5, .5, .16, GOLD); [m.bc(-1+.4*i, 1.5+.12*(i % 2), -.1+.3*(i % 3-1), .42, .36, .42, (LG, 0xE0263C, EM, 0xD8DCE4)[i % 4], (20*i, 30*i, 0)) for i in range(6)] if op else None
def inside():
    """ข้างในบ้าน ตัดหลังคาและผนังหน้าออก"""
    m = M(); W, L_ = 34, 24; m.b(0, -1.6, 0, W+1.4, 1.6, L_+1.4, DARK); [m.b(-W/2+1+2*i, 0, 0, 1.94, .3, L_, 0x9A6238, f=1-.07*(i % 3)) for i in range(17)]
    for z in (L_/2,): [m.b(-W/2+1+2*i, .3, z, 1.94, 11, .5, TEAK, f=1-.06*(i % 2)) for i in range(17)]
    for x in (-W/2,): [m.b(x, .3, -L_/2+1+2*i, .5, 11, 1.94, TEAK, f=1-.06*(i % 2)) for i in range(12)]
    m.b(0, 11.3, L_/2, W+1, .7, .9, DARK); m.b(-W/2, 11.3, 0, .9, .7, L_+1, DARK); [m.b(x, .3, L_/2-.4, .8, 11, .8, DARK) for x in (-W/2+.5, 0, W/2-.4)]; m.b(9, 4, L_/2-.3, 5, 4.4, .3, 0x9ACBE0, f=1.1); [m.b(9+a, 4, L_/2-.5, .3, 4.4, .3, DARK) for a in (-2.5, -1.2, 0, 1.2, 2.5)]; [m.b(9, y, L_/2-.5, 5.4, .3, .4, DARK) for y in (3.8, 8.3)]
    chest(m, 12.6, .3, -5, 1.5, 24, op=True); chest(m, 13, .3, 1.4, 1.35, 90, 0x2F5A48); chest(m, 13, .3, 6.4, 1.35, 90, 0x24405F)      # หีบ
    x0 = -8.4; m.b(x0, 3.0, 11.2, 13, .5, .7, DARK); m.b(x0, 6.6, 11.2, 13, .5, .7, DARK)      # ราวอาวุธ
    for i in range(6):
        with m.at(x0-5.4+2.1*i, 5.0, 10.6, 90, 1.25):
            with hold(m, (0, 0, 0), 0, 0): (sword(m, 2.7, GOLD, (DARK, RED, 0x24405F)[i % 3], .3, (STEEL, 0xD98A4A, 0xFFD24A, 0xA8C8FF)[i % 4]) if i < 4 else spear(m, 3.0, 2.9) if i == 4 else axe(m, 2.4))
    for j, x in enumerate((-13.6, -9.6)):      # หุ่นชุดเกราะ
        with m.at(x, .3, 3.0+0*j, -40, 1.15): m.cy(0, 0, 0, 1.8, .3, WOOD); m.cy(0, .3, 0, .4, 3.6, WOOD); m.b(0, 2.1, 0, 2.0, 1.9, 1.0, WOOD); plate(m, (0x9C2A22, 0x2F6A58)[j], GOLD, 1.0); m.ball(0, 4.7, 0, 1.2, 0xC9A26A); warhat((0xB23428, 0x2F6A58)[j], GOLD) and [m.F.append((m.F[-1][0], m.F[-1][0]@V(0, 4.0, 0)*m.F[-1][2]+m.F[-1][1], m.F[-1][2])), warhat((0xB23428, 0x2F6A58)[j], GOLD)(m), m.F.pop()]
    for i in range(3): m.b(3.6, .3+2.4*i+2.2, 10.8, 5.6, .3, 1.8, WOOD); [m.b(3.6-2+1.0*j, .3+2.4*i+(0 if not i else .1)+.0, 10.7, .8, .8+.2*(j % 2), .9, ((200, 116, 58), (213, 219, 224), (255, 201, 60), (31, 191, 107), (224, 38, 60))[(i+j) % 5][0]*65536+((200, 116, 58), (213, 219, 224), (255, 201, 60), (31, 191, 107), (224, 38, 60))[(i+j) % 5][1]*256+((200, 116, 58), (213, 219, 224), (255, 201, 60), (31, 191, 107), (224, 38, 60))[(i+j) % 5][2], (0, 20*j, 0)) for j in range(5)]      # ชั้นแร่
    [m.b(3.6+q*2.9, .3, 10.8, .3, 7.4, 1.8, WOOD) for q in (-1, 1)]; m.b(-3.5, .3, -3, 11, .08, 8, 0x8C2F2A); m.b(-3.5, .36, -3, 9.6, .06, 6.6, 0xD9A233); m.b(-3.5, .4, -3, 9, .06, 6, 0x9C3A30); m.b(-3.5, .4, -3, 4, 1.4, 2.6, WOOD); m.b(-3.5, 1.8, -3, 4.6, .3, 3.2, TEAK); m.pot(-4.2, -3, .5, 2.1, 0xE8E4D8); m.cy(-2.6, 2.1, -3.2, .6, .5, 0x3A6AA0)
    m.b(-13.4, .3, -6.4, 5.4, 1.4, 8.4, WOOD); m.b(-13.4, 1.7, -6.4, 5, .5, 8, 0xE8DCC0); m.b(-13.4, 2.2, -4.4, 5.1, .3, 4, 0x24507A); m.b(-13.4, 2.2, -9.6, 3, .6, 1.2, 0xB23428); [m.pot(8.4+1.9*i, 9.6, .8, .3, (0xA5603A, 0x7A8C6A, 0x8A5230)[i]) for i in range(3)]; add(m, blade(R=(1.6, 2.3, -.9), L=(-1.5, 2.5, -1.1)), 6.6, -5.4, 0, 1.15, .3); return m
def j_h(a):
    i, W, H = a; fn, yaw, el, pad = ((houses.h1, 28, 15, 1.12), (houses.h2, 28, 15, 1.12), (houses.h3, 28, 17, 1.1), (inside, 27, 27, 1.0))[i]; m = fn(); return render(m, W, H, yaw, el, 2, pad)
def house(p):
    H_ = p.map(j_h, [(0, 560, 420), (1, 560, 420), (2, 560, 420), (3, 1700, 1000)], 1); f = lambda s, b=0: ImageFont.truetype(r'C:\Windows\Fonts\%s.ttf' % ('LeelaUIb' if b else 'LeelawUI'), s); I = Image.new('RGB', (1720, 420+100+30+1000+90+10), '#3a2415'); d = ImageDraw.Draw(I)
    for i, (t, s) in enumerate((('กระท่อมไม้ไผ่', 'เก็บของได้ 40 ช่อง  บ้านหลังแรก'), ('เรือนไทย', 'เก็บของได้ 100 ช่อง  มีคอกสัตว์'), ('เรือนหมู่', 'เก็บของได้ 200 ช่อง  เพื่อนมาเยี่ยมได้'))): x = 10+i*570; I.paste(H_[i], (x, 10)); d.rectangle((x, 430, x+559, 519), fill='#f3ebd9'); label(d, x+16, 434, f'{i+1}. {t}', f(33, 1), '#3a2415'); label(d, x+16, 480, s, f(25), '#6b513a')
    I.paste(H_[3], (10, 530)); d.rectangle((10, 1530, 1709, 1629), fill='#f3ebd9'); label(d, 28, 1536, 'ข้างในบ้าน', f(36, 1), '#3a2415'); label(d, 28, 1584, 'หีบเก็บของ ราวอาวุธ หุ่นใส่ชุดเกราะ ชั้นวางแร่ และเตียงที่เป็นจุดเกิด', f(28), '#6b513a'); I.crop((0, 0, 1720, 1640)).save('house.png')
    u = UI(H_[3].filter(ImageFilter.GaussianBlur(4))); u.box(60, 60, 1480, 780, BG, 236, 18, GO, 2); u.t(100, 78, 'คลังในบ้าน', 40, GO, 1); u.box(1468, 84, 44, 44, RD, 255, 10); u.t(1490, 87, '×', 28, TX, 1, 'c')
    for i, t in enumerate(('ทั้งหมด', 'อาวุธ', 'ชุดเกราะ', 'แร่', 'วัตถุดิบ')): u.box(100+i*170, 146, 158, 50, GO if i == 0 else BG2, 255, 12); u.t(179+i*170, 153, t, 23, INK_ if i == 0 else TX, 1, 'c')
    IT = [('แร่ทองแดง', (200, 116, 58), 88), ('แร่เหล็ก', (160, 118, 96), 64), ('แร่เงิน', (226, 232, 240), 20), ('แร่ทองคำ', (255, 201, 60), 12), ('ทับทิม', (224, 38, 60), 5), ('มรกต', (31, 191, 107), 4), ('เหล็กไหล', (110, 70, 160), 3), ('หนังสัตว์', (156, 104, 66), 31), ('เชือกไหม', (178, 44, 48), 9), ('สมุนไพร', (120, 200, 80), 26), ('เขี้ยวเสือ', (240, 214, 160), 1)]
    for i in range(24):
        x, y = 100+i % 6*142, 214+i//6*150; e = i >= len(IT); u.box(x, y, 130, 138, BG2, 255 if not e else 120, 12)
        if not e: n, c, q = IT[i]; cx, cy = x+65, y+50; k = 30; u.d.polygon([v*Z for v in (cx-k, cy, cx-k*.4, cy-k, cx+k*.7, cy-k*.8, cx+k, cy+k*.1, cx+k*.4, cy+k, cx-k*.6, cy+k*.8)], fill=c); u.d.polygon([v*Z for v in (cx-k*.4, cy-k, cx+k*.7, cy-k*.8, cx+k*.1, cy-k*.1)], fill=tuple(min(255, int(v*1.25)) for v in c)); u.t(cx, y+100, n, 18, TX, 0, 'c'); u.t(x+120, y+4, str(q), 19, GO, 1, 'r')
    u.box(980, 146, 520, 656, (20, 28, 33), 255, 14); u.t(1006, 158, 'กระเป๋าติดตัว', 27, GO, 1); u.t(1480, 164, '9 / 30', 22, DIM, 0, 'r')
    for i in range(16):
        x, y = 1004+i % 4*120, 210+i//4*112; e = i > 8; u.box(x, y, 110, 102, BG2, 255 if not e else 120, 12)
        if not e: n, c, q = IT[(i*3+1) % 11]; cx, cy = x+55, y+52; k = 26; u.d.polygon([v*Z for v in (cx-k, cy, cx-k*.4, cy-k, cx+k*.7, cy-k*.8, cx+k, cy+k*.1, cx+k*.4, cy+k, cx-k*.6, cy+k*.8)], fill=c); u.t(x+102, y+2, str(i*2+1), 18, GO, 1, 'r')
    u.box(1004, 672, 474, 54, GO, 255, 12); u.t(1241, 680, 'เก็บแร่ทั้งหมดเข้าคลัง', 25, INK_, 1, 'c'); u.t(1241, 744, 'ของในคลังใช้ตีดาบที่ร้านช่างได้เลย', 21, DIM, 0, 'c'); u.save('screen_storage.png')
if __name__ == '__main__':
    from multiprocessing import Pool
    a = sys.argv[1:] or ['mini', 'forge', 'house']
    if 'mini' in a:
        U_ = [mg1(), mg2(), mg3(0), mg3(1), mg4(), mg5()]; grid(U_, ('ช่วงที่ 1  ลงเส้น: ลากตามจุดให้ตรง', 'ช่วงที่ 2  จังหวะเข็ม: แตะให้ตรงเสียงกลอง', 'ช่วงที่ 3 สายขาว  ตั้งจิต: ประคองแสงให้นิ่ง', 'ช่วงที่ 3 สายดำ  คุมผี: แตะรัวดันแรงผีกลับ', 'ผลลัพธ์  ทำดีแค่ไหน ยันต์ขลังแค่นั้น', 'หน้าเลือกยันต์  ติดตัว 3 ลายกับท่าใหญ่ 1 ลาย'), 'minigame.png')
    if 'forge' in a or 'house' in a:
        with Pool(6) as p: 'forge' in a and forge(p); 'house' in a and house(p)
