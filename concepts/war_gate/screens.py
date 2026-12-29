"""ภาพตัวอย่างหน้าจอรวมทีมและหน้าจอตอนรบ (วาดเฉย ๆ ยังไม่ใช่ UI ในเกม)"""
from war import *
from PIL import ImageEnhance
Z = 2; BG, BG2, GO, TX, DIM, RD, GN, INK_ = (12, 19, 23), (42, 52, 58), (255, 207, 90), (243, 246, 247), (176, 188, 194), (214, 74, 58), (88, 190, 104), (26, 20, 8)
F = lambda s, b=0: ImageFont.truetype(r'C:\Windows\Fonts\%s.ttf' % ('LeelaUIb' if b else 'LeelawUI'), int(s*Z))
class UI:
    def __init__(s, bg): s.I = bg.convert('RGB').resize((1600*Z, 900*Z), Image.LANCZOS); s.d = ImageDraw.Draw(s.I, 'RGBA')
    def box(s, x, y, w, h, c, a=255, r=10, o=None, ow=2): s.d.rounded_rectangle([v*Z for v in (x, y, x+w, y+h)], r*Z, fill=(*c, a), outline=o, width=ow*Z if o else 0)
    def t(s, x, y, t, size, c=TX, b=0, al='l'):
        f = F(size, b); w = s.d.textlength(t, f); label(s.d, x*Z-(w/2 if al == 'c' else w if al == 'r' else 0), y*Z, t, f, c)
    def pic(s, im, x, y, w, h, r=8):
        k = max(w*Z/im.width, h*Z/im.height); im = im.resize((round(im.width*k), round(im.height*k)), Image.LANCZOS); L, T = (im.width-w*Z)//2, (im.height-h*Z)//2; im = im.crop((L, T, L+w*Z, T+h*Z)); M_ = Image.new('L', im.size, 0); ImageDraw.Draw(M_).rounded_rectangle((0, 0, w*Z-1, h*Z-1), r*Z, fill=255); s.I.paste(im, (x*Z, y*Z), M_)
    def bar(s, x, y, w, h, v, c): s.box(x, y, w, h, (20, 26, 30), 235, h/2, (0, 0, 0)); s.box(x+2, y+2, max(h, (w-4)*v), h-4, c, 255, h/2-2)
    def save(s, n): s.I.resize((1600, 900), Image.LANCZOS).save(n)
def shot(n, i): im = Image.open(f'{n}_{i}.png').convert('RGB'); return im.crop((0, 0, im.width, im.height-94))
def face(i): m = HERO[i](); return render(m, 300, 300, 160 if False else -22, 6, 2, .97)
def lobby(P):
    bg = ImageEnhance.Brightness(shot('gate', 1).resize((1600, 1306)).crop((0, 230, 1600, 1130)).filter(ImageFilter.GaussianBlur(5))).enhance(.5); u = UI(bg)
    u.box(90, 50, 1420, 800, BG, 235, 18, GO, 2); u.t(130, 70, 'ประตูชัยศึก', 40, GO, 1); u.t(1410, 86, 'รหัสทีม 4821', 22, DIM, 0, 'r'); u.box(1438, 74, 44, 44, RD, 255, 10); u.t(1460, 77, '×', 28, TX, 1, 'c')
    N = [('ตีค่ายผาเสือดำ', 5), ('ป้องกันกรุงศรีฯ', 10), ('คืนผีแตกกรุ', 11), ('ศึกยุทธหัตถี', 13), ('บุกบัลลังก์นาคา', 15)]
    for i, (t, lv) in enumerate(N):
        y = 144+i*136; on = i == 1; u.box(130, y, 430, 124, BG2 if not on else (74, 62, 34), 255, 12, GO if on else None, 3); u.pic(shot('battle', i+1), 140, y+10, 160, 104); u.t(316, y+22, t, 24, GO if on else TX, 1); u.t(316, y+64, f'แนะนำเลเวล {lv}', 20, DIM)
    X = 590; u.pic(shot('battle', 2), X, 144, 880, 270, 12); u.box(X, 344, 880, 70, BG, 200, 0); u.t(X+20, 354, 'กันประตูเมือง 10 ระลอก แล้วปราบแม่ทัพอังวะ', 27, TX, 1)
    for i, (t, on) in enumerate((('ไพร่พล', 0), ('ขุนศึก', 1), ('มหาศึก', 0))): x = X+i*300; u.box(x, 432, 280, 58, GO if on else BG2, 255, 12); u.t(x+140, 441, t, 26, INK_ if on else TX, 1, 'c')
    for i in range(4):
        x = X+i*224; u.box(x, 510, 208, 214, BG2, 255, 12, (*GN, 255) if i < 3 else (*DIM, 90), 2)
        if i < 3: u.pic(P[i], x+34, 520, 140, 122); u.t(x+104, 646, ('ผู้เล่น 1 (หัวหน้า)', 'ผู้เล่น 2', 'ผู้เล่น 3')[i], 19, TX, 1, 'c'); u.t(x+104, 682, 'พร้อมแล้ว', 19, GN, 1, 'c')
        else: u.t(x+104, 548, '+', 60, DIM, 0, 'c'); u.t(x+104, 658, 'ชวนเพื่อน', 21, DIM, 1, 'c')
    u.t(X, 752, 'รางวัล', 22, GO, 1); u.t(X, 786, 'เงิน ค่าประสบการณ์ ตราศึก 6 อัน', 21, DIM); u.box(X+580, 744, 300, 78, GO, 255, 14); u.t(X+730, 757, 'เริ่มศึก', 34, INK_, 1, 'c'); u.save('screen_team.png')
def fight(P):
    u = UI(shot('battle', 2).resize((1600, 954)).crop((0, 30, 1600, 930)))
    u.box(500, 22, 600, 104, BG, 215, 14); u.t(800, 28, 'แม่ทัพอังวะ', 27, GO, 1, 'c'); u.bar(524, 74, 552, 26, .46, RD); u.t(800, 100, 'เดือดแล้ว ตีแรงขึ้น', 16, (255, 170, 120), 0, 'c')
    for i in range(4):
        y = 24+i*92; dn = i == 2; u.box(24, y, 300, 82, BG, 215, 12, (*RD, 255) if dn else None, 2); u.pic(P[i], 32, y+8, 66, 66); u.t(110, y+8, f'ผู้เล่น {i+1}', 20, TX, 1); u.bar(110, y+46, 200, 20, (.86, .62, .01, .38)[i], GN if i != 2 else (90, 40, 36)); 
        if dn: u.t(310, y+10, 'ช่วยด่วน 14 วิ', 18, (255, 140, 120), 1, 'r')
    u.box(1276, 24, 300, 158, BG, 215, 12); u.t(1294, 32, 'ระลอก 10 จาก 10', 23, GO, 1); u.t(1294, 72, 'ประตูเมือง', 19, DIM); u.bar(1294, 102, 264, 20, .71, (226, 160, 66)); u.t(1294, 138, 'ชีวิตทีมเหลือ 2', 20, TX, 1)
    u.box(560, 790, 480, 76, BG, 225, 14, GO, 2); u.box(576, 804, 48, 48, GO, 255, 10); u.t(600, 808, 'E', 27, INK_, 1, 'c'); u.t(644, 807, 'กดค้างเพื่อช่วยผู้เล่น 3', 25, TX, 1); u.save('screen_fight.png')
if __name__ == '__main__':
    P = [face(i) for i in range(4)]; lobby(P); fight(P)
    ims = [render(g[2](), 480, 400, 156, 14, 1, .97) for g in G]; I = Image.new('RGB', (1920, 400)); [I.paste(im, (i*480, 0)) for i, im in enumerate(ims)]; I.save('test_back.png')
