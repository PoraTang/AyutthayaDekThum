"""แผ่นภาพมุมกล้องและการเล็ง ใช้ภาพจริงจากเกม (build/shots/p_lk_*.png) แล้ววาดเป้าเล็งทับ   python sheets.py"""
import os, sys, math
_D = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, os.path.join(_D, '..', 'skill_masters')); os.chdir(_D)
from sheets import label, F
from PIL import Image, ImageDraw, ImageFilter
BG, INK, SUB, PAPER = '#3a2415', '#3a2415', '#6b513a', '#f3ebd9'
SH = '../../build/shots/p_lk_%s.png'; S = 2
def pic(n, w, h, z=1., tilt=0, dy=0.):
    I = Image.open(SH % n).convert('RGB'); W, H = I.size; I = I.crop((4, 7, W-26, H-36))
    if tilt: I = I.rotate(tilt, Image.BICUBIC); z = max(z, 1.1)
    W, H = I.size; k = min(W/w, H/h)/z; c = H*(.5+dy); return I.crop((int(W/2-w*k/2), int(c-h*k/2), int(W/2+w*k/2), int(c+h*k/2))).resize((w, h), Image.LANCZOS)
def cross(I, x, y, gap, col='#ffffff', arc=None, dot=True, hit=False, r=46, u=1.):
    """เป้าเล็ง: สี่ขีดหุบเข้าเมื่อเล็งนิ่ง  arc = วงบรรจุกระสุน 0..1"""
    L = Image.new('RGBA', (I.width*S, I.height*S), (0, 0, 0, 0)); d = ImageDraw.Draw(L); x, y = x*S, y*S; g, ln, r = gap*S*u, 17*S*u, r*S*u
    for w, c in ((int(8*S*u), (0, 0, 0, 130)), (int(4*S*u), col)):
        for a in range(4): q = math.radians(a*90); d.line((x+g*math.cos(q), y+g*math.sin(q), x+(g+ln)*math.cos(q), y+(g+ln)*math.sin(q)), fill=c, width=w)
        if dot: k = w*.75; d.ellipse((x-k, y-k, x+k, y+k), fill=c)
        if hit:
            for a in range(4): q = math.radians(45+a*90); b = (g+20*S*u); d.line((x+b*math.cos(q), y+b*math.sin(q), x+(b+ln*1.1)*math.cos(q), y+(b+ln*1.1)*math.sin(q)), fill=c, width=w)
    if arc is not None: d.ellipse((x-r, y-r, x+r, y+r), outline=(0, 0, 0, 120), width=int(8*S*u)); d.arc((x-r, y-r, x+r, y+r), -90, -90+360*arc, fill='#ffc845', width=int(8*S*u))
    I.paste(Image.alpha_composite(I.convert('RGBA'), L.resize(I.size, Image.LANCZOS)).convert('RGB'))
def arc(I, cx, cy, rx, ry, rot, a0, a1, wd):
    """ทางดาบ: เสี้ยวเรืองแสง หัวหนาท้ายเรียว"""
    P = []; Q = []
    for i in range(41):
        t = i/40; a = math.radians(a0+(a1-a0)*t); f = 1-wd*math.sin(math.pi*min(1, t**1.6))
        for L, k in ((P, 1), (Q, f)): x, y = rx*k*math.cos(a), ry*k*math.sin(a); c, n = math.cos(math.radians(rot)), math.sin(math.radians(rot)); L.append((cx+x*c-y*n, cy+x*n+y*c))
    G = Image.new('L', I.size, 0); ImageDraw.Draw(G).polygon(P+Q[::-1], fill=255); G = G.filter(ImageFilter.GaussianBlur(1.2)); H = G.filter(ImageFilter.GaussianBlur(12))
    I.paste('#ffb347', mask=H.point(lambda v: int(v*.8))); I.paste('#fff6dc', mask=G.point(lambda v: int(v*.88)))
    return I
def card(P, d, x, y, im, a, b, tag=None):
    h = 96; d.rectangle((x-4, y-4, x+im.width+3, y+im.height+h+3), fill='#c89a45'); P.paste(im, (x, y)); d.rectangle((x, y+im.height, x+im.width-1, y+im.height+h-1), fill=PAPER)
    label(d, x+20, y+im.height+6, a, F(36, 1), INK); label(d, x+20, y+im.height+52, b, F(27), SUB)
    if tag: w = d.textlength(tag, F(30, 1)); d.rounded_rectangle((x+16, y+16, x+48+w, y+68), 12, fill='#2b1a0e'); label(d, x+32, y+19, tag, F(30, 1), '#ffd98a')
def page(w, h, t):
    P = Image.new('RGB', (w, h), BG); d = ImageDraw.Draw(P); label(d, 40, 22, t, F(58, 1), '#ffd98a'); return P, d
def camera():
    P, d = page(2000, 1500, 'มุมกล้องตอนสู้'); w, h = 945, 560
    card(P, d, 40, 125, pic('now', w, h), 'ตอนนี้', 'กล้องอยู่ไกลและสูง ตัวละครบังเป้า', 'เดิม')
    card(P, d, 1015, 125, pic('lock', w, h), 'กล้องสู้', 'ใกล้ขึ้น ต่ำลง เยื้องข้ามไหล่ขวา เห็นศัตรูชัดขึ้น', 'ใหม่')
    card(P, d, 40, 815, arc(pic('hit', w, h, 1.4, 3, -.04), 430, 375, 300, 100, -8, 170, 20, .3), 'จังหวะฟันโดน', 'ซูมเข้าสั้น ๆ เอียงตามทางดาบ', 'ใหม่')
    card(P, d, 1015, 815, arc(pic('hit3', w, h, 1.5, -6, -.02), 440, 375, 330, 125, 6, 205, 15, .3), 'ท่าปิดท้าย', 'กล้องพุ่งเข้าใกล้ เอียงแรงขึ้น ช้าลงครู่หนึ่ง', 'ใหม่')
    P.save('sheet_camera.png')
def aim(P0=(0, 0)):
    P, d = page(2000, 1690, 'เล็งปืน'); I = pic(AIM, 1920, 960); cross(I, 960+P0[0], 480+P0[1], 13, '#ff4a3a', u=1.5)
    card(P, d, 40, 125, I, 'กดเมาส์ขวาค้างเพื่อเล็ง', 'กล้องซูมข้ามไหล่ ตัวกับปืนหันตามเป้า คลิกซ้ายเพื่อยิง  บนมือถือมีปุ่มเล็ง')
    B = pic(AIM, 1920, 960).crop((560, 560, 1010, 860)); w = 465
    base = pic('hip', 1500, 750).filter(ImageFilter.GaussianBlur(9)).crop((900, 380, 900+w, 380+330)); base = Image.blend(base, Image.new('RGB', base.size, '#1d2a1c'), .45)
    for i, (a, b, k) in enumerate((('เพิ่งยกปืน', 'เป้ากว้าง กระสุนเบี่ยงได้', dict(gap=44)), ('เล็งนิ่ง', 'เป้าหุบ ยิงตรงจุด', dict(gap=13)), ('ยิงโดน', 'มีขีดกากบาทบอก โดนหัวแรงขึ้น', dict(gap=15, col='#ff4a3a', hit=True)), ('บรรจุกระสุน', 'วงทองเต็มเมื่อยิงได้อีก', dict(gap=13, col='#b9b9b9', arc=.65)))):
        im = base.copy(); cross(im, w//2, 165, u=1.7, **k); card(P, d, 40+i*485, 1225, im, a, b)
    P.save('sheet_aim.png')
AIM = 'aim'
if __name__ == '__main__': camera(); aim(tuple(map(int, sys.argv[1:3])) if len(sys.argv) > 2 else (0, 0))
