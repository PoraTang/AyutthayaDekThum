"""แม่ทัพทรงอยุธยา แนวภาพจำพระนเรศวร 4 แบบ (ภาพให้เลือก ยังไม่อยู่ในเกม)   python commander2.py <โฟลเดอร์> f1 b1 h1 e1 ..."""
from cast import *
import general as G
RIDE = [False]; YEL, DKG = 0xF6D27A, 0xA87A22
def pose(sw):
    if RIDE[0]: return dict(R=(2.35, 3.7, -1.2), L=(-1.7, 2.4, -1.3), fr=(.95, -.5), fl=(-.95, -.5))
    return dict(R=(2.3, 3.2, -1.35), L=(-1.75, 2.15, -.35), fr=(.85, -.6), fl=(-.85, .45)) if sw else dict(R=(2.1, 2.7, -1.15), L=(-1.7, 2.1, -.6), fr=(.85, -.5), fl=(-.85, .45))
def mala(m, c, t=GOLD, h=5, fold=True, plume=None, gemc=RD):    # หมวกปีกทรงพระมาลา ปีกข้างหนึ่งพับขึ้น
    m.cy(0, 1.0, .02, 2.34, .12, c); m.cy(0, .97, .02, 2.42, .07, t); m.cy(0, 1.08, .02, 1.5, .24, t); m.cy(0, 1.15, .02, 1.54, .09, gemc); m.cy(0, .8, .02, 1.36, .24, BLK, 1.5)
    n = h*2+1; D = lambda u: 1.4*(1-.3*u-.42*u**5)
    for i in range(n): m.cy(0, 1.3+.115*i, .02, D(i/n), .125, c, 1.04-.012*i)
    [m.cy(0, 1.3+.115*i, .02, D(i/n)+.05, .06, t) for i in (n//2, n-3)]; y = 1.3+.115*n; m.cy(0, y, .02, .6, .1, t); m.cy(0, y+.09, .02, .4, .12, t); m.cy(0, y+.2, .02, .22, .2, YEL); m.ball(0, y+.46, .02, .22, YEL)
    m.b(0, 1.1, -.8, .46, .6, .1, t, f=1.05); m.bc(0, 1.7, -.78, .33, .33, .1, YEL, (0, 0, 45)); m.bc(0, 1.4, -.88, .3, .3, .1, gemc, (0, 0, 45), 1.1); [m.b(q*.31, 1.12, -.77, .17, .36, .1, YEL) for q in (-1, 1)]
    if fold: m.bc(-1.1, 1.42, .02, .14, 1.06, 1.7, c, (0, 0, 10)); m.bc(-1.19, 1.42, .02, .06, .5, .5, t, (45, 0, 10)); m.bc(-1.2, 1.98, .02, .16, .1, 1.76, t, (0, 0, 10))
    if plume is not None: m.path([(-1.05, 1.5, .3), (-1.2, 2.3, .5), (-1.05, 2.9, .95), (-.8, 3.0, 1.5)], (.34, .44, .34), plume)
    m.two(.67, .06, -.06, .08, .9, .12, t)
def vine(m, w, y, z, c, n=3, dy=.42):    # ลายทองบนเสื้อ
    for j in range(n):
        for q in (-1, 1): m.bc(q*.56*w, y+dy*j, z, .2, .2, .05, c, (0, 0, 45)); m.bc(q*.32*w, y+dy*j+.2, z, .13, .13, .05, c, (0, 0, 45))
def collar(m, w, c, t): m.cy(0, 3.72, 0, 1.72, .2, t); m.cy(0, 3.88, 0, 1.42, .18, c); m.b(0, 3.5, -.56, 1.5, .3, .14, t); m.b(0, 3.3, -.58, .9, .24, .13, t, f=.94); [m.bc((i-2)*.32, 3.6-.05*(2-abs(i-2)), -.65, .15, .15, .05, c, (0, 0, 45)) for i in range(5)]
def sang(m, w, t, g):    # สังวาลไขว้ ทับทรวง
    for q in (-1, 1):
        for z in (-1, 1): m.bc(0, 2.92, z*.62, .16, 2.1*w, .07, t, (0, 0, q*43)); m.bc(0, 2.92, z*.64, .06, 2.1*w, .06, g, (0, 0, q*43))
    m.bc(0, 2.92, -.7, .66, .66, .1, t, (0, 0, 45)); m.bc(0, 2.92, -.77, .42, .42, .08, g, (0, 0, 45), 1.05); m.bc(0, 2.92, -.82, .16, .16, .06, YEL, (0, 0, 45)); m.bc(0, 2.92, .7, .5, .5, .08, t, (0, 0, 45))
def epau(m, w, c, t, n=2):    # บ่าเกราะซ้อน ปลายงอนเล็กน้อยแบบอินทรธนู
    for q in (-1, 1):
        for i in range(n): m.b(q*(w+.46), 3.26+.27*i, 0, 1.16-.12*i, .28, 1.24-.1*i, c if i % 2 == 0 else t, (0, 0, -q*5)); m.b(q*(w+.47), 3.24+.27*i, 0, 1.2-.12*i, .07, 1.28-.1*i, t if i % 2 == 0 else c, (0, 0, -q*5))
        m.bar((q*(w+.9), 3.74, 0), (q*(w+1.3), 4.02, 0), .62, .13, t)
def lam(m, w, c, c2, t, rows=4):    # เกราะแผ่นร้อย
    for j in range(rows):
        m.b(0, 2.12+.36*j, 0, (2.1+.02*(j % 2))*w, .35, 1.16, c, f=1-.08*(j % 2)); m.b(0, 2.1+.36*j, 0, (2.12+.02*(j % 2))*w, .05, 1.18, t)
        [m.b((i-3)*.29*w, 2.17+.36*j, -.6, .2*w, .25, .05, c2, f=1-.07*((i+j) % 2)) for i in range(7)]
def skirt(m, w, c, c2, t, L=1.2):    # ชายไหวชายแครง
    for i, x in enumerate((-.78, -.42, .42, .78)): m.b(x*w, 1.86-L*.82, -.7+.06*abs(x), .42*w, L*.82, .13, c, (-6, 0, x*8)); m.b(x*w, 1.84-L*.82, -.74+.06*abs(x), .44*w, .13, .14, t, (-6, 0, x*8)); m.bc(x*w, 1.3, -.82+.06*abs(x), .18, .18, .06, t, (0, 0, 45))
    m.b(0, 1.86-L*1.15, -.8, .5*w, L*1.15, .13, c2, (-6, 0, 0)); m.b(0, 1.84-L*1.15, -.86, .54*w, .2, .14, t, (-6, 0, 0)); [m.bc(0, 1.52-.34*i, -.9+.03*i, .24, .24, .06, t, (0, 0, 45)) for i in range(3)]
    for q in (-1, 1): m.b(q*(w+.06), 1.86-L*.8, 0, .14, L*.8, 1.0, c, (0, 0, q*7)); m.b(q*(w+.12), 1.84-L*.8, 0, .16, .13, 1.04, t, (0, 0, q*7))
    m.b(0, 1.9, 0, 2.16*w, .44, 1.24, c2); [m.b(0, y, 0, 2.2*w, .09, 1.28, t) for y in (1.88, 2.3)]; m.bc(0, 2.12, -.68, .62, .5, .12, t); m.bc(0, 2.12, -.75, .3, .3, .08, RD, (0, 0, 45), 1.05)
def capeN(m, c, t, w=2.2, L=3.5):    # ผ้าคลุมทิ้งตัว ชายสะบัดนิดเดียว
    L = 2.2 if RIDE[0] else L; n = 7; P = [(.0, 3.86-L*i/n, .68+.03*i+.022*i*i) for i in range(n+1)]
    for i, (a, b) in enumerate(zip(P, P[1:])): [m.bar((a[0]+(j-1.5)*(w+.09*i)/4, a[1], a[2]+.06*(j % 2)), (b[0]+(j-1.5)*(w+.09*i)/4, b[1], b[2]+.06*(j % 2)), (w+.09*i)/4+.03, .12, c, 1-.07*(j % 2), .06) for j in range(4)]; [m.bar((q*(w+.09*i)/2, a[1], a[2]), (q*(w+.09*i)/2, b[1], b[2]), .13, .2, t, 1, .06) for q in (-1, 1)]
    m.b(0, P[-1][1]-.1, P[-1][2]+.02, w+.75, .18, .22, t); [m.bc((j % 2-.5)*1.0, 3.2-.55*j, P[min(j+1, 6)][2]+.2, .3, .3, .16, t, (0, 0, 45)) for j in range(5)]
def saber(m): m.cy(0, -.75, 0, .26, 1.1, 0x5A1614); [m.cy(0, -.6+.26*i, 0, .3, .08, GOLD) for i in range(4)]; m.cy(0, -.95, 0, .36, .26, GOLD); m.ball(0, -1.0, 0, .34, YEL); m.cy(0, .34, 0, .62, .1, GOLD); m.cy(0, .44, 0, .36, .2, GOLD); P = [(0, .6+3.7*t, -.62*t*t) for t in (0, .25, .5, .75, .92, 1)]; [limb(m, p, q, .09, (.3, .32, .35, .33, .2)[i], 0xE8EDF1, .94, .05) for i, (p, q) in enumerate(zip(P, P[1:]))]; [limb(m, V(*p)+V(0, 0, -.13), V(*q)+V(0, 0, -.13), .05, .09, 0xFFFFFF, 1, .04) for p, q in zip(P[:4], P[1:5])]
def sheath(m, c=0x5A1614):    # ฝักดาบข้างเอว
    with m.at(-1.32, 2.0, -.3, 0, 1, 62, 0): m.b(0, -3.0, 0, .22, 3.4, .4, c); [m.b(0, y, 0, .27, .18, .46, GOLD) for y in (-3.05, -2.0, -.9, .2)]
def ngao2(m, c=0x6E1614):    # ของ้าว ทรงจริง ใบเรียว มีขอ
    m.cy(0, -2.3, 0, .22, 5.9, c); m.cy(0, -2.5, 0, .36, .4, GOLD); [m.cy(0, y, 0, .32, .12, GOLD) for y in (-1.2, .7, 1.5, 2.6)]; m.cy(0, 3.4, 0, .4, .5, GOLD); m.ball(0, 3.5, 0, .5, GOLD); P = [(0, 3.9, 0), (0, 4.8, -.04), (0, 5.6, -.26), (0, 6.3, -.74), (0, 6.7, -1.2)]; [limb(m, p, q, .1, (.4, .52, .5, .3)[i], 0xE2E8EC, .95, .06) for i, (p, q) in enumerate(zip(P, P[1:]))]; [limb(m, V(*p)+V(0, 0, -.2), V(*q)+V(0, 0, -.2), .06, .1, 0xFFFFFF, 1, .05) for p, q in zip(P[:3], P[1:4])]
    m.path([(0, 4.0, .1), (0, 4.1, .6), (0, 4.5, .82), (0, 4.85, .66)], (.2, .18, .12), 0xE2E8EC); [m.b(x, 2.55, z, .13, .8, .13, RD) for x, z in ((.16, 0), (-.16, 0), (0, .16), (0, -.16))]
def shin2(m, c, p):
    for q in ('fr', 'fl'): x, z = p[q]; m.b(x, .36, z-.5, .6, .86, .12, c, (5, 0, 0)); [m.b(x, y, z-.53, .66, .08, .14, YEL if c == GOLD else GOLD, (5, 0, 0)) for y in (.36, .74, 1.14)]; m.bc(x, 1.3, z-.5, .3, .3, .1, GOLD, (0, 0, 45))
def make(sk, top, bot, armor, hat, cp, beard='curl', sw=True, w=1.1, boot=0x3A2016, hair='crew', brace=GOLD, sheathc=0x5A1614):
    p = pose(sw); m = M(); H = fig(m, sk, ('chong', *bot), top, 2, w=w, boot=boot, hr=(1, -.5, .4), hl=(-1, -.5, .4), **p); armor(m, w)
    guard(m, H, brace, YEL if brace == GOLD else GOLD); shin2(m, brace, p) if not RIDE[0] else None; cp and capeN(m, *cp)
    if not RIDE[0]: sheath(m, sheathc)
    head(m, sk, hair, BLK, beard, face='calm', hat=hat); [m.bc(q*.29, 4.87, -.66, .4, .13, .1, BLK, (0, 0, q*15)) for q in (-1, 1)]    # คิ้วเข้ม
    with hold(m, H['R'], *((-16, -20) if RIDE[0] else (-34, -16) if sw else (0, -5)), 0, 1.12 if RIDE[0] else 1): (saber if sw and not RIDE[0] else ngao2)(m)
    return m
def a1(m, w): lam(m, w, 0x26242C, 0x3C3944, GOLD); collar(m, w, 0x8C1F1C, GOLD); sang(m, w, GOLD, RD); epau(m, w, 0x2C2A33, GOLD); skirt(m, w, 0x26242C, 0x8C1F1C, GOLD)
def n1(): return make(SK, 0x8C1F1C, (0x6A1816, GOLD), a1, lambda m: mala(m, 0x24222A, GOLD), (0x8C1F1C, GOLD))
def a2(m, w): vest(m, 0x7E1B19, GOLD, w); m.b(0, 2.05, -.36, .82*w, 1.9, .4, 0x9A2420); vine(m, w, 2.45, -.6, GOLD); [m.b(0, 2.34+.3*i, -.58, .34, .1, .06, YEL) for i in range(3)]; collar(m, w, 0x24506A, GOLD); sang(m, w, GOLD, 0x2F7FA8); epau(m, w, 0x9A2420, GOLD); skirt(m, w, 0x7E1B19, 0x24405F, GOLD)
def n2(): return make(SK, 0x9A2420, (0x24405F, GOLD), a2, lambda m: mala(m, 0x8C1F1C, GOLD, 6, True, IVO, 0x2F7FA8), (0x24405F, GOLD), 'thick', False, sheathc=0x24405F)
def a3(m, w): lam(m, w, 0xC8962C, 0xE8BE58, 0x8C5E16); collar(m, w, 0x1F2C48, GOLD); sang(m, w, YEL, RD); epau(m, w, 0xC8962C, 0x1F2C48, 3); skirt(m, w, 0xC8962C, 0x1F2C48, YEL)
def n3(): return make(SK, 0x1F2C48, (0x1F2C48, GOLD), a3, lambda m: mala(m, 0x1F2C48, GOLD, 5, True, RD), (0x1F2C48, GOLD), 'curl', True, sheathc=0x1F2C48)
def crown(m):    # เกล้ามวย รัดเกี้ยวทอง
    m.cy(0, .84, .02, 1.46, .2, GOLD); m.b(0, .84, -.76, .6, .5, .1, YEL); m.bc(0, 1.38, -.76, .36, .36, .1, YEL, (0, 0, 45)); m.bc(0, 1.06, -.84, .28, .28, .08, RD, (0, 0, 45), 1.1); [m.bc(q*(.42+.18*i), 1.1-.06*i, -.68+.14*i, .2, .3, .08, GOLD, (0, 0, 45)) for q in (-1, 1) for i in range(2)]; m.cy(0, 1.3, .1, .74, .16, GOLD); m.ball(0, 1.62, .1, .74, BLK); m.cy(0, 1.86, .1, .3, .2, GOLD); m.bar((-.62, 1.6, .1), (.62, 1.6, .1), .1, .1, YEL)
def a4(m, w): lam(m, w, 0x7A1F1C, 0x9C2A24, GOLD); collar(m, w, 0x26242C, GOLD); sang(m, w, GOLD, 0x2F8A5A); epau(m, w, 0x7A1F1C, GOLD, 3); skirt(m, w, 0x7A1F1C, 0x26242C, GOLD)
def n4(): return make(SK2, 0x26242C, (0x26242C, GOLD), a4, crown, (0x26242C, GOLD), 'thick', True, 1.14, brace=0x4A2016, sheathc=0x26242C)
NN = [n1, n2, n3, n4]
def eleph(i, sc=1.45):
    m = M(); m.cy(0, -.6, .5, 25, .6, 0xB59A6C); m.cy(0, -.8, .5, 25.6, .3, 0x7A6E60); add(m, G.beasts.e2(), 0, 0, 0, 1.); RIDE[0] = True; add(m, NN[i](), 0, .4, 0, sc, 12.3); RIDE[0] = False; return m
def face(i):
    m = M(); [m.append(p) for p in NN[i]() if p[1][1] > 2.75 and abs(p[1][0]) < 1.95 and p[1][2] < 1.6 and not (p[1][0] > 1.5 and p[1][2] < -.9)]; y0 = min(p[1][1] for p in m); m[:] = [(a, V(*c)-V(0, y0-.4, 0), z, R, col) for a, c, z, R, col in m]; return shot(m, 1100, 1100, -20, 3, (.97, .94, .88), 2, .98)
if __name__ == '__main__':
    out = os.path.abspath(sys.argv[1]); B = (.97, .94, .88)
    for k in sys.argv[2:]:
        i = int(k[1])-1; im = shot(eleph(i), 1900, 1754, -38, 9, B, 2, .98).crop((250, 20, 1290, 1140)) if k[0] == 'e' else face(i) if k[0] == 'h' else shot(ped(NN[i], 1.3, 7.2), 860, 960, -24 if k[0] == 'f' else 152, 7, B, 2, 1.0); im.save(os.path.join(out, k+'.png'))
