"""ตัวละคร Part 1 แบบใหม่ 6 ตัว ตัวละ 2 แบบ (ภาพให้เลือก ยังไม่อยู่ในเกม)   python people.py jobs.json"""
import os, sys
_D = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, _D)
from wear import *
from hair import Hair, cyl, surf, V as HV
GREYH, FUR, FUR2, BONE = 'D8D4CB', 0x4A3A34, 0x342823, 0xE6DBC0
# ---------------- ผมและเครา ----------------
def mous(h, w=30, y=-.13, drop=.1, th=.24, tone=.06): [h.lay([(q*2, y, .05), (q*w*.55, y-.01, .09), (q*w, y-drop, .05)], th, th=.45, tip=1.3, swell=.35, tone=tone) for q in (-1, 1)]
def beard(h, L=.35, n=11, full=True, w=.3):
    for lv in range(2 if full else 1):
        for i in range(n):
            a = -88+176*(i+.5*(lv % 2))/(n-1+.5*(lv % 2)); f = abs(a)/88; y0 = -.36+.36*max(0, f-.25) if f < .75 else -.05+.3*(f-.75); y0 -= .08*lv; e = -.62-L*(1-f*f)*(1-.25*(1-lv)); h.lay([(a, y0, .02), (a*.97, (y0+e)*.5, .10+.03*(1-lv)), (a*.8, e, .02-.0*L)], w, tip=1.3, root=.7)
def bunhair(y=.92, z=.22, r=.25, flow=True, low=-.42):
    from hair import swept
    h = Hair(31); h.cap(front=.45, side=.0, low=-.45); swept(h, (0, .7, z), .4, 17, .33, low=low); h.bun((0, y, z), r); return h
def short(seed=3, spiky=.3): h = Hair(seed); h.cap(front=.45, side=.05, low=-.3); h.ring(75, 285, 11, .5, 1.25, .34, out=.1, curl=spiky); h.ring(20, 340, 13, .08, .85, .36, lift=(.04, .12, .12), curl=spiky); [h.bang(x, a, y, .28) for x, a, y in ((-.4, -36, .3), (-.1, -8, .34), (.2, 18, .3), (.45, 42, .32))]; return h
def bald(): return Hair(4)
# ---------------- ของประกอบ ----------------
def horn(m, q, y, z, c, k=1., rings=GD, tipc=None, up=1.):      # เขาควายโค้ง ใช้ทรงกระบอกหลายท่อนให้ดูโค้งจริง
    P = HR.spline([(q*.5, y, z), (q*1.0*k, y+.02, z+.05), (q*1.55*k, y+.3*k*up, z+.02), (q*1.72*k, y+.85*k*up, z-.12), (q*1.45*k, y+1.3*k*up, z-.3)], 11)
    for i in range(10): t = i/10; m.rod(P[i], P[i+1], (.42-.34*t**1.3)*k**.5, c if t < .8 or tipc is None else tipc, 1-.06*(i % 2), .05)
    for i in ((1, 4) if rings is not None else ()): m.rod(P[i], lerp(P[i], P[i+1], .6), (.50-.34*(i/10)**1.3)*k**.5, rings, 1, .02)
def skull(m, y=4.95, z=-.05, c=BONE, k=1., glow=0x1A1210):      # กะโหลกควายครอบหัว จมูกยาวยื่นลงหน้า เบ้าตาดำสองข้าง
    with m.at(0, y, z, 0, k, 0):
        m.p('e', (0, .22, .06), (1.44, .82, 1.4), c); m.cy(0, .04, .02, 1.38, .22, c, .95); m.p('e', (0, .3, -.5), (1.1, .6, .6), c, (0, 0, 0), 1.02)
        with m.at(0, .3, -.72, 0, 1., -24):
            m.bc(0, -.02, -.12, .56, .34, .5, c, f=1.02); m.bc(0, -.05, -.48, .44, .28, .42, c, f=.96); m.bc(0, -.07, -.74, .5, .24, .2, c, f=1.04); m.bc(0, .16, -.3, .1, .06, .8, c, f=.84); [m.bc(q*.12, -.04, -.85, .09, .1, .04, 0x3A2A24) or m.bc(q*.18, -.24, -.62, .07, .14, .3, 0xF4ECD8) for q in (-1, 1)]
        for q in (-1, 1): m.p('e', (q*.43, .22, -.74), (.34, .32, .2), 0x1E1512, (0, 0, q*18)); m.ball(q*.43, .22, -.83, .13, glow); m.bar((q*.2, .5, -.76), (q*.68, .38, -.56), .14, .14, c, .9)
        m.bc(0, .62, -.6, .32, .32, .08, GD, (0, 0, 45)); m.bc(0, .62, -.65, .17, .17, .08, RD, (0, 0, 45))
def fur(m, q, w=1., c=FUR, n=3):      # หนังสัตว์พาดไหล่ ปลายแหลมเป็นแฉก
    m.b(q*(w+.3), 3.72, 0, 1.36, .42, 1.3, c, (0, 0, -q*10)); m.p('e', (q*(w+.3), 4.06, 0), (1.5, .5, 1.36), c, (0, 0, -q*10), 1.12)
    for i in range(6): a = -.62+.25*i; [limb(m, (q*(w+.3)+a, 3.8-.1*abs(a), z), (q*(w+.3)+a*1.15, 3.3-.12*(i % 2), z*1.12), .24, .1, c, .85+.13*(i % 2)) for z in (-.66, .66)]
    for i in range(5): z = -.5+.25*i; limb(m, (q*(w+.98), 3.72, z), (q*(w+1.1), 3.2-.14*(i % 2), z), .1, .24, c, .85+.13*(i % 2))
def apronL(m, c, c2, w=1.):      # ผ้ากันเปื้อนหนังช่างเหล็ก
    m.b(0, 2.2, -.56, 1.42*w, 1.42, .1, c); panel(m, 0, .66, 1.6*w, c, c2, -.98, t=.08); [m.bar((q*.62*w, 3.62, -.56), (q*.5*w, 4.0, -.2), .16, .08, c2) or m.ball(q*.6*w, 3.5, -.64, .13, GD) for q in (-1, 1)]; m.bc(.3*w, 1.42, -.89, .56, .44, .1, c, (13, 0, 0), .84); m.bc(.3*w, 1.65, -.86, .6, .07, .12, c2, (13, 0, 0))
def headwrap(m, c, ch=None, y=4.62, k=1.08):
    with m.at(0, y, 0, 0, k):
        m.cy(0, .36, .02, 1.4, .17, c); m.cy(0, .5, .02, 1.36, .15, c, 1.08); m.p('e', (0, .6, .02), (1.3, .34, 1.3), c, (0, 0, 0), .96); m.ball(.5, .5, .5, .3, c, 1.05); m.bar((.52, .5, .56), (.95, .1, .74), .24, .09, c, .95); m.bar((.45, .45, .58), (.6, -.12, .84), .22, .09, c, .86)
        if ch is not None: m.cy(0, .43, .02, 1.42, .035, ch); m.cy(0, .55, .02, 1.385, .03, ch); [m.bc(.7*math.sin(a), .47, .02-.7*math.cos(a), .05, .26, .03, ch, (0, -math.degrees(a), 0)) for a in np.arange(0, 6.28, .449)]
def ngopN(m, y=4.62, k=1.08):      # งอบ
    with m.at(0, y, 0, 0, k): m.cy(0, .38, 0, 2.7, .07, 0x9A7A42); [m.cy(0, .44+.09*i, 0, 2.6-.27*i-.02*i*i, .1, 0xD6B676, 1-.07*(i % 2)) for i in range(7)]; m.cy(0, 1.06, 0, .5, .1, 0x9A7A42); m.cy(0, .3, 0, 1.36, .14, 0x9A7A42); [m.bar((q*.62, .34, -.2), (q*.5, -.62, -.34), .05, .05, RD) for q in (-1, 1)]
def mask(m, c, c2=None, y=4.62, k=1.08):      # ผ้าปิดครึ่งหน้า
    with m.at(0, y, 0, 0, k): m.cy(0, -.56, 0, 1.31, .46, c); m.cy(0, -.14, 0, 1.33, .08, c, .84); m.bc(0, -.52, -.62, .7, .42, .1, c, (0, 0, 45), .94); c2 is not None and [m.bc(x, -.3, -.665+.18*x*x, .12, .12, .05, c2, (0, 0, 45)) for x in (-.36, 0, .36)]; m.bar((.1, -.2, .62), (.35, -.8, .95), .3, .08, c, .9)
def herbs(m, x, y, z, k=1.):
    with m.at(x, y, z, 0, k):
        for i in range(4): m.cy(0, i*.14, 0, .92+.1*i, .15, 0xB08E55, 1-.13*(i % 2))
        m.cy(0, .54, 0, 1.3, .1, 0xD6B676); r = random.Random(2); [m.ball(.4*math.cos(i*.9), .66+.1*r.random(), .4*math.sin(i*.9), .34, (0x5E8A3C, 0x7FA84A, 0x4C7A34, 0xE8637A, 0xF0C04A)[i % 5]) for i in range(7)]; [limb(m, (.1*i-.15, .6, .1), (.22*i-.3, 1.15, .1+.1*i), .1, .05, 0x5E8A3C) for i in range(4)]
    Q = HR.spline([(x-.6*k, y+.55*k, z), (x-.45*k, y+1.2*k, z), (x, y+1.42*k, z), (x+.45*k, y+1.2*k, z), (x+.6*k, y+.55*k, z)], 9); [m.rod(a, b, .09, 0x8A6A35, 1, .02) for a, b in zip(Q, Q[1:])]
def hammerN(m): m.cy(0, -.7, 0, .2, 2.4, 0x7A4E2C); m.cy(0, -.5, 0, .25, .6, 0x3A2A20); m.bc(0, 1.75, 0, .6, .6, .8, IRON); m.bc(0, 1.75, -.52, .72, .72, .3, STEEL); m.bc(0, 1.75, .5, .66, .66, .24, STEEL, f=.9); m.cy(0, 1.38, 0, .34, .12, GD)
def tongs(m): m.bar((-.06, -.8, 0), (.1, 1.2, 0), .1, .1, IRON); m.bar((.06, -.8, 0), (-.1, 1.2, 0), .1, .1, IRON); m.b(0, 1.1, 0, .2, 1.0, .12, 0xFF7A2A, f=1.2); m.b(0, 1.8, 0, .16, .5, .1, 0xFFC04A, f=1.3)
def bigaxe(m, two=False):
    m.cy(0, -1.2, 0, .22, 3.7, 0x5A3820); [m.cy(0, -.9+.3*i, 0, .28, .13, RD if i % 2 else BRN) for i in range(4)]; m.b(0, 1.6, 0, .3, .9, .42, IRON); m.cy(0, 2.42, 0, .3, .2, GD)
    for s in ((-1, 1) if two else (-1,)): m.b(0, 1.72, s*.4, .18, .64, .5, IRON); m.b(0, 1.52, s*.72, .14, 1.04, .3, STEEL, f=.92); m.b(0, 1.34, s*.94, .08, 1.4, .2, 0xEDF1F4)
    if not two: m.bar((0, 2.05, .2), (0, 2.05, .8), .18, .22, IRON); 
def machN(m): m.cy(0, -.55, 0, .22, .9, 0x3A2A20); m.cy(0, -.62, 0, .3, .12, GD); m.cy(0, .32, 0, .4, .1, GD); [limb(m, (0, .4+.5*i, -.03*i*i), (0, .92+.5*i, -.03*(i+1)**2), .09, .32+.08*i-.12*(i == 3), 0xC9CED3, 1-.05*(i % 2)) for i in range(4)]; [limb(m, (0, .45+.5*i, -.03*i*i-.17-.04*i), (0, .92+.5*i, -.03*(i+1)**2-.17-.04*i), .05, .07, 0xF6F9FA) for i in range(3)]
def club(m): m.cy(0, -1.2, 0, .26, 2.4, 0x5A3820); [m.cy(0, -1+.28*i, 0, .33, .13, RD if i % 2 else BRN) for i in range(4)]; m.cy(0, 1.1, 0, .6, .4, 0x7A4E2C); m.cy(0, 1.45, 0, 1.0, 1.7, 0x8A5A32); [m.cy(0, y, 0, 1.08, .2, 0x3A3A42) for y in (1.5, 2.2, 2.9)]; m.cy(0, 3.15, 0, .86, .16, GD); [m.ball(.56*math.cos(i*1.047+j*.5), 1.95+.7*j, .56*math.sin(i*1.047+j*.5), .26, 0xD0D4D8) for i in range(6) for j in range(2)]
def capeN(m, c, c2, w=1.2, y=.5):
    for i in range(6): x = (i-2.5)*.38*w; m.bar((x*.9, 3.95, .62), (x*1.25, y+.18*(i % 2), 1.35), .42*w, .1, c, 1-.1*(i % 2)); m.b(x*1.25, y-.05+.18*(i % 2), 1.35, .44*w, .16, .14, c2)
    m.b(0, 3.8, .55, 2.2*w, .3, .3, c, f=1.1)
def hold_(m, H, fn, p=-20, r=-8, q='R'):
    with hold(m, H[q], p, r): fn(m)
FT = dict(R=(1.95, 2.55, -1.05), L=(-1.85, 2.05, -.55), fr=(.82, -.4), fl=(-.8, .36), hr=(1, -.5, .5), hl=(-1, -.4, .5))
CA = dict(R=(1.5, 2.55, -.95))
# ---------------- 6 ตัว ตัวละ 2 แบบ ----------------
def bua1():
    m, H, k = body(S2_, 'sarong', 0x5A3A6A, .96, {**FEM, 'R': (1.3, 2.4, -1.05), 'hr': (.8, -.5, .5)}); sarong(m, 0x5A3A6A, GD, .96, IVO); shirt(m, IVO, 0xC9A86A, .96, v=False, ties=3); sleeve(m, H, IVO, 0xC9A86A, 1.75); sabaiN(m, 0x9A78B4, 0xE8D0A0, .96); waist(m, 0x3E2A4A, GD, .96, tail=False); neck(m, 0x8A4A2A, .5, 3.98, .75, 15, .14, GD); sandal(m, k, BRN); x, y, z = H['R']; herbs(m, x-.05, y-.95, z-.35, .9)
    h = bunhair(); HR.flower(h, .62, .42, -.42, 1.1, HR.PINK, HR.GOLD, (0, -55, 0)); h.put('b', (0, .94, .22), (.8, .05, .05), HR.GOLD, (0, 15, 8)); return m, h, GREYH, S2_, face('shutf', 'soft', 'smile', bc='A7A49F', nose='1', mark='blush')
def bua2():
    m, H, k = body(S1, 'sarong', 0x2F5E54, .96, {**FEM, 'R': (1.6, 2.45, -.95), 'hr': (.8, -.5, .5)}); sarong(m, 0x2F5E54, 0xC9A86A, .96, 0x7A1F1C); shirt(m, 0x7E9A7A, 0x3E5A44, .96, ties=2, tie=IVO); sleeve(m, H, 0x7E9A7A, 0x3E5A44, 1.4); m.b(-.0, 3.6, 0, 2.5, .44, 1.34, 0xC98A4A); m.b(0, 3.42, 0, 2.62, .22, 1.42, 0xC98A4A, f=.88); [m.b(x, 3.2, z, .1, .24, .06, 0xF1E0B0) for x in np.arange(-1.2, 1.3, .24) for z in (-.7, .7)]; m.b(0, 3.5, 0, 2.6, .06, 1.44, 0x7A1F1C); m.bc(0, 3.6, -.74, .3, .3, .1, 0x2FA08A, (0, 0, 45)); waist(m, 0x7A1F1C, GD, .96, side=.5)
    [m.cy(-.7+.36*i, 1.5+.06*i, -.74, .24, .4, (0xB4532E, 0x5C8F43, IVO)[i]) or m.cy(-.7+.36*i, 1.88+.06*i, -.74, .15, .1, 0x5A3820) for i in range(3)]; sandal(m, k, BRN); hold_(m, H, lambda m: (m.rod((0, -2.35, 0), (.06, 1.0, 0), .2, 0x7A5230), m.rod((.06, .95, 0), (-.05, 2.3, .05), .19, 0x7A5230, .95), [m.rod(a, b, .15, 0x7A5230) for a, b in (((-.05, 2.2, .05), (.3, 2.6, 0)), ((.3, 2.6, 0), (.1, 2.95, -.05)), ((.1, 2.95, -.05), (-.25, 2.8, 0)))], [limb(m, (.02, 2.3, 0), (.3*math.cos(a), 1.75, .3*math.sin(a)), .12, .07, 0x5E8A3C) for a in range(5)], m.b(0, 2.15, 0, .3, .16, .3, RD)), 0, 0)
    from hair import swept
    h = Hair(8); h.cap(front=.45, side=.0, low=-.5); swept(h, (0, -.1, .72), .4, 17, .34, low=-.45); h.bun((0, -.1, .84), .3); h.put('c', (0, -.1, .7), (.44, .1, .44), HR.RED, (90, 0, 0)); [h.lay([(q*30, .55, .05), (q*52, .2, .08), (q*58, -.35, .05)], .16) for q in (-1, 1)]; return m, h, GREYH, S1, face('soft', 'sad', 'small', bc='A7A49F', nose='1', ic='3F9A5C')
SG = dict(R=(1.95, 2.55, -1.0), hr=(1, -.5, .5), L=(-1.75, 2.0, -.35), hl=(-1, 0, .6))
def seng1():
    w = 1.16; m, H, k = body(S4, c=0x2E3444, w=w, kw=SG); chong(m, k, 0x34405A, 0x1E2636, w); apronL(m, 0x7A4A2A, 0x3E2416, w); waist(m, 0x3E2416, GD, w, tail=False); bracer(m, H, 0x5A3820, 0x2E1C12); [m.b(q*(w+.42), 3.1, 0, .94, .2, .98, RD) for q in (-1, 1)]; m.b(0, 2.3, .54, 2*w, .3, .1, 0x3E2416); sandal(m, k, 0x3A2A20); headwrap(m, RD, IVO); hold_(m, H, hammerN, -14, -10)
    h = bald(); beard(h, .42); mous(h, 34); return m, h, '2A201C', S4, face('soft', 'thick', 'smile', nose='2', bc='2A201C')
def seng2():
    w = 1.16; m, H, k = body(S3, c=0x4A3626, w=w, kw=SG); chong(m, k, 0x5A4632, 0x3A2A1C, w); shirt(m, 0x8A8478, 0x4A443C, w, hem=False); apronL(m, 0x4A3A34, 0xB4703A, w); waist(m, 0xB4703A, None, w, tail=False); bracer(m, H, 0x3E3028, 0xB4703A); sandal(m, k, 0x3A2A20); [m.b(q*(w+.42), 3.36, 0, .9, .12, .93, 0x8A8478, (0, 0, q*8), .8) for q in (-1, 1)]; hold_(m, H, tongs, -30, -10); hold_(m, H, hammerN, 178, 6, 'L')
    h = bunhair(.9, .24, .2); mous(h, 46, drop=.32, th=.28); beard(h, .16, 9, False, .28); h.put('c', (0, .3, .01), (1.4, .13, 1.4), 'B4703A', (3, 0, 0)); return m, h, 'B8B2A6', S3, face('sharp', 'thick', 'smirk', nose='2', bc='A7A49F', mark='scar')
def cham1():
    m, H, k = body(S3, c=0x3E5F7A, w=1.02, kw={'R': (1.5, 2.45, -.95), 'hr': (.8, -.5, .5)}); chong(m, k, 0x3E5F7A, 0x223A4E, 1.02); shirt(m, 0xE4D3AE, 0x9A7A42, 1.02, ties=3); sleeve(m, H, 0xE4D3AE, 0x9A7A42, .85); waist(m, RD, None, 1.02, ch=IVO); sandal(m, k, BRN); m.bar((-.95, 3.98, -.58), (.9, 2.4, -.66), .2, .08, BRN); m.b(1.0, 1.3, -.4, .4, .8, .8, 0x9A6A3A); m.b(1.02, 1.8, -.4, .44, .36, .86, 0x7A4E2C); ngopN(m); m.p('e', (-.35, 3.0, 1.05), (1.7, 1.7, 1.1), 0xB79D68); m.ball(-.35, 3.92, 1.0, .5, 0xB79D68, .9); m.cy(-.35, 3.72, 1.0, .42, .12, RD); hold_(m, H, lambda m: m.rod((0, -2.35, 0), (0, 2.1, 0), .2, 0x8A6A3A), 0, 0)
    h = short(3, .15); mous(h, 26, drop=.05, th=.2); return m, h, '3A2A22', S3, face('round', 'arch', 'smile', nose='1', bc='3A2A22')
def cham2():
    m, H, k = body(S3, c=0x6A4A2A, w=1.02, kw={'R': (1.35, 3.1, -1.05), 'hr': (1, -.8, .2)}); chong(m, k, 0x7A5632, 0x4A3420, 1.02); vest(m, 0x2E6A6A, GD, 1.02); m.b(0, 2.05, .56, 2.06, 1.95, .06, 0x2E6A6A, f=.92); waist(m, 0xE0A43A, 0xB23428, 1.02); neck(m, 0xB23428, .5, 3.95, .5, 11, .14, GD); sandal(m, k, BRN); headwrap(m, 0xE0A43A, 0xB23428)
    m.rod((.95, 4.2, -2.1), (.95, 4.2, 2.1), .2, 0x8A5A32)
    for z, fs in ((-1.95, (0xE8791E, 0xF3B52A, 0x7FA84A)), (1.95, (0xC8381E, 0x8A5A9A, 0xF0C04A))):
        with m.at(.95, 1.0, z, 0, .92):
            for i in range(4): m.cy(0, i*.16, 0, 1.0+.12*i, .17, 0xB08E55, 1-.13*(i % 2))
            m.cy(0, .62, 0, 1.46, .1, 0xD6B676); [m.ball(.42*math.cos(i*1.05)*(i < 6), .76+.16*(i >= 6), .42*math.sin(i*1.05)*(i < 6), .46, fs[i % 3]) for i in range(7)]
            [m.rod((.64*math.cos(a), .68, .64*math.sin(a)), (0, 3.45, 0), .05, 0xC9A86A) for a in (.78, 2.35, 3.93, 5.5)]
    h = short(6, .1); mous(h, 40, drop=-.06, th=.22); beard(h, .1, 5, False, .2) if 0 else None; return m, h, '33211A', S3, face('round', 'up', 'laugh', nose='2', bc='33211A')
def band1():
    m, H, k = body(S3, c=0x5A1C1A, w=1.02, kw=FT); chong(m, k, 0x6A2422, 0x9A7A4A, 1.02); vest(m, 0x3A343A, 0x9A7A4A, 1.02); m.b(0, 2.05, .56, 2.06, 1.95, .06, 0x3A343A, f=.9); tattoo(m, 0x4A3A34); m.bar((-.9, 3.95, -.6), (.85, 2.45, -.66), .22, .08, BRN); waist(m, RD, 0x7A1F1C, 1.02, zb=-1.1); wraps(m, H, CR, RD); shinwrap(m, k, 0x5A4636, BRN); sandal(m, k, 0x3A2A20); fur(m, -1, 1.02); mask(m, RD, IVO); m.cy(0, 4.98, 0, 1.52, .16, 0x3A2A20); m.bc(0, 5.06, -.78, .26, .26, .08, GD, (0, 0, 45)); [horn(m, q, 5.1, 0, 0x6A5E54, .66) for q in (-1, 1)]; hold_(m, H, machN)
    return m, short(9, .5), '241B17', S3, face('sharp', 'angry', 'flat', ic='B8741E')
def band2():
    m, H, k = body(S1, c=0x3A3A34, w=1.02, kw=FT); chong(m, k, 0x46463C, 0x7A5A3A, 1.02); shirt(m, 0x7A5A3A, 0x3A2A20, 1.02, hem=False); [m.b(0, 2.35+.4*i, 0, 2.12, .2, 1.12, 0x4A3626) for i in range(3)]; sleeve(m, H, 0x7A5A3A, 0x3A2A20, .6); waist(m, 0x3A2A20, GD, 1.02, tail=False); bracer(m, H, 0x3A2A20, 0x8A7A6A); shinwrap(m, k, CR, BRN); sandal(m, k, 0x3A2A20); panel(m, 0, .8, .6, RD, GD, -1.12)
    m.cy(0, 3.72, 0, 1.6, .36, FUR); [limb(m, (.8*math.cos(a), 3.85, .7*math.sin(a)), (1.1*math.cos(a), 3.4-.1*(i % 2), .86*math.sin(a)), .34, .12, FUR, .85+.15*(i % 2)) for i, a in enumerate(np.arange(0, 6.2, .45))]; skull(m, 5.02, -.04); [horn(m, q, 5.24, .08, 0x5A5048, .72) for q in (-1, 1)]; hold_(m, H, machN)
    h = Hair(9); h.ring(70, 290, 11, .9, 1.7, .32, out=.05, curl=.3); return m, h, '241B17', S1, face('fierce', 'none', 'smirk', ic='B02820', mark='war') if 0 else face('fierce', 'angry', 'smirk', ic='B02820', mark='war')
def axe1():
    w = 1.22; m, H, k = body(S4, c=0x2E2A30, w=w, kw={**FT, 'R': (2.2, 2.6, -1.05), 'L': (-2.1, 2.1, -.6)}); chong(m, k, 0x3A343E, 0x8A7A6A, w); m.p('e', (0, 2.6, -.32), (1.8, 1.3, .9), S4); tattoo(m, 0x3A2A24); waist(m, 0x6A2422, GD, w, zb=-1.1); m.bar((-1.1, 3.95, -.62), (1.0, 2.5, -.78), .3, .1, BRN); m.bc(0, 3.22, -.78, .42, .42, .1, GD, (0, 0, 45)); fur(m, 1, w); fur(m, -1, w); wraps(m, H, 0x6A2422, BRN); shinwrap(m, k, 0x5A4636, BRN); sandal(m, k, 0x3A2A20); m.cy(0, 4.98, 0, 1.52, .18, RD); m.bc(0, 5.08, -.78, .3, .3, .08, GD, (0, 0, 45)); [horn(m, q, 5.1, 0, 0xCFC4A8, .85) for q in (-1, 1)]; hold_(m, H, bigaxe, -14, -10)
    h = bald(); beard(h, .5); mous(h, 36, th=.28); return m, h, '241B17', S4, face('fierce', 'thick', 'grit', nose='2', ic='B8741E')
def axe2():
    w = 1.22; m, H, k = body(S3, c=0x5A1C1A, w=w, kw={**FT, 'R': (2.2, 2.6, -1.05), 'L': (-2.1, 2.1, -.6)}); chong(m, k, 0x5A2A22, 0x3A2A20, w); m.b(0, 2.3, 0, 2.12*w, 1.3, 1.14, 0x4A3626); [m.bc((i-2)*.42*w, 2.5+.42*j, -.6, .3, .3, .06, 0x3A3A42, (0, 0, 45)) for i in range(5) for j in range(3)]; m.b(0, 3.55, 0, 2.16*w, .14, 1.18, 0x8A7A6A); waist(m, 0x2E2A30, 0x8A7A6A, w, tail=False); panel(m, 0, .8, .8, 0x7A1F1C, GD, -1.12); shoulder(m, 1, 0x3E3E48, 0x8A7A6A, w); [m.p('b', (w+.6+.3*i, 4.2-.1*i, 0), (.2, .5, .2), BONE, (0, 0, -20-10*i)) for i in range(2)]; fur(m, -1, w, 0x7A5A3A); bracer(m, H, 0x3E3E48, 0x8A7A6A); shinwrap(m, k, 0x3A2A20); sandal(m, k, 0x3A2A20); hold_(m, H, lambda m: bigaxe(m, True), -14, -10); [horn(m, q, 4.95, 0, 0x4A443E, .7) for q in (-1, 1)]
    h = Hair(5); h.cap(**HR.SHV, front=.42, side=.1, low=-.3, tone=-.3); [h.clump([HV((i % 2-.5)*.1, .6, .42-.17*i), HV(0, .92, .3-.17*i), HV(0, 1.1-.04*abs(i-2), .02-.17*i)], (0, .4, 1), .34, th=.5) for i in range(6)]; mous(h, 40, drop=.3, th=.24); return m, h, '7A2A1E', S3, face('sharp', 'cut', 'fang', nose='2', bc='7A2A1E', mark='scar')
BB = dict(R=(2.5, 2.7, -1.15), L=(-2.4, 2.2, -.8), fr=(1.0, -.45), fl=(-1.0, .45), hr=(1, -.5, .4), hl=(-1, -.4, .5))
def boss1():
    w = 1.34; m, H, k = body(S4, c=0x5A1C1A, w=w, kw=BB, boot=0x2E2622); chong(m, k, 0x7A2220, GD, w); m.p('e', (0, 2.65, -.34), (2.0, 1.4, 1.0), S4); tattoo(m, 0x3A2A24); capeN(m, FUR, 0x8A7A6A, w); fur(m, 1, w, FUR); fur(m, -1, w, FUR); waist(m, 0x3A2A20, GD, w, tail=False); m.bc(0, 2.18, -.72, .7, .7, .12, GD, (0, 0, 45)); m.bc(0, 2.18, -.8, .4, .4, .1, 0xC8352B, (0, 0, 45)); panel(m, 0, .55, .9, RD, GD, -1.2); bracer(m, H, 0x3A2A20, GD); [m.bar((q*1.2, 3.95, -.62), (0, 2.95, -.84), .16, .1, GD) for q in (-1, 1)]; m.cy(0, 2.55, -.95, .52, .5, GD); m.ball(0, 2.52, -.95, .22, 0x3A2A20)
    skull(m, 5.06, -.02, k=1.14, glow=0xFF7A2A); [horn(m, q, 5.35, .1, 0x3A3230, 1.35, GD, BONE) for q in (-1, 1)]; hold_(m, H, club, -10, -10)
    h = Hair(9); h.ring(75, 285, 11, .9, 2.0, .34, out=.05, curl=.3); beard(h, .62); mous(h, 38, drop=.2, th=.3); return m, h, '241B17', S4, face('fierce', 'angry', 'grit', nose='2', ic='B02820', mark='war')
def bullhead(m, y=5.0, z=.02, k=1.):      # หัวควายดำสวมครอบแบบเดิม ปั้นให้มน เขาโค้งใหญ่ คาดแดงทอง ห่วงจมูก
    C, C2, C3 = 0x4A434C, 0x2F2A32, 0xA08F84
    with m.at(0, y, z, 0, k, 4):
        m.cy(0, .02, .02, 1.46, .34, C); m.p('e', (0, .42, .02), (1.62, 1.16, 1.54), C); m.p('e', (0, .44, -.52), (1.24, .84, .9), C, (0, 0, 0), 1.04); m.p('e', (0, .26, -.98), (.98, .66, .9), C, (0, 0, 0), 1.08); m.p('e', (0, .16, -1.28), (1.06, .60, .56), C3); m.b(0, -.16, -1.22, .74, .14, .42, C3, f=.8)
        P = HR.spline([(-.2, .06, -1.5), (-.22, -.18, -1.6), (0, -.32, -1.64), (.22, -.18, -1.6), (.2, .06, -1.5)], 11); [m.rod(P[i], P[i+1], .09, GD, 1, .03) for i in range(10)]
        for q in (-1, 1):
            m.p('e', (q*.25, .24, -1.52), (.2, .15, .1), 0x1A1518, (0, 0, q*20)); m.p('e', (q*.50, .58, -.82), (.36, .27, .2), 0x15100E, (0, 0, -q*12)); m.p('e', (q*.50, .57, -.90), (.2, .15, .1), 0xFF7A2A, (0, 0, -q*12)); m.bar((q*.24, .66, -.98), (q*.76, .84, -.72), .17, .15, C2)
            m.bar((q*.74, .56, .22), (q*1.42, .30, .34), .44, .17, C, 1.05, .1); m.bar((q*.84, .55, .14), (q*1.34, .35, .26), .24, .1, 0xB08478); m.b(q*1.26, -.14, .3, .1, .5, .1, RD); m.b(q*1.26, -.34, .3, .2, .26, .2, RD, f=.85); m.ball(q*1.26, .16, .3, .17, GD)
            Q = HR.spline([(q*.5, .86, .1), (q*1.25, .98, .22), (q*1.95, 1.42, .24), (q*2.3, 2.15, .1), (q*2.05, 2.95, -.2)], 15)
            for i in range(14): t = i/14; m.rod(Q[i], Q[i+1], .60-.47*t**1.25, 0x5A5048 if i < 12 else GD, 1-.07*(i % 2), .05)
            for i, c in ((1, RD), (2, GD), (4, GD), (9, GD)): m.rod(Q[i], lerp(Q[i], Q[i+1], .62), .70-.47*(i/14)**1.25, c, 1, .02)
        for i in range(5): m.p('e', (-.36+.18*i, .98, -.42+.06*abs(i-2)), (.24, .22, .7), C2, (16, (i-2)*12, 0))
        m.bc(0, .80, -.93, .58, .58, .12, GD, (-14, 0, 45)); m.bc(0, .80, -1.0, .34, .34, .1, 0xC8352B, (-14, 0, 45)); m.bc(0, .80, -1.05, .12, .12, .08, GD2, (-14, 0, 45))
def boss2():      # แบบเดิม + แบบ ก
    w = 1.34; m, H, k = body(S4, c=0x5A1C1A, w=w, kw=BB, boot=0x3A2A22); chong(m, k, 0x7A2220, GD, w); m.p('e', (0, 2.65, -.34), (2.0, 1.4, 1.0), S4); tattoo(m, 0x3A2A24); capeN(m, FUR, 0x8A7A6A, w)
    for q in (-1, 1): fur(m, q, w, 0x3E363C); [m.b(q*(w+.42), 3.98+.2*i, 0, 1.3-.16*i, .24, 1.34-.1*i, (0x47414A, 0x2F2A32)[i], (0, 0, -q*8)) or m.b(q*(w+.42), 3.95+.2*i, 0, 1.33-.16*i, .06, 1.37-.1*i, GD, (0, 0, -q*8)) for i in range(2)]
    m.rod((-2.7, 4.62, .42), (2.7, 4.62, .42), .4, 0x8A5730); [m.rod((q*2.72, 4.62, .42), (q*2.5, 4.62, .42), .5, GD) or m.rod((q*1.5, 4.62, .42), (q*1.32, 4.62, .42), .48, GD) or m.b(q*2.2, 3.95, .42, .08, .6, .08, 0xC9A86A) or m.cy(q*2.2, 3.55, .42, .46, .46, GD) or m.ball(q*2.2, 3.52, .42, .2, 0x3A2A22) for q in (-1, 1)]
    waist(m, 0x3A2A20, GD, w, tail=False); m.bc(0, 2.18, -.74, .74, .74, .12, GD, (0, 0, 45)); m.bc(0, 2.18, -.82, .42, .42, .1, 0xC8352B, (0, 0, 45)); [panel(m, q*.72, .85, .46, GD if q > 0 else 0x7A2220, None if q > 0 else GD, -1.12, 1, q*.82) for q in (-1, 1)]; panel(m, 0, .5, .9, RD, GD, -1.24); panel(m, 0, .74, .22, GD, None, -1.26)
    bracer(m, H, 0x3A2A20, GD); [limb(m, lerp(*H['e'+q], .5), lerp(*H['e'+q], .6), 1.0, 1.04, GD) for q in 'RL']; [m.bar((q*1.2, 3.95, -.62), (0, 2.95, -.86), .16, .1, 0xC9A86A) for q in (-1, 1)]; m.b(0, 2.36, -.98, .66, .58, .4, 0x9A6236); m.b(0, 2.9, -.98, .4, .14, .3, GD); m.b(0, 2.24, -.98, .14, .26, .14, 0x3A2A22); bullhead(m); hold_(m, H, club, -10, -10)
    h = Hair(9); h.ring(75, 285, 11, .9, 2.0, .34, out=.05, curl=.3); beard(h, .55); mous(h, 38, drop=.2, th=.3); return m, h, '241B17', S4, face('fierce', 'angry', 'grit', nose='2', ic='B02820', mark='war')
def horn_small(m, q): P = [(q*.5, 3.35, -.72), (q*.85, 3.45, -.74), (q*.98, 3.78, -.72)]; m.rod(P[0], P[1], .2, BONE); m.rod(P[1], P[2], .13, BONE)
WHO = [('ยายบัว', 'หมอยาประจำบ้าน', bua1, bua2, 7.6), ('ลุงเส็ง', 'ช่างตีเหล็ก', seng1, seng2, 8.6), ('ลุงแช่ม', 'พ่อค้าหาบของ', cham1, cham2, 7.8), ('ลูกน้องโจร ถือมีด', 'โจรเขาควาย', band1, band2, 8.4), ('ลูกน้องโจร ถือขวาน', 'โจรเขาควาย', axe1, axe2, 9.0), ('หัวหน้าโจรเขาควาย', 'บอสตัวแรก', boss1, boss2, 10.4)]
if __name__ == '__main__':
    J = {}
    for i, (n, d, f1, f2, sp) in enumerate(WHO):
        for v, fn in (('k', f1), ('x', f2)):
            m, h, hc, sk, fc = fn(); big = 1.2 if i == 5 else 1.14 if i == 4 else 1.08; it = dict(prims=rows(m), head=headm(sk, fc, dict(h.mesh() if h.P or h.acc else dict(p=[], n=[], c=[], f=[], acc=[]), col=hc), big, 4.62+.0))
            for w, yaw in (('a', -26), ('b', 152)): J['%d%s%s' % (i+1, v, w)] = dict(w=640, h=800, yaw=yaw, pitch=7, look=[.4 if i > 2 else .15, 3.0+(sp-7.6)*.32, 0], span=sp, bg='#d8c6a0', disc=2.5+(sp-7.6)*.3, items=[it])
    sys.path.insert(0, os.path.join(_D, '..', '..', 'tools')); import sitaart as SA, monkeyart as MA
    for i, fn in enumerate((SA.bua, SA.seng, MA.cham, SA.g1, SA.g2, SA.boss1)):      # ตัวปัจจุบันไว้เทียบ
        m = [(k, c, s_, R, col) for k, c, s_, R, col in ((o['k'], o['c'], o['s'], o['R'], o['col']) if isinstance(o, dict) else o[:5] for o in fn()) if not (k == 'c' and s_[0] > 4)]; sp = WHO[i][4]; J['%doa' % (i+1)] = dict(w=640, h=800, yaw=-26, pitch=7, look=[.4 if i > 2 else .15, 3.0+(sp-7.6)*.32, 0], span=sp, bg='#d8c6a0', disc=2.5+(sp-7.6)*.3, items=[dict(prims=rows(m))])
    json.dump(J, open(sys.argv[1], 'w'))
