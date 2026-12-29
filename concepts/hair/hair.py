"""ทรงผมใหม่ 12 ทรง  ใช้ชุดคำสั่งเดียวกับ src/shared/Wardrobe.lua (lay, lock, fan, comb, hang ...) จึงย้ายลงเกมได้ตรง ๆ
python hair.py [t] = ภาพทดสอบเร็ว"""
import os, sys, math, random
D = os.path.dirname(os.path.abspath(__file__)); [sys.path.insert(0, D+'/../'+p) for p in ('look', 'world_models')]
from scene import praster, cam, dirs, np, V, rgb, gaussian_filter, Image, ImageDraw
from k3 import label; from PIL import ImageFont
sin, cos, rad, pi = math.sin, math.cos, math.radians, math.pi; mix = lambda a, b, t: a+(b-a)*t; hi = lambda i: 2 if i % 3 == 1 else 1
GOLD, RED, SKIN = 0xE2B04A, 0xB03028, 0xD09A6C
CAP = (.655, .51, .655, 0, .2, .09, 3.6); TOP = (.6, .35, .6, 0, .33, .02, 3.2); BACK = (.69, .95, .38, 0, -.36, .42, 3.4); SH = (.63, .5, .63, 0, .125, .04, 3.6)
def rx(a, b, c):
    a, b, c = map(rad, (a, b, c)); X = np.array([[1, 0, 0], [0, cos(a), -sin(a)], [0, sin(a), cos(a)]]); Y = np.array([[cos(b), 0, sin(b)], [0, 1, 0], [-sin(b), 0, cos(b)]]); Z = np.array([[cos(c), -sin(c), 0], [sin(c), cos(c), 0], [0, 0, 1]]); return X@Y@Z
class K(list):
    """รายการชิ้น (ชนิด, กลาง, ขนาด, มุม, สี[, ความเหลี่ยม])"""
    def E(s, x, y, z, a, b, c, r=(0, 0, 0), t=1, k='e'): s.append((k, V(x, y, z), V(a, b, c), r if isinstance(r, np.ndarray) else rx(*r), t))
    def ring(s, c, r, th, t, tilt=0, n=22):
        R = rx(tilt, 0, 0); P = [V(*c)+R@V(r*sin(i*2*pi/n), 0, r*cos(i*2*pi/n)) for i in range(n+1)]; [lock(s, a, b, R@V(0, 1, 0), th, th, t, 1.5) for a, b in zip(P, P[1:])]
    def S(s, c, t): s.append(('s', V(c[3], c[4], c[5]), V(c[0], c[1], c[2])*2, np.eye(3), t, c[6]))
def surf(c, d):
    q = c[6]; d = V(*d); p = d/(np.abs(d)**q).sum()**(1/q); n = np.sign(p)*np.abs(p)**(q-1)/V(*c[:3]); return V(c[3], c[4], c[5])+p*V(*c[:3]), n/np.linalg.norm(n)
def lock(k, a, b, nor, w, th, t, over=1.75):
    y = b-a; L = np.linalg.norm(y); y = y/L; x = np.cross(y, nor); x /= np.linalg.norm(x); m = (a+b)/2; k.E(*m, w, L*over, th, np.stack([x, y, np.cross(x, y)], 1), t)
def lay(k, c, fn, n, w, th, t, u0=0, u1=None):
    u1 = u0 if u1 is None else u1
    def at(q): p, m = surf(c, fn(q)); return p+m*(u0+(u1-u0)*q), m
    a = at(0)[0]
    for i in range(1, n+1): b = at(i/n)[0]; mid, m = at((i-.5)/n); lift, d = (mid-(a+b)/2)*.6, b-a; lock(k, a+lift-d*(.08 if i == 1 else .36), b+lift+d*(.08 if i == n else .36), m, w, th, t, 1); a = b
def fan(n, a0, a1, fn): [fn(rad(a0+(a1-a0)*i/max(n-1, 1)), i) for i in range(n)]
def gather(k, n, ty, tz, half=False, tx=0):
    def f(a, i): c = cos(a); y0 = mix(.35 if half else -.1, .72, c) if c > 0 else mix(-.1, -.55, -c); lay(k, CAP, lambda t: (mix(sin(a), tx+sin(a)*.14, t), mix(y0, ty, t), mix(-c, tz, t)), 4, .3, .09, hi(i))
    fan(n, -115 if half else -180+180/n, 115 if half else 180-180/n, f)
def comb(k, c, n, x1, t0, t1, seg, pinch=0, th=.12, u0=0):
    for i in range(n): x = (i/(n-1)*2-1)*x1; lay(k, c, lambda t: (x*(1-t*pinch), sin(rad(mix(t0, t1, t))), -cos(rad(mix(t0, t1, t)))), seg, x1*2/n, th, hi(i), u0, 0)
def sweep(k, s, x0, rows, y1=.1, c=CAP, u0=0, u1=0, w=.36):
    for i in range(rows): z = -.86+i*1.7/(rows-1); lay(k, c, lambda t: (mix(x0, s, t), mix(1, y1, t*t), z+t*.12), 3, w, .12, hi(i), u0, u1)
def bun(k, x, y, z, r, tilt=False, h=.93):
    k.E(x, y, z, r*2, r*2*h, r*2)
    for i in range(6):
        def f(t, a0=i*pi/3): a, e = a0+t*1.5, mix(-.8, 1.35, t); u, v = sin(e), cos(e)*cos(a); u, v = (-v, u) if tilt else (u, v); return cos(e)*sin(a), u, v
        lay(k, (r, r*h, r, x, y, z, 2), f, 3, r*.62, r*.24, i % 2+1)
def hang(k, P, r, n):
    for j in range(n):
        a = j/n*2*pi; o = V(sin(a)*r*.5, 0, cos(a)*r*.5)
        for i in range(len(P)-1): e = i == len(P)-2; lock(k, V(*P[i])+o*(.6 if i == 0 else 1), V(*P[i+1])+o*(.25 if e else 1), V(sin(a), .01, cos(a)), r*1.25*(.8 if e else 1), r*.9, j % 2+1, 1.6)
def curtain(k, wave=0, low=-.92, c=BACK):
    k.S(c, 1)
    for i in range(9): x = i/8*2-1; lay(k, c, lambda t: (x*.95+sin(t*9+i)*wave, mix(.75, low, t), .55 if abs(x) > .9 else 1), 6 if wave else 4, .24, .12, hi(i))
    for s in (-1, 1):
        for i in range(2): lay(k, c, lambda t: (s, mix(.8, low, t), (.15 if i == 0 else -.6)+sin(t*9+i*2)*wave), 6 if wave else 4, .26, .12, i+1)
def curve(P, n):
    P = [V(*p) for p in P]; P = [2*P[0]-P[1]]+P+[2*P[-1]-P[-2]]; o = []
    for i in range(n): u = i/(n-1)*(len(P)-3); j = min(int(u), len(P)-4); t = u-j; a, b, c, d = P[j:j+4]; o.append(.5*(2*b+(c-a)*t+(2*a-5*b+4*c-d)*t*t+(3*b-a-3*c+d)*t**3))
    return o
def braid(k, P, n, w, nor=None, tie=RED, taper=.35):
    """เปีย: ปอยสลับซ้ายขวาไปตามเส้น"""
    Q = curve(P, n)
    for i, p in enumerate(Q):
        y = Q[min(i+1, n-1)]-Q[max(i-1, 0)]; y /= np.linalg.norm(y); nn = V(*(nor(p) if callable(nor) else nor or (0, 0, -1))); x = np.cross(y, nn); x /= np.linalg.norm(x); q = 1 if i % 2 else -1; f = w*(1-taper*i/n); d = y*cos(rad(38))+x*q*sin(rad(38)); e = np.cross(d, nn); e /= np.linalg.norm(e); k.E(*(p+x*q*f*.2), f*.72, f*1.12, f*.78, np.stack([e, d, np.cross(e, d)], 1), i % 2+1)
    if tie: p = Q[-1]; k.E(*p, w*.62, w*.42, w*.62, t=tie); k.E(p[0], p[1]-w*.62, p[2], w*.5, w*1.05, w*.5)
    return Q
def flower(k, x, y, z, r, c=0xFFF3DC, m=0xF2B632, n=5, nor=(1, .15, -.3)):
    w = V(*nor)/np.linalg.norm(nor); u = np.cross(w, V(0, 1, 0)); u /= np.linalg.norm(u); v = np.cross(u, w)
    for i in range(n): a = i*2*pi/n; d = u*cos(a)+v*sin(a); lock(k, V(x, y, z)+d*r*.15, V(x, y, z)+d*r, w, r*.72, r*.26, c, 1.1)
    k.E(*(V(x, y, z)+w*r*.12), r*.42, r*.42, r*.42, t=m)
cap = lambda k: k.S(CAP, 1); shaved = lambda k: k.S((.619, .5, .619, 0, .125, .055, 3.6), 's')
WING = (.64, .4, .64, 0, .32, .03, 3.2)
def h1(k):
    shaved(k); k.S(TOP, 1)
    for s in (-1, 1): sweep(k, s, .03*s, 6, .18, WING, .0, .15, .3)
    for s in (-1, 1): [lay(k, WING, lambda t: (s*mix(.05+i*.05, .92-i*.1, t), 1, mix(-.5-i*.2, -1, t)), 3, .22, .13, i+1, .02, .13) for i in range(2)]
    [lay(k, WING, lambda t: ((i-2)*.42, mix(1, .1, t*t), 1), 2, .3, .12, hi(i), 0, .1) for i in range(5)]
def h2(k): shaved(k); c = (.52, .5, .57, 0, .44, .06, 2.8); k.S(c, 1); comb(k, c, 7, .85, 18, 168, 5, .15, .15, .05)
def h3(k):
    cap(k); comb(k, CAP, 9, .86, 48, 190, 5, .7, .13, .03); k.S((.69, .1, .69, 0, .3, .055, 3.6), RED); k.E(0, .3, .79, .26, .22, .2, t=RED)
    for s in (-1, 1): lock(k, V(s*.05, .28, .8), V(s*.34, -.42, 1.0), V(0, 0, 1), .17, .05, RED, 1.2); lay(k, CAP, lambda t: (s*mix(.35, .86, t), mix(.95, -.05, t), -1), 3, .15, .12, 2, .05, .1)
    k.ring((0, .52, .74), .13, .09, GOLD, 70, 12); hang(k, [(0, .52, .74), (0, .58, .98), (.02, .3, 1.16), (.03, -.05, 1.18)], .2, 5); k.E(0, .3, -.66, .2, .2, .1, (0, 0, 45), GOLD, 'b')
def h4(k):
    cap(k); gather(k, 14, 1, .02); k.ring((0, .76, .09), .25, .11, GOLD, 0, 16)
    for i in range(5): r = .33-i*.05; k.ring((0, .9+i*.17, .09), r*.62, r*.72, i % 2+1, 6*(-1)**i, 12); k.E(0, .9+i*.17, .09, r*1.4, .2, r*1.4)
    k.E(0, 1.72, .09, .17, .3, .17, t=2); k.E(0, 1.06, .09, 1.0, .07, .07, (0, 24, 10), GOLD, 'b'); [k.E(q*.5*cos(rad(24)), 1.06+q*.09, .09-q*.5*sin(rad(24)), .13, .13, .13, t=GOLD) for q in (-1, 1)]
def h5(k):
    cap(k); sweep(k, 1, -.25, 5, .25, u0=.05, u1=.05); sweep(k, -1, -.3, 5, .25, u0=.05, u1=.05)
    for i in range(6): x = -.8+i*.32; lay(k, CAP, lambda t: (mix(x*.75-.22, x+.14, t), mix(1.0, .2+.05*i, t), mix(-.5, -1, min(1, t*1.7))), 4, .33, .15, hi(i), .08, .06)
    [lay(k, CAP, lambda t: ((i-2)*.42, mix(.9, -.7, t), 1), 3, .3, .13, hi(i), .03, .03) for i in range(5)]
def h6(k):
    cap(k); curtain(k, .1, -.8); gather(k, 11, .95, .6, True); k.ring((0, .66, .5), .15, .1, GOLD, 40, 12); hang(k, [(0, .66, .5), (0, .98, .72), (0, .82, 1.02), (0, .3, 1.16), (0, -.1, 1.1)], .24, 6)
    for s in (-1, 1): lay(k, CAP, lambda t: (s*mix(.3, 1.0, t**.6), mix(1, -.75, t*t)+0, -1+.25*t), 5, .2, .14, 2, .06, .1); lay(k, CAP, lambda t: (s, mix(.5, -1, t), -.62+sin(t*7)*.1), 4, .24, .13, 1, .05, .06)
def h7(k):
    cap(k); gather(k, 16, 1, .35); [k.E(.29*sin(a), .72-.1*cos(a), .3+.27*cos(a), .13, .13, .13, t=0xFFF6E6 if i % 4 else 0xF2B632) for i in range(18) for a in (i*pi/9,)]; k.ring((0, .82, .33), .2, .1, GOLD, 20, 14); bun(k, 0, 1.08, .4, .3, h=1.12)
    k.E(0, 1.1, .4, 1.0, .06, .06, (0, 16, -12), GOLD, 'b'); flower(k, -.52, 1.23, .27, .15, GOLD, RED, 6, (-1, .2, -.6)); [k.E(-.56, 1.05-i*.1, .24, .06, .08, .06, t=GOLD) for i in range(3)]; [lay(k, CAP, lambda t: (s, mix(.4, -.55, t), -.72), 2, .1, .08, 2, .01, .04) for s in (-1, 1)]
def h8(k):
    cap(k); c = (.7, .74, .4, 0, -.2, .4, 3.4); curtain(k, 0, -.95, c)
    for s in (-1, 1): sweep(k, s, .03*s, 6, .3, WING, .06, .19, .3); [lay(k, WING, lambda t: (s*mix(.05+i*.05, .95-i*.1, t), 1, mix(-.5-i*.2, -1, t)), 3, .22, .13, i+1, .06, .16) for i in range(2)]; [lay(k, CAP, lambda t: (s, mix(.2, -1.3, t), -.62+i*.3), 3, .24, .12, i % 2+1, .03, .06) for i in range(3)]
    flower(k, -.8, .14, -.42, .2, 0xF0567A, 0xF2B632, 6, (-1, .1, -.55)); flower(k, -.82, -.08, -.26, .13, 0xFFF3DC, 0xF2B632, 5, (-1, 0, -.4))
def h9(k):
    cap(k); sweep(k, 1, -.4, 5, -.1); sweep(k, -1, -.44, 5, -.1); lay(k, CAP, lambda t: (mix(-.4, 1, t), mix(1, .35, t), -1), 4, .34, .16, 2, .03, .06); lay(k, CAP, lambda t: (mix(-.4, -1, t), mix(1, .4, t), -1), 3, .28, .14, 1, .03, .05)
    [lay(k, CAP, lambda t: (mix(1, -.5, t), mix(.5-i*.3, -.35, t), 1), 4, .28, .12, hi(i), .02, .02) for i in range(4)]; bun(k, -.58, -.22, .58, .34, True); k.ring((-.52, -.16, .5), .3, .08, GOLD, 80, 16)
    for a, b, c, r in ((-.84, .1, .12, .19), (-.92, -.14, .26, .16), (-.8, .3, -.04, .14)): flower(k, a, b, c, r, 0xFFC83A, 0xE88A1E, 6, (-1, .2, -.6))
def h10(k):
    cap(k); [sweep(k, s, .02*s, 5, -.2) for s in (-1, 1)]
    for s in (-1, 1): lay(k, CAP, lambda t: (s*mix(.04, .98, t**.7), mix(1, .1, t*t), -1), 4, .24, .13, 2, .04, .06); [lay(k, CAP, lambda t: (s*mix(.05, 1, t), mix(.7-i*.4, -.45, t), 1), 3, .3, .12, i+1, .02) for i in range(3)]; braid(k, [(s*.66, -.12, .22), (s*.84, -.46, .08), (s*.8, -.82, -.42), (s*.64, -1.25, -.66), (s*.6, -1.72, -.68)], 15, .3, lambda p: (s*.6, .1, -1)); k.ring((s*.7, -.18, .2), .13, .08, RED, 0, 12)
def h11(k):
    cap(k); [sweep(k, s, .02*s, 5, -.1) for s in (-1, 1)]; [lay(k, CAP, lambda t: ((i-3)*.3*(1-t*.6), mix(.8, -.4, t), 1), 3, .28, .12, hi(i), .02) for i in range(7)]; bun(k, 0, -.22, .78, .25, True)
    P = [surf((.68, .5, .68, 0, .2, .07, 3.2), (sin(a), .62+.22*cos(a), -cos(a)))[0] for a in (i*2*pi/14 for i in range(15))]; braid(k, P, 34, .29, lambda p: (p[0], .55, p[2]-.07), None, 0)
    [k.E(*(surf((.77, .58, .77, 0, .2, .07, 3.0), (sin(a), .64+.2*cos(a), -cos(a)))[0]), .12, .12, .12, t=GOLD) for a in (rad(q) for q in (-75, -45, -15, 15, 45, 75))]; [lay(k, CAP, lambda t: (s*.98, mix(.3, -.75, t), -.75), 3, .11, .09, 2, .02, .06) for s in (-1, 1)]
def h12(k):
    cap(k); sweep(k, 1, -.45, 5, -.25); sweep(k, -1, -.5, 5, -.1); lay(k, CAP, lambda t: (mix(-.45, 1, t), mix(1, .2, t*t), -1), 4, .36, .16, 2, .04, .07); lay(k, CAP, lambda t: (mix(-.45, -1, t), mix(1, .4, t), -1), 3, .26, .14, 1, .03, .05)
    [lay(k, CAP, lambda t: (mix(-1, .9, t), mix(.6-i*.3, -.5, t), 1), 4, .3, .13, hi(i), .02, .03) for i in range(4)]; Q = braid(k, [(.55, -.2, .55), (.86, -.42, .3), (.86, -.72, -.3), (.62, -1.1, -.7), (.52, -1.65, -.74), (.5, -2.15, -.7)], 22, .38, lambda p: (.5, .1, -1), GOLD, .4); [k.ring(tuple(Q[i]), .17-.01*j, .075, GOLD, 0, 12) for j, i in enumerate((7, 11, 15))]
    k.E(.8, .3, -.3, .08, .22, .36, (0, 0, -8), GOLD); k.E(.85, .3, -.3, .08, .12, .14, t=RED)
L = [('ผมปีก', 'ทรงโบราณ แสกกลาง ปลายเชิด', h1, 'v', 'โบราณ'), ('มหาดไทยยอดสูง', 'ไถข้าง เสยสูงแบบขุนนาง', h2, 'v', 'โบราณ'), ('นักรบคาดผ้าแดง', 'รวบหลัง ผ้าแดงคาดหน้าผาก', h3, 'dark', 'รบ'), ('มวยฤๅษี', 'มวยขดซ้อนชั้น ปิ่นทอง', h4, 'v', 'โบราณ'), ('หน้าม้าปัดข้าง', 'สั้นฟูนุ่ม แบบวัยรุ่น', h5, 'v', 'สั้น'), ('ขุนศึกผมยาว', 'รวบครึ่งหัว ปล่อยยาวหยัก', h6, 'dark', 'ยาว'),
     ('โซงโขดง', 'มวยสูงรัดพวงมาลัย ปิ่นทอง', h7, 'pink', 'มวย'), ('ปีกประบ่า', 'ยาวประบ่า ทัดดอกไม้', h8, 'green', 'ยาว'), ('มวยข้างจำปา', 'มวยต่ำข้างหู ดอกจำปา', h9, 'pink', 'มวย'), ('เปียคู่', 'เปียสองข้าง ผูกผ้าแดง', h10, 'green', 'เปีย'), ('เปียมงกุฎ', 'เปียพันรอบหัว ประดับทอง', h11, 'pink', 'เปีย'), ('เปียข้างรัดทอง', 'เปียยาวพาดไหล่ ปลอกทอง', h12, 'green', 'เปีย')]
CL = dict(v=(0xB9B2BE, 0x54505C), dark=(0x24405F, 0xD9A233), pink=(0xC8506A, 0xE8C05A), green=(0x3F7E5C, 0xE8C05A)); HC = (0x2C1D18, 0x5A3B2B)
def bust(k, cl, n0=0):
    """หัวกับช่วงอกแบบตัวละครในเกม"""
    c, e = CL[cl]; k.S((.6, .6, .6, 0, 0, 0, 3.6), 'face'); k.E(0, -.68, 0, .62, .3, .62, t='skin', k='c')
    if cl in 'v dark': k.S((1.0, 1.0, .5, 0, -1.72, 0, 9), c); [k.S((.48, 1.0, .5, s*1.5, -1.72, 0, 9), c) for s in (-1, 1)]; lock(k, V(-.36, -.72, -.5), V(0, -1.35, -.5), V(0, 0, -1), .1, .08, e, 1.15); lock(k, V(.36, -.72, -.5), V(0, -1.35, -.5), V(0, 0, -1), .1, .08, e, 1.15); k.E(0, -2.1, -.5, .08, 1.5, .06, t=e, k='b')
    else:
        k.S((1.0, 1.0, .5, 0, -1.72, 0, 9), 'skin'); [k.S((.44, 1.0, .46, s*1.46, -1.72, 0, 9), 'skin') for s in (-1, 1)]; k.S((1.03, .72, .53, 0, -2.05, 0, 12), c); k.E(0, -1.36, -.535, 2.0, .1, .06, t=e, k='b'); k.E(.22, -1.9, -.55, .62, 2.5, .07, (0, 0, 38), c, 'b'); k.E(-.02, -1.73, -.56, .07, 2.4, .08, (0, 0, 38), e, 'b'); k.E(-.62, -.74, 0, .74, .12, 1.12, t=c, k='b'); k.E(-.27, -.74, 0, .07, .13, 1.13, t=e, k='b')
        [k.E(s*1.46, -1.55, 0, .96, .16, .98, t=GOLD, k='b') for s in (-1, 1)]; [k.E(.52*sin(a), -.78-.12*cos(a), -.5*cos(a), .11, .11, .11, t=GOLD) for a in (rad(q) for q in range(-80, 81, 16))]
def supers(P, G, eye, R, fl, W, H):
    T, N, I = G; r, u, f = R
    for i, q in P:
        c, h, pw = q[1], q[2]/2, q[5]; C = V(*[(a, b, d) for a in (-1, 1) for b in (-1, 1) for d in (-1, 1)]).reshape(-1, 3)*h+c-eye; z = C@f; a = C@r/z*fl+W/2; b = H/2-C@u/z*fl; x0, x1, y0, y1 = max(0, int(a.min())), min(W, int(a.max())+2), max(0, int(b.min())), min(H, int(b.max())+2)
        if x1 <= x0 or y1 <= y0: continue
        X, Y = np.meshgrid((np.arange(x0, x1)+.5-W/2)/fl, (H/2-np.arange(y0, y1)-.5)/fl); d = (f+X[..., None]*r+Y[..., None]*u)/h; o = (eye-c)/h; F = lambda t: (np.abs(o+t[..., None]*d)**pw).sum(-1)
        lo, hi_ = [np.full(X.shape, v) for v in (((c-eye)@f)-h.max()*2.2, ((c-eye)@f)+h.max()*2.2)]; l0 = lo.copy()
        for _ in range(26): m1, m2 = lo+(hi_-lo)*.4, lo+(hi_-lo)*.6; g = F(m1) < F(m2); hi_ = np.where(g, m2, hi_); lo = np.where(g, lo, m1)
        tm = (lo+hi_)/2; ok = F(tm) < 1; a, b = l0, tm
        for _ in range(24): m = (a+b)/2; g = F(m) < 1; b = np.where(g, m, b); a = np.where(g, a, m)
        Z = T[y0:y1, x0:x1]; g = ok & (b < Z); Z[g] = b[g]; I[y0:y1, x0:x1][g] = i; p = o+b[g][:, None]*d[g]; n = np.sign(p)*np.abs(p)**(pw-1)/h; N[y0:y1, x0:x1][g] = n/np.linalg.norm(n, axis=-1, keepdims=True)
    return T, N, I
def gbuf(P, eye, R, fl, W, H): A = [i for i, q in enumerate(P) if q[0] != 's']; T, N, I = praster([P[i][:5] for i in A], eye, R, fl, W, H); I = np.where(I >= 0, np.array(A+[0])[I], -1).astype(np.int32); return supers([(i, q) for i, q in enumerate(P) if q[0] == 's'], (T, N, I), eye, R, fl, W, H)
def render(fn, cl='v', yaw=-28, W=480, H=520, ss=2, el=7, hc=HC, aim=(0, .12, 0), dist=13, fov=3.8, bg=None):
    """คืนภาพโปร่งใส หันหน้าตามมุม yaw"""
    k = K(); fn(k); nh = len(k); bust(k, cl); W *= ss; H *= ss; y, e = rad(yaw), rad(el); f = V(-sin(y)*cos(e), -sin(e), cos(y)*cos(e)); aim = V(*aim); eye = aim-f*dist; Rm = cam(eye, aim); fl = H*dist/fov; T, N, I = gbuf(k, eye, Rm, fl, W, H)
    c1, c2 = rgb(hc[0]), rgb(hc[1]); sk = rgb(SKIN); c2 = c1+(c2-c1)*.62; col = {1: c1, 2: c2, 's': sk+(c1-sk)*.55, 'skin': sk, 'face': sk}; C = ((np.array([col[q[4]] if q[4] in col else rgb(q[4]) for q in k])/255)**2.2)[I]; ish = (np.array([q[4] in (1, 2) for q in k]+[False]))[I] & (I >= 0); isg = np.array([q[4] == GOLD for q in k])[I]
    d = dirs(Rm, fl, W, H); p = eye+d*np.minimum(T, 99)[..., None]; g = I >= 0; q = p[..., 0], p[..., 1]; fc = np.array([z[4] == 'face' for z in k])[I] & g & (p[..., 2] < -.3)
    eyes = sum((((q[0]-s*.17)/.052)**2+((q[1]-.1)/.115)**2 < 1) for s in (-1, 1)) > 0; rr = np.hypot(q[0], (q[1]+.02)*1.05); mouth = (np.abs(rr-.29) < .022) & (q[1] < -.16); C[fc & (eyes | mouth)] = .008
    L = Rm[0]*-.55+V(0, .75, 0)-Rm[2]*.62; L /= np.linalg.norm(L); le = aim+V(0, -.4, 0)+L*30; lr = cam(le, le-L*30); n = 900*ss//2; lf = n*30/6.2; D_ = gbuf(k, le, lr, lf, n, n)[0]; v = p+N*.03-le; z = v@lr[2]; x_, y_ = v@lr[0]/z*lf+n/2, n/2-v@lr[1]/z*lf; sh = 0
    for a in range(12): w = 3.2*ss*math.sqrt((a+.5)/12)*1.6; sh = sh+(D_[np.clip(y_+w*sin(a*2.4), 0, n-1).astype(int), np.clip(x_+w*cos(a*2.4), 0, n-1).astype(int)] > z-.03)
    sh = sh/12; ao = np.zeros((H, W))
    for a in range(16): w = fl/dist*.32*math.sqrt((a+1)/16); jj = np.clip(np.arange(H)[:, None]+int(w*sin(a*2.4)), 0, H-1); ii = np.clip(np.arange(W)[None]+int(w*cos(a*2.4)), 0, W-1); v = p[jj, ii]-p; l2 = (v*v).sum(-1)+1e-4; ao += np.clip((v*N).sum(-1)/np.sqrt(l2)-.1, 0, 1)*(l2 < .5)*g[jj, ii]
    ao = np.clip(1-gaussian_filter(ao, ss)/16*1.9, .3, 1); lv = np.clip(N@L, 0, 1)*sh; vd = -d/np.linalg.norm(d, axis=-1, keepdims=True); hv = L+vd; hv /= np.linalg.norm(hv, axis=-1, keepdims=True); sp = np.clip((N*hv).sum(-1), 0, 1); rim = (1-np.clip((N*vd).sum(-1), 0, 1))**3*np.clip(.4+N@Rm[0], 0, 1)
    o = C*(V(1.0, .93, .82)*1.15*lv[..., None]+V(.62, .70, .86)*(.42+.3*N[..., 1:2])*ao[..., None]+V(.5, .4, .3)*.16); o += (sp**22*.16*ish*(.3+.7*sh)+sp**30*.5*isg*sh)[..., None]*V(1, .9, .75)+(rim*ao*(.10+.10*ish))[..., None]*V(1, .82, .55); o = np.clip(o*1.08, 0, None); o = (o*(2.51*o+.03))/(o*(2.43*o+.59)+.14); im = np.dstack([np.clip(o, 0, 1)**(1/2.2)*255, g*255]).astype(np.uint8)
    im = Image.fromarray(im, 'RGBA'); return im.resize((W//ss, H//ss), Image.LANCZOS), nh
def job(a): return render(*a[0], **a[1])
F = lambda s, b=1: ImageFont.truetype(r'C:\Windows\Fonts\%s.ttf' % ('LeelaUIb' if b else 'LeelawUI'), int(s))
if __name__ == '__main__':
    from multiprocessing import Pool
    t = 't' in sys.argv; ss = 1 if t else 2; w, h = 480, 500; J = [((f, c), dict(yaw=y, W=w if y > -90 else 340, H=h if y > -90 else 372, ss=ss, fov=3.8 if y > -90 else 3.1)) for _, _, f, c, _ in L for y in (-28, -205)]
    with Pool(6) as p: R = p.map(job, J, 1)
    S = Image.new('RGB', (6*(w+12)+12, 110+2*(h+120)), '#101a1e'); d = ImageDraw.Draw(S); label(d, 24, 22, 'ทรงผมใหม่ 12 ทรง', F(54), '#ffcf5a')
    for i, (n, u, _, _, _) in enumerate(L):
        x, y = 12+i % 6*(w+12), 110+i//6*(h+120); g = Image.linear_gradient('L').resize((w, h)); S.paste(Image.composite(Image.new('RGB', (w, h), '#6b4a34'), Image.new('RGB', (w, h), '#c79a6c'), g), (x, y)); im, c = R[i*2]; S.paste(im, (x, y), im); b = R[i*2+1][0]
        bx = Image.new('RGB', b.size, '#4a3428'); bx.paste(b, (0, 0), b); bx = bx.resize((150, 164), Image.LANCZOS); m = Image.new('L', bx.size); ImageDraw.Draw(m).rounded_rectangle((0, 0, 149, 163), 12, fill=255); S.paste(bx, (x+8, y+8), m); label(d, x+8, y+h+6, f'{i+1}. {n}', F(34), '#ffcf5a'); label(d, x+8, y+h+56, u, F(25, 0), '#e6ecee'); print(i+1, n, c, 'ชิ้น')
    S.save(D+('/test.png' if t else '/hair_options.png'))
