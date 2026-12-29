"""หน้าแต่งตัว แท็บทรงผม แบบปรับใหม่ (ภาพเท่านั้น)"""
from hair import *
from PIL import ImageFilter
from multiprocessing import Pool
W, H = 1760, 960; BG = (12, 19, 23); GO = '#ffcf5a'
def rr(S, box, r, fill, out=None, w=2):
    o = Image.new('RGBA', S.size); ImageDraw.Draw(o).rounded_rectangle(box, r, fill=fill, outline=out, width=w); S.alpha_composite(o)
def ctext(d, cx, y, t, f, c): label(d, cx-f.getlength(t)/2, y, t, f, c)
if __name__ == '__main__':
    pick = 6; J = [((L[pick][2], L[pick][3]), dict(yaw=-24, W=1100, H=900, ss=2, fov=3.7, aim=(0, .1, 0)))]+[((f, c), dict(yaw=-28, W=200, H=200, ss=3, fov=2.9, aim=(0, .3, 0), hc=(0x3A2820, 0x7A5440))) for _, _, f, c, _ in L]
    J += [((L[pick][2], L[pick][3]), dict(yaw=y, W=150, H=150, ss=3, fov=3.0, aim=(0, .3, 0))) for y in (0, -90, 180)]
    with Pool(4) as p: R = [q[0] for q in p.map(job, J, 1)]
    S = Image.open(D+'/../look/look_gold.png').convert('RGB').resize((W, 990)).crop((0, 0, W, H)).filter(ImageFilter.GaussianBlur(9)).convert('RGBA'); S.alpha_composite(Image.new('RGBA', S.size, (40, 22, 10, 60))); S.alpha_composite(R[0], (0, 60)); d = ImageDraw.Draw(S)
    for i, t in enumerate(('หน้า', 'ข้าง', 'หลัง')): x, y = 26, 200+i*172; rr(S, (x, y, x+140, y+160), 14, BG+(200,), (255, 207, 90, 255) if i == 0 else (255, 255, 255, 120), 2); S.alpha_composite(R[13+i].resize((124, 124)), (x+8, y+4)); ctext(ImageDraw.Draw(S), x+70, y+126, t, F(20), '#f3f6f7')
    rr(S, (330, 888, 700, 936), 22, BG+(200,)); ctext(ImageDraw.Draw(S), 515, 896, 'ลากเพื่อหมุน เลื่อนเพื่อซูม', F(22, 0), '#f3f6f7')
    X, Y, PW = 1000, 20, 740; rr(S, (X, Y, X+PW, H-20), 18, BG+(236,), (255, 255, 255, 150)); d = ImageDraw.Draw(S); label(d, X+24, Y+12, 'แต่งตัวก่อนเข้ากรุง', F(34), GO); x = X+24
    for t in ('รูปร่าง', 'ทรงผม', 'หนวด', 'เสื้อ', 'ผ้านุ่ง', 'คาดเอว', 'เครื่องประดับ'):
        f = F(21); label(d, x, Y+68, t, f, GO if t == 'ทรงผม' else '#b0bcc2'); q = f.getlength(t); d.rectangle((x, Y+104, x+q, Y+107), fill=GO) if t == 'ทรงผม' else None; x += q+28
    x = X+24
    for i, t in enumerate(('ทั้งหมด 36', 'โบราณ', 'มวย', 'เปีย', 'ยาว', 'สั้น', 'รบ')): f = F(19); q = f.getlength(t)+32; rr(S, (x, Y+122, x+q, Y+158), 18, (255, 207, 90, 255) if i == 0 else (42, 52, 58, 255)); label(ImageDraw.Draw(S), x+16, Y+125, t, f, '#1a1408' if i == 0 else '#f3f6f7'); x += q+9
    assert x < X+PW-10, x
    for i, (n, *_) in enumerate(L):
        cw, ch = 166, 172; x, y = X+22+i % 4*(cw+10), Y+174+i//4*(ch+10); on = i == pick; rr(S, (x, y, x+cw, y+ch), 12, (62, 50, 30, 255) if on else (30, 39, 45, 255)); g = Image.linear_gradient('L').resize((cw-12, 126)); th = Image.composite(Image.new('RGB', g.size, '#5c4030'), Image.new('RGB', g.size, '#c2976c'), g).convert('RGBA'); im = R[1+i].resize((150, 150), Image.LANCZOS); th.alpha_composite(im.crop((0, 0, 150, 126)), (2, 0)); m = Image.new('L', g.size); ImageDraw.Draw(m).rounded_rectangle((0, 0, cw-13, 125), 9, fill=255); S.paste(th, (x+6, y+6), m)
        rr(S, (x, y, x+cw, y+ch), 12, None, (255, 207, 90, 255), 4) if on else None; d = ImageDraw.Draw(S); f = F(19); assert f.getlength(n) < cw-6, n; ctext(d, x+cw/2, y+134, n, f, GO if on else '#f3f6f7'); d.rounded_rectangle((x+10, y+10, x+56, y+32), 10, fill='#c8321e'); ctext(d, x+33, y+9, 'ใหม่', F(14), 'white')
    y = Y+174+3*182+4; label(d, X+24, y, 'สีผม', F(20), GO); label(d, X+110, y, 'สีไฮไลต์', F(20), '#b0bcc2'); label(d, X+PW-120, y, 'ผสมสีเอง', F(20), '#f3f6f7'); C = '241B17 33211A 573524 7D4E2D A8743C D2A35A EAD7A4 F4F1EA A7A49F 5F6066 8C2A1E C4502A E98A3A E3719B 8A4BB8 3D4FB0 2F8FC4'.split()
    for i, c in enumerate(C): cx = X+42+i*41; d.ellipse((cx-16, y+36, cx+16, y+68), fill='#'+c, outline=GO if i == 0 else '#6d7a80', width=4 if i == 0 else 1)
    y += 82; rr(S, (X+22, y, X+202, y+56), 12, (42, 52, 58, 255)); ctext(ImageDraw.Draw(S), X+112, y+9, 'สุ่มทรงผม', F(23), '#f3f6f7'); rr(S, (X+214, y, X+PW-22, y+56), 12, (255, 207, 90, 255)); ctext(ImageDraw.Draw(S), X+466, y+7, 'เข้าสู่กรุงศรีอยุธยา', F(26), '#1a1408'); assert y+56 < H-24, y
    S.convert('RGB').save(D+'/hair_page.png')
