"""หน้าตาผู้เล่นให้เลือกตอนแต่งตัว (ภาพออกแบบ ยังไม่อยู่ในเกม)   python faces.py [t]
วาดหน้าเป็นภาพแผ่นเดียวแล้วแปะลงผิวหัวจริง ใช้ตัววาดผมจาก concepts/hair/modern.py"""
import os, sys, math
_D = os.path.dirname(os.path.abspath(__file__)); _H = os.path.join(_D, '..', 'hair'); sys.path.insert(0, _H)
_s = open(os.path.join(_H, 'modern.py'), encoding='utf8').read()
_a = "C[fc & (eyes | ((np.abs(rr-.29) < .022) & (q[1] < -.16)))] = .008"; assert _s.count(_a) == 1
_n = __name__; __name__ = 'modern_src'; exec(compile(_s.replace(_a, "C = paint(C, fc, q)"), 'modern.py', 'exec')); __name__ = _n; D = _D
from PIL import Image, ImageDraw, ImageFont, ImageFilter
N_ = 1000; R_ = .62; TEX = None
INK = (26, 17, 15); LIP = (150, 58, 52)
def paint(C, fc, q):
    a = np.asarray(TEX, np.float32)/255; i = lambda v: np.clip((v/R_+1)/2*(N_-1), 0, N_-1).astype(int); t = a[i(-q[1]), i(q[0])]
    al = (t[..., 3]*fc)[..., None]; return C*(1-al)+t[..., :3]**2.2*al
hx = lambda c: ((c >> 16) & 255, (c >> 8) & 255, c & 255)
class Face:
    """ผืนวาดหน้า หน่วยเดียวกับหัว (กว้างสูง -.6 ถึง .6)"""
    def __init__(s, sk): s.I = Image.new('RGBA', (N_, N_), (*sk, 0)); s.sk = sk
    def P(s, p): return [((x/R_+1)/2*N_, (1-y/R_)/2*N_) for x, y in p]
    def lay(s, fn, blur=0, a=1.):
        L = Image.new('L', (N_, N_)); fn(ImageDraw.Draw(L)); L = L.filter(ImageFilter.GaussianBlur(blur)) if blur else L; return L.point(lambda v: int(v*a)) if a < 1 else L
    def put(s, m, c): s.I = Image.alpha_composite(s.I, Image.merge('RGBA', [Image.new('L', (N_, N_), v) for v in c]+[m]))
    def poly(s, p, c, blur=0, a=1.): s.put(s.lay(lambda d: d.polygon(s.P(p), fill=255), blur, a), c)
    def dot(s, x, y, rx, ry, c, blur=0, a=1.): s.poly([(x+rx*math.cos(t/24*math.pi), y+ry*math.sin(t/24*math.pi)) for t in range(48)], c, blur, a)
    def line(s, p, w0, w1, c, blur=0, a=1., mid=None):
        """เส้นปลายเรียว w0 ต้น w1 ปลาย mid กลาง"""
        if len(p) < 8: p = [((1-j/70)*u[0]+j/70*v[0], (1-j/70)*u[1]+j/70*v[1]) for u, v in zip(p, p[1:]) for j in range(71)]
        def f(d):
            n = len(p)
            for i, (x, y) in enumerate(p):
                t = i/(n-1); w = w0+(w1-w0)*t if mid is None else (w0+(mid-w0)*math.sin(t*math.pi/2*2) if t < .5 else w1+(mid-w1)*math.sin(t*math.pi)); (X, Y), = s.P([(x, y)]); r = w/2/R_/2*N_; d.ellipse((X-r, Y-r, X+r, Y+r), fill=255)
        s.put(s.lay(f, blur, a), c)
def bz(*p, n=70):
    o = []
    for i in range(n+1):
        q = [V(*x) for x in p]; t = i/n
        while len(q) > 1: q = [a*(1-t)+b*t for a, b in zip(q, q[1:])]
        o.append(tuple(q[0]))
    return o
mul = lambda c, k: tuple(int(min(255, v*k)) for v in c)
def eye(f, s, k, iris=(58, 34, 22), x=.215, y=.085):
    """ดวงตา: w กว้าง u บน l ล่าง tilt เชิดหาง ir รัศมีตาดำ lash หนาขอบบน fl ขนตา lid เส้นชั้นตา look มองข้าง"""
    X = lambda p: [(s*(x+a*math.cos(T)-b*math.sin(T)), y+a*math.sin(T)+b*math.cos(T)) for a, b in p]; T = rad(k.get('tilt', 0)); w, u, l = k['w'], k['u'], k['l']; sh = k.get('sh', 0)
    if k.get('kind') == 'oval':
        f.dot(s*x, y, w, u, INK); f.dot(s*x-w*.32, y+u*.42, w*.34, u*.24, (255, 255, 255)); f.dot(s*x+w*.3, y-u*.5, w*.18, u*.13, (255, 255, 255), a=.7); return
    if k.get('kind') == 'shut': c = bz(*X([(-w, 0), (-w*.4, u*1.9), (w*.4, u*1.9), (w, 0)])); f.line(c, .022, .022, INK, mid=.045); [f.line(X([(w*(.78+.16*i), u*(.35-.3*i)), (w*(1.12+.16*i), u*(.62-.5*i))]), .02, .008, INK) for i in range(k.get('fl', 0))]; return
    top = [(-w, -l*.15), (-w*(.62-sh), u*1.32), (w*(.42+sh), u*1.36), (w, l*.1)]; bot = [(w, l*.1), (w*.55, -l*1.3), (-w*.5, -l*1.25), (-w, -l*.15)]; up, lo = bz(*X(top)), bz(*X(bot))
    f.poly(up+lo, (252, 248, 242)); M_ = f.lay(lambda d: d.polygon(f.P(up+lo), fill=255)); ir = k['ir']; cx = s*x+k.get('look', 0); cy = y+k.get('iy', 0)
    G = Face(f.sk); G.dot(cx, cy, ir, ir*1.12, mul(iris, .42)); G.dot(cx, cy, ir*.86, ir*.98, iris); G.dot(cx, cy-ir*.42, ir*.62, ir*.52, mul(iris, 1.75), 9, .8); G.dot(cx, cy, ir*.44, ir*.5, (14, 9, 9)); G.poly([(a, b-.0) for a, b in up]+[(a, b-u*.42) for a, b in up[::-1]], (40, 22, 26), 5, .42)
    G.dot(cx-ir*.36, cy+ir*.42, ir*.27, ir*.3, (255, 255, 255)); G.dot(cx+ir*.4, cy-ir*.42, ir*.14, ir*.15, (255, 255, 255), a=.85)
    A = G.I.copy(); A.putalpha(Image.composite(A.getchannel('A'), Image.new('L', A.size), M_)); f.I = Image.alpha_composite(f.I, A)
    h = k.get('lash', .035); f.line(up, h*.55, h*.8, INK, mid=h*1.15); f.line(lo[4:46], .006, .004, mul(f.sk, .45), a=.75, mid=.012)
    for i in range(k.get('fl', 0)): a = up[66-i*8]; dx = s*(.055-.012*i); f.line(bz(a, (a[0]+dx*.6, a[1]+.004), (a[0]+dx, a[1]+.034+.008*i)), h*.6, .004, INK)
    if k.get('wing'): f.line(bz(up[-6], (up[-1][0]+s*.03, up[-1][1]+.008), (up[-1][0]+s*k['wing'], up[-1][1]+k['wing']*.62)), h, .005, INK)
    if k.get('lid', 1): f.line([(a, b+.036+.012*math.sin(i/70*math.pi)) for i, (a, b) in enumerate(up)][10:64], .004, .006, mul(f.sk, .55), a=.8, mid=.011)
    if k.get('bag'): f.line([(a, b-.03) for a, b in lo[14:56]], .006, .006, mul(f.sk, .62), 2, .7, .014)
def brow(f, s, k, x=.215, c=(34, 23, 19)):
    y, w, t = k.get('y', .27), k.get('w', .135), k.get('t', .046); d, ar = k.get('d', 0), k.get('ar', .03)      # d>0 = ขมวด
    if s > 0 and 'up' in k: y += k['up']; ar += .02
    p = bz((s*(x-w), y-d), (s*(x-w*.2), y+ar), (s*(x+w*.4), y+ar*1.5+d*.7), (s*(x+w), y-.012+d*.9)); cut = k.get('cut'); f.line(p, t*.8, t*.2, c, mid=t)
    if cut and s > 0: f.line([(s*(x+w*.38), y-.05+d), (s*(x+w*.56), y+.11+d)], .02, .02, f.sk)
def nose(f, k=0):
    c = mul(f.sk, .66); y = -.075
    if k == 0: f.line(bz((-.045, y), (0, y-.034), (.045, y)), .006, .006, c, mid=.017)
    elif k == 1: f.line(bz((.018, y+.1), (.05, y), (-.02, y-.012)), .005, .008, c, mid=.017)
    else: f.line(bz((-.06, y+.012), (-.05, y-.028), (0, y-.014), (.05, y-.028), (.06, y+.012)), .008, .008, c, mid=.02)
    f.dot(-.012, y+.05, .02, .014, (255, 255, 255), 7, .35)
def mouth(f, k, y=-.255):
    ln = lambda p, m=.022: f.line(bz(*p), .008, .008, (92, 32, 28), mid=m); sk = mul(f.sk, .7)
    if k == 'smile': ln([(-.125, y+.03), (-.05, y-.045), (.05, y-.045), (.125, y+.03)], .026)
    elif k == 'smirk': ln([(-.09, y-.012), (0, y-.03), (.07, y-.016), (.13, y+.052)], .027); f.line(bz((.15, y+.03), (.165, y+.055), (.15, y+.085)), .005, .005, sk, mid=.012)
    elif k == 'flat': ln([(-.085, y), (-.02, y+.004), (.03, y+.004), (.085, y)], .022); f.line([(-.035, y-.05), (.035, y-.05)], .005, .005, sk, mid=.012)
    elif k == 'frown': ln([(-.11, y-.028), (-.04, y+.026), (.04, y+.026), (.11, y-.028)], .028); f.line([(-.035, y-.055), (.035, y-.055)], .005, .005, sk, mid=.013)
    elif k == 'small': ln([(-.05, y+.012), (-.02, y-.02), (.02, y-.02), (.05, y+.012)], .02)
    elif k == 'cat': ln([(-.1, y+.022), (-.075, y-.035), (-.02, y-.035), (0, y+.01)], .02); ln([(0, y+.01), (.02, y-.035), (.075, y-.035), (.1, y+.022)], .02)
    elif k in ('laugh', 'fang'):
        a, b = bz((-.135, y+.045), (-.05, y+.02), (.05, y+.02), (.135, y+.045)), bz((.135, y+.045), (.1, y-.12), (-.1, y-.12), (-.135, y+.045)); f.poly(a+b, (104, 26, 30)); M_ = f.lay(lambda d: d.polygon(f.P(a+b), fill=255)); G = Face(f.sk); G.dot(0, y-.105, .08, .05, (232, 116, 112)); G.poly(a+[(.14, y-.004), (-.14, y-.004)], (255, 252, 246))
        if k == 'fang': G.poly([(.05, y), (.09, y), (.07, y-.042)], (255, 252, 246))
        A = G.I; A.putalpha(Image.composite(A.getchannel('A'), Image.new('L', A.size), M_)); f.I = Image.alpha_composite(f.I, A); f.line(a, .012, .012, (92, 32, 28), mid=.018)
    elif k == 'grit':
        a, b = bz((-.12, y+.03), (-.05, y+.05), (.05, y+.05), (.12, y+.03)), bz((.12, y-.035), (.05, y-.02), (-.05, y-.02), (-.12, y-.035)); f.poly(a+b, (252, 248, 240)); f.line(a+b+a[:2], .018, .018, (72, 24, 24)); f.line([(-.115, y+.008), (.115, y+.008)], .009, .009, (72, 24, 24)); [f.line([(x, y+.04), (x, y-.022)], .008, .008, (72, 24, 24)) for x in (-.075, -.036, 0, .036, .075)]
    elif k in ('lips', 'red'):
        c = (196, 40, 48) if k == 'red' else (206, 104, 98); W_ = .088; a = bz((-W_, y), (-.05, y+.038), (-.018, y+.048), (0, y+.024))+bz((0, y+.024), (.018, y+.048), (.05, y+.038), (W_, y)); b = bz((W_, y), (.045, y-.062), (-.045, y-.062), (-W_, y)); f.poly(a+b, c); f.line(bz((-W_, y+.004), (-.03, y-.012), (.03, y-.012), (W_, y+.004)), .008, .008, mul(c, .5), mid=.013); f.dot(-.012, y-.026, .03, .008, (255, 255, 255), 4, .5)
def mark(f, k):
    if k == 'blush': [f.dot(s*.31, -.085, .075, .05, (236, 96, 88), 16, .55) for s in (-1, 1)]
    elif k == 'shy': [f.dot(s*.31, -.08, .075, .05, (236, 88, 82), 15, .6) or [f.line([(s*.31+d-.012, -.105), (s*.31+d+.012, -.06)], .008, .008, (198, 62, 58), a=.8) for d in (-.045, 0, .045)] for s in (-1, 1)]
    elif k == 'freck': [f.dot(s*(.29+a), -.05+b, .0085, .0085, mul(f.sk, .58), a=.85) for s in (-1, 1) for a, b in ((0, 0), (.05, .018), (.1, -.006), (.026, -.04), (.078, -.045))]
    elif k == 'mole': f.dot(.27, -.06, .013, .013, (52, 28, 22))
    elif k == 'scar': f.line(bz((-.17, .36), (-.2, .15), (-.235, -.13)), .008, .006, (214, 118, 100), mid=.03); f.line(bz((-.166, .34), (-.196, .15), (-.23, -.11)), .003, .003, (246, 178, 156), mid=.009); [f.line([(-.175-i*.02-.028, .29-i*.13), (-.175-i*.02+.028, .305-i*.13)], .008, .008, (190, 92, 78)) for i in range(4) if i != 1]
    elif k == 'cheek': [f.line([(.27+i*.055, -.02-i*.012), (.34+i*.055, -.12-i*.012)], .007, .005, (205, 108, 92), mid=.021) for i in range(2)]
    elif k == 'war': [f.line(bz((s*.2, -.06+i*-.062), (s*.32, -.047+i*-.062), (s*.43, -.026+i*-.062)), .036, .014, (178, 32, 26), a=.93) for s in (-1, 1) for i in range(2)]
    elif k == 'powder': [f.dot(s*.315, -.095, .09, .08, (250, 242, 222), 8, .8) for s in (-1, 1)]; f.dot(0, .4, .055, .04, (250, 242, 222), 8, .8)
    elif k == 'bless': [f.dot(x, y, .017, .017, (252, 246, 232)) for x, y in ((0, .345), (-.045, .345), (.045, .345), (-.022, .385), (.022, .385), (0, .425))]
    elif k == 'yant': [f.line(p, .011, .011, (44, 34, 40), a=.9) for p in (bz((-.05, .345), (0, .47), (.05, .345)), bz((-.05, .345), (0, .32), (.05, .345)), bz((0, .43), (.02, .455), (-.02, .47), (0, .5)))]; f.dot(0, .372, .014, .014, (44, 34, 40))
E1 = dict(oval=dict(kind='oval', w=.056, u=.112, l=0), sharp=dict(w=.118, u=.058, l=.05, tilt=7, ir=.055, lash=.042, iy=.004), round=dict(w=.112, u=.098, l=.082, tilt=2, ir=.082, lash=.04), mono=dict(w=.112, u=.032, l=.034, tilt=5, ir=.046, lash=.036, lid=0, iy=-.002), fierce=dict(w=.12, u=.034, l=.05, tilt=13, ir=.048, lash=.052, sh=.1, iy=-.008), sleepy=dict(w=.112, u=.03, l=.06, tilt=-4, ir=.06, lash=.044, iy=-.018, bag=1), doe=dict(w=.12, u=.1, l=.08, tilt=6, ir=.084, lash=.05, fl=3), fox=dict(w=.128, u=.052, l=.042, tilt=15, ir=.055, lash=.044, wing=.07), soft=dict(w=.112, u=.074, l=.062, tilt=-3, ir=.068, lash=.036), shut=dict(kind='shut', w=.105, u=.038, l=0), shutf=dict(kind='shut', w=.105, u=.038, l=0, fl=2), side=dict(w=.115, u=.05, l=.05, tilt=4, ir=.054, lash=.044, look=.034), down=dict(w=.114, u=.066, l=.058, tilt=0, ir=.066, lash=.044, fl=2, iy=-.018))
B1_ = dict(soft=dict(t=.036, y=.27, ar=.03, d=-.018), thick=dict(t=.066, y=.262, d=.012, w=.142), angry=dict(t=.062, y=.258, d=.05, w=.142), arch=dict(t=.032, y=.272, ar=.045, d=-.008), up=dict(t=.05, y=.262, d=.012, up=.055), sad=dict(t=.036, y=.275, d=-.035, ar=.03), cut=dict(t=.056, y=.262, d=.028, cut=1), straight=dict(t=.052, y=.25, ar=.008, d=0))
K1, K2, K3, K4, K5 = 0xF2CFA4, 0xDDA873, 0xC98F5C, 0xA56B42, 0xFFDDBE
BR, DB, AM, BL, GN, RD, GY, VT = 0x6E3E20, 0x3C2418, 0xB8741E, 0x2F86D0, 0x3F9A5C, 0xB02820, 0x7A8694, 0x8A54C8
# ชื่อ ตา คิ้ว ปาก จมูก ลาย สีตา ผิว ผม ชุด
L_ = [('ยิ้มแย้ม', 'round', 'soft', 'smile', 0, [], BR, K2, 0, 'v'), ('คมเข้ม', 'sharp', 'thick', 'smirk', 1, [], DB, K2, 1, 'dark'), ('ตี๋ตาชั้นเดียว', 'mono', 'straight', 'smile', 0, [], DB, K1, 4, 'v'), ('ขุนศึก', 'fierce', 'thick', 'flat', 2, [], DB, K3, 21, 'dark'),
      ('กวน ๆ', 'side', 'up', 'fang', 0, [], AM, K2, 3, 'v'), ('ง่วงนอน', 'sleepy', 'soft', 'flat', 0, [], BR, K1, 2, 'v'), ('นักรบแผลเป็น', 'sharp', 'cut', 'frown', 2, ['scar'], DB, K3, 23, 'dark'), ('ดุดัน', 'fierce', 'angry', 'grit', 2, ['war'], RD, K4, 25, 'dark'),
      ('ร่าเริง', 'round', 'arch', 'laugh', 0, ['blush'], AM, K1, 10, 'green'), ('หน้าหวาน', 'doe', 'arch', 'lips', 0, ['blush'], BR, K5, 9, 'pink'), ('ตาจิ้งจอก', 'fox', 'arch', 'red', 1, ['mole'], AM, K5, 14, 'pink'), ('เรียบร้อย', 'soft', 'soft', 'small', 0, ['bless'], DB, K2, 16, 'green'),
      ('ขี้อาย', 'down', 'sad', 'small', 0, ['shy'], VT, K5, 11, 'pink'), ('แก้มกระ', 'round', 'soft', 'cat', 0, ['freck'], GN, K1, 6, 'pink'), ('ตายิ้ม', 'shutf', 'soft', 'laugh', 0, ['powder'], BR, K2, 15, 'green'), ('เย็นชา', 'sharp', 'straight', 'flat', 1, [], BL, K5, 17, 'dark')]
def tex(e, b, m, n, mk, ic, sk, hair=None):
    f = Face(hx(sk)); [mark(f, k) for k in mk if k != 'scar']
    if n is not None: nose(f, n)
    if m: mouth(f, m)
    for s in (-1, 1):
        if e: eye(f, s, E1[e], hx(ic))
        if b: brow(f, s, B1_[b])
    [mark(f, k) for k in mk if k == 'scar']; return f.I
def job_(a):
    global TEX, SKIN
    i, kw = a; n, e, b, m, no, mk, ic, sk, h, cl = L_[i]; TEX = tex(e, b, m, no, mk, ic, sk); SKIN = sk; return shot(LM[h][1], cl, LM[h][3], **kw)[0]
if __name__ == '__main__':
    from multiprocessing import Pool
    t = 't' in sys.argv; w, h = 480, 480
    with Pool(8) as p: R = p.map(job_, [(i, dict(yaw=-17, W=w, H=h, ss=1 if t else 2, el=4, aim=(0, .06, 0), fov=2.35)) for i in range(16)], 1)
    S = Image.new('RGB', (4*(w+14)+14, 116+4*(h+78)), '#16191c'); d = ImageDraw.Draw(S); label(d, 26, 22, 'หน้าตาให้เลือก 16 แบบ', F(56), '#ffcf5a'); BGs = ('#8a6a48', '#4d6f5c', '#4f6d7c', '#7a5560')
    for i, im in enumerate(R):
        x, y = 14+i % 4*(w+14), 112+i//4*(h+78); bg = Image.new('RGB', (w, h), BGs[(i+i//4) % 4]); bg.paste(im, (0, 0), im); m = Image.new('L', (w, h)); ImageDraw.Draw(m).rounded_rectangle((0, 0, w-1, h-1), 22, fill=255); S.paste(bg, (x, y), m); label(d, x+10, y+h+8, '%d. %s' % (i+1, L_[i][0]), F(36), '#ffffff'); im.save('part_%d.png' % (i+1))
    S.save('sheet_faces.png')
