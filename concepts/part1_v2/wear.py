"""ชุดผู้เล่นใหม่ 12 ชุด (ภาพให้เลือก ยังไม่อยู่ในเกม) ตัวเป็นบล็อกเดิม หัวกับหน้าเป็นของผู้เล่น ผมจาก hair.py   python wear.py jobs.json"""
import os, sys, json
_D = os.path.dirname(os.path.abspath(__file__)); sys.path[:0] = [_D, os.path.join(_D, '..', 'npcs')]
from body import *
import hair as HR
RD, NAVY, IVO, INDI, GD, GD2, BRN, CR = 0xA82A22, 0x23385A, 0xF1E7D0, 0x2E4668, 0xD9A233, 0xF0C860, 0x6B4226, 0xE4D3AE
FR = dict(fr=(.56, -.16), fl=(-.56, .16))
RP = dict(R=(1.52, 1.93, -.42), L=(-1.52, 1.9, -.12), hr=(.1, 0, 1), hl=(-.1, 0, 1))
def legs(kw):
    o = []
    for q, (x, z) in ((1, kw.get('fr', (.58, -.08))), (-1, kw.get('fl', (-.58, .1)))): a = V(q*.5, 2.05, 0); kn, an = ik(a, (x, .22, z), .95, .95, (q*.12, 0, -1)); o.append((q, a, V(*kn), V(*an), x, z))
    return o
def off(m, a, b, dx, dz, w, d, c, f=1):      # แถบบางบนผิวแขนขา เลื่อน dx ข้าง dz หน้า
    a, b = V(*a), V(*b); y = (b-a)/np.linalg.norm(b-a); x = V(1, 0, 0)-y[0]*y; x /= np.linalg.norm(x); z = np.cross(x, y); z *= -1 if z[2] > 0 else 1; t = x*dx+z*dz; limb(m, a+t, b+t, w, d, c, f)
def chong(m, kw, c, c2, w=1., low=1.):      # โจงกระเบนทรงใหม่ พอง มีจีบ ขอบทอง ชายกระเบนหลัง
    for q, a, kn, an, x, z in legs(kw):
        e = lerp(a, kn, low); limb(m, a, e, 1.08, 1.12, c); limb(m, lerp(a, kn, .2), lerp(a, kn, .82), 1.16, 1.2, c, 1.04); low < 1 and (limb(m, lerp(a, kn, low-.1), lerp(a, kn, low+.06), 1.12, 1.16, c2), limb(m, lerp(a, kn, low-.16), lerp(a, kn, low-.12), 1.18, 1.21, c, .7))
        limb(m, lerp(a, kn, .9), lerp(kn, an, .3), 1.12, 1.16, c, .97) if low >= 1 else None; limb(m, lerp(kn, an, .2), lerp(kn, an, .36), 1.16, 1.2, c2) if low >= 1 else None
        for i in range(3): off(m, lerp(a, kn, .16), lerp(a, kn, .8), q*(-.3+.3*i), .605, .06, .04, c, .72)
        for i in range(2): off(m, lerp(a, kn, .2), lerp(a, kn, .78), q*.585, -.24+.44*i, .03, .07, c, .74)
    m.b(0, 1.72, 0, 2.08*w, .5, 1.12, c, f=.96); m.b(0, 1.12, -.6, .5, .82, .16, c, f=.9); [m.b(x, 1.14, -.69, .07, .78, .05, c, f=.68) for x in (-.13, .13)]
    m.b(0, 1.25, .62, .46, .8, .2, c, f=.9); m.b(0, 1.2, .64, .5, .1, .22, c2)
def sarong(m, c, c2, w=1., pat=None, h=.38):      # ผ้าซิ่น บานลงล่าง เชิงลาย
    n = 5
    for i in range(n): t = i/(n-1); y = h+(1.98-h)*i/n; m.b(0, y, 0, (2.2-.16*t)*w, (1.98-h)/n+.02, 1.26-.12*t, c, f=1-.035*(i % 2))
    m.b(0, h-.02, 0, 2.24*w, .3, 1.3, c2); m.b(0, h+.3, 0, 2.23*w, .05, 1.29, c, f=.65); m.b(.34*w, h, -.67, .44, 1.6, .06, c, f=.86); m.b(.34*w, h, -.7, .3, 1.58, .05, c, f=1.12); m.b(.34*w, h-.02, -.71, .46, .3, .07, c2, f=1.08)
    if pat is not None: [m.bc((i-3)*.32*w, h+.13, -.665, .14, .14, .05, pat, (0, 0, 45)) for i in range(7) if i not in (4,)]; [m.bc((i-3)*.32*w, h+.13, .665, .14, .14, .05, pat, (0, 0, 45)) for i in range(7)]
def panel(m, x, y0, w, c, c2=None, zb=-.92, f=1, x1=None, y1=2.05, t=.14):      # ผ้าหรือแผ่นเกราะห้อยหน้าขา ปลายยื่นพ้นขา
    x1 = x if x1 is None else x1; a, b = (x, y1, -.64), (x1, y0, zb); limb(m, a, b, w, .1, c, f); c2 is not None and limb(m, lerp(a, b, 1-t), lerp(a, b, 1.01), w+.05, .14, c2)
def waist(m, c, c2=None, w=1., tail=True, side=-.5, ch=None, zb=-.96):      # ผ้าคาดเอวพันสองชั้น ผูกปม
    m.b(0, 1.98, 0, 2.12*w, .22, 1.17, c); m.b(0, 2.18, 0, 2.15*w, .2, 1.2, c, f=1.08); m.b(0, 2.175, 0, 2.165*w, .03, 1.21, c, f=.6)
    if ch is not None: [m.b((i-3)*.31*w, 1.985, 0, .08, .39, 1.215, ch) for i in range(7)]; m.b(0, 2.08, 0, 2.17*w, .06, 1.212, ch); m.b(0, 2.28, 0, 2.17*w, .05, 1.212, ch)
    if c2 is not None: m.b(0, 2.35, 0, 2.17*w, .06, 1.22, c2); m.b(0, 1.95, 0, 2.14*w, .06, 1.19, c2)
    if tail:
        m.bc(side, 2.18, -.66, .34, .32, .2, c, (0, 0, 12), 1.1)
        for i, (dx, x1, L) in enumerate(((-.1, -.3, 1.15), (.18, .3, .95))): panel(m, side+dx, 2.08-L, .28, c, c2 if c2 is not None else c, zb, 1-.1*i, side+x1)
def shirt(m, c, c2, w=1., hem=True, v=True, ties=0, tie=None):      # เสื้อป้ายหน้า มีสาบ คอ ชายเสื้อ
    m.b(0, 2.18, 0, 2.05*w, 1.84, 1.05, c)
    if hem: [m.b(q*.53*w, 1.62, 0, 1.06*w, .42, 1.2, c, (0, 0, q*3), .95) or m.b(q*.53*w, 1.58, 0, 1.09*w, .09, 1.23, c2, (0, 0, q*3)) for q in (-1, 1)]
    if v: m.bc(0, 3.74, -.528, .44, .44, .02, 0xC68E63, (0, 0, 45), 1.0); [m.bc(q*.19, 3.72, -.55, .1, .68, .07, c2, (0, 0, q*30)) for q in (-1, 1)]; m.b(0, 2.35, -.55, .1, 1.12, .06, c2)
    else: m.b(0, 3.9, 0, 1.22, .14, 1.1, c2); m.b(0, 2.3, -.55, .1, 1.62, .06, c2)
    for i in range(ties): y = 3.2-.36*i; m.bc(0, y, -.6, .42, .08, .06, tie or c2); m.ball(0, y, -.63, .13, tie or c2, 1.1)
    for x, y, h, r in ((-.72, 2.45, .8, 6), (.72, 2.5, .7, -6), (.45, 2.35, .45, -14), (-.45, 2.35, .5, 14)): m.b(x*w, y, -.53, .045, h, .03, c, (0, 0, r), .74)
def sleeve(m, H, c, c2, k=.9, both=2, wd=.95):      # แขนเสื้อ k = ยาวถึงไหน (1 = ศอก 2 = ข้อมือ)
    for q in 'RL'[:both]:
        s = 1 if q == 'R' else -1; el, hn = H['e'+q]; a = V(s*(H['w']+.42), 3.62, 0); e = lerp(a, el, min(k, 1)); limb(m, lerp(a, el, -.24), e, wd, wd+.03, c, over=.1)
        if k > 1: j = lerp(el, hn, k-1); limb(m, el, j, wd-.02, wd+.01, c, .97, .12); e, a = j, el
        limb(m, lerp(e, a, .14), e, wd+.07, wd+.1, c2, over=.05); off(m, lerp(a, e, .3), lerp(a, e, .7), .0, wd/2+.02, .05, .03, c, .74)
def wraps(m, H, c, c2=None, k=(.2, .95), which='RL'):      # ผ้าพันแขน
    for q in which:
        el, hn = H['e'+q]; n = 5
        for i in range(n): t = k[0]+(k[1]-k[0])*i/n; limb(m, lerp(el, hn, t), lerp(el, hn, t+(k[1]-k[0])/n*.92), .89+.03*(i % 2), .93+.03*(i % 2), c, 1-.1*(i % 2))
        if c2 is not None: limb(m, lerp(el, hn, k[1]-.08), lerp(el, hn, k[1]+.02), .96, 1.0, c2)
def shinwrap(m, kw, c, c2=None):
    for q, a, kn, an, x, z in legs(kw):
        for i in range(5): limb(m, lerp(kn, an, .4+.115*i), lerp(kn, an, .4+.115*i+.105), 1.0+.03*(i % 2), 1.0+.03*(i % 2), c, 1-.1*(i % 2))
        if c2 is not None: limb(m, lerp(kn, an, .38), lerp(kn, an, .46), 1.06, 1.06, c2)
def sandal(m, kw, c):
    for q, a, kn, an, x, z in legs(kw): m.b(x, -.04, z-.13, .98, .14, 1.32, c); m.bar((x-.34, .3, z-.3), (x, .33, z-.62), .1, .06, c, .8); m.bar((x+.34, .3, z-.3), (x, .33, z-.62), .1, .06, c, .8)
def bracer(m, H, c, c2, which='RL', k=(.2, .92)):
    for q in which: el, hn = H['e'+q]; limb(m, lerp(el, hn, k[0]), lerp(el, hn, k[1]), .94, .98, c); [limb(m, lerp(el, hn, t), lerp(el, hn, t+.09), 1.0, 1.04, c2) for t in (k[0], k[1]-.09)]
def neck(m, c, r=.6, y=3.92, drop=.6, n=13, d=.13, pend=None, w=1.): beads(m, c, r, n, d, y, drop, pend)
def shoulder(m, q, c, c2, w=1., n=3):      # เกราะไหล่ซ้อนแผ่น
    for i in range(n): m.b(q*(w+.44+.05*i), 3.86-.27*i, 0, 1.04+.06*i, .3, 1.08+.06*i, c, (0, 0, -q*(12+3*i)), 1-.06*i); m.b(q*(w+.46+.05*i), 3.84-.27*i, 0, 1.06+.06*i, .07, 1.1+.06*i, c2, (0, 0, -q*(12+3*i)))
def pattern(m, c, w, y0, y1, d=.13, n=6, z=-.545): [m.bc((i-(n-1)/2+.5*(j % 2)-.25)*1.9*w/n, y, zz, d, d, .03, c, (0, 0, 45)) for j, y in enumerate(np.arange(y0, y1, .3)) for i in range(n) for zz in (z, -z)]
def body(sk, bot='short', c=0x5A3A28, w=1., kw=None, top=None, sl=0, shoe=None, boot=None, **k):
    m = M(); kw = {**FR, **RP, **(kw or {})}; H = fig(m, sk, (bot, c), top, sl, w=w, shoe=shoe, boot=boot, **kw, **k); H['w'] = w; return m, H, kw
S1, S2_, S3, S4 = 0xD9A47A, 0xE9BE98, 0xC68E63, 0xB07850
# ---------------- 12 ชุด ----------------
def o1(sk):   # ลูกทุ่งบ้านสีทา ม่อฮ่อม ผ้าขาวม้า
    m, H, k = body(sk, c=0x4A3626); chong(m, k, 0x54402E, 0x7A6246); shirt(m, INDI, 0x1B2B42, ties=3, tie=IVO); sleeve(m, H, INDI, 0x1B2B42, .85); waist(m, 0xB3362C, None, ch=IVO); sandal(m, k, 0x5A3A22); return m
def o2(sk):   # นักดาบพเนจร
    m, H, k = body(sk, c=0x2A2A33); chong(m, k, 0x33333F, 0x8A6A3A); vest(m, 0x4A3A34, 0x9A7A4A); m.b(0, 2.05, .56, 2.04, 1.95, .06, 0x4A3A34, f=.92); waist(m, RD, 0x7A1F1C); m.bar((.95, 3.95, -.6), (-.8, 2.4, -.66), .24, .08, BRN); m.bc(.1, 3.22, -.7, .3, .3, .08, GD, (0, 0, 45)); wraps(m, H, CR, BRN); shinwrap(m, k, CR, BRN); sandal(m, k, 0x3A2A20)
    m.cy(0, 3.78, 0, 1.44, .3, RD); m.cy(0, 3.66, -.05, 1.6, .2, RD, .86); m.b(-.4, 2.7, .66, .4, 1.15, .1, RD, (6, 0, -8)); m.b(.05, 2.95, .68, .38, .9, .1, RD, (8, 0, 9), .86); return m
def o3(sk):   # นักมวยคาดเชือก
    m, H, k = body(sk, c=0x7A1F1C); chong(m, k, RD, GD, low=.8); waist(m, IVO, GD, side=0); wraps(m, H, CR, RD, (.1, 1.1)); [m.b(q*1.42, 3.05, 0, .93, .2, .97, RD) or m.b(q*1.42, 3.11, 0, .95, .07, .99, IVO) or m.bar((q*1.9, 3.12, .1), (q*2.12, 2.7, .4), .16, .07, RD) for q in (-1, 1)]; neck(m, 0x5A3420, .5, 3.95, .55, 13, .13, GD); shinwrap(m, k, CR); tattoo(m, 0x4A3A34); return m
def o4(sk):   # พรานป่า
    m, H, k = body(sk, c=0x4A3A24); chong(m, k, 0x5E5230, 0x8A6A3A); shirt(m, 0x4E6238, 0x2E3C24); sleeve(m, H, 0x4E6238, 0x2E3C24, .8); m.b(0, 2.2, 0, 2.1, 1.0, 1.1, 0x7A4E2C); [m.b(x, 2.24, -.56, .05, .9, .04, 0x4A2C18) for x in (-.6, -.2, .2, .6)]; waist(m, 0x5A3820, GD, tail=False); bracer(m, H, 0x7A4E2C, 0x4A2C18); shinwrap(m, k, 0x7A5A3A, 0x4A2C18); sandal(m, k, 0x3A2A20)
    m.bar((.95, 3.96, -.58), (-.85, 2.4, -.64), .2, .08, 0x4A2C18); m.b(-.75, 1.55, -.72, .56, .56, .26, 0x8A5A32); m.b(-.75, 1.88, -.75, .6, .26, .28, 0x6B4226); m.bc(-.75, 1.9, -.9, .12, .12, .05, GD)
    for i in range(4): m.b((-.95-.24*i), 3.86-.1*i, (.1 if i % 2 else -.1), .34, .3, 1.2, 0xB98A54, (0, 0, 12+6*i), 1-.1*(i % 2))
    with m.at(.35, 2.5, .78, pitch=0, roll=-20): m.cy(0, 0, 0, .52, 1.5, 0x7A4E2C); m.cy(0, 1.4, 0, .58, .12, GD); [m.cy(x, 1.5, z, .06, .55, 0xC9A86A) or m.b(x, 1.85, z, .16, .32, .05, c) for x, z, c in ((-.1, -.08, IVO), (.12, 0, RD), (0, .12, IVO))]
    return m
def o5(sk):   # ลูกขุนนาง ราชปะแตน
    m, H, k = body(sk, c=NAVY, shoe=0x2A2024); chong(m, k, 0x2C3E72, GD); shirt(m, IVO, GD, v=False, ties=4, tie=GD); sleeve(m, H, IVO, GD, 1.85); waist(m, 0x7A1F3A, GD, tail=True, side=.5); m.bc(0, 2.18, -.68, .4, .34, .1, GD2); m.bc(0, 2.18, -.74, .2, .2, .06, RD, (0, 0, 45)); [m.b(q*1.4, 3.92, 0, .8, .1, 1.0, GD) or m.b(q*.62, 3.9, 0, .5, .13, 1.16, GD) for q in (-1, 1)]; [m.b(x, .3, z-.13, .98, .05, 1.3, GD) for x, z in ((.56, -.16), (-.56, .16))]
    return m
def o6(sk):   # ทหารหัดใหม่
    m, H, k = body(sk, c=0x3A2A2A); chong(m, k, 0x3E3440, GD); shirt(m, RD, 0x5E1614, v=False, hem=True); sleeve(m, H, RD, 0x5E1614, .8)
    for j in range(4): m.b(0, 2.36+.32*j, 0, 2.12+.02*(j % 2), .3, 1.12+.02*(j % 2), 0x7A5232, f=1-.1*(j % 2)); [m.bc((i-2.5)*.36, 2.5+.32*j, -.585, .09, .09, .04, GD) for i in range(6)]
    [m.b(q*.62, 3.55, 0, .3, .5, 1.14, 0x5A3A22) for q in (-1, 1)]; shoulder(m, 1, 0x7A5232, GD); shoulder(m, -1, 0x7A5232, GD); waist(m, 0x2C3E72, GD); bracer(m, H, 0x7A5232, GD); shinwrap(m, k, 0x7A5232, GD); sandal(m, k, 0x3A2A20); return m
def o7(sk):   # แม่ทัพน้อย เกราะดำแดง
    m, H, k = body(sk, c=0x2A2A33, boot=0x2A2228); chong(m, k, 0x7E2020, GD); shirt(m, 0x7E2020, 0x4A1212, v=False, hem=False); sleeve(m, H, 0x7E2020, 0x4A1212, .8); m.b(0, 2.3, 0, 2.12, 1.62, 1.14, 0x34333E); pattern(m, GD, 1, 2.55, 3.3, .14, 5, -.58); m.b(0, 3.8, 0, 1.6, .2, 1.2, GD); m.bc(0, 3.42, -.62, .56, .56, .1, GD, (0, 0, 45)); m.bc(0, 3.42, -.68, .32, .32, .1, 0xC8352B, (0, 0, 45)); shoulder(m, 1, 0x34333E, GD); shoulder(m, -1, 0x34333E, GD); waist(m, 0x7E2020, GD, tail=False)
    for i in range(5): x = (i-2)*.42; panel(m, x, 1.05+.1*abs(i-2), .4, 0x34333E, GD, -.94, 1-.08*(i % 2), x*1.08)
    bracer(m, H, 0x34333E, GD); return m
def o8(sk):   # หมอยันต์
    m, H, k = body(sk, c=IVO); chong(m, k, 0xE6D9BC, 0xC9A86A); [m.bc(x, 3.05, z*.56, .74, 2.2, .1, IVO, (0, 0, -34)) for x, z in ((-.05, -1), (-.05, 1))]; m.b(-.72, 3.92, 0, .74, .15, 1.2, IVO); m.b(-.78, 2.1, -.6, .5, 1.75, .12, IVO, f=.95); [m.bc(-.05+.22*q, 3.05+.15*q, -.62, .05, 2.2, .03, 0xB3362C, (0, 0, -34)) for q in (-1, 1)]; neck(m, 0x6A3A22, .62, 3.95, .95, 17, .15, RD); waist(m, 0xC9A86A, 0x8A5A2A, side=.45); wraps(m, H, IVO, 0xB3362C, (.5, .95)); [m.bc(.52, 3.3+.0*i, -.5, .4, .4, .03, 0x3A3A44, (0, 0, 45)) or m.bc(.52, 3.3, -.51, .26, .26, .03, sk, (0, 0, 45)) for i in (0,)]; m.b(.85, 1.4, -.74, .46, .5, .26, 0x9A6A3A); m.b(.85, 1.68, -.76, .5, .22, .28, 0x7A4E2C); sandal(m, k, BRN); return m
def tubeN(m, c, c2, w=1., pat=None): m.b(0, 2.2, 0, 2.06*w, 1.2, 1.08, c); m.p('b', (0, 3.04, -.5), (1.5*w, .56, .28), c, f=1.05); m.b(0, 3.32, 0, 2.09*w, .13, 1.12, c2); m.b(0, 3.3, -.5, 1.52*w, .14, .3, c2); [m.b(x*w, 2.35, -.56, .04, .5, .03, c, (0, 0, x*18), .74) for x in (-.6, -.3, .3, .6)]; pat is not None and pattern(m, pat, w, 2.5, 2.9, .11, 6, -.56)
def sabaiN(m, c, c2, w=1.):
    for z in (-1, 1): m.bc(-.3*w, 3.38, z*(.66 if z < 0 else .58), .74, 1.42, .09, c, (0, 0, -30), 1.05); [m.bc((-.3+dx)*w, 3.38+dx*.25, z*(.7 if z < 0 else .62), .05, 1.4, .04, c, (0, 0, -30), .8) for dx in (-.14, .1)]; m.bc(.06*w, 3.24, z*(.69 if z < 0 else .61), .09, 1.42, .08, c2, (0, 0, -30))
    m.b(-.66*w, 3.93, 0, .8, .13, 1.24, c, f=1.06); m.b(-.66*w, 1.25, .66, .72, 2.72, .09, c, f=.96); [m.b((-.66+d)*w, 1.4, .71, .05, 2.5, .03, c, f=.78) for d in (-.2, .05, .25)]; m.b(-.66*w, 1.16, .67, .76, .2, .11, c2)
FEM = dict(R=(1.44, 1.93, -.42), L=(-1.44, 1.9, -.12))
def o9(sk):   # สาวบ้านสีทา สไบ ผ้าซิ่น
    m, H, k = body(sk, 'sarong', 0x2F6B5E, .94, FEM); sarong(m, 0x2F6B5E, 0xD9A233, .94, RD); tubeN(m, 0xE08A9C, 0xF6D9C0, .94); sabaiN(m, 0xF0A8B4, 0xF6E3C8, .94); waist(m, GD, None, .94, tail=False); neck(m, GD2, .42, 3.96, .4, 11, .1, RD); [limb(m, lerp(*H['e'+q], t), lerp(*H['e'+q], t+.08), .9, .94, GD2) for q in 'RL' for t in (.72, .86)]; return m
def o10(sk):   # นักดาบหญิง
    m, H, k = body(sk, c=0x7A1F1C, w=.94, kw=FEM); chong(m, k, 0x9E2A2A, GD, .94); tubeN(m, 0x2E2C38, GD, .94); shoulder(m, -1, 0x7A5232, GD, .94); m.bar((-.8, 3.95, -.6), (.85, 2.45, -.72), .2, .08, 0x5A3A22); m.bar((-.8, 3.95, .58), (.85, 2.45, .62), .2, .08, 0x5A3A22); waist(m, IVO, RD, .94, side=.45); bracer(m, H, 0x7A5232, GD); shinwrap(m, k, 0x7A5232, GD); sandal(m, k, 0x3A2A20); neck(m, GD2, .4, 3.96, .34, 9, .1, RD); return m
def o11(sk):   # แม่ค้าตลาดน้ำ
    m, H, k = body(sk, 'sarong', 0x7A3A5E, .94, FEM); sarong(m, 0x6E3358, 0xE8B23A, .94, IVO); shirt(m, 0xF6E9CC, 0xE07A4A, .94, v=True, ties=3, tie=0xE07A4A); sleeve(m, H, 0xF6E9CC, 0xE07A4A, 1.45); [([m.ball(x+.09*math.cos(a), y+.09*math.sin(a), -.56, .1, 0xE8637A, h=.1) for a in np.arange(0, 6.2, 1.2566)], m.ball(x, y, -.6, .08, GD2)) for x, y in ((-.62, 3.4), (.62, 2.95), (-.55, 2.6))]; waist(m, 0xE07A4A, 0xF6D27A, .94, side=.45); sandal(m, k, 0x8A5A32); return m
def o12(sk):   # สาวชาววัง
    m, H, k = body(sk, c=0x6A2A5A, w=.94, kw=FEM); chong(m, k, 0x5A2F72, GD, .94); tubeN(m, 0xC8382E, GD2, .94, GD2); sabaiN(m, 0xE3A63A, 0xFFE3A0, .94); waist(m, GD, GD2, .94, tail=False); m.bc(0, 2.18, -.66, .44, .36, .1, GD2); m.bc(0, 2.18, -.72, .22, .22, .08, 0x2FA08A, (0, 0, 45))
    panel(m, 0, .9, .44, GD, GD2, -.96); [m.bc(0, 1.75-.33*i, -.80-.09*i, .17, .17, .06, (RD, 0x2FA08A, RD)[i], (0, 0, 45)) for i in range(3)]
    neck(m, GD2, .46, 3.98, .42, 13, .12, 0xC8382E); neck(m, GD, .34, 3.98, .26, 9, .1); bracer(m, H, GD, GD2, k=(.66, .92))
    for q in (-1, 1): limb(m, (q*1.36, 3.2, 0), (q*1.37, 3.05, 0), .92, .96, GD); m.bc(q*1.36, 3.14, -.5, .2, .2, .06, RD, (0, 0, 45))
    for q, a, kn, an, x, z in legs(k): limb(m, lerp(kn, an, .82), lerp(kn, an, .94), .98, .98, GD2)
    return m
def face(e, b, mo, ic='6E3E20', bc='241B17', nose='0', mark=None): return ([('mark_'+mark, None)] if mark else [])+([] if e in ('oval', 'shut', 'shutf') else [('iris_'+e, ic)])+[('eye_'+e, None), ('nose_'+nose, None), ('mouth_'+mo, None), ('brow_'+b, bc)]
OUT = [('ลูกทุ่งบ้านสีทา', 'เสื้อม่อฮ่อม ผ้าขาวม้า', o1, 7, S3, ('round', 'soft', 'smile')), ('นักดาบพเนจร', 'กั๊กหนัง ผ้าพันคอแดง', o2, 4, S3, ('sharp', 'angry', 'flat')), ('นักมวยคาดเชือก', 'โจงแดง ผ้าประเจียด', o3, 12, S4, ('fierce', 'thick', 'smirk')), ('พรานป่า', 'เสื้อเขียว กระบอกลูกธนู', o4, 1, S1, ('fox', 'up', 'smirk')),
    ('ลูกขุนนาง', 'เสื้อขาวขลิบทอง', o5, 3, S2_, ('soft', 'straight', 'small')), ('ทหารหัดใหม่', 'เกราะหนังทับเสื้อแดง', o6, 6, S1, ('sharp', 'straight', 'flat')), ('ขุนศึกหนุ่ม', 'เกราะดำขลิบทอง', o7, 5, S3, ('sharp', 'thick', 'flat')), ('หมอยันต์', 'ผ้าขาวพาดบ่า ลูกประคำ', o8, 2, S1, ('soft', 'soft', 'small')),
    ('สาวบ้านสีทา', 'สไบชมพู ผ้าซิ่นเขียว', o9, 9, S2_, ('doe', 'arch', 'lips')), ('นักดาบหญิง', 'เกราะไหล่ โจงแดง', o10, 6, S2_, ('fox', 'arch', 'small')), ('แม่ค้าตลาดน้ำ', 'เสื้อลายดอก ผ้าซิ่นม่วง', o11, 10, S2_, ('round', 'soft', 'smile')), ('สาวชาววัง', 'สไบทอง เครื่องทอง', o12, 9, S2_, ('doe', 'arch', 'red'))]
METAL = {0xD9A233, 0xF0C860, STEEL, IRON}
def rows(m): 
    o = []
    for k, c, s, R, col in m: col = np.clip(col, 0, 255); h = (int(round(col[0])) << 16)+(int(round(col[1])) << 8)+int(round(col[2])); o.append([k, *np.round(c, 4).tolist(), *np.round(s, 4).tolist(), *np.round(np.asarray(R).ravel(), 5).tolist(), h, 0, 'm' if h in METAL else ''])
    return o
def headm(sk, fc, hair, k=1.08, y=4.62): return dict(skin='%06x' % sk, face=fc, hair=hair, m=[k, 0, 0, 0, 0, k, 0, y, 0, 0, k, 0])
if __name__ == '__main__':
    J = {}; F = [HR.ALL[i][1]().mesh() for i in range(12)]
    for i, (n, d, fn, hi, sk, fc) in enumerate(OUT):
        hc = HR.ALL[hi-1][2]; it = dict(prims=rows(fn(sk)), head=headm(sk, face(*fc, bc=hc), dict(F[hi-1], col=hc)))
        for v, yaw in (('a', -26), ('b', 152)): J['%02d%s' % (i+1, v)] = dict(w=600, h=760, yaw=yaw, pitch=7, look=[0, 2.85, 0], span=7.2, bg='#d8c6a0', items=[it])
    json.dump(J, open(sys.argv[1], 'w'))
