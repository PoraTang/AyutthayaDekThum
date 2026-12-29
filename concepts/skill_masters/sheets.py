"""รวมภาพอาจารย์เป็นแผ่น แผนที่ และหน้าจอใส่สกิล   python sheets.py"""
import sys, os; sys.path.insert(0, os.path.join('..', 'world_models'))
from PIL import Image, ImageDraw, ImageFont, ImageFilter, ImageEnhance
import numpy as np, math
def label(d, x, y, t, f, fill):
    """เหมือนของ k3 แต่ยกวรรณยุกต์หน้าสระอำด้วย (น้ำ ถ้ำ)"""
    out = ''; T = []
    for i, ch in enumerate(t):
        p = t[i-1] if i else ''; am = t[i+1:i+2] == 'ำ'; up = p and p in 'ิีึืั'; tail = p and p in 'ปฝฟ'
        if ch in '่้๊๋' and (up or tail or am): T.append((x+d.textlength(out, f)-(f.size*.16 if tail else 0), y-(f.size*.2 if up or am else f.size*.04), ch))
        else: out += ch
    d.text((x, y), out, font=f, fill=fill); [d.text((a, b), c, font=f, fill=fill) for a, b, c in T]
F = lambda s, b=0: ImageFont.truetype(r'C:\Windows\Fonts\%s.ttf' % ('LeelaUIb' if b else 'LeelawUI'), int(s))
# ชื่ออาจารย์, จุดเรียน, เลเวล, ชื่อด่าน, เงื่อนไขผ่าน, สกิล, ผล, พัก, ตำแหน่งบนแผนที่ (พิกเซลในภาพหน้าจอ), สี
D = [('ครูเสือผา', 'ยอดผาเสือดำ', 6, 'ไต่ผาหลบซุง', 'ไต่ถึงยอดใน 90 วินาที ตกแล้วเริ่มใหม่', 'เสือตะปบ', 'กระโจนไกล ตะปบทุกตัวที่ลงใส่', 8, (1053, 235), 0xE08A2E),
     ('แม่เฒ่าเงา', 'ป่าช้า เฉพาะกลางคืน', 8, 'ห้ามหันหลัง', 'เดินตามโคมจนสุดทาง หันมองผีคือเริ่มใหม่', 'กำบังกาย', 'หายตัว 4 วินาที ตีครั้งแรกแรงสองเท่า', 18, (818, 405), 0x9A5CE0),
     ('ฤๅษีตาไฟ', 'ห้องไฟ ถ้ำลพบุรี', 7, 'ฝ่าช่องไฟ', 'ข้ามให้ถึงแท่น โดนไฟได้ไม่เกิน 2 ครั้ง', 'พ่นเพลิง', 'พ่นไฟไปข้างหน้า ศัตรูไหม้ต่ออีก 4 วินาที', 12, (978, 190), 0xF06A1E),
     ('แม่ย่านาค', 'ใต้น้ำ ถ้ำนาคา', 14, 'ดำเก็บมุก', 'เก็บมุก 3 เม็ดก่อนหมดลม ระวังจระเข้', 'คลื่นนาคา', 'คลื่นซัดศัตรูกระเด็นทั้งแถบ', 14, (1105, 679), 0x2FA6D8),
     ('ครูหมัดเหล็ก', 'ลานเสา แม่น้ำป่าสัก', 5, 'ต่อยบนเสา', 'ชนะครู 3 ยก ตกน้ำคือแพ้ยกนั้น', 'จระเข้ฟาดหาง', 'เตะหมุน โล่แตก ศัตรูมึน 2 วินาที', 9, (1040, 531), 0xD8382E),
     ('พ่อเฒ่าหิน', 'โบราณสถานร้าง', 10, 'จำแผ่นหิน', 'จำลายที่สว่าง แล้วเดินให้ถูกทุกแผ่น', 'กายศิลา', 'ตัวเป็นหิน 5 วินาที โดนตีเบาลงครึ่งหนึ่ง', 20, (1090, 384), 0x7E8A86),
     ('พรานเหยี่ยว', 'สะพานเหว บางสะพาน', 12, 'ยิงเป้าบนสะพาน', 'ยิงโดน 8 จาก 10 เป้า บนสะพานที่แกว่ง', 'เหยี่ยวโฉบ', 'เหยี่ยวโฉบตัวที่เล็ง ตัวนั้นโดนแรงขึ้น 6 วินาที', 15, (753, 693), 0x5E9A3A),
     ('ขุนอัสนี', 'ยอดเขาฟ้าผ่า (เขาใหม่)', 15, 'อยู่ใต้ฟ้าผ่า', 'หลบฟ้าผ่าให้รอด 60 วินาที', 'อัสนีบาต', 'เรียกฟ้าผ่า วิ่งต่อกัน 3 ตัว', 22, (742, 235), 0x3F8AF0)]
C = lambda h: (h >> 16 & 255, h >> 8 & 255, h & 255)
P = lambda k, i: Image.open(f'part_{k}{i+1}.png').convert('RGB')
BR, CR_, RED_, TXT = '#3a2415', '#f3ebd9', '#8c2a1c', '#6b513a'
def sheet(n, idx):
    H = 600+128; I = Image.new('RGB', (400+900+620+40, (H+10)*len(idx)+10), BR); d = ImageDraw.Draw(I)
    for r, i in enumerate(idx):
        a = D[i]; y = 10+r*(H+10); X = 10
        for k, w, t, s in (('t', 400, f'{i+1}. {a[0]}', f'เลเวล {a[2]} ขึ้นไป'), ('l', 900, f'{a[1]}: {a[3]}', a[4]), ('k', 620, f'สกิล {a[5]}', a[6])):
            I.paste(P(k, i), (X, y)); d.rectangle((X, y+600, X+w-1, y+H-1), fill='#f7dc96' if k == 'k' else CR_); label(d, X+18, y+610, t, F(40, 1), BR); label(d, X+18, y+670, s, F(29), RED_ if k == 't' else TXT); X += w+10
    I.save(f'sheet_masters_{n}.png')
S = Image.open('../../build/shots/p_ui_play.png').convert('RGB').crop((3, 6, 1843, 934))
def disc(im, x, y, r, src=None, ring=(243, 246, 247), key='', cd=None, w=3, lock=False):
    """ปุ่มกลม ใส่ภาพท่าในวง"""
    z = 4; R = int(r*z); L = Image.new('RGBA', (2*R+8*z, 2*R+8*z), (0, 0, 0, 0)); d = ImageDraw.Draw(L); o = 4*z; box = (o, o, o+2*R, o+2*R)
    if src is None: d.ellipse(box, fill=(24, 28, 31, 235)); [d.arc(box, a, a+11, fill=(*ring, 200), width=w*z) for a in range(0, 360, 20)]
    else:
        m = Image.new('L', L.size, 0); ImageDraw.Draw(m).ellipse(box, fill=255); t = src.resize((2*R, 2*R), Image.LANCZOS); t = ImageEnhance.Brightness(t.convert('L').convert('RGB')).enhance(.4) if lock else t; q = Image.new('RGBA', L.size); q.paste(t, (o, o)); L.paste(q, (0, 0), m); d = ImageDraw.Draw(L)
        if cd: s = Image.new('RGBA', L.size, (0, 0, 0, 0)); ImageDraw.Draw(s).pieslice(box, -90, -90+360*cd[0], fill=(10, 14, 18, 190)); L = Image.alpha_composite(L, s); d = ImageDraw.Draw(L)
        d.ellipse(box, outline=(*ring, 255), width=w*z)
    L = L.resize((L.width//z, L.height//z), Image.LANCZOS); im.paste(L, (int(x-L.width/2), int(y-L.height/2)), L); d = ImageDraw.Draw(im)
    if cd: f = F(r*.75, 1); d.text((x-d.textlength(cd[1], f)/2, y-r*.55), cd[1], font=f, fill='white', stroke_width=2, stroke_fill='black')
    if key: f = F(r*.5, 1); d.text((x+r*.62, y+r*.36), key, font=f, fill='white', stroke_width=2, stroke_fill='black')
CUT = [(60, 60), (30, 60), (50, 90), (80, 60), (60, 60), (60, 70), (100, 60), (40, 110)]
def icon(i, s=460): x, y = CUT[i]; return P('k', i).crop((x, y, x+s, y+s))
def hud():
    I = Image.new('RGB', (1840, 10+2*(620+76)), BR); d = ImageDraw.Draw(I)
    for r, (t, set_) in enumerate((('เริ่มเกม: ปุ่ม 1 ถึง 4 ว่างหมด ต้องไปเรียนเอง', None), ('เรียนแล้วใส่ครบ 4 ช่อง: สกิล 2 กำลังพัก', (0, 2, 5, 7)))):
        im = S.copy()
        for j, x in enumerate((700, 774, 847, 921)): ImageDraw.Draw(im).ellipse((x-35, 876-35, x+35, 876+35), fill=(60, 56, 54)); disc(im, x, 876, 33, None if set_ is None else icon(set_[j]), key=str(j+1), cd=(.6, '7') if set_ and j == 1 else None, w=2)
        im = im.crop((380, 928-420, 380+1100, 928)).resize((1820, 695), Image.LANCZOS).crop((0, 75, 1820, 695)); y = 10+r*696; I.paste(im, (10, y)); d = ImageDraw.Draw(I); d.rectangle((10, y+620, 1829, y+685), fill=CR_); label(d, 30, y+630, t, F(36, 1), BR)
    I.save('screen_hud.png')
def page():
    Z = 2; bg = ImageEnhance.Brightness(S.resize((3200, 1614)).filter(ImageFilter.GaussianBlur(14))).enhance(.42); I = Image.new('RGB', (3200, 1800)); I.paste(bg.resize((3200, 1800))); d = ImageDraw.Draw(I, 'RGBA'); GO, TX, DIM, BG = (255, 207, 90), (243, 246, 247), (176, 188, 194), (12, 19, 23)
    def box(x, y, w, h, c, a=255, r=12, o=None, ow=2): d.rounded_rectangle([v*Z for v in (x, y, x+w, y+h)], r*Z, fill=(*c, a), outline=o, width=ow*Z if o else 0)
    def t(x, y, s, z, c=TX, b=0, al='l'): f = F(z*Z, b); w = d.textlength(s, f); label(d, x*Z-(w/2 if al == 'c' else w if al == 'r' else 0), y*Z, s, f, c)
    box(60, 36, 1480, 828, BG, 238, 20, GO); t(100, 54, 'สกิลของเรา', 40, GO, 1); t(1420, 70, 'เรียนแล้ว 5 จาก 8', 24, DIM, 0, 'r'); box(1452, 62, 48, 48, (214, 74, 58)); t(1476, 65, '×', 30, TX, 1, 'c')
    got, eq, sel = {0, 2, 4, 5, 1}, [0, 2, 5, None], 4
    box(100, 130, 900, 176, (26, 36, 42), 255, 16); t(124, 142, 'ช่องใส่สกิล ใส่ได้ 4 ท่า', 23, DIM)
    for j, i in enumerate(eq):
        x = 230+j*212; disc(I, x*Z, 222*Z, 42*Z, None if i is None else icon(i), GO if i is not None else (243, 246, 247), str(j+1)); d = ImageDraw.Draw(I, 'RGBA'); t(x, 268, D[i][5] if i is not None else 'ว่าง', 21, TX if i is not None else DIM, 1, 'c')
    for i, a in enumerate(D):
        x, y = 100+i % 4*228, 326+i//4*260; on = i in got; box(x, y, 216, 248, (42, 52, 58) if i != sel else (78, 66, 36), 255, 14, GO if i == sel else None, 3); disc(I, (x+108)*Z, (y+86)*Z, 68*Z, icon(i), C(a[9]) if on else (90, 98, 104), lock=not on); d = ImageDraw.Draw(I, 'RGBA')
        if not on: X, Y = x+108, y+86; d.arc([(X-13)*Z, (Y-30)*Z, (X+13)*Z, (Y+2)*Z], 180, 360, fill=TX, width=6*Z); box(X-20, Y-12, 40, 32, TX, 255, 6); box(X-3, Y-3, 6, 14, BG, 255, 3)
        t(x+108, y+164, a[5], 25, TX if on else DIM, 1, 'c'); s = ('ใส่ช่อง %d อยู่' % (eq.index(i)+1) if i in eq else 'เรียนแล้ว') if on else a[1].split(' เฉ')[0].split(' (')[0]; t(x+108, y+204, s, 18, (120, 214, 130) if i in eq else DIM if on else GO, 0, 'c')
    a = D[sel]; box(1024, 130, 476, 704, (26, 36, 42), 255, 16); im = P('k', sel).crop((0, 60, 620, 460)).resize((444*Z, 286*Z), Image.LANCZOS); m = Image.new('L', im.size, 0); ImageDraw.Draw(m).rounded_rectangle((0, 0, *im.size), 12*Z, fill=255); I.paste(im, (1040*Z, 146*Z), m); d = ImageDraw.Draw(I, 'RGBA')
    t(1048, 446, a[5], 38, GO, 1); t(1048, 506, 'เรียนจาก '+a[0], 22, DIM); t(1048, 552, 'เตะหมุน โล่แตก', 26); t(1048, 590, 'ศัตรูมึน 2 วินาที', 26); t(1048, 638, f'พัก {a[7]} วินาที', 22, DIM); t(1048, 690, 'ใส่ช่องไหน', 22, DIM)
    for j in range(4): on = eq[j] is None; box(1048+j*108, 732, 96, 78, GO if on else (54, 66, 74), 255, 14); t(1096+j*108, 744, str(j+1), 36, (26, 20, 8) if on else TX, 1, 'c')
    I.resize((1600, 900), Image.LANCZOS).save('screen_skills.png')
def map_():
    a = np.asarray(Image.open('../../build/shots/p_ui_map.png').convert('RGB').crop((680, 140, 1166, 799))).copy(); v = a.astype(int); mx, mn = v.max(2), v.min(2)
    sat = mx-mn; bad = ((mn > 205) | (mx < 100) | (sat < 40)).astype('uint8'); bad[0:26, 454:] = 1; bad[352:374, 262:276] = 1     # ตัวหนังสือขาวขอบดำ และหมุดผู้เล่น
    q = Image.fromarray(bad*255); near, far = np.asarray(q.filter(ImageFilter.MaxFilter(3))) > 0, np.asarray(q.filter(ImageFilter.MaxFilter(5))) > 0; bad = far.copy(); bad[205:480, 195:360] = near[205:480, 195:360]; bad[480:, 135:290] = near[480:, 135:290]
    while bad.any():        # เติมรอยตัวหนังสือด้วยสีของจุดข้าง ๆ
        b0 = bad.copy(); a0 = a.copy()
        for dy, dx in ((0, 1), (0, -1), (1, 0), (-1, 0)):
            n = np.roll(b0, (dy, dx), (0, 1)); g = bad & ~n; a[g] = np.roll(a0, (dy, dx), (0, 1))[g]; bad = bad & ~g
    a = np.asarray(Image.fromarray(a).filter(ImageFilter.MedianFilter(5)))
    k = 2.6; im = Image.fromarray(a).resize((int(486*k), int(659*k)), Image.BICUBIC).filter(ImageFilter.GaussianBlur(1)); W, H = im.size
    I = Image.new('RGB', (W+740, H+20), BR); I.paste(im, (10, 10)); d = ImageDraw.Draw(I); q = lambda p: (10+(p[0]-680)*k, 10+(p[1]-140)*k)
    x, y = q(D[7][8]); [d.ellipse((x-s*1.2, y-s, x+s*1.2, y+s), fill=c) for s, c in ((92, (134, 142, 88)), (70, (120, 118, 88)), (46, (104, 98, 86)))]
    for t, p in (('พระราชวัง', (951, 397)), ('ตลาด', (950, 495)), ('ค่ายพม่า', (780, 504)), ('ค่ายลาว', (1000, 262)), ('ค่ายขเมร', (1108, 331)), ('หมู่บ้านญี่ปุ่น', (868, 616)), ('หมู่บ้านโปรตุเกส', (976, 663)), ('ป้อมเพชร', (968, 600))):
        x, y = q(p); f = F(24, 1); w = d.textlength(t, f); d.rounded_rectangle((x-w/2-10, y-20, x+w/2+10, y+18), 8, fill='#4a3a28'); label(d, x-w/2, y-18, t, f, '#e9dcc0')
    d.rectangle((W+20, 10, W+729, H+9), fill=CR_); label(d, W+44, 22, 'จุดเรียนสกิล 8 จุด', F(46, 1), BR)
    for i, a in enumerate(D):
        x, y = q(a[8]); im2 = P('t', i).crop((70, 70, 330, 330)); disc(I, x, y, 56, im2, C(a[9]), w=5); d = ImageDraw.Draw(I); d.ellipse((x-68, y-66, x-24, y-22), fill='#8c2a1c', outline='white', width=3); f = F(28, 1); d.text((x-46-d.textlength(str(i+1), f)/2, y-64), str(i+1), font=f, fill='white')
        Y = 104+i*198; disc(I, W+112, Y+88, 66, im2, C(a[9]), w=5); d = ImageDraw.Draw(I); label(d, W+200, Y+12, f'{i+1}. {a[0]}', F(36, 1), BR); label(d, W+200, Y+62, a[1], F(27), RED_); label(d, W+200, Y+100, f'เลเวล {a[2]} ขึ้นไป', F(27), TXT); label(d, W+200, Y+138, f'สอน {a[5]}', F(27, 1), TXT)
    I.save('map_masters.png')
if __name__ == '__main__':
    sheet(1, range(4)); sheet(2, range(4, 8)); hud(); page(); map_()
