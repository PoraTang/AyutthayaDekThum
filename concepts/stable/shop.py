"""ตัวอย่างหน้าซื้อม้ากับนายม้า (ภาพให้ดู ยังไม่ใช่ UI ในเกม)  ราคาเป็นข้อเสนอ"""
from stable import *
os.chdir(os.path.dirname(os.path.abspath(__file__)))
from screens import *
from stable import _brown, _war
def hs(fn): return lambda: [(k, c+V(0, .45, 0), s, R, col) for k, c, s, R, col in fn()]
# ชื่อ, โมเดล, ราคา, เงื่อนไข
H_ = [('ม้าบ้าน', _brown, 0, 'ตัวแรกฟรี'), ('ม้าแกลบ', bh.b13, 250, ''), ('ม้าบรรทุก', bh.b9, 400, ''), ('ม้าด่าง', bh.b7, 600, ''), ('ม้าขาวอานหนัง', bh.b3, 800, ''), ('ม้าทองชาวบ้าน', bh.b6, 1000, ''), ('ม้าสีหมอก', bh.b5, 1500, 'เลเวล 5'), ('ม้าศึก', _war, 2500, 'เลเวล 8'), ('ม้าขุนนาง', bh.b4, 3500, 'เลเวล 10'),
      ('ม้าซามูไร', bh.b10, -1, 'เควสหมู่บ้านญี่ปุ่น'), ('ม้าหมอผี', bh.b11, -1, 'เควสสยบผีหลวง'), ('ม้าเกราะเหล็ก', bh.b8, -1, 'ชนะแม่ทัพอังวะ'), ('ม้านิลมังกร', bh.b14, -1, 'ชนะยักษ์ถ้ำนาคา'), ('ม้าทรงหลวง', bh.b12, -1, 'เควสจอมทัพทองคำ')]
def pic_(a): fn, w, h, yaw = a; return render(hs(H_[fn][1])() if fn >= 0 else quest.q15()[2:], w, h, yaw, 10, 2, .94, False)
def cut(im):   # ตัดฉากหลังไล่สีออก
    a = np.asarray(im).astype(float); bgc = a[:, :1]; k = np.abs(a-bgc).max(-1) > 7; return Image.fromarray(np.dstack([a, k*255]).astype(np.uint8), 'RGBA')
def shop(P, big, face_):
    bg = ImageEnhance.Brightness(Image.open('stable_2.png').convert('RGB').crop((0, 0, 1140, 640)).resize((1600, 900)).filter(ImageFilter.GaussianBlur(4))).enhance(.5); u = UI(bg)
    def put_(im, x, y, w, h): im = cut(im).resize((w*Z, h*Z), Image.LANCZOS); u.I.paste(im, (x*Z, y*Z), im)
    u.box(80, 46, 1440, 808, BG, 238, 18, GO, 2); u.box(110, 66, 84, 84, BG2, 255, 12); put_(face_, 114, 62, 76, 92); u.t(212, 68, 'โรงม้านายม้า', 38, GO, 1); u.t(212, 118, 'ม้าดีมีทุกสี เลือกได้เลย ลองขี่ก่อนก็ได้', 20, DIM); u.t(1400, 84, '1,840 พดด้วง', 24, GO, 1, 'r'); u.box(1438, 76, 46, 46, RD, 255, 10); u.t(1461, 80, '×', 28, TX, 1, 'c')
    for i, t in enumerate(('ซื้อม้า', 'ม้าของฉัน')): u.box(110+i*170, 168, 158, 44, GO if i == 0 else BG2, 255, 10); u.t(189+i*170, 173, t, 22, INK_ if i == 0 else TX, 1, 'c')
    w, h = 156, 192
    for i, (t, _, p, c) in enumerate(H_):
        x, y = 110+i % 5*(w+10), 228+i//5*(h+10); on = i == 6; lock = p < 0; u.box(x, y, w, h, (74, 62, 34) if on else BG2, 255, 12, GO if on else None, 3)
        im = P[i] if not lock else ImageEnhance.Brightness(P[i]).enhance(.72); u.box(x+6, y+6, w-12, 112, (30, 38, 43), 255, 8); a = cut(P[i]); a = a if not lock else Image.merge('RGBA', (*[ch.point(lambda v: v*.6) for ch in a.split()[:3]], a.split()[3])); a = a.resize((132*Z, 110*Z), Image.LANCZOS); u.I.paste(a, ((x+12)*Z, (y+7)*Z), a)
        u.t(x+w/2, y+120, t, 18, GO if on else TX, 1, 'c'); own = i in (0, 2)
        u.t(x+w/2, y+146, 'มีแล้ว' if own else f'{p:,} พดด้วง' if p >= 0 else 'รับจากภารกิจ', 16, GN if own else GO if p >= 0 else (214, 170, 255), 1, 'c'); u.t(x+w/2, y+168, c, 13.5, DIM, 0, 'c')
    X = 956; u.box(X, 168, 534, 662, BG2, 255, 14); u.box(X+16, 184, 502, 296, (30, 38, 43), 255, 12); put_(big, X+88, 188, 350, 288); u.t(X+24, 492, 'ม้าสีหมอก', 34, GO, 1); u.t(X+24, 542, 'เทาลายจุด ตาฟ้า วิ่งทนกว่าม้าบ้าน', 19, DIM)
    for i, (t, v, b, q) in enumerate((('ความเร็ว', .74, .66, '+5%'), ('ความอึด', .78, .6, '+15%'), ('กระโดด', .66, .66, 'เท่าเดิม'))): y = 584+i*36; u.t(X+24, y, t, 19, TX); u.bar(X+130, y+5, 270, 18, v, GN if v > b else GO); u.t(X+510, y, q, 18, GN if v > b else DIM, 1, 'r')
    u.t(X+24, 702, 'ต้องเลเวล 5', 19, GN, 1); u.t(X+510, 698, '1,500 พดด้วง', 25, GO, 1, 'r'); u.box(X+16, 748, 200, 66, (62, 76, 84), 255, 12); u.t(X+116, 762, 'ลองขี่ 60 วิ', 23, TX, 1, 'c'); u.box(X+228, 748, 290, 66, GO, 255, 12); u.t(X+373, 758, 'ซื้อม้าตัวนี้', 28, INK_, 1, 'c'); u.save('stable_shop.png')
if __name__ == '__main__':
    from multiprocessing import Pool
    with Pool(6) as p: o = p.map(pic_, [(i, 300, 250, 38) for i in range(14)]+[(6, 760, 626, 38), (-1, 250, 300, -20)], 1)
    shop(o[:14], o[14], o[15])
