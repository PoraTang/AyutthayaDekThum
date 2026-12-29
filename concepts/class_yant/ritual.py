"""พิธีลงยันต์ 4 สำนัก: ภาพเคลื่อนไหว (gif) และแผ่นสรุป 5 จังหวะ   python ritual.py [1-4] [t]"""
from fx import *
ss_ = lambda t, a, b: max(0., min(1., (t-a)/(b-a)))
ease = lambda x: x*x*(3-2*x)
W_, D_ink = 0x6A1A16, 0x2A1020
N = 26
def student(m, t, dark, art, x=0, z=0, y0=0, c=LG, skin=SK, rise=0., arms_up=0., prog=0., glow=False, shake=0., k=.0052):
    """คนนั่งหันหลังให้กล้อง (หันไป +Z)  ลายยันต์ค่อย ๆ ขึ้นบนหลัง"""
    with m.at(x+shake, y0, z, 0, 1.25):
        bw = ss_(t, 0, .06)*(1-ss_(t, .09, .15)); st_ = ease(rise)
        with m.at(0, 1.35*st_, 0, 0, 1, 26*bw):
            c1 = 0x2A2230 if dark else 0xF1E6CE; c2 = 0x7A2A8A if dark else GOLD
            if st_ < .5:
                for q in (-1, 1): limb(m, (q*.45, .5, 0), (q*1.45, .42, .7), .95, .85, c1); limb(m, (q*1.4, .35, .8), (-q*.3, .3, 1.1), .8, .6, skin, .94)
            else:
                for q in (-1, 1): limb(m, (q*.5, .6, 0), (q*.6, -1.1, .1), .98, .98, c1); limb(m, (q*.6, -.2, .1), (q*.62, -1.3, .1), .86, .86, skin)
            m.b(0, .1, 0, 2.1, .8, 1.2, c1); m.b(0, .8, 0, 2.12, .22, 1.2, c2); m.b(0, .95, 0, 2.05, 2.05, 1, skin)
            for q in (-1, 1):
                a = (q*1.38, 2.7, 0); h = lerp((q*.16, 2.0, 1.25), (q*2.0, 4.1, .2), arms_up); el, hn = ik(a, h, .85, .85, (q, -.6, -.2)); limb(m, V(*a)+V(0, .28, 0), el, .82, .86, skin, over=.12); limb(m, el, hn, .78, .8, skin, .97, .15); limb(m, lerp(el, hn, .7), lerp(el, hn, .95), .9, .9, c2)
            m.cy(0, 2.95, 0, .8, .2, skin, .85); m.cy(0, 3.08, 0, 1.3, 1.15, skin); m.cy(0, 3.55, 0, 1.42, .72, BLK); m.cy(0, 4.2, 0, 1.16, .16, BLK, 1.1); m.b(0, 3.3, -.4, 1.2, .8, .5, BLK); m.b(0, 3.95, 0, 1.46, .16, 1.46, c2)
            tip = flat(m, art, 0, 1.98, -.53, k, c if glow else (0xFF5A48 if dark else 0x8A1E18), 1.35 if glow else 1.25, prog, 'back', 4, 1.2 if glow or dark else 1.0, .05) if prog > 0 else None
            if tip is not None: R, T, q = m.F[-1]; tip = tuple(R@V(*tip)*q+T)
            if 0 < prog < 1 and tip: L_ = len(m); F_ = m.F[:]; m.F[:] = m.F[:1]; m.ball(*tip, .22, WH if not dark else CR, 1.2); m.F[:] = F_
    return tip or (x, y0+3.4, z-.7)
def rod_(m, hand, tip, c, w=.1, tc=STEEL): a, b = V(*hand), V(*tip); u = (b-a)/np.linalg.norm(b-a); limb(m, a-u*1.1, b-u*.35, w*1.5, w*1.5, c); limb(m, b-u*.4, b, w*.7, w*.7, tc)
def floor(c, c2, seed): m = M(); disc(m, c, 7.2, c2, seed); return m
TIM = lambda t: (ss_(t, .15, .62), ss_(t, .62, .72), ss_(t, .74, .84), ss_(t, .8, .9))     # ลงเข็ม ปลุกเสก ระเบิดพลัง ลุกขึ้น
def master(m, x, z, yaw, tip, fn, off=(0, 0)): 
    with m.at(x, 0, z, yaw): h = fn(m)
def seat_fig(m, x, z, yaw, tip, tap, sk, robe, robe2, headf, rodc, tc=STEEL, k=1.18, bare=False):
    """ครูนั่งข้างศิษย์ มือขวาถือเข็มยื่นไปที่ปลายลาย"""
    R0 = rot(0, yaw); o = V(x, 0, z); loc = lambda p: R0.T@(V(*p)-o)/k
    with m.at(x, 0, z, yaw, k):
        for q in (-1, 1): limb(m, (q*.45, .5, 0), (q*1.4, .42, -.7), .95, .85, robe); limb(m, (q*1.35, .35, -.8), (-q*.3, .3, -1.05), .8, .6, robe, .92)
        m.b(0, .1, 0, 2.1, .7, 1.2, robe); m.b(0, .72, 0, 2.0, 1.95, 1, sk if bare else robe); m.b(0, .72, 0, 2.1, .24, 1.15, robe2)
        if not bare: [m.bc(-.05, 1.75, zz*.55, .5, 2.1, .08, robe2, (0, 0, -38)) for zz in (-1, 1)]
        lt = loc(tip); d = V(*lt)-V(0, 2.4, 0); d /= np.linalg.norm(d); H = {}
        for q in (-1, 1):
            a = (q*1.38, 2.35, 0); h = V(0, 2.5, 0)+d*1.65+V(q*.25, .35+.35*tap*(q > 0), 0); el, hn = ik(a, h, .85, .85, (q, -.6, .2)); limb(m, V(*a)+V(0, .3, 0), el, .82, .86, robe if not bare else sk, over=.1); limb(m, el, hn, .78, .8, sk, over=.12); H[q] = hn
        rod_(m, H[1], lt-d*.22*tap, rodc, .11, tc); headf(m)
def aura(m, p, c, r=2.6, y=0, n=9, h=5.5, t=0): [m.b(r*math.cos(i*6.283/n+t*5), y+.1, r*math.sin(i*6.283/n+t*5), .2, h*p*(1-.2*(i % 3)), .2, c, f=1.2) for i in range(n)] if p > .02 else None
def petal(m, x, y, z, c, a): m.p('e', (x, y, z), (.5, .1, .28), c, (a*40, a*70, 20*math.sin(a)), 1.05)
def r1(t):   # พระอาจารย์คง
    m = floor(0xC8B48C, 0xB8A278, 1); pr, ch, bu, up = TIM(t); tap = abs(math.sin(t*75))*(0 < pr < 1)
    for q in (-1, 1): [m.cy(q*(5.0-.7*i), 0, 3.6-.2*i, .3, 1.0+.3*i, 0xF1E6CE) or m.b(q*(5.0-.7*i), 1.0+.3*i, 3.6-.2*i, .2, .4+.12*math.sin(t*60+i), .2, OR, f=1.2) for i in range(3)]
    m.b(0, 0, 4.6, 5.2, 1.2, 1.4, 0x8C1F1C); m.b(0, 1.2, 4.6, 5.4, .2, 1.6, GOLD); [m.p('e', (x, 1.9, 4.6), (.8, 1.1, .8), 0xFF9ACB) or m.cy(x, 1.3, 4.6, .4, .4, GOLD) for x in (-1.6, 0, 1.6)]
    for i, r in enumerate((3.0, 3.6)): circ(m, 0, .1, 0, r, LG, .13+.1*ch, 26, t*180*(1-2*i), t*180*(1-2*i)+360) if t > .1 else None
    tip = student(m, t, 0, YA.w1(), prog=pr, glow=ch > .3, rise=up, arms_up=up, y0=.9*bu*(1-up))
    if up < .4:
        def hd(m): m.b(.62, 1.9, 0, .78, .78, 1.04, SK); head(m, SK, 'bald', face='old', y=2.68); beads(m, 0x5A3420, .6, 11, .2, 2.5, .8, GOLD)
        seat_fig(m, 4.3, -.6, 78, tip if pr < 1 else (.6, 4.6, -.4), tap, SK, SAF, 0xB8661A, hd, 0xB08E55, LG)
    aura(m, bu, LG, 2.7, t=t); r = random.Random(2)
    for i in range(22): x, z, s, y0 = r.uniform(-5, 5), r.uniform(-3, 4), r.uniform(.6, 1.2), r.uniform(0, 7); petal(m, x+.4*math.sin(t*9+i), (y0-t*9*s) % 7+.1, z, 0xFFC2DE if i % 2 else 0xFFF0C8, t*6+i) if t > .55 else None
    if bu > 0: [m.bc((3.6+1.4*bu)*math.cos(a), 1.6+3.2*bu, (3.6+1.4*bu)*.7*math.sin(a), .5, .9, .2, LG, (0, -math.degrees(a), 0), 1.2) for a in np.arange(9)*6.283/9+t*3]
    return m
def r2(t):   # ฤๅษีถ้ำแก้ว
    m = floor(0x7A8A98, 0x6A7A8A, 2); pr, ch, bu, up = TIM(t); DI = 0x8FE8FF; tap = .3*abs(math.sin(t*40))*(0 < pr < 1)
    r = random.Random(3); [m.b(x, 0, z, 1.0*k, 4*k, 1.0*k, (0xA8D8E8, 0xC8B8E8, 0x9AE0D8)[i % 3], (r.uniform(-14, 14), 30*i, r.uniform(-14, 14)), 1.0) for i, (x, z, k) in enumerate(((-5.6, 2.6, 1), (-4.6, 3.8, 1.4), (-3, 4.8, .9), (3.4, 4.8, 1.2), (5.0, 3.4, 1.0), (5.9, 2.0, .7)))]
    fl = ease(ss_(t, .12, .24))*(1-ease(ss_(t, .92, 1)))*1.0; tip = student(m, t, 0, YA.w6(), prog=pr, glow=ch > .3, c=DI, rise=up, arms_up=up, y0=fl+.12*math.sin(t*25)*fl, k=.0054)
    for i in range(6):
        a = i*math.pi/3+t*7; rr = 2.9-1.2*bu; y = 1.2+2.0*fl+.5*math.sin(a*2); x, z = rr*math.cos(a), rr*math.sin(a)
        with m.at(x, y, z, t*300+60*i): m.bc(0, 0, 0, .42, .42, .42, DI, (45, 0, 45), 1.2); m.bc(0, .5, 0, .2, .5, .2, DI, f=1.2); m.bc(0, -.5, 0, .2, .5, .2, DI, f=1.2)
    if .15 < t < .75: bolt(m, (tip[0]+1.2, tip[1]+3.4, tip[2]-.6), tip, DI, 7, .22, .09, int(t*60))
    circ(m, 0, .1, 0, 3.3, DI, .16, 24, -t*200, 360-t*200)
    if up < .4:
        def hd(m): 
            S = 0xE0A04A; m.b(0, .74, 0, 2.06, 1.9, 1.06, S); [m.bc(q*.6, 1.2+.5*i, -.55, .6, .14, .06, DARK, (0, 0, q*18)) for q in (-1, 1) for i in range(3)]; head(m, SK2, 'juk', 0xD8D4CC, 'sage', face='calm', y=2.68, hat=lambda m: [m.cy(0, 1.0+.3*i, 0, 1.4-.26*i, .32, 0x8A5A2A if i % 2 else S) for i in range(4)]); beads(m, 0x6B3A1E, .62, 11, .22, 2.55, .85, 0x8FE8FF)
        seat_fig(m, 4.4, -.4, 78, tip if pr < 1 else (.8, 4.8, -.4), tap, SK2, 0xE0A04A, 0x6B3A1E, hd, 0xA8D8E8, DI, bare=True)
    aura(m, bu, DI, 2.4, t=-t, n=12); 
    if bu > 0: [fishm_(m, 3.4*math.cos(a), 3+2.6*bu, 2.6*math.sin(a), -math.degrees(a)+(0 if 1 else 0), .75) for a in (t*9, t*9+math.pi)]
    return m
def fishm_(m, x, y, z, yaw, k):
    with m.at(x, y, z, yaw, k): m.p('e', (0, 0, 0), (1.0, 1.7, 3.0), 0xFFD24A, f=1.2); [m.p('w', (0, 0, 1.9), (.24, 1.7, 1.1), 0xFFB03A, (0, 0, a), 1.2) for a in (0, 180)]; m.bc(0, 1.0, .1, .18, .8, 1.1, OR, (-14, 0, 0), 1.2); m.two(.42, .2, -.95, .2, .28, .28, INK)
def r3(t):   # หมอผีดำ
    m = floor(0x4A4650, 0x3C3842, 3); pr, ch, bu, up = TIM(t); r = random.Random(4)
    for x, z, k in ((-5.4, 2.8, .8), (-3.4, 4.6, 1), (4.0, 4.4, .9)): grave(m, x, z, k, r.uniform(-12, 12))
    for i in range(9): a = i*6.283/9+.3; x, z = 4.0*math.cos(a), 3.6*math.sin(a); (m.cy(x, 0, z, .34, .7, 0x221A28), m.b(x, .7, z, .2, .4+.14*math.sin(t*50+i*2), .2, VI, f=1.2)) if not (x > 2.6 and z < 1) else None
    # หมึกดำไหลจากพื้นเข้าหาตัว
    if .12 < t < .72:
        for i in range(8):
            a = i*.785+.4; P = [(3.6*(1-s)*math.cos(a+s*1.6), .12, 3.4*(1-s)*math.sin(a+s*1.6)) for s in np.linspace(0, ss_(t, .12, .45), 7)]; [m.bar(p, q, .3-.03*j, .1, 0x120A18) for j, (p, q) in enumerate(zip(P, P[1:]))] if ss_(t, .12, .45) > .05 else None
    sh = .05*math.sin(t*140)*(0 < pr < 1); tip = student(m, t, 1, YA.b1(), prog=pr, glow=ch > .3, c=VI, skin=SK2, rise=up, arms_up=up, shake=sh, k=.0053, y0=.7*bu*(1-up))
    if up < .4:
        def hd(m): head(m, SK2, 'long', 0xE4E1DA, 'sage', face='angry', y=2.68, hat=band(0x6B3A63, 0xC04CFF), eye=0xB04CFF); beads(m, 0xE9E0C8, .62, 9, .24, 2.55, .9, 0xC04CFF); [m.bc(q*1.2, 2.72, 0, 1.0, .3, 1.24, 0x6B3A63, (0, 0, -q*14)) for q in (-1, 1)]
        seat_fig(m, 4.3, -.6, 78, tip if pr < 1 else (.6, 4.6, -.4), abs(math.sin(t*95))*(0 < pr < 1), SK2, 0x25202B, 0x6B3A63, hd, 0xE9E0C8, VI)
    for i in range(6):
        g = ss_(t, .3+.04*i, .5+.04*i)*(1-ss_(t, .95, 1.1)); a = i*1.047+t*4; rr = 4.2-2.0*ease(ss_(t, .66, .8))+3.0*bu; y = .4+3.8*g+.5*math.sin(t*20+i)
        if g > .05:
            x, z = rr*math.cos(a), rr*.75*math.sin(a); k = .75*g; m.ball(x, y, z, 1.1*k, VI, 1.2); [m.bc(x+q*.22*k, y+.05, z-.52*k, .18*k, .28*k, .1, INK) for q in (-1, 1)]; [m.b(x-.35*math.sin(a)*0+(.0), y-(.6+.4*j)*k, z, (.6-.16*j)*k, .4*k, (.5-.12*j)*k, VI, (0, 30*j, 12*math.sin(t*30+j)), 1.2) for j in range(3)]
    aura(m, bu, VI, 2.6, t=t*1.4, n=10); burst(m, 0, 3.6, 0, 1.5+3.2*bu, VI, 16, 3, 1.4, .16) if 0 < bu < 1 else None; circ(m, 0, .1, 0, 3.0, VI if ch else CR, .16, 24, -t*260, 360-t*260); return m
def r4(t):   # พ่อครูเสือ
    m = floor(0x6E6048, 0x5E5038, 4); pr, ch, bu, up = TIM(t); [m.tree(x, z, k) for x, z, k in ((-5.0, 4.4, .62), (4.6, 4.8, .7))]; [m.bar((-4.6+.8*math.cos(a), .2, -1.2+.8*math.sin(a)), (-4.6, .6, -1.2), .3, .3, 0x4A2E1A) for a in (0, 1.6, 3.1, 4.7)]
    fk = .9+.16*math.sin(t*70)+.5*ch; fire(m, -4.6, .4, -1.2, fk); r = random.Random(5); [m.bc(-4.6+r.uniform(-.8, .8), (r.uniform(0, 5)+t*14) % 5+1, -1.2+r.uniform(-.8, .8), .14, .14, .14, OR, f=1.2) for _ in range(9)]
    k_ = 11; hit = max(0, math.cos(t*2*math.pi*k_))*(0 < pr < 1); tip = student(m, t, 1, YA.b6(), prog=pr, glow=ch > .3, c=CR, skin=SK2, rise=up, arms_up=up, shake=.09*hit, k=.0056)
    if hit > .7: burst(m, *tip, 1.3, OR, 9, int(t*90), .15, .1)
    if up < .4:
        def hd(m): 
            C = 0xE08A2E; head(m, SK3, 'long', BLK, 'full', face='angry', y=2.68, hat=lambda m: (m.cy(0, .9, 0, 1.6, .5, C), m.b(0, .95, -.7, .9, .5, .5, C), m.two(.55, 1.3, -.1, .4, .45, .2, C), m.two(.3, 1.2, -.92, .16, .14, .1, CR, f=1.2), [m.b(q*.4, .96, -.88, .1, .4, .1, DARK) for q in (-1, 0, 1)])); m.b(-.55, 1.5, 0, 1.0, 1.2, 1.16, C); [m.b(-.55, 1.6+.36*i, 0, 1.04, .14, 1.2, DARK) for i in range(3)]; beads(m, 0xE9E0C8, .6, 7, .26, 2.5, .8, WHITE)
        seat_fig(m, 4.3, -.6, 78, tip if pr < 1 else (.8, 4.8, -.4), 1.6*(1-hit)*(0 < pr < 1), SK3, 0x4A2E1A, 0x8A1F1C, hd, 0x3A2A22, 0xFF6A2A, bare=True)
    circ(m, 0, .1, 0, 3.0, CR, .14+.1*ch, 22, t*120, t*120+360)
    if bu > 0:   # เงาเสือไฟผงาดเหนือหัว
        with m.at(0, 7.0+.6*bu, 2.0, 0, .45+.6*bu): fierce(m)
    aura(m, bu*.7, CR, 2.7, t=t, n=9); return m
def fierce(m):
    C, D = 0xFF7A2E, 0x2A1410; m.p('e', (0, 0, 0), (2.6, 2.3, 1.8), C, f=1.2); m.b(0, -1.0, -.8, 1.3, .8, .8, 0xFFE0B0); m.bc(0, -.18, -1.2, .5, .3, .2, D); m.b(0, -1.55, -.7, 1.1, .5, .7, 0x7A1410); m.two(.34, -1.35, -1.22, .2, .56, .16, WHITE); m.two(.62, .25, -.86, .5, .3, .2, LG, (0, 0, 16), 1.2); m.two(.95, .95, 0, .7, .8, .3, C, (0, 0, -12), 1.2); [m.b(q*.42, .55, -.72+.1*abs(q), .16, .6, .2, D, (0, 0, -q*8)) for q in (-1, 0, 1)]; [m.two(1.12, -.5+.34*i, -.4, .5, .14, .5, D, (0, 0, 10)) for i in range(3)]
R_ = [('สำนักพระอาจารย์คง', 'สายขาว  เข็มไม้ไผ่ปลายทอง ยันต์สว่างแล้วกลีบบัวโปรย', r1, 0, YA.w1), ('สำนักฤๅษีถ้ำแก้ว', 'สายขาว  ตัวลอยในถ้ำผลึก แสงจากแก้วเขียนลายให้เอง', r2, 0, YA.w6), ('สำนักหมอผีดำ', 'สายดำ  หมึกดำไหลจากป่าช้า พรายลอยวนแล้วพุ่งเข้าตัว', r3, 1, YA.b1), ('สำนักพ่อครูเสือ', 'สายดำ  เหล็กเผาไฟตอกทีละครั้ง เงาเสือผงาดเหนือหัว', r4, 1, YA.b6)]
STEP = [(.08, 'ไหว้ครู'), (.38, 'ลงเข็ม ลายค่อย ๆ ขึ้น'), (.7, 'ปลุกเสก ยันต์เรืองแสง'), (.79, 'พลังระเบิดเข้าตัว'), (.96, 'ลุกขึ้น ได้ยันต์แล้ว')]
def job(a):
    i, t, W, H, ss = a; m = R_[i][2](t)
    for p in ((-7.6, -1.6, 0), (7.6, -1.6, 0), (0, 10.6 if i == 3 else 9.6, 0)): m.append(('b', V(*p), V(1, 1, 1)*1e-5, np.eye(3), rgb(0)))
    T = (.52, .47, .68) if R_[i][3] else ((.76, .74, .84), (.6, .68, .86))[i % 2]; p_ = 1.0 if i == 3 else 1.28; return tint(render(m, W, H, -14, 12, ss, p_), m, T, W, H, -14, 12, p_)
if __name__ == '__main__':
    from multiprocessing import Pool
    t = 't' in sys.argv; S_ = [int(x)-1 for x in sys.argv[1:] if x.isdigit()] or [0, 1, 2, 3]; F = lambda s, b=0: ImageFont.truetype(r'C:\Windows\Fonts\%s.ttf' % ('LeelaUIb' if b else 'LeelawUI'), s); w, h = (300, 250) if t else (600, 500)
    with Pool(7) as p:
        J = [(i, s, w, h, 1 if t else 2) for i in S_ for s, _ in STEP]; G_J = [] if t else [(i, k/(N-1), 520, 434, 1 if 0 else 2) for i in S_ for k in range(N)]; out = p.map(job, J+G_J, 1)
    for q, i in enumerate(S_):
        n, u, _, dk, _ = R_[i]; I = Image.new('RGB', (5*(w+8)+8, h+(150 if not t else 40)), '#1c1422' if dk else '#f3ebd9'); d = ImageDraw.Draw(I); fg, dm = ('#e88cff', '#d8c8e4') if dk else ('#8c2a1c', '#6b513a')
        if not t: label(d, 20, 8, n, F(42, 1), fg); label(d, 40+d.textlength(n, F(42, 1)), 24, u, F(28), dm)
        for j, (_, s) in enumerate(STEP): I.paste(out[q*5+j], (8+j*(w+8), 70 if not t else 0)); label(d, 22+j*(w+8), h+(80 if not t else 4), f'{j+1}. {s}', F(28 if not t else 16, 1), dm)
        I.save((f'test_ritual_{i+1}.png') if t else f'ritual_{i+1}.png')
        if not t:
            fr = out[len(J)+q*N:len(J)+(q+1)*N]; fr = [Image.new('RGB', (520, 490), '#1c1422' if dk else '#f3ebd9') if 0 else f for f in fr]; O = []
            for k, f in enumerate(fr): c = Image.new('RGB', (520, 486), '#1c1422' if dk else '#f3ebd9'); c.paste(f, (0, 0)); label(ImageDraw.Draw(c), 14, 438, n, F(28, 1), fg); O.append(c)
            pal = O[int(N*.8)].quantize(128, dither=0) if 0 else None; O = [o.quantize(160, method=Image.Quantize.MEDIANCUT, dither=Image.Dither.NONE) for o in O]; O[0].save(f'ritual_{i+1}.gif', save_all=True, append_images=O[1:], duration=[140]*(N-1)+[1400], loop=0, disposal=1)
    if t: ims = [Image.open(f'test_ritual_{i+1}.png') for i in S_]; S = Image.new('RGB', (ims[0].width, sum(m.height for m in ims))); y = 0; [S.paste(m, (0, k*m.height)) for k, m in enumerate(ims)]; S.save('test_rituals.png')
