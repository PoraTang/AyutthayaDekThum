"""ชุดต่อตัวคนสำหรับ NPC (ภาพให้เลือก ยังไม่อยู่ในเกม)  สัดส่วนเท่าหุ่น Roblox สูง 5 studs หน้าหันไป -Z มือขวา = +X"""
import os, sys
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', 'world_models'))
from k3 import *
SK, SK2, SK3, FAIR, PALE = 0xC68E63, 0xA9714A, 0x8A5A3A, 0xEBC3A0, 0xD9A47A
BLK, GREY, SILV, STEEL, INK, SAF, LTH, CREAM = 0x1E1512, 0x8A857E, 0xCFCBC2, 0xC9CED3, 0x25222A, 0xDD7F22, 0x6B4226, 0xF1E6CE
def limb(m, a, b, w, d, c, f=1, over=0.):
    a, b = V(*a), V(*b); z = b-a; L = np.linalg.norm(z); y = z/L; e = V(1, 0, 0) if abs(y[0]) < .85 else V(0, 1, 0); x = e-(e@y)*y; x /= np.linalg.norm(x); m.p('b', (a+b)/2, (w, L+over, d), c, np.stack([x, y, np.cross(x, y)], 1), f)
def ik(a, h, l1, l2, hint):
    a, h = V(*a), V(*h); d = h-a; L = np.linalg.norm(d); M_ = (l1+l2)*.998
    if L > M_: d *= M_/L; h = a+d; L = M_
    u = d/L; k = (l1*l1-l2*l2+L*L)/(2*L); n = V(*hint); n = n-(n@u)*u; n /= np.linalg.norm(n); return a+u*k+n*math.sqrt(max(l1*l1-k*k, 0)), h
def head(m, sk, hair='crew', hc=BLK, beard=None, bc=None, face='calm', hat=None, hd=1., wrap=None, y=4., eye=0x15100E, z=0, tilt=0, yaw=0):
    """hair: crew bun juk klae mahat long wrap bald wavy tail   face: calm lady angry old smile ghost"""
    bc = hc if bc is None else bc; wrap = wrap or (RED, None)
    with m.at(0, y, z, yaw, hd, pitch=tilt):
        m.cy(0, -.12, 0, .8, .2, sk, .85); m.cy(0, .06, 0, 1.3, 1.08, sk); m.cy(0, 0, 0, 1.12, 1.2, sk); m.two(.66, .42, .02, .16, .34, .26, sk, f=.94)
        lady = face in ('lady', 'granny')
        m.two(.25, .5, -.6, .17, .27, .1, eye); m.two(.22, .64, -.63, .06, .07, .08, WHITE)
        if lady: m.two(.27, .75, -.6, .24, .05, .1, eye)
        t = {'angry': -20, 'old': 12, 'ghost': -14}.get(face, 6 if not lady else 9); m.two(.27, .87, -.6, .32, .07 if lady else .1, .1, hc if hair != 'bald' else BLK, (0, 0, -t))
        m.bc(0, .42, -.67, .15, .2, .12, sk, f=.9)
        if face == 'angry': m.b(0, .17, -.62, .42, .08, .1, 0x5A2A22, f=.8); m.two(.16, .17, -.65, .07, .1, .06, WHITE)
        elif face in ('smile', 'granny'): m.b(0, .15, -.62, .34, .08, .1, 0xB3403A if lady else 0x7A2F28); m.two(.19, .2, -.6, .09, .08, .1, 0xB3403A if lady else 0x7A2F28)
        else: m.b(0, .19, -.62, .3 if lady else .36, .1 if lady else .07, .1, 0xB3262E if lady else 0x7A4232)
        if face in ('old', 'granny'): m.two(.36, .33, -.57, .2, .04, .08, sk, (0, 0, 30), .75); m.b(0, .97, -.6, .5, .04, .08, sk, f=.75)
        # หนวดเครา
        if beard in ('curl', 'full', 'walrus', 'sage', 'thick'): w = {'walrus': .34, 'thick': .28}.get(beard, .25); m.two(w*.55, .27, -.66, w, .12 if beard != 'walrus' else .2, .1, bc, (0, 0, -14 if beard != 'curl' else 14))
        if beard == 'full': m.b(0, -.12, -.44, .95, .36, .4, bc); m.two(.56, .1, -.2, .16, .5, .5, bc); m.b(0, -.3, -.46, .6, .22, .3, bc)
        if beard == 'goat': m.b(0, -.16, -.58, .3, .34, .16, bc)
        if beard == 'sage': m.b(0, -.1, -.55, .6, .24, .22, bc); m.b(0, -.5, -.58, .44, .42, .2, bc, f=.95); m.b(0, -.95, -.6, .24, .46, .16, bc, f=.9)
        # ผม
        if hair in ('crew', 'bun', 'long', 'wavy', 'tail'):
            m.cy(0, .93, .04, 1.42, .3, hc); m.cy(0, 1.2, .06, 1.16, .16, hc, 1.08); m.b(0, .3, .42, 1.22, .8, .52, hc); m.two(.62, .5, .2, .2, .56, .5, hc)
        if hair == 'bun': m.ball(0, .85, .86, .72, hc); m.cy(0, .8, .84, .76, .1, GOLD)
        if hair == 'tail': m.ball(0, 1.3, .55, .42, hc); m.path([(0, 1.3, .65), (0, .8, 1.0), (0, -.1, 1.02), (0, -.9, .85)], (.42, .38, .28), hc); m.bc(0, 1.24, .72, .36, .36, .16, RED)
        if hair == 'long': m.b(0, -1.5, .6, 1.42, 2.3, .34, hc); m.b(0, -2.1, .6, 1.1, .8, .28, hc, f=.9); m.two(.66, -1, .08, .24, 1.8, .4, hc, f=1.08)
        if hair == 'wavy': [m.ball(q*.66, .2+.3*j, .24, .46, hc, 1-.06*(j % 2)) for q in (-1, 1) for j in range(3)]; [m.ball(x, .05, .55, .5, hc) for x in (-.36, 0, .36)]
        if hair == 'mahat': m.cy(0, 1.12, .02, 1.0, .26, hc); m.b(0, 1.2, -.18, .7, .22, .6, hc, f=1.1); m.cy(0, .95, .03, 1.33, .2, hc, 1.5 if hc == BLK else 1.02)
        if hair == 'juk': m.cy(0, 1.14, 0, .72, .16, hc); m.cy(0, 1.28, 0, .34, .2, GOLD); m.ball(0, 1.66, 0, .58, hc); m.bar((-.5, 1.62, 0), (.5, 1.62, 0), .07, .07, GOLD); m.cy(0, 1.0, .02, 1.22, .16, hc, 1.8)
        if hair == 'klae': m.cy(0, 1.0, .02, 1.22, .16, hc, 1.8); m.two(.56, 1.05, 0, .34, .3, .34, hc); [m.ball(q*.8, 1.1, 0, .42, hc) or m.b(q*.86, .5, 0, .2, .55, .2, hc) or m.bc(q*.66, 1.1, 0, .12, .34, .34, RED) for q in (-1, 1)]
        if hair == 'knot': m.cy(0, .95, .06, 1.38, .22, hc); m.b(0, .34, .42, 1.2, .76, .5, hc); m.two(.62, .5, .22, .18, .5, .46, hc); m.cy(0, 1.14, .08, 1.0, .14, hc, 1.08); m.bar((0, 1.34, .55), (0, 1.46, -.12), .24, .2, hc)
        if hair == 'wrap': a, b = wrap; m.cy(0, .8, .02, 1.44, .3, a); m.cy(0, 1.08, .02, 1.3, .24, a, .92); m.cy(0, 1.3, .03, .9, .14, a, 1.05); m.b(0, .3, .42, 1.2, .56, .5, hc); m.bar((-.62, .84, -.4), (.62, 1.06, -.4), .5, .13, b or a, 1.12); m.ball(.62, .95, .42, .34, b or a); m.bar((.66, .95, .5), (.86, .3, .66), .24, .1, b or a, .94)
        if hat: hat(m)
# ---- หมวก (พิกัดในกรอบหัว ยอดหัว y=1.2) ----
def ngop(m):
    for i in range(5): m.cy(0, 1.0+i*.17, 0, 2.7-i*.5, .18, 0xD0B070, 1-.08*(i % 2))
    m.cy(0, .96, 0, 2.76, .07, 0x9A7A42); m.two(.6, -.05, -.2, .06, 1.1, .06, DARK, (0, 0, 8))
def lomphok(m):
    m.cy(0, .92, 0, 1.52, .22, GOLD); [m.cy(0, 1.12+i*.27, .02*i, 1.36-i*.18, .29, GOLD if i % 3 == 2 else WHITE) for i in range(7)]; m.cy(0, 3.0, .13, .12, .5, GOLD); [m.bc((i-2)*.27, 1.2+.1*(2-abs(i-2)), -.74+abs(i-2)*.1, .2, .4, .08, GOLD, (0, 0, 45)) for i in range(5)]; m.ball(0, 1.22, -.8, .2, RED)
def warhat(c, plume=None):
    def f(m):
        m.cy(0, .94, 0, 2.1, .1, GOLD); m.cy(0, 1.03, 0, 1.94, .1, c); [m.cy(0, 1.12+i*.2, 0, 1.4-i*.32, .21, c, 1-.08*(i % 2)) for i in range(4)]; m.cy(0, 1.9, 0, .16, .4, GOLD)
        if plume: m.ball(0, 2.36, 0, .34, plume)
    return f
def wide(c, band=RED, feather=None):
    def f(m):
        m.cy(0, .94, 0, 2.7, .1, c); m.cy(0, 1.02, .02, 1.42, .8, c, 1.1); m.cy(0, 1.04, .02, 1.48, .2, band); m.bc(.3, 1.14, -.74, .3, .26, .08, GOLD)
        if feather: m.path([(.72, 1.2, 0), (.85, 1.6, .4), (.85, 1.7, .9), (.75, 1.4, 1.4)], (.26, .34, .24), feather)
    return f
def cap(m): m.b(0, .86, .42, 1.26, .3, .57, INK); m.cy(0, .86, .02, 1.42, .3, INK); m.cy(0, 1.14, .02, 1.2, .26, INK, 1.25); m.ball(0, 1.48, .02, .22, RED); m.cy(0, .86, .02, 1.45, .08, GOLD)
def chada(m):
    m.b(0, .84, .42, 1.26, .24, .57, GOLD)
    m.cy(0, .84, 0, 1.46, .24, GOLD); [m.cy(0, 1.06+i*.22, 0, 1.24-i*.19, .23, GOLD, 1-.12*(i % 2)) for i in range(6)]; m.cy(0, 2.36, 0, .14, .7, GOLD); m.ball(0, 1.14, -.72, .24, 0xC8352B)
    for q in (-1, 1): m.bc(q*.76, .55, 0, .1, .7, .4, GOLD); m.bc(q*.86, 1.1, 0, .1, .7, .24, GOLD, (0, 0, -q*24)); [m.bc(q*.32*(j+1)*.7, 1.2, -.7+.12*j, .18, .36, .08, GOLD, (0, 0, 45), 1.1) for j in range(2)]
    m.b(.86, -.2, -.1, .16, .8, .16, WHITE); m.ball(.86, -.3, -.1, .26, 0xE8517A)
def band(c, g=None): return lambda m: (m.cy(0, .82, 0, 1.42, .18, c), m.b(0, .82, .42, 1.27, .18, .56, c), m.bc(0, .91, -.72, .26, .24, .08, g) if g else None, m.bar((.2, .9, .72), (.5, .3, 1.1), .18, .08, c), m.bar((-.1, .9, .72), (.1, .2, 1.05), .18, .08, c, .9))
def flower(c=0xF7F2E6): return lambda m: ([m.ball(-.72, .84+a, -.3+b, .24, c) for a, b in ((0, 0), (.16, .1), (.02, .22), (-.14, .08))], m.ball(-.82, .87, -.24, .14, GOLD))
# ---- ตัว ----
def fig(m, sk=SK, bot=('chong', RED, GOLD), top=None, sl=0, R=(1.7, 1.9, -.2), L=(-1.7, 1.9, -.2), fr=(.58, -.08), fl=(-.58, .1), w=1., shoe=None, boot=None, sc=None, hr=(.4, -.5, .8), hl=(-.4, -.5, .8), belly=0, cuff=None, limbs=True):
    """bot: chong=โจงกระเบน long short wrap sarong robe   sl: แขนเสื้อ 0-2   คืนตำแหน่งมือ"""
    k, c, c2 = (*bot, None, None)[:3]; t = sk if top is None else top; sc = t if sc is None else sc
    if k in ('sarong', 'robe'): fr, fl = (.5, 0), (-.5, 0)
    for q, (x, z) in ((1, fr), (-1, fl)):
        a = (q*.5, 2.05, 0); kn, an = ik(a, (x, .22, z), .95, .95, (q*.12, 0, -1)); lo = c if k == 'long' else sk
        limb(m, a, kn, .97, .97, c if k in ('long', 'chong', 'short') else sk, over=.12) if k not in ('sarong', 'robe') else None; limb(m, kn if k not in ('sarong', 'robe') else V(q*.45, .7, 0), an, .9 if k not in ('sarong', 'robe') else .7, .9 if k not in ('sarong', 'robe') else .7, lo, .97, .1); m.b(x, 0, z-.12, .92, .3, 1.24, shoe if shoe is not None else boot if boot is not None else sk, f=.96)
        if boot is not None: limb(m, lerp(kn, an, .25), an, 1.02, 1.02, boot, 1, .1); limb(m, lerp(kn, an, .2), lerp(kn, an, .36), 1.12, 1.12, boot, 1.2)
        if k == 'chong': limb(m, a, lerp(a, kn, .98), 1.14, 1.16, c, 1.04); limb(m, lerp(a, kn, .84), lerp(kn, an, .1), 1.2, 1.22, c2 if c2 is not None else c, .92)
        if k == 'wrap': limb(m, a, lerp(a, kn, .7), 1.06, 1.08, c); limb(m, lerp(a, kn, .58), lerp(a, kn, .72), 1.09, 1.11, c2 if c2 is not None else c, .9)
        if cuff is not None: limb(m, lerp(kn, an, .8), lerp(kn, an, .95), 1.0, 1.0, cuff)
    if k in ('sarong', 'robe'):
        for i in range(4): m.b(0, .42-.3*(k == 'robe')+i*(.42 if k == 'sarong' else .5), 0, 2.08*w+.02*i, .43 if k == 'sarong' else .51, 1.2+.02*i, c, f=1+.03*(i % 2))
        h = .42 if k == 'sarong' else .12; m.b(0, h-.01, 0, 2.12*w, .22, 1.26, c2 if c2 is not None else c, f=1 if c2 is not None else .85); m.b(.3, h, -.64, .5, 1.7, .06, c, f=.86); (m.b(.3, h, -.68, .12, 1.7, .04, c2) if c2 is not None else None)
    if k == 'chong': m.b(0, 1.3, .56, .5, .9, .2, c, f=.88); m.b(0, 1.1, -.58, .42, .95, .12, c, f=.86)
    m.b(0, 1.78, 0, 2.05*w, .55, 1.1, c, f=1.02); m.b(0, 2.2, 0, 2*w, 1.8, 1, t)
    if belly: m.p('e', (0, 2.75, -.38), (1.9*w, 1.7, belly), t)
    if top is None: m.two(.47*w, 3.12, -.47, .74*w, .55, .1, sk, f=1.05); m.b(0, 2.35, -.48, .7*w, .7, .06, sk, f=.94); m.bc(0, 2.5, -.505, .1, .1, .03, sk, f=.6)
    H = {}
    for q, h, hint in ((1, R, hr), (-1, L, hl)):
        a = (q*(w+.42), 3.55, 0); el, hn = ik(a, h, .85, .85, hint); u = V(*hn)-el; u /= np.linalg.norm(u); s1 = sc if sl >= 1 else sk; s2 = sc if sl >= 2 else sk
        limb(m, V(*a)+(V(*a)-el)*.3, el, .82, .86, s1, over=.1); limb(m, el, hn, .8, .84, s2, .97, .12); limb(m, hn, hn+u*.34, .72, .7, sk, 1.02)
        if sl >= 1: j = (lerp(a, el, .8), lerp(a, el, 1.05)) if sl == 1 else (lerp(el, hn, .8), lerp(el, hn, 1.02)); limb(m, *j, .96, 1, sc, .82)
        H['R' if q > 0 else 'L'] = tuple(hn+u*.2); H['e'+('R' if q > 0 else 'L')] = (el, hn)
    return H
def arms(m, H, c, k=(.35, .85), which='RL', d=.94, f=1):
    for q in which: el, hn = H['e'+q]; limb(m, lerp(el, hn, k[0]), lerp(el, hn, k[1]), d, d+.04, c, f)
# ---- เครื่องแต่งกาย ----
def sash(m, c, c2=None, w=1., tail=1, side=.35): m.b(0, 1.98, 0, 2.12*w, .36, 1.16, c); m.b(0, 2.1, 0, 2.15*w, .1, 1.19, c2 if c2 is not None else c, f=.9); [m.b(side+i*.3, 1.0-.12*i, -.8, .3, 1.1, .1, c, (0, 0, 4), 1-.08*i) or m.b(side+i*.3, .98-.12*i, -.81, .32, .16, .11, c2 if c2 is not None else c, (0, 0, 4)) for i in range(2)] if tail else None
def tube(m, c, c2, w=1.): m.b(0, 2.3, 0, 2.07*w, 1.12, 1.08, c); m.b(0, 3.3, 0, 2.1*w, .14, 1.11, c2); m.p('b', (0, 3.02, -.5), (1.5*w, .5, .24), c, f=1.05)
def sabai(m, c, c2, w=1.):
    tube(m, c, c2, w); 
    for z in (-1, 1): m.bc(-.36*w, 3.5, z*.56, .8, 1.15, .1, c, (0, 0, -22*1), 1.04); m.bc(-.0*w, 3.42, z*.58, .1, 1.05, .1, c2, (0, 0, -22))
    m.b(-.62*w, 3.96, 0, .84, .12, 1.2, c, f=1.04); m.b(-.62*w, 1.5, .64, .8, 2.5, .1, c, f=.95); m.b(-.62*w, 1.45, .66, .82, .2, .1, c2)
def drape(m, c, c2=None, w=1., x=True): x and [m.bc(-.05, 3.1, z*.57, .66, 2.35, .1, c, (0, 0, -36), 1.0) for z in (-1, 1)]; m.b(-.72*w, 3.94, 0, .7, .14, 1.22, c); m.b(-.76*w, 2.1, -.62, .5, 1.6, .1, c, f=.92); m.b(-.76*w, 2.0, -.63, .52, .18, .11, c2 if c2 is not None else c, f=.8)
def vest(m, c, c2, w=1.): [m.b(q*.72*w, 2.05, 0, .62*w, 1.98, 1.1, c) or m.b(q*.42*w, 2.05, -.53, .08, 1.98, .08, c2) for q in (-1, 1)]; m.b(0, 2.05, .3, 1.5*w, 1.98, .5, c, f=.95)
def coat(m, c, c2, w=1., y=.9): vest(m, c, c2, w); [m.b(q*.72*w, y, 0, .66*w, 2.1-y, 1.28, c, f=.97) or m.b(q*.4*w, y, -.63, .08, 3.1-y, .06, c2) or m.b(q*.72*w, y, 0, .68*w, .14, 1.3, c2) for q in (-1, 1)]; m.b(0, y, .5, 2*w, 1.3, .3, c, f=.93)
def plate(m, c, c2, w=1., pad=True, n=4):
    for i in range(n): m.b(0, 2.12+i*.44, 0, (2.14+.02*(i % 2))*w, .41, 1.16, c, f=1-.1*(i % 2)); [m.bc((j-1.5)*.5*w, 2.36+i*.44, -.6, .08, .08, .05, c2) for j in range(4)]
    m.b(0, 3.86, 0, 1.3, .22, 1.2, c2)
    if pad: [m.b(q*(w+.45), 3.42+.24*i, 0, 1.12-.1*i, .26, 1.16-.08*i, c if i != 1 else c2, (0, 0, -q*8)) for q in (-1, 1) for i in range(3)]
def cross(m, c, w=1.): [m.bc(0, 3.05, z*.55, .26, 2.45*w, .08, c, (0, 0, q*42), 1-.05*(q > 0)) for z in (-1, 1) for q in (-1, 1)]
def strap(m, c, q=1, w=1.): [m.bc(0, 3.05, z*.58, .24, 2.45*w, .08, c, (0, 0, q*42)) for z in (-1, 1)]
def beads(m, c, r=.62, n=11, d=.17, y=3.85, drop=.75, pend=None):
    for i in range(n): a = math.pi*i/(n-1); m.ball(r*math.cos(a), y-drop*math.sin(a), -.56-.03*math.sin(a), d, c, 1-.08*(i % 2))
    if pend is not None: m.bc(0, y-drop-.17, -.62, .28, .28, .1, pend, (0, 0, 45))
def apron(m, c, c2, w=1.): m.b(0, 2.1, -.56, 1.4*w, 1.4, .1, c); m.b(0, .8, -.66, 1.7*w, 1.4, .1, c, (-3, 0, 0)); m.b(0, .8, -.7, 1.72*w, .12, .1, c2); m.two(.5*w, 3.4, -.56, .16, .6, .08, c2, (0, 0, -8)); m.b(0, 2.0, 0, 2.1*w, .2, 1.2, c2)
def tattoo(m, c=0x3A4A55): m.bc(0, 3.4, -.565, .5, .5, .03, c, (0, 0, 45)); m.bc(0, 3.4, -.57, .3, .3, .04, SK2, (0, 0, 45)); [m.bc(q*.6, 3.35, -.565, .34, .06, .03, c) or m.bc(q*.6, 3.2, -.565, .22, .06, .03, c) for q in (-1, 1)]
# ---- ของในมือ  ยาวไปทาง +Y จุดจับ y=0 ----
@contextmanager
def hold(m, h, pitch=0, roll=0, yaw=0, k=1.):
    with m.at(*h, yaw, k, pitch, roll): yield m
# ใบดาบงอไปทางสันดาบ (+z เข้าหาตัว) ด้านโค้งนูนคือคม หันออกหาศัตรู เหมือนดาบของผู้เล่นใน tools/weapons.py
def sword(m, L=2.8, c=GOLD, g=DARK, curve=.35, b=STEEL, w=.26): m.cy(0, -.6, 0, .24, .95, g); m.cy(0, -.7, 0, .32, .14, c); m.cy(0, .32, 0, .5, .1, c); P = [(0, .4+L*t, curve*t*t*1.4) for t in (0, .3, .6, .85, 1)]; [limb(m, p, q, .09, (w, w*1.05, w*1.15, w*.7)[i], b, over=.04) for i, (p, q) in enumerate(zip(P, P[1:]))]
def katana(m): sword(m, 3.2, GOLD, 0x2D3550, .45, 0xDDE3E8, .2)
def spear(m, up=3.6, dn=2.4, c=WOOD, tip=STEEL, tas=RED): m.cy(0, -dn, 0, .2, up+dn, c); m.cy(0, up-.1, 0, .32, .24, GOLD); m.b(0, up+.1, 0, .14, .8, .42, tip); m.b(0, up+.75, 0, .12, .5, .24, tip); [m.b(x, up-.6, z, .1, .5, .1, tas) for x, z in ((.12, 0), (-.12, 0), (0, .12), (0, -.12))] if tas is not None else None
def glaive(m, up=2.8, dn=2.4, c=0x7A2620): m.cy(0, -dn, 0, .22, up+dn, c); m.cy(0, up-.1, 0, .4, .2, GOLD); P = [(0, up+t*1.8, -.5*t*t) for t in (0, .35, .7, 1)]; [limb(m, p, q, .1, (.4, .52, .34)[i], STEEL, over=.05) for i, (p, q) in enumerate(zip(P, P[1:]))]; m.b(0, up+.5, .3, .1, .3, .24, STEEL)
def axe(m, L=1.9, c=WOOD): m.cy(0, -.5, 0, .2, L+.5, c); m.b(0, L-.5, -.35, .14, .46, .6, IRON); m.b(0, L-.68, -.72, .1, .84, .3, STEEL); m.b(0, L-.4, .2, .16, .28, .3, IRON)
def machete(m): m.cy(0, -.5, 0, .22, .85, WOOD); limb(m, (0, .3, 0), (0, 1.4, -.05), .1, .34, STEEL, over=.04); limb(m, (0, 1.4, -.08), (0, 2.1, -.16), .1, .5, STEEL)
def hammer(m): m.cy(0, -.6, 0, .2, 2.2, WOOD); m.bc(0, 1.6, 0, .62, .62, 1.1, IRON); m.bc(0, 1.6, -.56, .7, .7, .12, STEEL)
def gun(m): m.bc(0, .1, 0, .3, 2.2, .3, 0x7A4A2A); limb(m, (0, -.9, .1), (0, -1.7, .5), .32, .5, 0x7A4A2A, over=.2); m.cy(0, -.4, -.2, .2, 4.4, IRON); [m.cy(0, y, -.14, .34, .1, GOLD) for y in (.4, 1.6, 3.2)]; m.bc(.2, -.5, 0, .1, .4, .26, GOLD); m.bc(0, 2, 0, .2, 2.4, .2, 0x7A4A2A)
def bow(m, c=0x7A3A22): P = [(0, 2.2, .75), (0, 1.9, .3), (0, 1.0, -.06), (0, 0, -.1), (0, -1.0, -.06), (0, -1.9, .3), (0, -2.2, .75)]; [limb(m, p, q, .18, .22, c if i % 5 else GOLD, over=.06) for i, (p, q) in enumerate(zip(P, P[1:]))]; m.b(0, -2.2, .75, .04, 4.4, .04, CREAM)
def staff(m, up=2.6, dn=2.2, c=WOOD): m.cy(0, -dn, 0, .24, up+dn, c); m.ball(0, up, 0, .42, c, 1.2)
def torch(m): m.cy(0, -.6, 0, .22, 2, WOOD); m.cy(0, 1.2, 0, .5, .4, DARK); m.b(0, 1.5, 0, .5, .6, .5, 0xFF7A1E, (0, 30, 0), 1.3); m.b(0, 1.8, 0, .34, .8, .34, 0xFFC23A, (0, 60, 0), 1.4)
def shield(m, c, c2, d=2.2): 
    with m.at(pitch=-90): m.cy(0, 0, 0, d, .16, c); m.cy(0, .05, 0, d*.72, .16, c2); m.cy(0, .1, 0, d*.5, .17, c); m.ball(0, .28, 0, .5, GOLD); [m.ball(d*.43*math.cos(i*.785), .17, d*.43*math.sin(i*.785), .15, GOLD) for i in range(8)]
def basket(m, x, y, z, k=1., fill=None, seed=0):
    with m.at(x, y, z, 0, k):
        for i in range(4): m.cy(0, i*.25, 0, 1.3+i*.14, .26, 0xB08E55, 1-.12*(i % 2))
        if fill: r = random.Random(seed); [m.ball(.52*math.cos(i*1.05)*(i < 6), 1.02+.2*(i >= 6), .52*math.sin(i*1.05)*(i < 6), .56, fill[i % len(fill)]) for i in range(7)]
def base(m, c=0xB7A98C, d=5.2): m.cy(0, -.3, 0, d, .3, c); m.cy(0, -.5, 0, d+.3, .22, c, .8)
# ---- แผ่นภาพ ----
def _job(a):
    fn, y, ss, box = a; m = fn(); n = len(m); X, H, Z = box
    for p in ((-X, -.5, 0), (X, -.5, 0), (0, H, 0)): m.append(('b', V(*p), V(1, 1, 1)*1e-5, np.eye(3), rgb(0)))
    return render(m, 560, 640, y, 9, ss, .96), n
def sheets(G, sel=None, yaw=None):
    """G = [(ไฟล์, คำนำหน้า, เลขเริ่ม, [(ชื่อ, คำอธิบาย, ฟังก์ชัน)], กล่องภาพ)]"""
    from multiprocessing import Pool
    test = yaw is not None; w, h = 560, 640; F = lambda s, b=0: ImageFont.truetype(r'C:\Windows\Fonts\%s.ttf' % ('LeelaUIb' if b else 'LeelawUI'), s); G = [g for g in G if not sel or g[0] in sel]; J = [(f, -26 if yaw is None else yaw, 1 if test else 2, g[4]) for g in G for _, _, f in g[3]]
    with Pool(8) as p: out = iter(p.map(_job, J, 1))
    for name, pre, n0, L, _ in G:
        S = Image.new('RGB', (w*4+50, (h+104)*-(-len(L)//4)+20), '#3a2415'); d = ImageDraw.Draw(S); C = []
        for i, (t, s, _) in enumerate(L):
            im, c = next(out); C.append(c); x, y = 10+i % 4*(w+10), 10+i//4*(h+104); S.paste(im, (x, y)); d.rectangle((x, y+h, x+w-1, y+h+93), fill='#f3ebd9'); label(d, x+16, y+h+6, f'{pre} {n0+i}. {t}', F(33, 1), '#3a2415'); label(d, x+16, y+h+52, s, F(24), '#6b513a')
            if not test: S.crop((x, y, x+w, y+h+94)).save('%s_%d.png' % (name.rstrip('_12'), n0+i))
        S.save(('test_%s_%d.png' % (name, yaw)) if test else 'sheet_'+name+'.png'); print(name, C)
