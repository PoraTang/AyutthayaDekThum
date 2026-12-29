"""นาฬิกาเล็กใต้แผนที่ย่อ 4 แบบ (ภาพเท่านั้น)  หน่วยเดียวกับ UI ในเกม: แผนที่ย่อกว้าง 164"""
import os, sys, math
D = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, D+'/../world_models'); from k3 import label; from PIL import Image, ImageDraw, ImageFont, ImageFilter
F = lambda s, b=1: ImageFont.truetype(r'C:\Windows\Fonts\%s.ttf' % ('LeelaUIb' if b else 'LeelawUI'), int(s))
BG, GOLD, TX, DIM, MOON = (12, 19, 23), (255, 207, 90), (243, 246, 247), (196, 206, 212), (214, 226, 255); night = lambda t: t >= 18.5 or t < 5.5
def thai(t):
    h = int(t)
    return {0: 'เที่ยงคืน', 6: '6 โมงเช้า', 12: 'เที่ยงวัน', 13: 'บ่ายโมง', 18: '6 โมงเย็น'}.get(h) or ('ตี %d' % h if h < 6 else '%d โมงเช้า' % h if h < 12 else 'บ่าย %d โมง' % (h-12) if h < 16 else '%d โมงเย็น' % (h-12) if h < 19 else '%d ทุ่ม' % (h-18))
def left(t):
    """วินาทีจริงจนกว่าจะมืดหรือสว่าง: กลางวัน 1 ชม.เกม = 40 วิ กลางคืน = 20 วิ"""
    e = 5.5 if night(t) else 18.5; s = 0; dt = 1/60
    while abs(t-e) > dt/2+1e-9: s += dt*(40 if 6 <= t < 18 else 20); t = (t+dt) % 24
    return s
def leftx(t): s = left(t); w = 'สว่าง' if night(t) else 'มืด'; return f'อีก {math.ceil(s/60)} นาที{w}' if s >= 60 else f'ใกล้{w}แล้ว'
def tw(t, f): return f.getlength(t)
SKY = [(0, (16, 24, 58)), (4.8, (22, 32, 72)), (6, (240, 150, 100)), (7.5, (120, 190, 226)), (15, (120, 190, 226)), (17.4, (250, 180, 90)), (18.4, (200, 96, 110)), (19.4, (30, 38, 84)), (24, (16, 24, 58))]
def skyc(t):
    for (a, p), (b, q) in zip(SKY, SKY[1:]):
        if a <= t <= b: k = (t-a)/(b-a); return tuple(int(x+(y-x)*k) for x, y in zip(p, q))
def new(w, h, s): im = Image.new('RGBA', (int(w*s), int(h*s))); return im, ImageDraw.Draw(im)
def panel(d, w, h, s, r=12): d.rounded_rectangle((s, s, (w-1)*s, (h-1)*s), r*s, fill=BG+(224,), outline=(255, 255, 255, 200), width=max(1, int(1.6*s)))
def sun(im, x, y, r, s):
    g = Image.new('RGBA', im.size); q = ImageDraw.Draw(g); q.ellipse([(x-r*1.9)*s, (y-r*1.9)*s, (x+r*1.9)*s, (y+r*1.9)*s], fill=(255, 190, 70, 120)); im.alpha_composite(g.filter(ImageFilter.GaussianBlur(r*.5*s))); d = ImageDraw.Draw(im)
    for i in range(8): a = i*math.pi/4; d.line([(x+math.cos(a)*r*1.25)*s, (y+math.sin(a)*r*1.25)*s, (x+math.cos(a)*r*1.62)*s, (y+math.sin(a)*r*1.62)*s], fill=GOLD, width=max(1, int(r*.24*s)))
    d.ellipse([(x-r)*s, (y-r)*s, (x+r)*s, (y+r)*s], fill=GOLD)
def moon(im, x, y, r, s):
    k = 4; n = int(r*2*s*k); m = Image.new('L', (n, n)); q = ImageDraw.Draw(m); q.ellipse((0, 0, n-1, n-1), fill=255); q.ellipse((n*.36, -n*.12, n*1.24, n*.76), fill=0); m = m.resize((n//k, n//k), Image.LANCZOS); im.paste(Image.new('RGBA', m.size, MOON+(255,)), (int((x-r)*s), int((y-r)*s)), m)
def orb(im, t, x, y, r, s): moon(im, x, y, r*1.15, s) if night(t) else sun(im, x, y, r, s)
hm = lambda t: '%02d:%02d' % (int(t), round(t % 1*60))
def c1(t, s):
    """ทางตะวัน: ดวงอาทิตย์หรือจันทร์เดินตามโค้ง"""
    im, d = new(164, 50, s); panel(d, 164, 50, s); cx, cy, R = 42, 38, 24; N = night(t); k = ((t-18.5) % 24)/11 if N else (t-5.5)/13; col = MOON if N else GOLD
    P = [((cx+R*1.08*math.cos(math.pi*(1-i/40)))*s, (cy-R*.98*math.sin(math.pi*(1-i/40)))*s) for i in range(41)]
    for i in range(40): d.line(P[i]+P[i+1], fill=col+(255,) if i/40 < k else (255, 255, 255, 70), width=int(2.2*s))
    d.line((11*s, cy*s, 73*s, cy*s), fill=(255, 255, 255, 120), width=max(1, int(1.2*s))); a = math.pi*(1-k); orb(im, t, cx+R*1.08*math.cos(a), cy-R*.98*math.sin(a), 5.4, s); d = ImageDraw.Draw(im)
    label(d, 82*s, 3*s, hm(t), F(20*s), TX); label(d, 82*s, 28*s, thai(t), F(12*s), col); return im
def c2(t, s):
    """เหรียญฟ้า: จานฟ้าหมุนตามเวลา"""
    im, d = new(164, 50, s); d.rounded_rectangle((26*s, 9*s, 163*s, 41*s), 16*s, fill=BG+(224,), outline=(255, 255, 255, 200), width=max(1, int(1.6*s))); n = int(46*s); c = Image.new('RGBA', (n, n)); q = ImageDraw.Draw(c); R = n/2
    for i in range(180): h = i/180*24; a = 270+(h-t)*15; q.pieslice((0, 0, n-1, n-1), a-1, a+3, fill=skyc(h)+(255,))
    q.ellipse((R*.62, R*.62, R*1.38, R*1.38), fill=BG+(255,)); m = Image.new('L', (n*2, n*2)); ImageDraw.Draw(m).ellipse((0, 0, n*2-1, n*2-1), fill=255); im.paste(c, (int(2*s), int(2*s)), m.resize((n, n), Image.LANCZOS)); d = ImageDraw.Draw(im)
    d.ellipse((2*s, 2*s, 48*s, 48*s), outline=(222, 170, 70), width=int(2.6*s)); d.polygon([(20.5*s, 1*s), (29.5*s, 1*s), (25*s, 9.5*s)], fill=(255, 92, 60), outline=(255, 255, 255)); orb(im, t, 25, 25, 4.6, s); d = ImageDraw.Draw(im)
    label(d, 55*s, 12.5*s, hm(t), F(18*s), TX); u = thai(t); f = F(10.5*s); label(d, 158*s-tw(u, f), 18*s, u, f, MOON if night(t) else GOLD); return im
def c3(t, s):
    """แถบวัน: เห็นทั้งวันในแถบเดียว บอกว่าอีกกี่นาทีมืด"""
    im, d = new(164, 46, s); panel(d, 164, 46, s); label(d, 10*s, 3*s, hm(t), F(16*s), TX); u = leftx(t); f = F(11.5*s); label(d, 154*s-tw(u, f), 7*s, u, f, MOON if night(t) else GOLD)
    a, b, y = 13, 151, 34; [d.line(((a+(b-a)*i/300)*s, (y-3.5)*s, (a+(b-a)*i/300)*s, (y+3.5)*s), fill=skyc(((i/300*24)+5.5) % 24), width=max(1, int(.6*s))) for i in range(301)]; d.rounded_rectangle((a*s, (y-3.5)*s, b*s, (y+3.5)*s), 2*s, outline=(255, 255, 255, 150), width=max(1, int(.8*s)))
    x = a+(b-a)*((t-5.5) % 24)/24; d.ellipse(((x-8)*s, (y-8)*s, (x+8)*s, (y+8)*s), fill=BG+(255,), outline=(255, 255, 255), width=max(1, int(1.2*s))); orb(im, t, x, y, 3.9, s); return im
def c4(t, s):
    """กะลาลอยน้ำ: น้ำในกะลาเพิ่มขึ้นจนครบชั่วโมงแล้วจม"""
    im, d = new(164, 50, s); panel(d, 164, 50, s); k = t % 1; W = (70, 160, 178); cx = 32; d.rounded_rectangle((9*s, 26*s, 55*s, 44*s), 6*s, fill=W+(255,)); d.line((9*s, 27*s, 55*s, 27*s), fill=(190, 234, 236), width=int(1.4*s)); y = 13+9*k
    n = int(30*s*3); g = Image.new('RGBA', (n, n)); q = ImageDraw.Draw(g); q.pieslice((0, -n//2, n-1, n//2), 0, 180, fill=(112, 70, 40)); q.pieslice((n*.09, -n*.41, n*.91, n*.41), 0, 180, fill=(236, 220, 190)); w = Image.new('RGBA', (n, n)); ImageDraw.Draw(w).pieslice((n*.09, -n*.41, n*.91, n*.41), 0, 180, fill=(96, 196, 214)); h = int(n*.41*(1-.12-.8*k)); g.paste(w.crop((0, h, n, n)), (0, h), w.crop((0, h, n, n))); g = g.resize((n//3, n//3), Image.LANCZOS); im.alpha_composite(g, (int((cx-15)*s), int(y*s))); d = ImageDraw.Draw(im)
    v = Image.new('RGBA', im.size); ImageDraw.Draw(v).rounded_rectangle((9*s, 28*s, 55*s, 44*s), 6*s, fill=W+(110,)); im.alpha_composite(v); d = ImageDraw.Draw(im); orb(im, t, 147, 13.5, 4.8, s); d = ImageDraw.Draw(im); label(d, 64*s, 3*s, hm(t), F(20*s), TX); label(d, 64*s, 28*s, thai(t), F(12*s), MOON if night(t) else GOLD); return im
L = [(c1, 'ทางตะวัน', 'ดวงอาทิตย์และดวงจันทร์ เดินไปตามโค้งฟ้า'), (c2, 'เหรียญฟ้า', 'จานสีฟ้าหมุนตามเวลา เข็มแดงชี้ตอนนี้'), (c3, 'แถบวัน', 'เห็นทั้งวันในแถบเดียว บอกว่าอีกกี่นาทีมืด'), (c4, 'กะลาลอยน้ำ', 'นาฬิกาไทยโบราณ น้ำเต็มกะลาครบ 1 ชั่วโมง')]
def draw(f, t, s): return f(t, s*3).resize((lambda i: (i.width//3, i.height//3))(f(t, s*3)), Image.LANCZOS)
def sheet():
    TS = (6.5, 12.25, 17.5, 21.3); s = 2.35; cw = int(164*s)+26; W = 380+cw*4+20; S = Image.new('RGB', (W, 150+4*160+20), '#26302f'); d = ImageDraw.Draw(S); label(d, 28, 20, 'นาฬิกาเล็กใต้แผนที่ย่อ', F(44), '#ffcf5a')
    for j, n in enumerate(('เช้า', 'เที่ยง', 'เย็น', 'กลางคืน')): label(d, 390+j*cw, 98, n, F(28), '#f3f6f7')
    for i, (f, n, u) in enumerate(L):
        y = 150+i*160; d.line((24, y-6, W-24, y-6), fill='#46524f', width=2); label(d, 28, y+22, f'แบบ {i+1}', F(28), '#ffcf5a'); label(d, 130, y+22, n, F(28), '#f3f6f7')
        a, b = u.split(' ', 1) if ' ' in u else (u[:17], u[17:]); fo = F(19, 0); label(d, 28, y+70, a, fo, '#c4ced4'); label(d, 28, y+98, b, fo, '#c4ced4'); assert max(tw(a, fo), tw(b, fo)) < 355, u
        for j, t in enumerate(TS): im = draw(f, t, s); S.paste(im, (390+j*cw, y+14), im)
    S.save(D+'/clock_options.png')
def ingame():
    """วางบนภาพถ่ายในเกมจริง เฉพาะมุมขวาบน ขนาดเท่าจริง"""
    k = 206/164; box = (1330, 45, 1845, 465); z = 1.8; w, h = int((box[2]-box[0])*z), int((box[3]-box[1])*z); S = Image.new('RGB', (w*4+50, h*2+60+130), '#26302f'); d = ImageDraw.Draw(S); label(d, 24, 14, 'วางบนหน้าจอเกมจริง (ซูมมุมขวาบน)', F(44), '#ffcf5a')
    for r, (shot, t) in enumerate((('p_stable', 9.47), ('p_night', 20.32))):
        for i, (f, n, _) in enumerate(L):
            im = Image.open(f'{D}/../../build/shots/{shot}.png').convert('RGB'); c = im.crop((1560, 312, 1846, 420)); bgs = im.crop((1560, 282, 1846, 312)); c2_ = im.crop((1340, 282, 1560, 420)).transpose(Image.FLIP_LEFT_RIGHT)
            im.paste(im.crop((1274, 280, 1560, 420)).transpose(Image.FLIP_LEFT_RIGHT), (1560, 280)); g = draw(f, t, k*z)
            o = im.crop(box).resize((w, h), Image.LANCZOS); q = c.crop((8, 3, 274, 108 if r else 46)); q = q.resize((int(q.width*z), int(q.height*z)), Image.LANCZOS); mk = Image.new('L', q.size); e = ImageDraw.Draw(mk); [e.rounded_rectangle((2*z, a*z, 263*z, b*z), 9*z, fill=255) for a, b in (((3, 59), (62, 101)) if r else ((3, 41),))]; o.paste(q, (int((1568-box[0])*z), int((352-box[1])*z)), mk); o.paste(g, (int((1626-box[0])*z), int((283-box[1])*z)), g)
            x, y = 10+i*(w+10), 80+r*(h+10); S.paste(o, (x, y)); label(d, x+10, 80+2*(h+10)+10, f'แบบ {i+1}  {n}', F(34), '#f3f6f7') if r else None
    S.save(D+'/clock_ingame.png')
if __name__ == '__main__': [print(t, thai(t), leftx(t)) for t in (0, 2, 5.6, 9, 13, 15.5, 17.9, 18.2, 21, 23)]; sheet(); ingame()
