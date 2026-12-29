"""สตอรี่บอร์ดฉากเปิดเรื่อง 7 ฉาก 12 ภาพ (ภาพที่ 13 = หน้าดวงชะตา): ต่อฉากจากบล็อก -> story.json แล้วให้ story.html (three.js) ถ่ายภาพ   python story.py <ไฟล์ json ปลายทาง>"""
import json
from start import *
sys.path.insert(0, os.path.join(HERE, '..', 'horse_models')); sys.path.insert(0, os.path.join(HERE, '..', 'horse_gallop'))
import run as HR, block_horses as BH
def white():   # ม้าเกราะเหล็กแบบ 8 เปลี่ยนตัวเป็นสีขาว
    n = len(BH.base(0x1D1B1E, 0x0D0C0E, 0x0B0B0C, muz=.8, eye=0xC23B22)); m = BH.b8(); m[:n] = BH.base(0xF4EFE6, 0xE6DDC8, 0x5A4A40, muz=0xC4B4AC); m[n:] = [(*q[:4], q[4]*1.35) for q in m[n:]]; return m
HR.H.HORSES.append(('', '', '', white)); W_ = len(HR.H.HORSES)-1; HR.COL[W_] = (0xF2EDE2, 0xE8E0D2, 0x6A5444, 0xE4DAC4); STL, STD, STB, BRS = 0x8E959C, 0x4A4E54, 0xD2D8DE, 0xC09A4A
SKN, HAIR, EMB, FLA = 0xC68E63, 0x1E1512, 0xFFB02A, 0xFF7A1E
def act(m, x, y, z, yaw=0, k=1., c=0x7E1F1A, top=None, band=None, lh=None, rh=None, lf=None, rf=None, lean=0, roll=0, nod=0, turn=0, w=None, wv=(0, 1, -.4), hat=None, mouth='grit', vest=None, hair=HAIR, armor=False, belt=None):
    """ตัวละครจัดท่าได้: มือ lh rh / เท้า lf rf เทียบกับสะโพก  lean เอนหน้า(-)หลัง(+)  w อาวุธในมือขวา wv ทิศปลายอาวุธ"""
    if armor: top, belt, hair = 0x33241F, 0xD9C7A0, STL
    lh, rh = lh or (-1.25, .1, -.2), rh or (1.25, .1, -.2); lf, rf = lf or (-.5, -2.1, 0), rf or (.5, -2.1, 0)
    with m.at(x, y+2.1*k, z, yaw, k):
        for q, f in ((-1, lf), (1, rf)):
            kx, ky, kz = q*.55, f[1]*.5+.15, f[2]*.5-.45; m.bar((q*.45, .1, 0), (kx, ky, kz), .85, .9, c, over=.35); m.bar((kx, ky, kz), f, .68, .72, SKN, .96, .2); m.b(f[0], f[1]-.12, f[2]-.2, .72, .4, 1.1, SKN, f=.9)
        with m.at(0, 0, 0, 0, 1, lean, roll):
            m.b(0, -.35, 0, 1.8, .9, 1.05, c); m.b(0, .5, 0, 1.75, .35, 1.05, belt or band or GOLD); m.b(0, .5, 0, 1.75, 1.85, .95, top if top is not None else SKN)
            if vest and not armor: m.b(0, .8, 0, 1.85, 1.5, 1.05, vest); m.b(0, 1.2, -.55, .7, .7, .1, GOLD, (0, 0, 45)); m.two(.95, 1.9, 0, .8, .45, 1.15, vest, f=1.15)
            if armor:   # ชุดออกรบเต็มยศ: เกราะเหล็กขอบทองเหลือง
                m.b(0, .85, 0, 1.92, 1.52, 1.12, STL); m.two(.46, 1.35, -.58, .8, .75, .2, STB); m.b(0, 1.3, -.7, .62, .62, .12, BRS, (0, 0, 45)); m.b(0, 1.42, -.78, .3, .3, .1, STB, (0, 0, 45)); [m.b(0, .85+i*.24, 0, 1.98, .1, 1.2, (STD, BRS)[i % 2]) for i in range(2)]
                m.two(1.2, 2.05, 0, 1.05, .34, 1.4, STL, f=1.1); m.two(1.32, 1.8, 0, .95, .3, 1.3, BRS); m.two(1.4, 1.55, 0, .85, .3, 1.2, STL); m.two(.62, -.6, -.1, .8, 1.05, 1.25, STL); m.two(.62, -.7, -.1, .86, .16, 1.3, BRS)
            for q, h in ((-1, lh), (1, rh)): e = (q*1.25, h[1]*.45+1, h[2]*.45); m.bar((q*1.1, 2.1, 0), e, .62, .66, top if top is not None else SKN, .97, .3); m.bar(e, h, .55, .58, SKN, 1, .25); armor and m.bar(tuple(V(*e)*.75+V(*h)*.25), tuple(V(*e)*.2+V(*h)*.8), .74, .76, STL)
            with m.at(0, 2.45, 0, turn, 1, nod):
                m.b(0, -.15, 0, .6, .4, .6, SKN, f=.9); m.b(0, .1, 0, 1.2, 1.2, 1.15, SKN); m.b(0, 1.1, .08, 1.3, .45, 1.25, hair); m.b(0, .55, .5, 1.3, .7, .3, hair); m.two(.27, .68, -.58, .2, .2, .06, 0x15100D); m.two(.3, .95, -.6, .36, .1, .08, HAIR, (0, 0, {'soft': -14, 'smile': 0}.get(mouth, 12)))
                if mouth == 'smile': m.b(0, .3, -.6, .36, .1, .06, 0x8A3A2E); m.two(.2, .36, -.6, .1, .12, .06, 0x8A3A2E)
                else: m.b(0, .33, -.6, .42 if mouth == 'grit' else .3, .1 if mouth == 'grit' else .24, .06, 0x6A2A22 if mouth != 'grit' else 0xF1EBDC)
                if band: m.b(0, .9, 0, 1.32, .26, 1.27, band); m.bar((.2, 1, .65), (.7, .7, 1.9), .3, .1, band); m.bar((-.1, 1, .65), (.1, .5, 1.8), .3, .1, band, .9)
                if armor: m.b(0, .82, .04, 1.5, .62, 1.46, STL); m.b(0, .84, .02, 1.6, .18, 1.56, BRS); m.b(0, 1.44, .04, 1.15, .32, 1.12, STL, f=1.1); [m.cy(0, 1.74+i*.24, .04, .7-i*.17, .26, (BRS, STB)[i % 2]) for i in range(4)]; m.b(0, .98, -.76, .46, .46, .1, STB, (0, 0, 45)); m.b(0, -.1, .72, 1.4, 1, .14, 0x5B3A26); m.two(.7, 0, .2, .14, .9, .8, 0x5B3A26)
                if hat: m.cy(0, 1.2, 0, 2.1, .3, hat); m.cy(0, 1.45, 0, 1.4, .5, hat); m.cy(0, 1.9, 0, .6, .5, hat)
            if w:
                d = V(*wv)/np.linalg.norm(wv); h = V(*rh); a = lambda t: tuple(h+d*t)
                if w == 'sword': m.bar(a(-.6), a(.7), .26, .26, DARK); m.bar(a(.6), a(.8), .8, .3, GOLD); m.bar(a(.75), a(4.4), .14, .46, 0xDCE4EA)
                if w == 'spear': m.bar(a(-3), a(4.6), .2, .2, WOOD); m.bar(a(4.6), a(6), .42, .14, 0xDCE4EA); m.b(*(h+d*4.3-V(0, .25, 0)), .5, .5, .5, RED)
                if w == 'gun': m.bar(a(-1.3), a(.2), .4, .62, WOOD); m.bar(a(0), a(3), .34, .34, WOOD); m.bar(a(.1), a(4), .2, .24, 0x3A3F46)
                if w == 'bow': s_ = np.cross(d, (1., 0, 0)); s_ /= np.linalg.norm(s_); Q = [tuple(h+d*(1.6-.32*t*t)+s_*t*1.05) for t in (-2, -1, 0, 1, 2)]; m.path(Q, (.16, .24, .24, .16), 0x7A4A22); [m.bar(q_, tuple(h), .05, .05, WHITE) for q_ in (Q[0], Q[-1])]; m.rod(a(0), a(3), .12, WOOD)
                if w == 'torch': m.bar(a(-.5), a(1.9), .26, .26, WOOD); q_ = a(2); [m.b(q_[0]+i, q_[1], q_[2]+j, .4, l, .4, cc) for i, j, l, cc in ((0, 0, 1.3, EMB), (.25, .1, .9, FLA), (-.25, -.1, 1, FLA))]
                if w == 'flag': m.bar(a(-2), a(8), .22, .22, WOOD); p_ = a(6.3); [m.b(p_[0]+.1*(i % 2), p_[1]-.5+.2*math.sin(i), p_[2]+.8+i*1.35, .14, 2.2-.25*i, 1.4, (RED, GOLD, RED)[i]) for i in range(3)]
def horse(m, x, z, yaw=0, k=1., t=.3, kind=0, y=0, S=None, cloth_=RED):
    kind = W_ if kind == 2 else kind
    with m.at(x, y, z, yaw, k):
        P, _ = HR.frame(kind, t, S); R, tr, q = m.F[-1]; m.extend((a, R@c*q+tr, s*q, R@r, col) for a, c, s, r, col in P); b = (HR.g.body(t)[0] if S is None else S['bob']+S['lift'])
        if kind == W_: return
        m.b(0, 5.85+b, .3, 2.9, .3, 2.8, cloth_); m.two(1.46, 4.2+b, .3, .12, 1.8, 2.6, cloth_); m.two(1.5, 4.2+b, .3, .12, .3, 2.6, GOLD)
def rider(m, x, z, yaw=0, k=1., t=.3, kind=0, y=0, S=None, pit=0, cl=RED, **a):
    horse(m, x, z, yaw, k, t, kind, y, S, cl); b = HR.g.body(t)[0] if S is None else S['bob']+S['lift']; a.setdefault('lf', (-1.75, -1.7, -.5)); a.setdefault('rf', (1.75, -1.7, -.5))
    with m.at(x, y, z, yaw, k): act(m, 0, 4.35+b, .2, 0, 1.05, **a)
HERO = dict(c=0x5A2A2C, armor=True); ALLY = lambda i: dict(c=(0x5A1F1A, 0x2D3F6B, 0x4A3A22)[i % 3], band=RED, vest=(0x6A2A20, 0x3A4A6B, 0x5A4426)[i % 3]); BU = lambda i: dict(c=(0x3A4A2A, 0x54324A, 0x2A3A4A)[i % 3], top=(0x5A5030, 0x6A3A4A, 0x3A4A5A)[i % 3], band=0xE8E0D0)
def field(m, W, D, c, n, seed=1, keep=lambda x, z: True, g=0x6F9E44, h=2.4):
    m.b(0, -1, 0, W, 1, D, c); r = random.Random(seed)
    for i in range(n):
        x, z = r.uniform(-W/2, W/2), r.uniform(-D/2, D/2)
        if keep(x, z): [m.b(x+(k-1)*.4, 0, z, .28, r.uniform(1, h), .28, g, (r.uniform(-10, 10), 0, (k-1)*-14), r.uniform(.8, 1.2)) for k in range(3)]
def dust(E, P, c=0xE8C08A, a=.35): E['fx'] += [[*p[:3], p[3], c, a] for p in P]
def new(): return M(), dict(fx=[], pts=[])

def bolt(m, E, x, z, top=95, lo=20, w=1.1, s=1, glow=70):   # สายฟ้า
    r = random.Random(s); n = 7; Q = [(x+(r.uniform(-7, 7) if 0 < i < n else 0), top+(lo-top)*i/n, z) for i in range(n+1)]; m.path(Q, [w*(1-.09*i) for i in range(n)], 0xF4F8FF, (1, 1))
    for j in (2, 4): a = Q[j]; q = r.choice((-1, 1)); m.path([a, (a[0]+q*9, a[1]-8, z), (a[0]+q*13, a[1]-19, z)], (w*.55, w*.35), 0xF4F8FF, (1, 1))
    dust(E, [(x, (top+lo)/2, z-1, glow)], 0x9AB8FF, .5)
def arrows(m, r, n, X, Y, Z, d=(-.4, -.35, -1)):   # ลูกธนูกลางอากาศ d = ทิศที่บิน
    d = V(*d)/np.linalg.norm(d)
    for _ in range(n): p = V(r.uniform(*X), r.uniform(*Y), r.uniform(*Z)); a = lambda t: tuple(p+d*t); m.rod(a(0), a(3), .12, WOOD); m.bar(a(-.1), a(.7), .4, .07, WHITE); m.bar(a(3), a(3.6), .2, .2, 0xDCE4EA)
def boom(m, E, x, z, k=1., y=0, s=1):   # ระเบิดดินกระจาย
    r = random.Random(s); [m.bc(x+u*k*r.uniform(1, 6), y+k*r.uniform(2, 9), z+w*k*r.uniform(1, 6), *(k*r.uniform(.3, 1.1),)*3, (0x5A4630, 0x3E3226)[i % 2], (40*i, 30*i, 0)) for i, (u, w) in enumerate(ang(i, 18) for i in range(18))]
    [m.bc(x+r.uniform(-1.5, 1.5)*k, y+r.uniform(.6, 3)*k, z+r.uniform(-1.5, 1.5)*k, *(k*r.uniform(.7, 1.5),)*3, (EMB, FLA)[i % 2], (30*i, 45, 20*i)) for i in range(8)]; dust(E, [(x, y+3*k, z, 15*k)], 0xFF9A40, .7); dust(E, [(x+r.uniform(-4, 4)*k, y+r.uniform(4, 13)*k, z+3, r.uniform(8, 13)*k) for _ in range(8)], 0x5A4C44, .32)
def shell(m, E, x, z, k=1., s=1):   # ลูกปืนใหญ่ลอยมาจากนอกจอ (ไม่เห็นตัวปืน)
    m.ball(x, 0, z, 1.5*k, 0x22262A); dust(E, [(x+i*2.4, .4+i*1.1, z+i*.8, (2.2+i*.55)*k) for i in range(1, 11)], 0xD8D0C8, .3)
def eleph(m, x, z, yaw=0, k=1., foe=0):   # ช้างศึกแบบ 2 ของแม่ทัพ
    n = len(m); beast(m, beasts.e2, x, z, yaw, k)
    if foe: m[n:] = [(*p[:4], rgb(0x2E3A44, .9) if p[4][0] > 90 and p[4][1] < 60 and p[4][2] < 60 else rgb(0xE8E0D0) if p[4][0] > 170 and p[4][1] > 120 and p[4][2] < 90 else p[4]) for p in m[n:]]
    c = dict(c=0x3A1A1A, top=0x7E1F1A, band=GOLD, vest=0xB88A2A, hat=GOLD) if not foe else dict(c=0x22303A, top=0x2E3A44, band=0xE8E0D0, vest=0x6A6E74, hat=0x8E959C)
    with m.at(x, 0, z, yaw, k):
        act(m, 0, 13.2, .6, 0, 1.12, w='spear', wv=(.15, .8, -.7), rh=(1.5, 2.6, -1.1), lh=(-1.2, .9, -1.3), mouth='o', **c); act(m, 0, 10.9, -3.4, 0, .95, lf=(-1.5, -1.5, -.6), rf=(1.5, -1.5, -.6), rh=(.8, .6, -1.6), lh=(-.8, .6, -1.6), **(BU(1) if foe else ALLY(0)))
RUN = lambda i: dict(lf=(-.5, -1.6, 1.5 if i % 2 else -1.4), rf=(.5, -1.9, -1.3 if i % 2 else 1.4))
FOE = lambda i: dict(w=('sword', 'spear', 'gun', 'sword', 'bow')[i % 5], wv=((.1, .9, -.5), (0, .5, -1), (0, .06, -1), (.3, .9, -.2), (0, .05, -1))[i % 5], rh=((1.1, 2.6, -1), (1, 1.6, -1.2), (.7, 2.1, -1), (1.3, 2.9, -.7), (.6, 2.2, -.9))[i % 5], lh=((-1.2, .9, -1.2), (-.3, 1.4, -1.8), (-.1, 2.1, -2), (-1.1, 1.4, -1), (-.4, 2.2, -2))[i % 5], lean=-8)
def city(m):
    for q in (-1, 1): m.wall((q*13, 92), (q*170, 92), 20, 6, BRICK, gap=6, cap=0xC98A5A); [C.tower(m, q*x, 92, 1.7, BRICK, 13) for x in (60, 118)]
    [m.b(q*10, 0, 92, 9, 24, 12, BRICK) for q in (-1, 1)]; m.b(0, 17, 92, 14, 7, 10, BRICK)
    with m.at(0, 24, 92, 90): m.thai(0, 16, 32, 10, CLAY, GOLD)
    chedi(m, -44, 150, 2.6); prang(m, 46, 160, 1.9, 0xB07A5A); chedi(m, 92, 150, 1.8)
DAWN = dict(sun=[-90, 40, 150], sc=0xFFB066, si=4.2, amb=[0xFFC890, 0x6A4A3A, 1.5], sky=[0x6F8FC0, 0xFFC070])
def march(m, r, z1=86, front=10, side=13):   # ทัพเดินเป็นแถว
    for i in range(int((z1-front)/7)):
        z = front+i*7
        for q in (-1, 1):
            for j in range(3): act(m, q*(side+j*4.2)+r.uniform(-.3, .3), 0, z+r.uniform(-.4, .4), 0, 1, w=('spear', 'spear', 'flag')[2 if j == 2 and i % 3 == 0 else i % 2], wv=(0, 1, -.06), rh=(1.3, 1, -.8), lh=(-1.2, .3, -.5), **RUN(i+j), **ALLY(j+(i//2)))
def s1():   # 1ก มองจากฟ้า ทัพออกจากกรุง
    m, E = new(); r = random.Random(3); field(m, 420, 420, 0x9A9A52, 900, 1, lambda x, z: abs(x) > 26, 0x7E8E3E, 3); m.b(0, 0, 0, 50, .1, 420, 0xB08A58); m.b(0, 0, 0, 20, .14, 420, 0xC79A62); city(m)
    m.b(0, .05, 190, 300, .4, 160, 0x9A9A62); [temples and m.roof(x, 0, z, 12, 18, 13, (CLAY, 0xA8522E)[i % 2], GOLD, TEAK) for i, (x, z) in enumerate((r.uniform(-150, 150), r.uniform(112, 230)) for _ in range(46)) if abs(x) > 14]
    [m.palm(r.choice((-1, 1))*r.uniform(40, 150), r.uniform(-70, 80), 2.2) for _ in range(20)]; [m.tree(r.choice((-1, 1))*r.uniform(46, 170), r.uniform(-110, 80), 2.4) for _ in range(44)]
    rider(m, 0, -34, 0, 1.25, .30, 2, w='sword', wv=(.15, 1, -.3), rh=(1.6, 3.4, -.4), lh=(-.3, .9, -1.6), **HERO)
    for i in range(17): rider(m, (-6.5, 6.5, -6.5, 6.5, 0)[i % 5] if i < 15 else (-9, 9)[i-15], -18+(i//5)*17+(i % 5)*3.4 if i < 10 else 58+(i-10)*4, 0, 1, (.1+i*.23) % 1, i % 2, w=('spear', 'flag')[i % 3 == 1], wv=(0, 1, -.1), rh=(1.4, 1.8, -.7), lh=(-.3, .9, -1.5), **ALLY(i))
    march(m, r, 88, -14, 15); eleph(m, 0, 38, 0, 1.35)
    dust(E, [(r.uniform(-34, 34), 2, r.uniform(-20, 84), r.uniform(12, 24)) for _ in range(40)], 0xF0C890, .1); dust(E, [(x, y, z, k) for x, y, z, k in ((52, 62, -30, 26), (-34, 62, -40, 26), (-44, 58, -14, 32), (10, 78, -78, 13))], 0xFFF4E4, .42)
    E.update(DAWN, cam=[27, 62, -92], at=[-1, 0, 6], fov=46, fog=[0xF2C890, 150, 520], roll=-5, fill=[0xFFE0B8, 1.9, [30, 60, -70]]); return m, E
def s2():   # 1ข กล้องลงมาหยุดที่ทหารเอกบนม้าขาว
    m, E = new(); r = random.Random(4); field(m, 420, 420, 0x9A8A4E, 700, 1, lambda x, z: abs(x) > 24, 0x8A8A3E, 3); m.b(0, 0, 0, 46, .12, 420, 0xC79A62); city(m); [m.palm(x, z, 2.2) for x, z in ((-42, 78), (44, 76), (-80, 70), (74, 66))]
    rider(m, 1.5, -22, 14, 1.06, .30, 2, w='sword', wv=(.25, 1, -.25), rh=(1.7, 3.3, -.5), lh=(-.3, .9, -1.6), lean=-4, **HERO)
    for i in range(14): x, z = ((-10, -3), (-21, -6), (-4, 9), (-15, 14), (-30, 14), (4, 22), (-31, 30), (-17, 32), (-2, 44), (10, 46), (-14, 52), (3, 60), (-8, 66), (10, 70))[i]; rider(m, x, z, r.uniform(-5, 5), .98, (.1+i*.23) % 1, i % 2, lean=-8, w=('flag', 'spear', 'sword', 'spear')[i % 4], wv=(.05, 1, -.25), rh=(1.4, 1.6 if i % 4 else 2, -.7), lh=(-.3, .9, -1.5), **ALLY(i))
    eleph(m, 21, 24, 4, 1.4)
    dust(E, [(r.uniform(-26, 26), r.uniform(1, 5), r.uniform(-6, 80), r.uniform(8, 18)) for _ in range(46)], 0xF0B878, .13)
    E.update(DAWN, cam=[13.5, 4.6, -39], at=[3.2, 8.6, 0], fov=47, fog=[0xF2B070, 70, 330], roll=0, disc=[-62, 46, 300, 20, 0xFFE0A0], fill=[0xFFE0C0, 2.3, [10, 16, -60]]); return m, E
def melee(m, r, n, X, Z, keep):
    k = 0
    while k < n:
        x, z = r.uniform(*X), r.uniform(*Z)
        if not keep(x, z): continue
        a = r.uniform(0, 360); k += 1; act(m, x, 0, z, a, 1, w=('sword', 'spear')[k % 2], wv=(0, .8, -.6), rh=(.9, 2.3, -1.3), lh=(-1, 1.6, -1), lean=-8, **RUN(k), **ALLY(k)); u, w = -math.sin(math.radians(a)), -math.cos(math.radians(a)); act(m, x+u*4.6, 0, z+w*4.6, a+180, 1, w=('spear', 'sword')[k % 2], wv=(0, .7, -.7), rh=(.9, 2.4, -1.2), lh=(-1, 1.4, -1), lean=8*(k % 3 == 0), **RUN(k+1), **BU(k))
def s3():   # 2ก สนามรบเต็มจอ
    m, E = new(); r = random.Random(7); field(m, 420, 420, 0x8A7446, 800, 3, lambda x, z: math.hypot(x, z) > 8, 0x7E7A3A, 2.6)
    rider(m, 4, -20, 28, 1.1, .8, 2, w='sword', wv=(.5, .8, -.6), rh=(1.9, 3, -.8), lh=(-.3, .9, -1.6), lean=-12, mouth='o', **HERO)
    eleph(m, 24, 22, 74, 1.4); eleph(m, -30, 26, -74, 1.4, 1)
    melee(m, r, 46, (-62, 40), (-6, 80), lambda x, z: math.hypot(x-24, z-22) > 15 and math.hypot(x+30, z-26) > 15)
    for i, (x, z) in enumerate(((-9, -26), (-15, -14), (-22, -22), (-4, -4))): act(m, x, 0, z, 200+i*22, 1.02, **FOE((1, 3, 0, 1)[i]), **BU(i))
    for i in range(6): rider(m, -12+i*9, 18+(i*7 % 5)*6, r.uniform(20, 70), 1, r.random(), i % 2, lean=-8, w='spear', wv=(0, .4, -1), rh=(1.2, 2.2, -1.2), **(ALLY(i) if i % 2 else BU(i)))
    arrows(m, r, 60, (-60, 50), (14, 44), (-20, 70), (.9, -.42, -.35)); boom(m, E, -5, 26, 1.7, 0, 2); boom(m, E, -33, 0, 2, 0, 3); boom(m, E, 44, 60, 1.6, 0, 4)
    with m.at(16, 27, 6): shell(m, E, 0, 0, 1.2)
    E['fx'][-10:] = [[f[0]+16, f[1]+27, f[2]+6, *f[3:]] for f in E['fx'][-10:]]
    dust(E, [(r.uniform(-90, 90), r.uniform(1, 9), r.uniform(20, 130), r.uniform(16, 30)) for _ in range(46)], 0xC09070, .15)
    E.update(cam=[11, 8.5, -45], at=[-1.5, 9.6, 0], fov=54, sun=[60, 50, 70], sc=0xFFA868, si=3.9, amb=[0xF0C8A0, 0x4A3428, 1.4], fog=[0xC98E66, 50, 220], sky=[0x6A5E70, 0xE09A66], roll=4, fill=[0xFFDCC0, 1.9, [30, 26, -60]]); return m, E
def s4():   # 2ข ฟันทีละตัวบนหลังม้า
    m, E = new(); r = random.Random(8); field(m, 260, 260, 0x8A7446, 500, 3, lambda x, z: math.hypot(x, z) > 9, 0x7E7A3A, 2.6)
    S = dict(bob=.6, pit=15, nod=-8, lift=.8, feet=[(2.4, 3.6), (1.9, 2.8), (.1, 0), (-.5, 0)], tail=50, curl=5, wag=6)
    rider(m, 0, 2, 28, 1, 0, 2, S=S, w='sword', wv=(-.9, -.2, -1), rh=(.3, 1.6, -1.9), lh=(-.6, .9, -1.4), lean=-14, turn=-14, nod=-8, mouth='o', **HERO)
    act(m, -4.6, 0, -8.6, 205, 1.12, w='sword', wv=(.9, .5, -.3), rh=(.3, 3.1, -1.5), lh=(-.4, 2.8, -1.2), lf=(-.9, -2.1, -.9), rf=(.8, -2.1, 1.3), lean=14, nod=16, mouth='o', **BU(0))
    act(m, -11.5, 0, 0, 250, 1.05, **{**FOE(1), 'lean': -10}, **BU(1))
    eleph(m, -34, 34, -60, 1.35); melee(m, r, 14, (-46, 22), (18, 60), lambda x, z: math.hypot(x+34, z-34) > 15)
    boom(m, E, -34, 2, 1.7, 0, 6); arrows(m, r, 26, (-34, 16), (9, 24), (2, 40), (.8, -.5, -.5))
    p = (-2.7, 6.2, -7); [m.bar(p, (p[0]+u*L, p[1]+w*L, p[2]+v*L), .09, .09, 0xFFE08A) for u, w, v, L in ((r.uniform(-1, 1), r.uniform(-.7, 1), r.uniform(-1, 1), r.uniform(.8, 2.6)) for _ in range(26))]; m.bc(*p, .7, .7, .7, 0xFFF4C8, (45, 45, 0)); dust(E, [(*p, 5)], 0xFFD070, .7)
    dust(E, [(r.uniform(-40, 30), r.uniform(.5, 6), r.uniform(14, 60), r.uniform(9, 17)) for _ in range(34)], 0xC98A68, .18)
    E.setdefault('pl', []).append([*p, 0xFFC060, 120, 26]); E.update(cam=[14.5, 2.6, -14], at=[-1.4, 6.3, -2.4], fov=48, sun=[40, 40, 60], sc=0xFF9A58, si=3.8, amb=[0xE8B898, 0x4A3428, 1.4], fog=[0xB88060, 30, 130], sky=[0x5E5464, 0xD08A60], roll=8, fill=[0xFFE0C8, 2.1, [50, 20, -40]]); return m, E
STORM = dict(sc=0xA8C0FF, amb=[0x5A6C94, 0x1A2024, 1.6], sky=[0x10162A, 0x4A5A7C])
def puddles(m, r, n, X, Z): [m.b(r.uniform(*X), .06, r.uniform(*Z), r.uniform(1.5, 5), .06, r.uniform(1, 4), 0x6A7A90) for _ in range(n)]
def s5():   # 3ก ฝนตก ถูกฟัน ฟ้าผ่า
    m, E = new(); r = random.Random(9); field(m, 260, 260, 0x4A4436, 500, 3, lambda x, z: math.hypot(x, z) > 9, 0x4A5A34, 2.6); puddles(m, r, 40, (-34, 34), (-14, 40))
    S = dict(bob=.7, pit=22, nod=-14, lift=1.1, feet=[(2.6, 4.4), (2.1, 3.4), (.3, 0), (-.3, 0)], tail=44, curl=5, wag=6)
    rider(m, 1, 0, 62, 1.05, 0, 2, S=S, lean=30, nod=-20, turn=12, lh=(-2.1, 2.7, -.9), rh=(2.2, 2.5, -.4), mouth='o', **HERO)
    with m.at(5.2, 15.6, -4, 30, 1, 0, 130): m.bar((0, -.6, 0), (0, .7, 0), .26, .26, DARK); m.bar((0, .75, 0), (0, 4.4, 0), .14, .46, 0xDCE4EA)
    rider(m, -11, 3.5, -64, 1.05, .8, 1, w='sword', wv=(1, -.15, -.35), rh=(1.2, 2.3, -1.9), lh=(-.3, .9, -1.5), lean=-14, turn=-8, mouth='o', cl=0xE8E0D0, **{**BU(1), 'vest': 0x2A2428})
    A = [(-5.6+math.cos(a)*7.4, 8.6+math.sin(a)*4.8, -3.4-1.2*math.sin(a)) for a in (math.radians(150-i*17) for i in range(10))]; m.path(A, [.05, .1, .17, .24, .28, .28, .22, .14, .06], 0xF4F8FF)
    [act(m, x, 0, z, y, 1, **FOE(i), **BU(i)) for i, (x, z, y) in enumerate(((-20, 14, -120), (14, 14, 60), (20, 6, 80), (-24, 2, -90), (4, 20, 10)))]; melee(m, r, 9, (-44, 40), (26, 60), lambda x, z: True)
    bolt(m, E, 44, 100, 84, 4, 1.7, 4, 90); E['rain'] = 1000; dust(E, [(r.uniform(-40, 40), r.uniform(2, 7), r.uniform(26, 70), r.uniform(12, 20)) for _ in range(20)], 0x5A6478, .2)
    E.update(STORM, cam=[-1.5, 3, -24], at=[-1.8, 8, 0], fov=50, sun=[40, 60, 60], si=4.2, fog=[0x35415C, 30, 150], roll=-8, fill=[0xE0E8FF, 2.7, [-14, 18, -50]]); return m, E
def s6():   # 3ข สลบกลางโคลน
    m, E = new(); r = random.Random(10); field(m, 260, 260, 0x453C30, 420, 5, lambda x, z: math.hypot(x, z) > 9, 0x44522E, 2.4); puddles(m, r, 46, (-26, 26), (-12, 40))
    with m.at(4.6, .8, -4.5, 78, 1.3, -90): act(m, 0, -2.1, 0, 0, 1, lh=(-2, 2.5, .2), rh=(2.2, 1.5, .2), lf=(-.8, -2.1, -.1), rf=(.8, -2, -.7), turn=-24, mouth='shut', **HERO)
    with m.at(-5.5, .25, -9.5, 60, 1.1, 90): m.bar((0, -.6, 0), (0, .7, 0), .26, .26, DARK); m.bar((0, .6, 0), (0, .8, 0), .8, .3, GOLD); m.bar((0, .75, 0), (0, 4.4, 0), .46, .14, 0xDCE4EA)
    horse(m, 17, 22, -140, 1.05, .8, 2); [act(m, x, 0, z, y, 1.08, c=0x1E1A1C, top=0x2A2428, band=0xE8E0D0, w=w, wv=(.05, w == 'spear' or -1, -.3), rh=(1.3, .6 if w == 'sword' else 1, -.6), lf=(-.6, -2.1, -.5), rf=(.6, -2.1, .5)) for x, z, y, w in ((-7, 11, -22, 'sword'), (1, 14, 4, 'spear'), (8.5, 11, 28, 'sword'))]
    [act(m, r.uniform(-50, 50), 0, r.uniform(36, 70), r.uniform(0, 360), 1, **FOE(i), **BU(i)) for i in range(12)]; [m.rod((x, 0, z), (x-1.5, 5, z+2.6), .13, WOOD) for x, z in ((-16, 4), (12, 2), (-22, 14), (20, 9))]
    bolt(m, E, -20, 104, 84, 8, 1.4, 6, 90); E['rain'] = 900; E.update(STORM, cam=[1.5, 6.2, -20], at=[-.4, 3.4, 2], fov=50, sun=[-20, 60, 70], si=3.8, fog=[0x35415C, 26, 140], roll=9, fill=[0xD8E2FF, 2.3, [10, 24, -50]]); return m, E
CAP = dict(c=0x5A2A2C, top=0xC8B892, belt=0xB3201C)   # เราตอนถูกจับ: ไม่มีเกราะแล้ว
def captive(m, x, z, yaw, y=0, i=0, k=1.): act(m, x, y-1.35*k, z, yaw, k, c=(0x5A4A3A, 0x3A3A48, 0x5A2A2C)[i % 3], top=(None, 0x8A7A5E, 0x6E6A5A)[i % 3], belt=0x8A7A5E, lean=-14, nod=24, lf=(-.7, -.7, -1.9), rf=(.7, -.7, -1.9), lh=(-.3, .3, -1.5), rh=(.3, .3, -1.5), mouth='soft'); m.b(x, 0, z, .01, .01, .01, ROPE)
def s7():   # 4 ลืมตาในกรงเชลย
    m, E = new(); r = random.Random(11); field(m, 240, 240, 0x3E362C, 150, 5, lambda x, z: abs(x) > 26, 0x3A4A2A, 2); puddles(m, r, 40, (-26, 26), (6, 50)); m.b(0, 1.6, 0, 19, .6, 11, WOOD)
    [m.rod((x, 2.2, 4.4), (x, 13, 4.4), .6, 0x8A7038, .9+.1*(i % 2)) for i, x in enumerate((-8.8, -6.6, -4.4, -2.1, 2.1, 4.4, 6.6, 8.8))]; [m.rod((-9.4, y, 4.4), (9.4, y, 4.4), .5, 0x7A6030) for y in (3, 10.4)]; [m.bar((x, 10.4, 4.5), (x+.5, 10.5, 4.5), .8, 1, ROPE) for x in (-6.6, -2.1, 2.1, 6.6)]
    with m.at(0, 2.2, 1.2, 180):       # มือเราถูกมัด แขนพันผ้าเปื้อนแผล
        [m.bar((q*2.4, .1, 3.4), (q*.5, 1.5, -.2), .85, .85, SKN, .95) for q in (-1, 1)]; [m.b(q*.5, 1.2, -.5, .75, .9, .8, SKN) for q in (-1, 1)]; [m.b(0, .95+i*.26, .25-.05*i, 1.95, .24, 1.05, ROPE, f=.9+.1*(i % 2)) for i in range(3)]
        m.bar((1.95, .43, 2.55), (1.2, .97, 1.15), 1.02, 1.02, 0xD8CDB4); m.bar((1.72, .66, 2.1), (1.45, .85, 1.6), 1.06, 1.06, 0x9A2A22)
    captive(m, 5.9, 2.2, 68, 2.2, 1, 1.05); captive(m, -5.6, 2.6, -64, 2.2, 2, 1.05); captive(m, -7.2, -.6, -80, 2.2, 0, 1.05)
    for gx, gz, n in ((-17, 25, 4), (19, 27, 4)):    # กรงอื่น เชลยเต็ม
        m.b(gx, .8, gz, 13, .5, 8, WOOD); [m.rod((gx-6+i*1.7, 1, gz-4), (gx-6+i*1.7, 9, gz-4), .42, 0x8A7038) for i in range(8)]; [m.rod((gx-6.5, y, gz-4), (gx+6.5, y, gz-4), .4, 0x7A6030) for y in (1.8, 8.6)]; m.b(gx, 9, gz, 14, .5, 9, 0x6A5A34)
        for i in range(n): act(m, gx-4.6+i*3.1, 1.2, gz+(i % 2)*1.6, r.uniform(-20, 20), .98, c=(0x5A4A3A, 0x3A3A48, 0x5A2A2C)[i % 3], top=(None, 0x8A7A5E)[i % 2], belt=0x8A7A5E, nod=16, lh=(-.4, .6, -1.3), rh=(.4, .6, -1.3), mouth='soft')
    act(m, -2.2, 0, 17, 4, 1.4, c=0x3A1A1A, top=0x7E1F1A, band=GOLD, vest=0x8A6A2A, hat=GOLD, rh=(1.7, -.2, -.3), lh=(-1.7, -.2, -.3)); act(m, 4.6, 0, 15, 20, 1.05, w='spear', wv=(0, 1, 0), rh=(1.3, 1, -.7), **BU(0)); act(m, -9.4, 0, 18, -15, 1.05, w='torch', wv=(0, 1, -.2), rh=(1.3, 2, -1), **BU(1))
    for x, z in ((3, 33), (-8, 38)): fire(m, x, z, 0, 2.4)
    for i, (x, z, k) in enumerate(((-32, 50, 1.4), (4, 58, 1.5), (32, 52, 1.4), (-10, 78, 1.5), (22, 80, 1.6))):
        with m.at(x, 0, z, r.uniform(-20, 20), k): m.roof(0, 0, 0, 14, 16, 9, (0x9A8A6A, 0x8A3A34)[i % 2], WOOD, (0x8A7A5A, 0x7A302C)[i % 2], .4, 0, 0); m.b(0, 0, -7.4, 3.4, 5, .4, DARK); m.flag(0, 9, -7, 8, 0xE8E0D0, RED)
    logs(m, [(-90, 96), (90, 96)], 14, 3); [tower(m, x, 90, 0, 22, 1.4) for x in (-40, 40)]; E['rain'] = 800; bolt(m, E, 34, 150, 110, 24, 1.6, 9, 80)
    dust(E, [(3, 4, 33, 13), (-8, 4, 38, 12), (-8.4, 7.4, 16.6, 6)], 0xFF8A30, .5)
    E.update(cam=[.3, 6.4, -6.2], at=[-.4, 5.7, 20], fov=62, sun=[-40, 60, -30], sc=0x7A96D8, si=1.5, amb=[0x465888, 0x1A1614, 1.3], fog=[0x222A48, 30, 150], sky=[0x0A0E20, 0x333C5E], roll=4, pl=[[0, 9, -2, 0xC8D4FF, 26, 14], [3, 4, 32, 0xFF8A3A, 1100, 70], [-8, 4, 37, 0xFF8A3A, 800, 60], [-8, 8, 14.6, 0xFFA04A, 300, 34], [1, 8, 9, 0xFF9A50, 90, 22]]); return m, E
def trees6(m, r, a=9, n=17):
    for q in (-1, 1):
        for i in range(n): x, z = q*(a+r.uniform(0, 34)), -22+i*7; m.b(x, 0, z, 2.2, 34, 2.2, 0x3A2E28, (r.uniform(-4, 4), 20*i, r.uniform(-4, 4))); [m.b(x+r.uniform(-4, 4), 22+j*4, z+r.uniform(-4, 4), 11, 5, 11, 0x26402A, (0, 30*j, 0)) for j in range(3)]
def flash(m, E, x, y, z, u=0, w=-1): [m.bc(x+u*i*.6, y, z+w*i*.6, 1-.2*i, 1-.2*i, 1-.2*i, (0xFFF4C8, EMB, FLA)[min(i, 2)], (30*i, 45, 0)) for i in range(4)]; dust(E, [(x, y, z-1, 5.5)], 0xFFB050, .75); dust(E, [(x+u*i, y+.4*i, z-1-i, 3+i) for i in range(4)], 0xC8CCD8, .3)
def s8():   # 5 วิ่งหนีเข้าป่า ม้าไล่ ปืนยิง
    m, E = new(); r = random.Random(13); field(m, 240, 240, 0x2E3C28, 700, 6, lambda x, z: abs(x) > 9, 0x3A5A30, 3.4); m.b(0, .02, 0, 17, .1, 240, 0x4A3A2A); puddles(m, r, 26, (-7, 7), (-24, 50))
    act(m, 2.2, .5, -9, 8, 1.15, lean=-24, nod=12, lh=(-1.3, 1.6, -1.9), rh=(1.6, .8, 1.4), lf=(-.5, -1.5, 1.9), rf=(.5, -1.9, -1.5), mouth='o', **CAP); m.bar((.75, 3.9, -10.6), (.3, 4.7, -11.6), .85, .85, ROPE)
    rider(m, -5.5, 9, -8, 1.02, .8, 1, w='sword', wv=(.2, 1, -.5), rh=(1.6, 3.2, -.7), lh=(-.3, .9, -1.5), lean=-12, mouth='o', cl=0xE8E0D0, **BU(1)); rider(m, 6.5, 19, 6, 1.02, .3, 0, w='torch', wv=(.1, 1, -.3), rh=(1.6, 2.8, -.7), lh=(-.3, .9, -1.5), lean=-10, mouth='o', cl=0xE8E0D0, **BU(0)); rider(m, -4, 33, 0, 1.02, .5, 1, w='torch', wv=(.1, 1, -.3), rh=(1.6, 2.8, -.7), lean=-10, cl=0xE8E0D0, **BU(2))
    for i, (x, z, f) in enumerate(((-10.5, 4, 2), (8.6, 4, 2), (1, 16, 4), (0, 26, 0), (10, 28, 2), (-9, 24, 1))): act(m, x, .1, z, -math.degrees(math.atan2(x-2, z+9))*-1*.6, 1.05, **FOE(f), **RUN(i), **BU(i))
    flash(m, E, -7.4, 4.4, -.6, .5, -.9); flash(m, E, 7, 4.4, -.6, -.4, -.9); arrows(m, r, 12, (-7, 9), (4, 11), (-12, 14), (.05, -.12, -1)); E['streak'] = [[-1.5, 5.4, -14, 14], [5, 6, -13, 16]]
    [E['fx'].append([x, y, z, 9, 0xFF8A30, .6]) or E.setdefault('pl', []).append([x, y, z-1.6, 0xFF8A3A, 420, 38]) for x, y, z in ((8.4, 11.6, 17), (-2.4, 11.6, 31))]; E['pl'] += [[-6.8, 4.6, -2, 0xFFB050, 160, 20], [6.6, 4.6, -2, 0xFFB050, 160, 20]]
    trees6(m, r, 12.5); [[m.bar((q*9.6, .3, z), (q*9.6+q*u*4, 3+abs(w)*2, z+w*4), 1.1, .12, 0x2A5230) for u, w in (ang(i, 8) for i in range(8))] for q, z in ((-1, -14), (1, -16))]; bolt(m, E, -14, 118, 78, 14, 1.2, 12, 70)
    E['rain'] = 900; E.update(cam=[-.6, 2, -22], at=[.4, 5.8, -4], fov=52, sun=[-30, 70, 90], sc=0xA8C0FF, si=3.2, amb=[0x4A5C88, 0x141A18, 1.6], fog=[0x1E2A44, 28, 140], sky=[0x0C1224, 0x33456C], roll=-6, fill=[0xD0DCFF, 2.6, [-16, 14, -50]]); return m, E
def cliff(m, r, seed=17):
    for i in range(11): w = 44-i*1.2; m.b(47+r.uniform(-2, 2)+(10-i)*.6, -31+i*3.1, 10+r.uniform(-2, 2), w, 3.3, 54-i, (0x4A4650, 0x3E3A46, 0x565060)[i % 3], (0, r.uniform(-5, 5), 0))
    m.b(46, 2.8, 10, 40, .8, 50, 0x2E4430)
def s9():   # 6ก จนมุมที่หน้าผา
    m, E = new(); r = random.Random(15); m.b(0, -1, 50, 200, 1, 110, 0x33422E); [m.b(x, -9, -5.4+r.uniform(-1, 1), 9, 9, 4, (0x4A4650, 0x3E3A46, 0x565060)[i % 3]) for i, x in enumerate(range(-90, 95, 8))]; puddles(m, r, 30, (-30, 30), (0, 40)); [m.b(r.uniform(-50, 50), 0, r.uniform(2, 60), .28, r.uniform(1, 3), .28, 0x3A5A30, (r.uniform(-14, 14), 0, 0)) for _ in range(260)]
    act(m, 0, 0, -4.4, 172, 1.2, lean=6, turn=-60, lh=(-1.8, 1.7, -.7), rh=(1.8, 1.7, -.7), lf=(-.9, -2.1, -.7), rf=(.9, -2.1, 1), mouth='o', **CAP); [m.bc(*q, .7, .6, .7, 0x565060, (30, 20*i, 10)) for i, q in enumerate(((1.6, -1.4, -8), (-.6, -3.2, -8.4), (2.4, -4.6, -8.2)))]
    for i, (x, z, f) in enumerate(((-13, 7, 1), (-7.5, 10.5, 2), (-2.6, 13, 0), (3.4, 13, 4), (8.4, 10, 2), (13.5, 6.5, 1), (-17, 12, 3), (18, 12, 0), (0, 19, 1), (9, 20, 3), (-9, 20, 2))): act(m, x, 0, z, math.degrees(math.atan2(x, z+4)), 1.05, **FOE(f), lf=(-.7, -2.1, -.7), rf=(.7, -2.1, .7), **BU(i))
    for i, (x, z) in enumerate(((-14, 24), (3, 27), (16, 24))): rider(m, x, z, math.degrees(math.atan2(x, z+4)), 1.05, 0, i % 2, S=dict(bob=0, pit=0, nod=0, lift=0, feet=[(0, 0)]*4, tail=30, curl=5, wag=4), w='torch', wv=(.1, 1, -.2), rh=(1.5, 2.7, -.6), cl=0xE8E0D0, **BU(i)); E['fx'].append([x+1.6, 11.6, z-1.6, 9, 0xFF8A30, .6]); E.setdefault('pl', []).append([x+1.6, 11.6, z-3, 0xFF8A3A, 520, 44])
    [m.b(x, 0, z, 2.4, 36, 2.4, 0x2E2628, (0, 0, a)) or [m.b(x, 22+j*4, z, 13-j, 5, 13-j, 0x1E3828, (0, 30*j, 0)) for j in range(3)] for x, z, a in ((-30, 34, 2), (-20, 44, -2), (26, 40, 2), (36, 30, -3), (4, 50, 0), (-42, 24, 3), (48, 44, 0))]; bolt(m, E, -27, 112, 92, 12, 1.9, 21, 90)
    E['rain'] = 900; E.update(cam=[-5.6, 8, -18.5], at=[-1, 4.6, 4], fov=56, sun=[30, 60, 70], sc=0xB8CCFF, si=3.6, amb=[0x54688E, 0x1A2430, 1.6], fog=[0x2A3C5C, 40, 190], sky=[0x0A1024, 0x40587E], roll=-6, fill=[0xD0DCFF, 3, [-20, 20, -50]]); return m, E
def s10():   # 6ข กระโดด
    m, E = new(); r = random.Random(17); m.b(0, -31, 0, 500, 1, 500, 0x1E4660); [m.b(r.uniform(-90, 90), -30, r.uniform(-90, 150), r.uniform(4, 16), .1, .5, 0x6A90B0) for _ in range(150)]; cliff(m, r)
    [m.b(x, 3, z, 1.6, 20, 1.6, 0x2A2428, (0, 0, a)) or [m.b(x, 17+j*3, z, 9-j, 4, 9-j, 0x1E3828, (0, 30*j, 0)) for j in range(3)] for x, z, a in ((42, 26, 2), (54, 14, -3), (60, 30, 0), (50, -6, 2), (38, 32, -2))]
    act(m, 9, 2.6, -4, 72, 1.7, lean=-20, nod=6, lh=(-2.6, 3, -.6), rh=(2.6, 2.8, -.4), lf=(-.6, -1.3, 1.9), rf=(.7, -1.7, -1.3), mouth='o', **CAP)
    for i, (x, z) in enumerate(((29, 0), (31, 7), (30, -8), (36, 3))): act(m, x, 3.6, z, 80, 1.15, **({**FOE(2)} if i % 2 else dict(w='torch', wv=(0, 1, -.4), rh=(1.3, 2.5, -1), lean=-6)), **BU(i)); i % 2 == 0 and (E['fx'].append([x-1.7, 11.5, z, 9, 0xFF8A30, .6]), E.setdefault('pl', []).append([x-2, 11, z, 0xFF8A3A, 480, 40]))
    rider(m, 40, -3, 80, 1.1, 0, 1, y=3.6, S=dict(bob=0, pit=0, nod=0, lift=0, feet=[(0, 0)]*4, tail=30, curl=5, wag=4), w='spear', wv=(0, 1, 0), rh=(1.4, 1.6, -.7), cl=0xE8E0D0, **BU(1)); arrows(m, r, 7, (8, 26), (4, 12), (-9, 3), (-1, -.12, 0))
    for q, z0 in ((-1, 130), (1, 160)): [m.b(q*(50+i*30)-10, -31, z0+r.uniform(-8, 20), 44, r.uniform(14, 34), 34, 0x1A2A3A, (0, 20*i, 0)) for i in range(5)]
    bolt(m, E, -40, 220, 96, -26, 2.6, 31, 130); bolt(m, E, -92, 240, 96, 10, 1.4, 8, 60); E['rain'] = 420; E.update(cam=[-15, -7.5, -44], at=[10, 1.5, 0], fov=50, sun=[-60, 70, 90], sc=0xBCD0FF, si=3.2, amb=[0x54688E, 0x1A2430, 1.6], fog=[0x2A3C5C, 60, 330], sky=[0x0A1024, 0x4A6490], roll=5, fill=[0xC8D8FF, 1.7, [-40, 10, -60]]); return m, E
def morning(m, r, E): m.extend(v4(False)); wreck(m, 14, -29, 30); dust(E, [(r.uniform(-50, 50), r.uniform(1, 9), r.uniform(-6, 60), r.uniform(12, 24)) for _ in range(26)], 0xFFE8C0, .1); m.b(0, -1.4, -80, 400, .6, 80, WATER); m.b(0, -1.2, 150, 460, 1, 220, 0x93AE5A); [m.tree(r.uniform(-130, 130), r.uniform(62, 120), 2.6) for _ in range(34)]
SUNNY = dict(sun=[80, 60, 40], sc=0xFFDCA0, si=4, amb=[0xD8E8FF, 0x7A6A4A, 1.7], fog=[0xF4E4C0, 70, 260], sky=[0x86B8E0, 0xFFF0D0])
ELDER = dict(c=0x5A3A6A, top=0xF1EBDC, band=0xC9A050, hair=0xC8C4BC, mouth='soft')   # ยายบัวหมอยา
def s11():   # 7ก ลืมตา คนแก่ก้มมอง
    m, E = new(); r = random.Random(19); morning(m, r, E); act(m, -.8, .15, -29.6, -6, 1.15, lean=-32, nod=-14, rh=(.9, .2, -2.4), lh=(-1, .4, -1.7), **ELDER)
    E.update(SUNNY, cam=[.4, 1.3, -37.6], at=[.1, 5.9, -24], fov=56, roll=-8, fill=[0xFFF0DC, 2, [10, 10, -60]]); return m, E
def s12():   # 7ข ลุกขึ้น เริ่มเล่น
    m, E = new(); r = random.Random(20); morning(m, r, E); act(m, 1.6, .15, -30, 176, 1.1, c=0x5A2A2C, top=0xC8B892, belt=0xB3201C, band=0xF1EBDC, turn=8, lh=(-1.3, .2, -.1), rh=(1.15, 1.7, -1)); act(m, 5.2, .15, -19.5, 14, 1.08, rh=(.7, .9, -1.8), lh=(-1, .4, -1), **ELDER)
    m.b(5.2, 9.2, -19.5, .5, 1.5, .5, 0xFFD45A); m.b(5.2, 8.2, -19.5, .5, .5, .5, 0xFFD45A)
    E.update(SUNNY, cam=[7, 8.6, -44], at=[-1.4, 5.2, -20], fov=50, roll=0, fill=[0xFFF0DC, 2, [10, 20, -60]]); return m, E
def fate():   # ภาพประกอบหน้าดวงชะตา
    m, E = new(); ring(m, 0, 0, 7); act(m, 0, 1, 0, 14, 1.25, w='sword', wv=(.25, 1, -.2), rh=(1.5, .6, -.9), lh=(-1.3, .1, -.3), lf=(-.6, -2.1, -.2), rf=(.6, -2.1, .3), c=0x7E1F1A, band=0xD8281E, vest=0x7E1F1A)
    for i in range(12): u, v_ = ang(i, 12); m.b(u*8.4, 0, v_*8.4, .6, .9, .6, 0xF1EBDC); m.b(u*8.4, .9, v_*8.4, .3, .6, .3, EMB)
    for i in range(24): a = i*2.4; m.bc(math.cos(a)*(3+i % 3), 1+i*.36, math.sin(a)*(3+i % 3), .22, .22, .22, 0xFFE08A, (45, 30*i, 45))
    dust(E, [(0, 5, 3, 20)], 0xFFB040, .5); E.update(cam=[0, 5.6, -21], at=[0, 4.6, 0], fov=32, sun=[-30, 40, -40], sc=0xFFD9A0, si=2.6, amb=[0x6A5A90, 0x3A2418, 1.4], fog=[0x1A1230, 30, 90], sky=[0x0C0820, 0x3A2450], roll=0, pl=[[0, 3, 5, 0xFFA040, 200, 24]]); E['stars'] = 1; return m, E
if __name__ == '__main__':
    glow = {EMB, FLA, 0xFFE08A, 0xFFF4C8, 0xF4F8FF, 0xFFD45A, 0xFFC458, 0xFF6A1E, CY, CY2}; out = []
    for f in (s1, s2, s3, s4, s5, s6, s7, s8, s9, s10, s11, s12, fate):
        m, E = f(); P = []
        for k, c, s, R, col in m: h = int(col[0]) << 16 | int(col[1]) << 8 | int(col[2]); P.append([k, *(round(float(v), 3) for v in (*c, *s, *R.flatten())), h, int(h in glow)])
        E['parts'] = P; out.append(E); print(f.__name__, len(P))
    json.dump(out, open(sys.argv[1], 'w'))
