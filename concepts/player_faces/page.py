"""แผ่นชิ้นส่วนหน้า และหน้าจอแต่งตัวพร้อมแท็บหน้าตา   python page.py   (ต้องรัน faces.py ก่อน)"""
from faces import *
EN = [('oval', 'ตากลมเดิม'), ('round', 'ตากลมโต'), ('soft', 'ตาอ่อนโยน'), ('sharp', 'ตาคม'), ('mono', 'ตาชั้นเดียว'), ('fierce', 'ตาดุ'), ('sleepy', 'ตาง่วง'), ('doe', 'ตาหวาน'), ('fox', 'ตาจิ้งจอก'), ('shut', 'ตายิ้ม')]
BN = [('soft', 'คิ้วธรรมดา'), ('thick', 'คิ้วเข้ม'), ('straight', 'คิ้วตรง'), ('arch', 'คิ้วโก่ง'), ('angry', 'คิ้วขมวด'), ('up', 'คิ้วเลิก'), ('sad', 'คิ้วตก'), ('cut', 'คิ้วบาก')]
MN = [('smile', 'ยิ้ม'), ('smirk', 'ยิ้มมุมปาก'), ('small', 'ยิ้มเล็ก'), ('cat', 'ปากแมว'), ('laugh', 'หัวเราะ'), ('fang', 'ยิ้มเขี้ยว'), ('flat', 'ปากตรง'), ('frown', 'ปากคว่ำ'), ('grit', 'กัดฟัน'), ('lips', 'ปากอิ่ม')]
KN = [('blush', 'แก้มแดง'), ('freck', 'กระ'), ('mole', 'ไฝเสน่ห์'), ('scar', 'แผลที่ตา'), ('war', 'ลายออกศึก'), ('powder', 'ดินสอพอง'), ('bless', 'แป้งเจิม'), ('yant', 'ยันต์หน้าผาก')]
IC = [(DB, 'ดำ'), (BR, 'น้ำตาล'), (AM, 'อำพัน'), (GN, 'เขียว'), (BL, 'ฟ้า'), (GY, 'เทา'), (VT, 'ม่วง'), (RD, 'แดง')]
SKN = 0xE0B07E
def crop(I, x0, x1, y0, y1, w):
    a = lambda v: int((v/R_+1)/2*N_); bg = Image.new('RGB', I.size, hx(SKN)); bg.paste(I, (0, 0), I); c = bg.crop((a(x0), a(-y1), a(x1), a(-y0))); return c.resize((w, int(w*c.height/c.width)), Image.LANCZOS)
def pieces():
    W = 2000; rows = []
    big = (-.44, .44, -.05, .37); rows += [('ตา 10 แบบ', [(crop(tex(e, None, None, None, [], BR, SKN), -.4, .4, -.07, .25, 370), n) for e, n in EN], 5)]
    rows += [('คิ้ว 8 แบบ', [(crop(tex('soft', b, None, None, [], DB, SKN), -.42, .42, -.03, .43, 466), n) for b, n in BN], 4), ('ปาก 10 แบบ', [(crop(tex(None, None, m, None, [], DB, SKN), -.24, .24, -.4, -.16, 370), n) for m, n in MN], 5)]
    rows += [('ลายบนหน้า 8 แบบ', [(crop(tex('soft', 'soft', 'small', 0, [k], DB, SKN), -.56, .56, -.36, .56, 466), n) for k, n in KN], 4)]
    H = 40+sum(80+math.ceil(len(q)/c)*(q[0][0].height+66)+16 for _, q, c in rows)+210; S = Image.new('RGB', (W, H), '#16191c'); d = ImageDraw.Draw(S); y = 26
    for t, q, c in rows:
        label(d, 30, y, t, F(44), '#ffcf5a'); y += 80; w, h = q[0][0].size
        for i, (im, n) in enumerate(q):
            x = 30+i % c*(w+22); Y = y+i//c*(h+66); m = Image.new('L', (w, h)); ImageDraw.Draw(m).rounded_rectangle((0, 0, w-1, h-1), 18, fill=255); S.paste(im, (x, Y), m); label(d, x+8, Y+h+6, n, F(30), '#ffffff')
        y += math.ceil(len(q)/c)*(h+66)+16
    label(d, 30, y, 'สีตา', F(44), '#ffcf5a')
    for i, (c, n) in enumerate(IC): x = 30+i*243; d.ellipse((x, y+84, x+70, y+154), fill=hx(c), outline='#ffffff', width=4); d.ellipse((x+23, y+107, x+47, y+131), fill='#120a08'); label(d, x+86, y+94, n, F(32), '#ffffff')
    S.save('sheet_parts.png')
def screen():
    I = Image.open('../../build/shots/p_dress_beard.png').convert('RGB').crop((4, 7, 1845, 934)); a = np.asarray(I, np.float32).copy(); ox, oy = 4, 7
    # ลบหน้าเดิมออกแล้วแปะหน้าใหม่บนหัวจริงในเกม
    x0, x1, y0, y1 = 545-ox, 672-ox, 384-oy, 552-oy; z = a[y0:y1, x0:x1].copy(); n = x1-x0; u = np.linspace(0, 1, n)[None, :, None]; L_0 = a[y0:y1, x0-14:x0-4].mean(1)[:, None]; R_0 = a[y0:y1, x1+4:x1+14].mean(1)[:, None]; base = L_0*(1-u)+R_0*u; k = np.exp(-((u-.5)/.3)**2)*np.array([8, 7, 5]); base += k; dk = (z.sum(2) < base.sum(2)-45).astype(np.uint8)*255
    m = Image.fromarray(dk).filter(ImageFilter.MaxFilter(13)).filter(ImageFilter.GaussianBlur(4)); m = np.asarray(m, np.float32)[..., None]/255; a[y0:y1, x0:x1] = z*(1-m)+base*m
    I = Image.fromarray(a.clip(0, 255).astype(np.uint8)); sc = 205; T = tex('sharp', 'thick', 'smirk', 1, [], DB, 0xD9A66C); w = int(2*R_*sc*.96); T = T.resize((w, int(2*R_*sc)), Image.LANCZOS); I.paste(T, (607-ox-w//2, 447-oy-T.height//2), T)
    d = ImageDraw.Draw(I); X, Y = 1201-ox, 135-oy; d.rectangle((X-6, 128-oy, 1816-ox, 664-oy), fill='#0d1417'); g = '#ffcf5a'
    for x, t in zip((1206, 1282, 1366, 1440, 1510, 1568, 1642, 1716), ('รูปร่าง', 'หน้าตา', 'ทรงผม', 'หนวด', 'เสื้อ', 'ผ้านุ่ง', 'คาดเอว', 'เครื่องประดับ')): label(d, x-ox, 143-oy, t, F(17), g if t == 'หน้าตา' else '#a9b3b6')
    d.line((X, 175-oy, 1813-ox, 175-oy), fill='#8a7434', width=2); d.rounded_rectangle((1282-ox, 171-oy, 1334-ox, 176-oy), 2, fill=g)
    for i, t in enumerate(('ทั้งหน้า', 'ตา', 'คิ้ว', 'ปาก', 'ลายหน้า')): x = X+i*124; d.rounded_rectangle((x, 188-oy, x+114, 224-oy), 9, fill=g if i == 0 else '#28333a'); q = F(16); label(d, x+57-d.textlength(t, q)/2, 194-oy, t, q, '#0d1417' if i == 0 else '#ffffff')
    for i in range(8):
        x, y = X+i % 4*151, 236-oy+i//4*214; s = i == 1; d.rounded_rectangle((x, y, x+142, y+204), 10, fill='#5b6c76' if s else '#28333a', outline=g if s else None, width=3); p = Image.open('part_%d.png' % (i+1)); b = Image.new('RGB', p.size, '#7a4f34'); b.paste(p, (0, 0), p); b = b.crop((40, 40, 440, 480)).resize((132, 145), Image.LANCZOS); I.paste(b, (x+5, y+5)); q = F(15); t = L_[i][0]; label(d, x+71-d.textlength(t, q)/2, y+164, t, q, '#ffffff')
        if s: d.ellipse((x+108, y+8, x+134, y+34), fill=g); d.line([(x+115, y+21), (x+120, y+27), (x+128, y+15)], fill='#0d1417', width=3)
    d.rounded_rectangle((1806-ox, 236-oy, 1813-ox, 450-oy), 3, fill='#8a7434')
    d.rectangle((X-6, 666-oy, 1816-ox, 834-oy), fill='#0d1417'); d.rounded_rectangle((X, 672-oy, X+120, 708-oy), 9, fill='#5b6c76'); label(d, X+42, 678-oy, 'สีตา', F(16), '#ffffff'); d.rounded_rectangle((X+130, 672-oy, X+250, 708-oy), 9, fill='#28333a'); label(d, X+170, 678-oy, 'สีคิ้ว', F(16), '#ffffff')
    for i, (c, _) in enumerate(IC): x = X+4+i*76; d.ellipse((x, 736-oy, x+52, 788-oy), fill=hx(c), outline=g if i == 0 else '#6b777c', width=5 if i == 0 else 2)
    I.save('screen_face.png')
if __name__ == '__main__': pieces(); screen()
