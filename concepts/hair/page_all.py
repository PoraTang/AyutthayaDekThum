"""หน้าแต่งตัว แท็บทรงผม รวม 66 ทรง (ภาพเท่านั้น) -> hair_page_all.png"""
from all import *; from page import rr, ctext, W, H, BG, GO; from PIL import ImageFilter
from multiprocessing import Pool
PICK = 26; SHOW = [26, 34, 39, 13, 17, 28, 20, 29, 45, 50, 8, 12, 47, 57, 3, 36]
if __name__ == '__main__':
    kw = dict(W=220, H=220, ss=2, fov=3.1, aim=(0, .25, 0), yaw=-26); o, b, m = jobs(**kw); A = {43+i: j for i, j in enumerate(o)} | {1+i: j for i, j in enumerate(b+m)}; nm = {n: t for _, l in SEC() for n, t in l}
    big = lambda **k: A[PICK][:4]+(k,); J = [big(yaw=-24, W=1100, H=900, ss=2, fov=3.7, aim=(0, .1, 0))]+[big(yaw=y, W=150, H=150, ss=3, fov=3.0, aim=(0, .3, 0)) for y in (0, -90, 180)]+[A[n] for n in SHOW]
    with Pool(8) as p: R = p.map(one, J, 1)
    S = Image.open(D+'/../look/look_gold.png').convert('RGB').resize((W, 990)).crop((0, 0, W, H)).filter(ImageFilter.GaussianBlur(9)).convert('RGBA'); S.alpha_composite(Image.new('RGBA', S.size, (40, 22, 10, 60))); S.alpha_composite(R[0], (0, 60))
    for i, t in enumerate(('หน้า', 'ข้าง', 'หลัง')): x, y = 26, 200+i*172; rr(S, (x, y, x+140, y+160), 14, BG+(200,), (255, 207, 90, 255) if i == 0 else (255, 255, 255, 120), 2); S.alpha_composite(R[1+i].resize((124, 124)), (x+8, y+4)); ctext(ImageDraw.Draw(S), x+70, y+126, t, F(20), '#f3f6f7')
    rr(S, (330, 888, 700, 936), 22, BG+(200,)); ctext(ImageDraw.Draw(S), 515, 896, 'ลากเพื่อหมุน เลื่อนเพื่อซูม', F(22, 0), '#f3f6f7')
    X, Y, PW = 1000, 20, 740; rr(S, (X, Y, X+PW, H-20), 18, BG+(236,), (255, 255, 255, 150)); d = ImageDraw.Draw(S); label(d, X+24, Y+12, 'แต่งตัวก่อนเข้ากรุง', F(34), GO); x = X+24
    for t in ('รูปร่าง', 'ทรงผม', 'หนวด', 'เสื้อ', 'ผ้านุ่ง', 'คาดเอว', 'เครื่องประดับ'):
        f = F(21); label(d, x, Y+68, t, f, GO if t == 'ทรงผม' else '#b0bcc2'); q = f.getlength(t); d.rectangle((x, Y+104, x+q, Y+107), fill=GO) if t == 'ทรงผม' else None; x += q+28
    x = X+24
    for i, t in enumerate(('ทั้งหมด 66', 'ทันสมัย', 'ไทย', 'ผู้ชาย', 'ยาว', 'มวย/เปีย', 'โพก')): f = F(18); q = f.getlength(t)+28; rr(S, (x, Y+122, x+q, Y+158), 18, (255, 207, 90, 255) if i == 0 else (42, 52, 58, 255)); label(ImageDraw.Draw(S), x+14, Y+126, t, f, '#1a1408' if i == 0 else '#f3f6f7'); x += q+8
    assert x < X+PW-10, x
    cw, ch = 163, 130
    for i, n in enumerate(SHOW):
        x, y = X+22+i % 4*(cw+9), Y+172+i//4*(ch+8); on = n == PICK; rr(S, (x, y, x+cw, y+ch), 12, (62, 50, 30, 255) if on else (30, 39, 45, 255)); g = Image.linear_gradient('L').resize((cw-10, 94)); th = Image.composite(Image.new('RGB', g.size, '#5c4a3c'), Image.new('RGB', g.size, '#a89480'), g).convert('RGBA'); im = R[4+i].resize((124, 124), Image.LANCZOS); th.alpha_composite(im.crop((0, 12, 124, 106)), (15, 0)); m_ = Image.new('L', g.size); ImageDraw.Draw(m_).rounded_rectangle((0, 0, cw-11, 93), 9, fill=255); S.paste(th, (x+5, y+5), m_)
        rr(S, (x, y, x+cw, y+ch), 12, None, (255, 207, 90, 255), 4) if on else None; d = ImageDraw.Draw(S); s = 18
        while F(s).getlength(nm[n]) > cw-12: s -= 1
        ctext(d, x+cw/2, y+101, nm[n], F(s), GO if on else '#f3f6f7')
        if n < 43: d.rounded_rectangle((x+9, y+9, x+53, y+30), 10, fill='#c8321e'); ctext(d, x+31, y+8, 'ใหม่', F(14), 'white')
    y0 = Y+172; y = y0+4*(ch+8); d.rounded_rectangle((X+PW-20, y0, X+PW-12, y-8), 4, fill='#2a343a'); d.rounded_rectangle((X+PW-20, y0, X+PW-12, y0+130), 4, fill=GO)
    y += 2; label(d, X+24, y, 'สีโคน', F(20), GO); label(d, X+110, y, 'สีปลาย', F(20), '#b0bcc2'); label(d, X+PW-120, y, 'ผสมสีเอง', F(20), '#f3f6f7'); C = '241B17 33211A 573524 7D4E2D A8743C D2A35A EAD7A4 F4F1EA A7A49F 5F6066 8C2A1E C4502A E98A3A E3719B 8A4BB8 3D4FB0 2F8FC4'.split()
    for i, c in enumerate(C): cx = X+42+i*41; d.ellipse((cx-16, y+36, cx+16, y+68), fill='#'+c, outline=GO if i == 0 else '#6d7a80', width=4 if i == 0 else 1)
    y += 84; rr(S, (X+22, y, X+202, y+56), 12, (42, 52, 58, 255)); ctext(ImageDraw.Draw(S), X+112, y+9, 'สุ่มทรงผม', F(23), '#f3f6f7'); rr(S, (X+214, y, X+PW-22, y+56), 12, (255, 207, 90, 255)); ctext(ImageDraw.Draw(S), X+466, y+7, 'เข้าสู่กรุงศรีอยุธยา', F(26), '#1a1408'); assert y+56 < H-24, y
    S.convert('RGB').save(D+'/hair_page_all.png')
