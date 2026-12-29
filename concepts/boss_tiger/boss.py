"""เสือคำ บอสผาเสือดำ 4 แบบ (ภาพให้เลือก ยังไม่อยู่ในเกม)   python boss.py [test|part f1..f4|b1..b4|h1..h4]"""
import os, sys
_D = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, os.path.join(_D, '..', 'skill_masters'))
from people import *
OR_, OR2, CRM, BLK_, FUR, FUR2 = 0xDB8630, 0xB8641E, 0xF3E6CE, 0x1E1512, 0x2B2630, 0x3C3644
BONE, AMB = 0xE9DEC2, 0xFFB52E
def st3(m, x, y, z, w, d, n, dy, c, h=.13): [m.bc(x, y+dy*i, z, w, h, d, c) for i in range(n)]
def tigerhead(m, c, s, cr, eye, k=1., y=0, z=0, pitch=0, hood=True, fang=WHITE):
    """หัวเสือบล็อก  hood=ครอบบนหัวคน เห็นหน้าใต้ขากรรไกรบน"""
    with m.at(0, y, z, 0, k, pitch):
        m.b(0, .1, .06, 1.62, 1.0, 1.4, c); m.b(0, 1.02, .1, 1.36, .22, 1.2, c, f=1.05)
        m.b(0, .1, -.98, 1.0, .5, .86, c, f=1.04); m.b(0, .06, -1.0, 1.06, .26, .9, cr); m.b(0, .5, -1.34, .4, .2, .22, 0x3A1F1C if c != FUR else 0x8A4A4A)   # จมูก
        for q in (-1, 1):
            m.bc(q*.62, 1.24, .22, .46, .46, .22, c, (0, 0, -q*12)); m.bc(q*.62, 1.24, .09, .26, .28, .06, 0xD79A86 if c != FUR else 0x6A5866, (0, 0, -q*12))
            m.bc(q*.44, .74, -.68, .36, .2, .1, eye, (0, 0, q*16), 1.2); m.bc(q*.44, .74, -.74, .09, .19, .06, BLK_); m.bc(q*.45, .92, -.7, .5, .13, .16, s, (0, 0, q*18))
            m.b(q*.86, .02, -.05, .24, .66, .8, cr); m.b(q*.96, -.1, .12, .18, .46, .5, c, f=.92)
            [m.bc(q*.83, .5+.24*i, .15+.2*i, .06, .11, .6, s) for i in range(3)]; [m.bc(q*.4, 1.12, -.36+.34*i, .5, .3, .11, s) for i in range(3)]
            m.b(q*.36, -.28, -1.28, .17, .42, .17, fang); m.b(q*.36, -.4, -1.28, .1, .16, .1, fang); [m.b(q*(.12+.0*i), -.06, -1.38, .1, .14, .08, fang) for i in range(1)]
            [m.bar((q*.45, .3-.1*i, -1.25), (q*1.05, .36-.2*i, -1.2), .035, .035, WHITE) for i in range(2)]
        m.bc(0, 1.0, -.66, .13, .34, .06, s); [m.bc(q*.4, .3+.28*i, .78, .56, .12, .06, s, (0, 0, -q*12)) for q in (-1, 1) for i in range(3)]
        if not hood:
            m.b(0, -.36, -.74, .84, .22, .9, cr, (12, 0, 0)); m.b(0, -.14, -.8, .7, .26, .7, 0x7A1F22); m.b(0, -.1, -.98, .34, .1, .6, 0xD8667A, (10, 0, 0)); [m.b(q*.3, -.2, -1.1, .13, .3, .13, fang) for q in (-1, 1)]; m.b(0, -.55, -.1, 1.2, .7, .9, c, f=.93)
def cape(m, c, s, cr, w=2.3, L=3.4, tail=True):
    """หนังเสือพาดหลัง มีลาย ขาหน้าพาดบ่า และหาง"""
    with m.at(0, 3.95, .72, 0, 1, -9):
        n = 7
        for i in range(n): ww = w*(1-.05*i)+(.12 if i % 2 else 0); m.b(0, -L*(i+1)/n, 0, ww, L/n+.03, .2, c, f=1-.03*(i % 2)); [m.b(q*(ww/2-.34), -L*(i+.72)/n, .06, .6, .15, .16, s, (0, 0, q*10)) for q in (-1, 1)]; m.b(0, -L*(i+.4)/n, .06, .34, .13, .16, s)
        [m.b(q*(w/2-.28), -L-.32, 0, .5, .4, .2, c, f=.95) or m.b(q*(w/2-.28), -L-.46, 0, .54, .18, .24, cr) for q in (-1, 1)]
        if tail: m.path([(0, -L+.1, .1), (.1, -L-.55, .35), (.35, -L-.75, .95)], (.24, .22), c); m.bc(.42, -L-.76, 1.1, .28, .28, .36, s)
def paw(m, q, c, s, cr, w=1.):
    """ขาหน้าเสือพาดบ่ามาห้อยหน้าอก"""
    m.b(q*.72*w, 2.9, -.62, .46, 1.12, .2, c); [m.b(q*.72*w, 3.1+.34*i, -.66, .48, .12, .18, s) for i in range(3)]; m.b(q*.72*w, 2.66, -.66, .56, .3, .28, cr); [m.b(q*.72*w+.16*j, 2.52, -.74, .09, .2, .12, WHITE) for j in (-1, 0, 1)]
def shoulder(m, q, c, s, w=1., n=3):
    [m.b(q*(w+.46), 3.4+.27*i, 0, 1.3-.12*i, .29, 1.32-.12*i, c if i % 2 == 0 else s, (0, 0, -q*9)) for i in range(n)]
def bigaxe(m, blade=STEEL, wood=WOOD, trim=GOLD, L=2.1, claw=False, edge=0xEEF2F5):
    m.cy(0, -.9, 0, .25, L+.9, wood); m.cy(0, -1.0, 0, .36, .2, trim); [m.cy(0, -.3+.26*i, 0, .3, .12, LTH) for i in range(3)]; m.cy(0, L-.02, 0, .34, .26, trim)
    m.bc(0, L-.36, -.3, .26, .6, .56, IRON); m.bc(0, L-.36, .3, .22, .34, .4, IRON); m.b(0, L-.46, .46, .12, .2, .4, blade)
    for y, h, z in ((-.36, .8, -.66), (-.36, 1.2, -.92)): m.bc(0, L+y, z, .16, h, .32, blade, f=.92)
    m.bc(0, L-.36, -1.13, .1, 1.5, .16, edge); m.bc(0, L+.32, -1.05, .1, .34, .3, edge, (30, 0, 0)); m.bc(0, L-1.04, -1.05, .1, .34, .3, edge, (-30, 0, 0)); m.bc(.1, L-.36, -.62, .08, .3, .3, trim, (45, 0, 0))
def fur(m, H, c, s, w=1., cr=CRM):
    """ขนเสือบนแขน"""
    for q in 'RL':
        el, hn = H['e'+q]; [limb(m, lerp(el, hn, .2+.26*i), lerp(el, hn, .3+.26*i), .87, .92, s) for i in range(3)]
def twin(m, H, pr=(-24, -14), pl=(-24, 14), k=1., **kw):
    for q, p in (('R', pr), ('L', pl)):
        with hold(m, H[q], *p, 0, k): bigaxe(m, **kw)
PZ = dict(R=(1.95, 2.35, -1.0), L=(-1.95, 2.35, -1.0), fr=(.9, -.5), fl=(-.9, .5), hr=(1, -.5, .4), hl=(-1, -.5, .4))
def v1():   # ขุนโจรหนังเสือ
    w = 1.14; m = M(); H = fig(m, SK2, ('chong', 0x4A2A1C, OR_), None, 0, w=w, boot=0x3A2415, **PZ); tattoo(m, 0x2A2220)
    m.b(0, 2.02, 0, 2.42, .5, 1.24, LTH); m.b(0, 2.42, 0, 2.38, .1, 1.2, GOLD); m.bc(0, 2.26, -.68, .7, .7, .14, GOLD, (0, 0, 45)); m.bc(0, 2.26, -.76, .4, .4, .1, 0xB3261E, (0, 0, 45)); [m.b(q*.62, .75, -.7, .6, 1.4, .12, OR_, (-5, 0, q*4)) or [m.b(q*.62, .9+.36*i, -.77, .62, .13, .08, BLK_, (0, 0, q*4)) for i in range(4)] for q in (-1, 1)]
    cape(m, OR_, BLK_, CRM); [paw(m, q, OR_, BLK_, CRM, w) or shoulder(m, q, OR_, BLK_, w) for q in (-1, 1)]; arms(m, H, LTH, (.25, .95), d=1.0); arms(m, H, GOLD, (.78, .9), d=1.06)
    head(m, SK2, 'crew', BLK, 'full', face='angry', eye=0x15100E); m.bc(-.32, 4.72, -.68, .07, .7, .06, 0x7A3A30, (0, 0, 12))
    tigerhead(m, OR_, BLK_, CRM, AMB, 1.0, 4.86, .12, 11); beads(m, BONE, .55, 7, .2, 3.8, .55); twin(m, H); return m
def v2():   # เสือดำแห่งผา
    w = 1.08; m = M(); H = fig(m, SK3, ('chong', 0x1F1C26, 0x8A1F1C), None, 0, w=w, boot=0x17141B, **PZ)
    sash(m, 0x8A1F1C, GOLD, w); m.bc(0, 2.16, -.66, .5, .5, .12, GOLD, (0, 0, 45))
    m.bc(0, 3.2, -.56, .8, .8, .06, AMB, (0, 0, 45), 1.2); m.bc(0, 3.2, -.58, .56, .56, .07, SK3, (0, 0, 45)); m.bc(0, 3.2, -.6, .24, .24, .08, AMB, (0, 0, 45), 1.2); [m.bc(q*.68, 3.5-.24*i, -.56, .46-.1*i, .07, .06, AMB, (0, 0, q*14), 1.2) for q in (-1, 1) for i in range(3)]
    for q in 'RL': el, hn = H['e'+q]; [limb(m, lerp(el, hn, t), lerp(el, hn, t+.08), .9, .94, AMB, 1.2) for t in (.08, .24)]
    cape(m, FUR, 0x15121A, FUR2, 2.4, 3.5); [paw(m, q, FUR, 0x15121A, FUR2, w) or shoulder(m, q, FUR, FUR2, w) for q in (-1, 1)]; arms(m, H, 0x2A2228, (.45, .95), d=1.0); arms(m, H, GOLD, (.42, .5), d=1.06)
    head(m, SK3, 'crew', BLK, 'goat', face='angry', eye=0xFFC23A); m.b(0, 3.98, -.56, 1.34, .36, .3, 0x8A1F1C); m.b(0, 3.95, .1, 1.4, .34, 1.2, 0x8A1F1C, f=.92)
    m.two(.25, 4.5, -.68, .22, .2, .06, AMB, f=1.2); m.two(.23, 4.5, -.72, .06, .2, .04, BLK_)
    tigerhead(m, FUR, 0x15121A, FUR2, AMB, 1.0, 4.86, .12, 11); twin(m, H, blade=0x3A3844, wood=0x2A1A18, edge=AMB); return m
def v3():   # เสือสมิง
    w = 1.26; m = M(); H = fig(m, OR_, ('short', 0x6A1F1C, GOLD), None, 0, R=(2.25, 2.0, -1.1), L=(-2.25, 2.0, -1.1), fr=(1.0, -.6), fl=(-1.0, .6), w=w, hr=(1, -.3, .5), hl=(-1, -.3, .5))
    m.b(0, 2.2, -.5, 1.5, 1.7, .12, CRM); [m.b(q*1.0, 2.4+.4*i, -.5, .5, .15, .14, BLK_, (0, 0, q*12)) for q in (-1, 1) for i in range(4)]; [m.b(0, 2.3+.38*i, .5, 1.7, .15, .1, BLK_) for i in range(5)]
    for q, x, z in ((1, 1.0, -.6), (-1, -1.0, .6)): [m.b(x-q*.06*i, .35+.32*i, z*(1-.1*i), 1.02, .12, 1.02, BLK_) for i in range(2)]; m.b(x, 0, z-.2, 1.12, .36, 1.4, OR_); m.b(x, 0, z-.86, 1.14, .24, .3, CRM); [m.b(x+.32*j, 0, z-1.08, .15, .16, .26, WHITE) for j in (-1, 0, 1)]
    m.b(0, 1.95, 0, 2.66, .4, 1.26, GOLD); m.b(0, .7, -.72, .9, 1.4, .1, 0x8A1F1C); m.b(0, .7, -.76, .4, 1.4, .1, GOLD); m.bc(0, 2.14, -.7, .6, .6, .14, 0xB3261E, (0, 0, 45))
    fur(m, H, OR_, BLK_)
    for q in 'RL':
        el, hn = H['e'+q]; limb(m, lerp(el, hn, .8), hn, 1.0, 1.02, CRM); limb(m, V(*H['e'+q][0])+V(0, .55, -.1), V(*el)+V(0, .35, -.05), .96, 1.0, GOLD); x, y, z = H[q]; m.b(x, y-.42, z-.1, .96, .72, .96, OR_); m.b(x, y-.5, z-.2, .8, .2, .8, CRM); [limb(m, (x+.3*j, y-.1, z-.5), (x+.36*j, y-.62, z-1.25), .16, .22, 0xFFF3D0) for j in (-1, 0, 1)]
    for q in (-1, 1): m.b(q*(w+.44), 3.3, 0, 1.1, .8, 1.12, OR_); [m.b(q*(w+.44), 3.42+.3*i, 0, 1.13, .13, 1.15, BLK_) for i in range(2)]
    m.b(0, 3.72, .1, 1.9, .5, 1.3, CRM); m.b(0, 3.84, .2, 2.2, .3, 1.2, OR_, f=.95); beads(m, 0x6A3A22, .7, 9, .24, 3.75, .6, 0xB3261E); m.path([(0, 1.9, .6), (.3, 1.2, 1.5), (.7, 1.3, 2.4), (.8, 2.2, 3.0), (.6, 3.1, 2.9)], (.44, .4, .36, .34), OR_); [m.bc(x, y, z, .5, .5, .3, BLK_, (a, 0, 0)) for x, y, z, a in ((.5, 1.24, 1.95, 0), (.76, 1.8, 2.72, 50), (.6, 3.1, 2.9, 80))]
    tigerhead(m, OR_, BLK_, CRM, AMB, 1.16, 4.35, -.08, 0, False); return m
def v4():   # ขุนศึกกระดูกเสือ
    w = 1.2; m = M(); H = fig(m, SK, ('long', 0x3A2E2A, None), None, 0, w=w, boot=0x2A201C, **PZ)
    plate(m, 0x4A2C1E, BONE, w, False, 3); [m.bc(q*.52, 2.62+.38*i, -.68, .86-.1*i, .16, .16, BONE, (0, 0, q*16)) for q in (-1, 1) for i in range(4)]; m.b(0, 2.3, -.68, .2, 1.7, .16, BONE)
    m.b(0, 1.95, 0, 2.6, .36, 1.26, LTH); [m.b(-.9+.6*i, 1.2-.14*(i % 2), -.72, .44, .9, .14, OR_, f=1-.07*(i % 2)) or m.b(-.9+.6*i, 1.5, -.78, .46, .13, .08, BLK_) or m.b(-.9+.6*i, 1.22, -.78, .46, .13, .08, BLK_) for i in range(4)]
    cape(m, 0xE9E2D2, 0x3A3436, WHITE, 2.4, 3.2)
    for q in (-1, 1): shoulder(m, q, 0xE9E2D2, 0x4A2C1E, w); [m.path([(q*(w+.3+.42*i), 4.1-.14*i, .1), (q*(w+.5+.5*i), 4.6-.12*i, .05), (q*(w+.46+.5*i), 5.05-.16*i, -.15)], (.26, .18), BONE) for i in range(2)]
    arms(m, H, 0x4A2C1E, (.25, .95), d=1.0); [limb(m, lerp(*H['e'+s], .3+.22*i), lerp(*H['e'+s], .4+.22*i), 1.06, 1.1, BONE) for s in 'RL' for i in range(3)]
    for q in (-1, 1): limb(m, (q*.8, .95, -.62*(1 if q > 0 else -.3)-.2), (q*.86, 1.35, -.62*(1 if q > 0 else -.3)-.3), .7, .2, BONE)
    head(m, SK, 'crew', 0x8A2A1E, 'full', 0x8A2A1E, face='angry'); [m.two(.45, 4.42, -.67, .34, .09, .05, 0xB3261E, (0, 0, -8))]
    with m.at(0, 4.86, .12, 0, 1.0, 11):   # กะโหลกเสือ
        m.b(0, .1, .06, 1.6, .9, 1.36, BONE); m.b(0, .95, .1, 1.2, .2, 1.1, BONE, f=1.04); m.b(0, .06, -.98, .92, .54, .9, BONE, f=.97); m.b(0, .4, -1.38, .34, .26, .14, 0x2A1C18); [m.b(0, .99, -.36+.4*i, .16, .3, .3, BONE, f=.9) for i in range(3)]
        for q in (-1, 1): m.bc(q*.44, .66, -.6, .48, .38, .14, 0x1A1210); m.bc(q*.44, .66, -.66, .2, .2, .08, 0xFF5A2A, f=1.2); m.bc(q*.46, .92, -.66, .6, .16, .2, BONE, (0, 0, q*16), .95); m.b(q*.78, .02, -.4, .22, .3, .7, BONE, f=.93); m.b(q*.34, -.4, -1.28, .2, .54, .2, WHITE); m.b(q*.34, -.54, -1.28, .12, .2, .12, WHITE); [m.b(q*(.12+.0), -.06, -1.38, .12, .16, .08, WHITE)]; [m.path([(q*.7, .8, .3), (q*1.05, 1.3, .35), (q*1.0, 1.85, .1)], (.28, .2), 0x5A2A1E)]
        [m.path([(.24*j, 1.05, .5), (.3*j, 1.75, .9), (.3*j, 1.9, 1.7)], (.24, .2), RED if j else OR_) for j in (-1, 0, 1)]
    twin(m, H, blade=BONE, wood=0x4A2C1E, trim=0x8A2A1E, edge=WHITE, k=1.08); return m
VV = [v1, v2, v3, v4]
def stand(f, hero_=False, yaw=0):
    m = M(); m.cy(0, -.4, 0, 9 if not hero_ else 9, .4, 0x8E8478); m.cy(0, -.8, 0, 9.8, .4, 0x6E655C)
    with m.at(0, 0, 0, yaw, 1.35): R, t, q = m.F[-1]; [m.append((k, R@c*q+t, s*q, R@r, col)) for k, c, s, r, col in f()]
    return m
def front(i):
    m = stand(VV[i]); add(m, player(), -5.3, -1.2, 0, 1.0, -.4); return shot(m, 760, 720, -24, 8, (.95, .93, .98), 2, .94)
def back(i): return shot(stand(VV[i]), 520, 720, 152, 10, (.95, .93, .98), 2, 1.0)
def face(i):
    im = shot(stand(VV[i]), 1400, 1400, -20, 4, (.95, .93, .98), 1, 1.0); a = np.asarray(im).astype(int); c = CUT[i]; return im.crop((c[0], c[1], c[0]+560, c[1]+776)).resize((520, 720), Image.LANCZOS)
CUT = [(420, 60)]*4
if __name__ == '__main__':
    os.chdir(_D); a = sys.argv[1]
    if a == 'test':
        I = Image.new('RGB', (1680, 1040))
        for i in range(4): I.paste(front(i).resize((420, 420)), (i*420, 0)); I.paste(back(i).resize((270, 410)), (i*420, 425))
        I.save('test.png')
    else:
        for s in sys.argv[1:]: dict(f=front, b=back, h=face)[s[0]](int(s[1])-1).save(f'part_{s}.png')
