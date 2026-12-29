"""อาจารย์ 8 คน กับตัวผู้เล่น สำหรับภาพระบบเรียนสกิล (ภาพเท่านั้น ยังไม่อยู่ในเกม)"""
import os, sys
_D = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, os.path.join(_D, '..', 'class_yant'))
import fx
from fx import *
def body0(*a, **k):
    h = fx.head; fx.head = lambda *a, **k: None
    try: return body_(*a, **k)
    finally: fx.head = h
GREY = 0xCFCBC4; TIG = 0xE08A2E; TD = 0x2A1A14
def player(R=(1.7, 1.9, -.2), L=(-1.7, 1.9, -.2), fr=(.7, -.3), fl=(-.7, .4), face='calm', pr=None, wpn=None):
    m = M(); H = fig(m, SK, ('chong', 0x8A2420, GOLD), 0x8FA6CC, 1, R, L, fr, fl, hr=(1, -.5, .4), hl=(-1, -.5, .4)); sash(m, 0x24407A, 0x24407A); head(m, SK, 'tail', face=face)
    if wpn:
        with hold(m, H['R'], *(pr or (0, 0))): wpn(m)
    return m
def paint(m, c, k=.75, f=1.):
    """ย้อมทั้งตัวเป็นสีเดียว คงน้ำหนักมืดสว่างเดิมไว้บ้าง"""
    o = M()
    for t, p, s, R, col in m: v = np.floor(col).mean()/255; o.append((t, p, s, R, np.floor(np.clip(rgb(c)*(1-k+k*(.35+v))*f, 0, 255))))
    return o
def t1(R=(1.8, 2.3, -.9), L=(-1.8, 2.6, -1.0)):   # ครูเสือผา: หนังเสือพาดบ่า เล็บเหล็ก
    m, H = body_(SK2, ('chong', 0x5A3A22, TIG), None, R, L, None, 1.08, hat=band(TIG, GOLD), sashc=0x8A1F1C, face='angry', hair='tail', beard='goat', sl=0)
    m.b(-.75, 2.35, 0, .95, 1.6, 1.16, TIG); [m.b(-.75, 2.5+.42*i, 0, .99, .15, 1.2, TD) for i in range(4)]; m.b(-1.0, 3.95, 0, 1.5, .24, 1.3, TIG); [m.b(-1.4+.4*i, 3.97, 0, .12, .25, 1.33, TD) for i in range(3)]
    for s in 'RL':
        el, hn = H['e'+s]; limb(m, lerp(el, hn, .25), hn, .96, 1.0, 0x4A2C1A); x, y, z = H[s]; [limb(m, (x+.24*q, y+.05, z-.2), (x+.3*q, y-.15, z-1.3), .13, .2, STEEL) for q in (-1, 0, 1)]
    beads(m, WHITE, .6, 7, .22, 3.75, .7, None); return m
def t2(R=(1.6, 3.0, -1.2), L=(-1.5, 2.0, -.6)):   # แม่เฒ่าเงา: ผ้าดำ โคมม่วง
    m = M(); H = fig(m, SK, ('sarong', 0x2A2234, 0x7A4AA0), None, 0, R, L); sabai(m, 0x3A2A4C, 0x9A6AC8); head(m, SK, 'bun', GREY, face='granny'); beads(m, 0x9A6AC8, .6, 9, .18, 3.8, .7, VI); arms(m, H, GOLD, (.8, .95))
    x, y, z = H['R']; m.cy(x, y-.1, z-.1, .12, 1.4, DARK); m.bar((x, y+1.2, z), (x, y+1.2, z-1.2), .14, .14, DARK); m.cy(x, y-.2, z-1.2, .9, .12, DARK); m.b(x, y-.1, z-1.2, .6, .8, .6, VI, f=1.2); m.cy(x, y+.7, z-1.2, .9, .2, DARK); return m
def t3(R=(1.7, 3.0, -1.0), L=(-1.9, 2.4, -1.0)):   # ฤๅษีตาไฟ
    m, H = body0(SK2, ('robe', 0xA8391E, OR), None, R, L, None, 1., hair='juk', beard=None, sashc=0x6B2A18, face='angry', sl=0)
    m.b(0, 1.98, 0, 2.1, .4, 1.14, 0x6B2A18); drape(m, 0xA8391E, OR); head(m, SK2, 'juk', GREY, 'sage', face='angry', eye=0xFF5A1E, hat=lambda m: (m.cy(0, .8, 0, 1.46, .2, 0x6B2A18), m.bc(0, .98, -.7, .3, .34, .1, OR, (0, 0, 45), 1.2))); beads(m, 0x4A2A1A, .66, 11, .22, 3.8, .95, OR)
    with hold(m, H['R']): m.cy(0, -2.9, 0, .26, 5.0, WOOD); m.cy(0, 2.1, 0, .9, .3, IRON); fire(m, 0, 2.3, 0, .75)
    x, y, z = H['L']; fire(m, x, y+.35, z-.2, .7); return m
def t4(R=(1.6, 3.1, -1.1), L=(-1.6, 2.4, -.9)):   # แม่ย่านาค
    G2 = 0x1F8A78; m = M(); H = fig(m, PALE, ('sarong', G2, GOLD), None, 0, R, L); sabai(m, 0x2FA68E, GOLD); arms(m, H, GOLD, (.75, .95)); arms(m, H, GOLD, (.0, .1))
    head(m, PALE, 'long', BLK, face='lady'); 
    with m.at(0, 4, 0):
        m.cy(0, .84, 0, 1.44, .24, GOLD); [m.cy(0, 1.06+i*.2, 0, 1.2-i*.24, .22, GOLD if i % 2 else G2) for i in range(4)]
        for q in (-1, 0, 1): m.path([(q*.55, 1.1, -.3), (q*.8, 1.9, -.2), (q*.72, 2.35-.0*q, -.6)], (.3, .3), G2 if q else GOLD); m.bc(q*.72, 2.4, -.8, .34, .28, .5, GOLD)
        m.ball(0, 1.05, -.72, .26, EM, 1.2)
    x, y, z = H['R']; orb(m, x, y+.6, z-.2, .85, CY); return m
def t5(R=(1.0, 3.1, -1.7), L=(-.9, 3.4, -1.5), fr=(.8, -.5), fl=(-.8, .6)):   # ครูหมัดเหล็ก
    m = M(); H = fig(m, SK3, ('short', 0xB3262E, GOLD), None, 0, R, L, fr, fl, 1.2, hr=(1, -.8, .2), hl=(-1, -.8, .2)); m.b(0, 1.98, 0, 2.5, .36, 1.18, GOLD); m.b(0, .9, -.68, .7, 1.2, .1, 0xB3262E); m.b(0, .9, -.72, .3, 1.2, .1, GOLD)
    head(m, SK3, 'crew', BLK, 'walrus', face='angry', hat=lambda m: (m.cy(0, .84, 0, 1.46, .22, WHITE), m.bar((0, .95, .7), (0, 1.0, 1.7), .3, .3, 0xB3262E)))
    for s in 'RL':
        el, hn = H['e'+s]; [limb(m, lerp(el, hn, .25+.2*i), lerp(el, hn, .4+.2*i), .98, 1.02, ROPE if i % 2 else WHITE) for i in range(4)]; x, y, z = H[s]; m.bc(x, y, z, .95, .85, .95, IRON); [m.bc(x+.26*q, y+.05, z-.5, .18, .3, .16, GOLD) for q in (-1, 0, 1)]
    m.b(-1.62, 3.0, 0, .92, .2, .92, 0xB3262E); tattoo(m, 0x2A2A30); return m
def t6(R=(1.9, 2.2, -.8), L=(-1.8, 2.0, -.5)):   # พ่อเฒ่าหิน
    S, S2 = 0x8E9390, 0x6E7672; m, H = body0(SK2, ('long', 0x5A5446, 0x7A8A5A), 0x6B6354, R, L, None, 1.16, sashc=0x5E7A44, face='old', hair='bald', beard='full', sl=1)
    head(m, SK2, 'mahat', GREY, 'full', face='old')
    for q in (-1, 1): [m.b(q*(1.6), 3.35+.32*i, 0, 1.36-.2*i, .36, 1.36-.16*i, S if i % 2 else S2, (0, 6*q*i, -6*q)) for i in range(3)]; m.b(q*1.6, 4.28, 0, .7, .1, .8, 0x6E9A4A)
    m.b(0, 2.5, -.56, 1.5, 1.2, .24, S); m.bc(0, 3.1, -.72, .7, .7, .14, S2, (0, 0, 45)); m.bc(0, 3.1, -.8, .32, .32, .1, LG, (0, 0, 45), 1.2)
    for s in 'RL': el, hn = H['e'+s]; limb(m, lerp(el, hn, .3), lerp(el, hn, .95), 1.02, 1.04, S)
    with hold(m, H['R'], 0): m.cy(0, -2.0, 0, .28, 4.6, WOOD); m.bc(0, 2.9, 0, 1.3, 1.2, 1.9, S); m.bc(0, 2.9, 0, 1.4, .3, 2.0, GOLD); m.b(.1, 3.5, .3, .8, .1, .9, 0x6E9A4A)
    return m
def hawk_(m, x, y, z, k=1.):   # เหยี่ยวเกาะแขน หุบปีก
    B, B2, W = 0x8A5A30, 0x5A3A22, 0xF0E2C4
    with m.at(x, y, z, 25, k):
        m.two(.16, 0, -.05, .1, .25, .1, 0xE0A030); m.b(0, .2, 0, .62, 1.0, .62, W); m.b(0, .25, .16, .7, 1.0, .5, B); [m.b(q*.4, .1, .1, .16, 1.0, .7, B2, (8, 0, 0)) for q in (-1, 1)]; m.b(0, -.5, .5, .4, .9, .14, B2, (24, 0, 0)); [m.b(0, .4+.24*i, -.33, .36, .08, .04, B) for i in range(3)]
        m.b(0, 1.15, -.06, .56, .5, .58, W); m.b(0, 1.5, -.02, .6, .2, .64, B); m.b(0, 1.25, -.46, .16, .2, .26, 0xE0A030); m.b(0, 1.14, -.55, .12, .14, .1, 0x3A2415); m.two(.2, 1.36, -.36, .12, .14, .06, 0x15100E)
def t7(R=(1.6, 2.6, -1.0), L=(-1.9, 2.7, -1.2), hawk=True):   # พรานเหยี่ยว
    m, H = body_(SK, ('long', 0x6B4A2C, 0x8A6A3A), 0x4F6E3A, R, L, None, .96, boot=0x3A2415, sashc=0x8A5230, face='lady', hair='tail', sl=1)
    strap(m, LTH, 1, .95); arms(m, H, LTH, (.25, .95)); m.bar((.75, 1.6, .75), (-.7, 4.3, .85), .7, .7, 0x6B4326); [limb(m, (-.7+.16*i, 4.2, .8), (-1.0+.16*i, 5.1, .85), .08, .08, WHITE if i % 2 else RED) for i in range(-1, 3)]
    with m.at(0, 4, 0): m.cy(0, .86, 0, 1.44, .16, 0x8A5230); [limb(m, (.66, .9, .1+.2*i), (.95+.1*i, 1.9-.25*i, .4+.35*i), .1, .24, c) for i, c in enumerate((WHITE, 0x8A5230, RED))]
    with hold(m, H['R'], 0, 0, 0, .85): bow(m)
    if hawk: x, y, z = H['L']; hawk_(m, x, y+.35, z-.1)
    return m
def t8(R=(1.9, 3.0, -.9), L=(-2.0, 2.6, -1.0), pr=(-10, -12)):   # ขุนอัสนี
    m, H = body0(PALE, ('long', 0x2A3158, GOLD), 0xDDE4F2, R, L, None, 1.02, boot=0x1C2036, sashc=GOLD, face='angry', hair='long', sl=2); coat(m, 0x2A3A78, GOLD, 1.03, .7); [m.b(q*1.45, 3.6, 0, 1.1, .3, 1.2, GOLD, (0, 0, -q*10)) for q in (-1, 1)]
    head(m, PALE, 'long', 0xE8EEF6, face='angry', eye=0x3FB4FF, beard='goat', hat=lambda m: (m.cy(0, .82, 0, 1.45, .18, GOLD), m.bc(0, .95, -.72, .3, .4, .1, BL, (0, 0, 45), 1.2)))
    with hold(m, H['R'], *pr): sword(m, 3.2, b=0xBFE6FF)
    x, y, z = H['L']; orb(m, x, y+.55, z-.2, .7, BL); [bolt(m, (x, y+.6, z-.2), (x+1.1*math.cos(a), y+.6+1.1*math.sin(a), z-.5), BL, 3, .2, .1, int(a*9)) for a in (.6, 2, 3.4, 5)]; return m
T = [t1, t2, t3, t4, t5, t6, t7, t8]
if __name__ == '__main__':
    I = Image.new('RGB', (8*300, 420))
    for i, f in enumerate(T):
        m = M(); m.cy(0, -.3, 0, 5, .3, 0xB7A98C); m += f(); I.paste(shot(m, 300, 420, -24, 9, (.95, .93, .98), 1, 1.08), (i*300, 0))
    I.save('test_people.png')
