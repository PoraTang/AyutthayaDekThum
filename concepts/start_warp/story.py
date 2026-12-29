"""สตอรี่บอร์ดฉากเปิดเรื่อง 8 ช็อต: ต่อฉากจากบล็อก -> story.json แล้วให้ story.html (three.js) ถ่ายภาพ   python story.py <ไฟล์ json ปลายทาง>"""
import json
from start import *
sys.path.insert(0, os.path.join(HERE, '..', 'horse_models')); sys.path.insert(0, os.path.join(HERE, '..', 'horse_gallop'))
import run as HR
SKN, HAIR, EMB, FLA = 0xC68E63, 0x1E1512, 0xFFB02A, 0xFF7A1E
def act(m, x, y, z, yaw=0, k=1., c=0x7E1F1A, top=None, band=None, lh=None, rh=None, lf=None, rf=None, lean=0, roll=0, nod=0, turn=0, w=None, wv=(0, 1, -.4), hat=None, mouth='grit', vest=None, hair=HAIR):
    """ตัวละครจัดท่าได้: มือ lh rh / เท้า lf rf เทียบกับสะโพก  lean เอนหน้า(-)หลัง(+)  w อาวุธในมือขวา wv ทิศปลายอาวุธ"""
    lh, rh = lh or (-1.25, .1, -.2), rh or (1.25, .1, -.2); lf, rf = lf or (-.5, -2.1, 0), rf or (.5, -2.1, 0)
    with m.at(x, y+2.1*k, z, yaw, k):
        for q, f in ((-1, lf), (1, rf)):
            kx, ky, kz = q*.55, f[1]*.5+.15, f[2]*.5-.45; m.bar((q*.45, .1, 0), (kx, ky, kz), .85, .9, c, over=.35); m.bar((kx, ky, kz), f, .68, .72, SKN, .96, .2); m.b(f[0], f[1]-.12, f[2]-.2, .72, .4, 1.1, SKN, f=.9)
        with m.at(0, 0, 0, 0, 1, lean, roll):
            m.b(0, -.35, 0, 1.8, .9, 1.05, c); m.b(0, .5, 0, 1.75, .35, 1.05, band or GOLD); m.b(0, .5, 0, 1.75, 1.85, .95, top if top is not None else SKN)
            if vest: m.b(0, .8, 0, 1.85, 1.5, 1.05, vest); m.b(0, 1.2, -.55, .7, .7, .1, GOLD, (0, 0, 45)); m.two(.95, 1.9, 0, .8, .45, 1.15, vest, f=1.15)
            for q, h in ((-1, lh), (1, rh)): e = (q*1.25, h[1]*.45+1, h[2]*.45); m.bar((q*1.1, 2.1, 0), e, .62, .66, top if top is not None else SKN, .97, .3); m.bar(e, h, .55, .58, SKN, 1, .25)
            with m.at(0, 2.45, 0, turn, 1, nod):
                m.b(0, -.15, 0, .6, .4, .6, SKN, f=.9); m.b(0, .1, 0, 1.2, 1.2, 1.15, SKN); m.b(0, 1.1, .08, 1.3, .45, 1.25, hair); m.b(0, .55, .5, 1.3, .7, .3, hair); m.two(.27, .68, -.58, .2, .2, .06, 0x15100D); m.two(.3, .95, -.6, .36, .1, .08, HAIR, (0, 0, -14 if mouth == 'soft' else 12))
                m.b(0, .33, -.6, .42 if mouth == 'grit' else .3, .1 if mouth == 'grit' else .24, .06, 0x6A2A22 if mouth != 'grit' else 0xF1EBDC)
                if band: m.b(0, .9, 0, 1.32, .26, 1.27, band); m.bar((.2, 1, .65), (.7, .7, 1.9), .3, .1, band); m.bar((-.1, 1, .65), (.1, .5, 1.8), .3, .1, band, .9)
                if hat: m.cy(0, 1.2, 0, 2.1, .3, hat); m.cy(0, 1.45, 0, 1.4, .5, hat); m.cy(0, 1.9, 0, .6, .5, hat)
            if w:
                d = V(*wv)/np.linalg.norm(wv); h = V(*rh); a = lambda t: tuple(h+d*t)
                if w == 'sword': m.bar(a(-.6), a(.7), .26, .26, DARK); m.bar(a(.6), a(.8), .8, .3, GOLD); m.bar(a(.75), a(4.4), .14, .46, 0xDCE4EA)
                if w == 'spear': m.bar(a(-3), a(4.6), .2, .2, WOOD); m.bar(a(4.6), a(6), .42, .14, 0xDCE4EA); m.b(*(h+d*4.3-V(0, .25, 0)), .5, .5, .5, RED)
                if w == 'torch': m.bar(a(-.5), a(1.9), .26, .26, WOOD); q_ = a(2); [m.b(q_[0]+i, q_[1], q_[2]+j, .4, l, .4, cc) for i, j, l, cc in ((0, 0, 1.3, EMB), (.25, .1, .9, FLA), (-.25, -.1, 1, FLA))]
                if w == 'flag': m.bar(a(-2), a(8), .22, .22, WOOD); p_ = a(6.3); [m.b(p_[0]+.1*(i % 2), p_[1]-.5+.2*math.sin(i), p_[2]+.8+i*1.35, .14, 2.2-.25*i, 1.4, (RED, GOLD, RED)[i]) for i in range(3)]
def horse(m, x, z, yaw=0, k=1., t=.3, kind=0, y=0, S=None, cloth_=RED):
    with m.at(x, y, z, yaw, k):
        P, _ = HR.frame(kind, t, S); R, tr, q = m.F[-1]; m.extend((a, R@c*q+tr, s*q, R@r, col) for a, c, s, r, col in P); b = (HR.g.body(t)[0] if S is None else S['bob']+S['lift'])
        m.b(0, 5.85+b, .3, 2.9, .3, 2.8, cloth_); m.two(1.46, 4.2+b, .3, .12, 1.8, 2.6, cloth_); m.two(1.5, 4.2+b, .3, .12, .3, 2.6, GOLD)
def rider(m, x, z, yaw=0, k=1., t=.3, kind=0, y=0, S=None, pit=0, cl=RED, **a):
    horse(m, x, z, yaw, k, t, kind, y, S, cl); b = HR.g.body(t)[0] if S is None else S['bob']+S['lift']; a.setdefault('lf', (-1.75, -1.7, -.5)); a.setdefault('rf', (1.75, -1.7, -.5))
    with m.at(x, y, z, yaw, k): act(m, 0, 4.35+b, .2, 0, 1.05, **a)
HERO = dict(c=0x7E1F1A, band=0xD8281E, vest=0x7E1F1A); ALLY = lambda i: dict(c=(0x5A1F1A, 0x2D3F6B, 0x4A3A22)[i % 3], band=RED, vest=(0x6A2A20, 0x3A4A6B, 0x5A4426)[i % 3]); BU = lambda i: dict(c=(0x3A4A2A, 0x54324A, 0x2A3A4A)[i % 3], top=(0x5A5030, 0x6A3A4A, 0x3A4A5A)[i % 3], band=0xE8E0D0)
def field(m, W, D, c, n, seed=1, keep=lambda x, z: True, g=0x6F9E44, h=2.4):
    m.b(0, -1, 0, W, 1, D, c); r = random.Random(seed)
    for i in range(n):
        x, z = r.uniform(-W/2, W/2), r.uniform(-D/2, D/2)
        if keep(x, z): [m.b(x+(k-1)*.4, 0, z, .28, r.uniform(1, h), .28, g, (r.uniform(-10, 10), 0, (k-1)*-14), r.uniform(.8, 1.2)) for k in range(3)]
def dust(E, P, c=0xE8C08A, a=.35): E['fx'] += [[*p[:3], p[3], c, a] for p in P]
def new(): return M(), dict(fx=[], pts=[])

def s1():   # รุ่งสาง ทัพม้าออกจากประตูกรุง
    m, E = new(); field(m, 420, 420, 0x9A8A4E, 700, 1, lambda x, z: abs(x) > 14, 0x8A8A3E, 3); m.b(0, 0, 0, 24, .12, 420, 0xC79A62); r = random.Random(3)
    for q in (-1, 1): m.wall((q*13, 92), (q*170, 92), 20, 6, BRICK, gap=6, cap=0xC98A5A); [C.tower(m, q*x, 92, 1.7, BRICK, 13) for x in (60, 118)]
    [m.b(q*10, 0, 92, 9, 24, 12, BRICK) for q in (-1, 1)]; m.b(0, 17, 92, 14, 7, 10, BRICK)
    with m.at(0, 24, 92, 90): m.thai(0, 16, 32, 10, CLAY, GOLD)
    chedi(m, -44, 150, 2.6); prang(m, 46, 160, 1.9, 0xB07A5A); chedi(m, 92, 150, 1.8); [m.palm(x, z, 2.2) for x, z in ((-30, 78), (28, 76), (-80, 70), (74, 66), (-56, 40), (52, 34))]
    rider(m, 1.5, -22, 6, 1, .30, 1, w='sword', wv=(.15, 1, -.5), rh=(1.6, 3.4, -.6), lh=(-.3, .9, -1.6), lean=-8, mouth='o', **HERO)
    for i in range(16): x, z = ((-9, -4), (11, -6), (-3, 10), (17, 8), (-16, 12), (6, 24), (-10, 28), (15, 30), (-2, 42), (9, 46), (-13, 48), (3, 60), (-8, 66), (10, 70), (0, 82), (-20, 34))[i]; rider(m, x, z, r.uniform(-6, 6), .98, (.1+i*.23) % 1, i % 2, lean=-10, w=('flag', 'spear', 'sword', 'spear')[i % 4], wv=(.05, 1, -.25), rh=(1.4, 1.6 if i % 4 else 2, -.7), lh=(-.3, .9, -1.5), **ALLY(i))
    dust(E, [(r.uniform(-26, 26), r.uniform(1, 5), r.uniform(-8, 80), r.uniform(8, 18)) for _ in range(60)], 0xF0B878, .16); dust(E, [(r.uniform(-4, 6), 1.4, -17+r.uniform(0, 5), 5) for _ in range(6)], 0xE8B47A, .3)
    E.update(cam=[9.5, 3, -40], at=[-1, 9.3, 0], fov=46, sun=[-90, 40, 150], sc=0xFFB066, si=4.2, amb=[0xFFC890, 0x6A4A3A, 1.5], fog=[0xF2B070, 70, 330], sky=[0x6F8FC0, 0xFFC070], roll=0, disc=[-62, 46, 300, 20, 0xFFE0A0], fill=[0xFFD0A0, 1.6, [-10, 14, -60]]); return m, E
def s2():   # กล้องวิ่งขนานข้างม้า
    m, E = new(); r = random.Random(5); field(m, 300, 300, 0xA08A4C, 900, 2, lambda x, z: x < -4 or x > 4, 0x9A9440, 3.6)
    rider(m, 0, 0, 0, 1, .82, 1, w='sword', wv=(.1, .85, -1), rh=(1.4, 3.3, -1.2), lh=(-.3, .9, -1.6), lean=-14, turn=0, **HERO)
    for i, (x, z) in enumerate(((-9, 5), (-13, -7), (-19, 9), (-24, -4), (-30, 12))): rider(m, x, z, 0, 1, (.2+i*.31) % 1, i % 2, lean=-10, w=('flag', 'spear')[i % 2], wv=(0, 1, -.35), rh=(1.4, 1.8, -.7), lh=(-.3, .9, -1.5), **ALLY(i))
    [m.tree(-60-r.uniform(0, 60), z, 2.4) for z in range(-140, 140, 14)]; dust(E, [(r.uniform(-30, 3), r.uniform(.6, 3), r.uniform(3, 26), r.uniform(4, 9)) for _ in range(46)], 0xEFC08A, .22); dust(E, [(r.uniform(3, 7), 1, 4+i*2, 4) for i in range(6)], 0xEFC08A, .3)
    E['streak'] = [[r.uniform(6, 10), r.uniform(.5, 13), r.uniform(-14, 14), r.uniform(4, 10)] for _ in range(26)]
    E.update(cam=[15.5, 5.2, -11], at=[-1, 7.4, -1.6], fov=42, sun=[60, 46, 70], sc=0xFFC078, si=4.4, amb=[0xFFD8A8, 0x6A5030, 1.4], fog=[0xEDBB80, 40, 190], sky=[0x7FA0CC, 0xFFD090], roll=-4, fill=[0xFFE0C0, 1.8, [40, 20, -40]]); return m, E
def s3():   # ปะทะ
    m, E = new(); r = random.Random(7); field(m, 260, 260, 0x8A7446, 500, 3, lambda x, z: math.hypot(x, z) > 9, 0x7E7A3A, 2.6)
    S = dict(bob=.6, pit=17, nod=-8, lift=.9, feet=[(2.4, 3.8), (1.9, 3), (.1, 0), (-.5, 0)], tail=50, curl=5, wag=6)
    rider(m, 0, 2, 28, 1, 0, 1, S=S, w='sword', wv=(-.9, -.2, -1), rh=(.3, 1.6, -1.9), lh=(-.6, .9, -1.4), lean=-16, turn=-14, nod=-8, mouth='o', **HERO)
    act(m, -4.6, 0, -8.6, 205, 1.12, w='sword', wv=(.9, .5, -.3), rh=(.3, 3.1, -1.5), lh=(-.4, 2.8, -1.2), lf=(-.9, -2.1, -.9), rf=(.8, -2.1, 1.3), lean=14, nod=16, mouth='o', **BU(0))
    act(m, -11, 0, 1, 250, 1.05, w='spear', wv=(-.3, .3, -1), rh=(1, 1.2, -1.3), lh=(-.2, 1.2, -1.8), lf=(-.7, -2.1, -1), rf=(.7, -2.1, 1), lean=-10, **BU(1)); act(m, -8, .4, 12, 100, 1, lean=70, rh=(1.6, 2.6, -1), lh=(-1.7, 2.4, -.8), mouth='o', **BU(2))
    for i in range(12): a = 2.2+i*.2; R_ = 19+(i*7 % 5)*5; x, z = -abs(math.sin(a+1.2))*R_-4, 2-math.cos(a)*R_*.9; (rider(m, x, z, r.uniform(-70, 70), 1, r.random(), i//3 % 2, lean=-8, w='spear' if i % 2 else 'sword', wv=(0, .5, -1), rh=(1.2, 2.3, -1.3), **(ALLY(i))) if i % 3 == 0 else act(m, x, 0, z, r.uniform(0, 360), 1.02, w=('sword', 'spear')[i % 2], wv=(0, .8, -.6), rh=(.9, 2.2, -1.3), lf=(-.7, -2.1, -.8), rf=(.7, -2.1, .8), lean=-8, **(BU(i) if i % 2 else ALLY(i))))
    [(m.rod((x, 0, z), (x-1.5, 5, z+2.6), .13, WOOD), m.b(x-1.5, 4.6, z+2.6, .5, .8, .1, WHITE)) for x, z in ((-16, -14), (-20, -3), (4, 16), (-14, 14))]
    p = (-2.7, 6.2, -7); [m.bar(p, (p[0]+u*L, p[1]+w*L, p[2]+v*L), .09, .09, 0xFFE08A) for u, w, v, L in ((r.uniform(-1, 1), r.uniform(-.7, 1), r.uniform(-1, 1), r.uniform(.8, 2.6)) for _ in range(26))]; m.bc(*p, .7, .7, .7, 0xFFF4C8, (45, 45, 0)); dust(E, [(*p, 5.5)], 0xFFD070, .7)
    dust(E, [(r.uniform(-30, 30), r.uniform(.5, 5), r.uniform(4, 40), r.uniform(8, 15)) for _ in range(40)], 0xD9A070, .2)
    E.update(cam=[14.5, 2.6, -13], at=[-1.6, 6.5, -2.4], fov=46, sun=[40, 40, 60], sc=0xFF9A58, si=4, amb=[0xF0B890, 0x4A3428, 1.4], fog=[0xD69060, 30, 120], sky=[0x8A6A70, 0xF0A060], roll=8, pl=[[*p, 0xFFC060, 120, 26]], fill=[0xFFD8B8, 1.9, [50, 20, -40]]); return m, E
def s4():   # ซุ่มโจมตี ตาข่ายกับลูกธนู ร่วงจากม้า
    m, E = new(); r = random.Random(9); field(m, 240, 240, 0x5E6A38, 600, 4, lambda x, z: math.hypot(x, z) > 8, 0x4E6A30, 3.4); m.b(0, .02, 0, 16, .1, 240, 0x8A6A44)
    S = dict(bob=.9, pit=34, nod=-16, lift=1.7, feet=[(2.6, 5.4), (2.2, 4.2), (.5, 0), (-.1, 0)], tail=30, curl=5, wag=6); horse(m, 2, 0, 58, 1, 0, 1, 0, S)
    act(m, -4.4, 5.6, 3.4, 55, 1.1, lean=58, nod=-18, lf=(-.9, -.6, -2), rf=(1, -1.2, -1.8), lh=(-2, 3, -.7), rh=(2.1, 2.7, -.5), mouth='o', **HERO)
    with m.at(-9.6, 5, -1.4, 40, .9, 150): m.bar((0, -.6, 0), (0, .7, 0), .26, .26, DARK); m.bar((0, .75, 0), (0, 4.4, 0), .14, .46, 0xDCE4EA)
    G_ = lambda i, j: (-9.4+i*1.35, 12.6-((i-3.5)**2+(j-3.5)**2)*.17, -3.6+j*1.6); [m.rod(G_(i, j), G_(i+1, j), .15, ROPE) for i in range(7) for j in range(8)]; [m.rod(G_(i, j), G_(i, j+1), .15, ROPE) for i in range(8) for j in range(7)]; [m.ball(*G_(i, j), .7, STONE) for i in (0, 7) for j in (0, 7)]
    for i in range(16): x, y, z = r.uniform(-14, 14), r.uniform(3, 17), r.uniform(-9, 14); m.rod((x, y, z), (x-1.2, y+1.5, z+2.5), .11, WOOD); m.bar((x-1, y+1.25, z+2.1), (x-1.3, y+1.6, z+2.7), .4, .06, WHITE); m.bar((x, y, z), (x+.2, y-.25, z-.4), .2, .2, 0xDCE4EA)
    for q in (-1, 1): [m.tree(q*(16+r.uniform(0, 34)), z, 2.3+r.uniform(0, .8), 0, 0x3E6A34) for z in range(-30, 90, 10)]
    [act(m, x, 0, z, y, 1, w=w, wv=(0, .9, -.5), rh=(1, 2.2, -1.2), lean=-8, lf=(-.6, -2.1, -.7), **BU(i)) for i, (x, z, y, w) in enumerate(((13, 15, 40, 'spear'), (-14, 18, -40, 'sword'), (8, 24, 20, 'spear'), (-9, 28, -20, 'spear'), (18, 24, 40, 'sword')))]
    dust(E, [(r.uniform(-18, 18), r.uniform(.5, 4), r.uniform(6, 50), r.uniform(9, 16)) for _ in range(30)], 0xC0A878, .15)
    E.update(cam=[-11.5, 1.4, -10.5], at=[-2.6, 7.2, 2], fov=54, sun=[30, 60, 40], sc=0xFFE0A8, si=3.4, amb=[0xB8C8A8, 0x3A4028, 1.5], fog=[0x9AA878, 26, 110], sky=[0x8AA0A0, 0xC8C890], roll=-10, fill=[0xFFE8D0, 2, [-30, 16, -50]]); return m, E
def s5():   # มองจากในกรงเชลย ค่ายข้าศึกกลางคืน
    m, E = new(); r = random.Random(11); field(m, 240, 240, 0x4A3E30, 150, 5, lambda x, z: abs(x) > 26, 0x3A4A2A, 2); m.b(0, 1.6, 0, 11, .6, 9, WOOD)
    [m.rod((x, 2.2, 4.4), (x, 12, 4.4), .62, 0x8A7038, .9+.1*(i % 2)) for i, x in enumerate((-5.2, -3.5, -1.8, 1.9, 3.6, 5.2))]; [m.rod((-6, y, 4.4), (6, y, 4.4), .55, 0x7A6030) for y in (3, 9.6)]; [m.rod((q*5.4, 2.2, z), (q*5.4, 12, z), .55, 0x8A7038) for q in (-1, 1) for z in (-3, -.5, 2)]; [m.bar((x, 9.6, 4.5), (x+.5, 9.7, 4.5), .8, 1, ROPE) for x in (-5.2, -1.8, 1.8, 5)]
    with m.at(0, 2.2, 1.6, 180):       # มือตัวเราถูกมัด
        [m.bar((q*2.4, .2, 3.4), (q*.5, 1.9, -.2), .85, .85, SKN, .95) for q in (-1, 1)]; [m.b(q*.5, 1.6, -.5, .75, .9, .8, SKN) for q in (-1, 1)]; [m.b(0, 1.35+i*.26, .25-.05*i, 1.95, .24, 1.05, ROPE, f=.9+.1*(i % 2)) for i in range(3)]
    act(m, 5.4, 0, 14, 25, 1.05, w='spear', wv=(0, 1, 0), rh=(1.3, 1, -.7), **BU(0)); act(m, -14, 0, 24, -15, 1.05, w='torch', wv=(0, 1, -.2), rh=(1.3, 2, -1), **BU(1)); act(m, -9.8, 0, 26, 30, 1.05, **BU(2))
    act(m, -2.2, 0, 20, 4, 1.45, c=0x3A1A1A, top=0x7E1F1A, band=GOLD, vest=0x8A6A2A, hat=GOLD, rh=(1.7, -.2, -.3), lh=(-1.7, -.2, -.3))        # แม่ทัพ
    for x, z in ((-1, 32), (15, 27), (-24, 34)): fire(m, x, z, 0, 2.6); [m.b(x+2.3*u, 0, z+2.3*w, 1.2, .9, 1.2, STONE) for u, w in (ang(i, 7) for i in range(7))]
    for i, (x, z, k) in enumerate(((-22, 46, 1.3), (4, 54, 1.5), (26, 44, 1.3), (-44, 40, 1.4), (46, 50, 1.5), (-8, 74, 1.5), (22, 78, 1.6))):
        with m.at(x, 0, z, r.uniform(-20, 20), k): m.roof(0, 0, 0, 14, 16, 9, (0x9A8A6A, 0x8A3A34)[i % 2], WOOD, (0x8A7A5A, 0x7A302C)[i % 2], .4, 0, 0); m.b(0, 0, -7.4, 3.4, 5, .4, DARK); m.flag(0, 9, -7, 8, 0xE8E0D0, RED)
    [act(m, x, 0, z, y, 1, **BU(i)) for i, (x, z, y) in enumerate(((3, 34, 100), (-5, 35, -80), (19, 29, 80), (12, 30, -60)))]; logs(m, [(-90, 96), (90, 96)], 14, 3); [tower(m, x, 90, 0, 22, 1.4) for x in (-40, 40)]
    E.update(cam=[.3, 6.1, -4.6], at=[-.5, 5.6, 20], fov=58, sun=[-40, 60, 30], sc=0x6A86C8, si=.9, amb=[0x3A4A78, 0x1A1410, 1.1], fog=[0x1A1E38, 24, 130], sky=[0x070B1C, 0x2A2C48], roll=3, pl=[[0, 8, -2, 0xFFB070, 14, 9], [-1, 4, 31, 0xFF8A3A, 1500, 70], [15, 4, 26, 0xFF8A3A, 900, 60], [-24, 4, 33, 0xFF8A3A, 900, 60], [-13, 8, 22, 0xFFA04A, 260, 30], [1, 8, 10, 0xFF9A50, 130, 22]]); dust(E, [(-1, 4, 32, 15), (15, 4, 27, 13), (-24, 4, 34, 13), (-13.2, 7.4, 22.6, 6)], 0xFF8A30, .5); dust(E, [(r.uniform(-30, 30), 6+r.uniform(0, 12), r.uniform(28, 50), r.uniform(8, 16)) for _ in range(16)], 0x4A4A60, .2); E['stars'] = 1; return m, E
def s6():   # หนีกลางพายุ
    m, E = new(); r = random.Random(13); field(m, 240, 240, 0x2E3C28, 700, 6, lambda x, z: abs(x) > 4, 0x3A5A30, 3.4); m.b(0, .02, 0, 8, .1, 240, 0x4A3A2A); [m.b(r.uniform(-3.4, 3.4), .1, r.uniform(-30, 50), r.uniform(1.5, 4), .06, r.uniform(1, 3), 0x6A7A90) for _ in range(22)]
    act(m, .6, .5, -9, 8, 1.12, c=0x6A2A22, band=0xD8281E, lean=-24, nod=12, lh=(-1.3, 1.6, -1.9), rh=(1.6, .8, 1.4), lf=(-.5, -1.5, 1.9), rf=(.5, -1.9, -1.5), mouth='o'); [m.b(.6+q*1.45, y, z, .75, .5, .75, ROPE) for q, y, z in ((-1, 4.6, -11.2), (1.1, 3.4, -7.4))]; m.bar((2.3, 3.3, -7.3), (3, 1.7, -6.3), .16, .16, ROPE)
    for i, (x, z) in enumerate(((-6, 13), (4, 18), (-1, 25), (9, 27), (-11, 30), (2, 38))): act(m, x, .1, z, r.uniform(-8, 8), 1.05, w=('torch', 'sword')[i % 3 == 2], wv=(.1, 1, -.4), rh=(1.3, 2.6, -1), lh=(-1.2, .9, -1.2), lean=-16, lf=(-.5, -1.6, 1.5 if i % 2 else -1.4), rf=(.5, -1.9, -1.3 if i % 2 else 1.4), mouth='o', **BU(i)); i % 3 != 2 and (E['fx'].append([x+1.3, 7.6, z-1.6, 8, 0xFF8A30, .6]), E.setdefault('pl', []).append([x+1.4, 7.5, z-2, 0xFF8A3A, 330, 34]))
    for q in (-1, 1):
        for i in range(17): x, z = q*(9+r.uniform(0, 34)), -22+i*7; m.b(x, 0, z, 2.2, 34, 2.2, 0x3A2E28, (r.uniform(-4, 4), 20*i, r.uniform(-4, 4))); [m.b(x+r.uniform(-4, 4), 22+j*4, z+r.uniform(-4, 4), 11, 5, 11, 0x26402A, (0, 30*j, 0)) for j in range(3)]
    for q, z in ((-1, -13), (1, -15)): [m.bar((q*8.5, .3, z), (q*8.5+q*u*4, 3+abs(w)*2, z+w*4), 1.1, .12, 0x2A5230) for u, w in (ang(i, 8) for i in range(8))]
    m.path([(6, 74, 118), (12, 58, 118), (5, 48, 118), (14, 34, 118), (9, 20, 118)], (1, .9, .8, .6), 0xF4F8FF); m.path([(12, 58, 118), (22, 48, 118), (25, 38, 118)], (.6, .4), 0xF4F8FF); dust(E, [(11, 46, 117, 70)], 0x9AB8FF, .5)
    E['rain'] = 900; E.update(cam=[-1.2, 2, -21.5], at=[.7, 5.4, -4], fov=50, sun=[-30, 70, 90], sc=0xA8C0FF, si=3.2, amb=[0x4A5C88, 0x141A18, 1.5], fog=[0x1E2A44, 24, 130], sky=[0x0C1224, 0x33456C], roll=-7, fill=[0xD0DCFF, 2.6, [-16, 14, -50]]); return m, E
def s7():   # โดดผาลงแม่น้ำ
    m, E = new(); r = random.Random(17); m.b(0, -31, 0, 500, 1, 500, 0x1E4660); [m.b(r.uniform(-90, 90), -30, r.uniform(-90, 150), r.uniform(4, 16), .1, .5, 0x6A90B0) for _ in range(150)]
    for i in range(11): w = 44-i*1.2; m.b(47+r.uniform(-2, 2)+(10-i)*.6, -31+i*3.1, 10+r.uniform(-2, 2), w, 3.3, 54-i, (0x4A4650, 0x3E3A46, 0x565060)[i % 3], (0, r.uniform(-5, 5), 0))
    m.b(46, 2.8, 10, 40, .8, 50, 0x2E4430); [m.b(x, 3, z, 1.6, 20, 1.6, 0x2A2428, (0, 0, a)) or [m.b(x, 17+j*3, z, 9-j, 4, 9-j, 0x1E3828, (0, 30*j, 0)) for j in range(3)] for x, z, a in ((42, 26, 2), (54, 14, -3), (60, 30, 0), (50, -6, 2), (38, 32, -2))]
    act(m, 9, 3.6, -4, 72, 1.5, c=0x7A2A22, band=0xD8281E, lean=-20, nod=6, lh=(-2.6, 3, -.6), rh=(2.6, 2.8, -.4), lf=(-.6, -1.3, 1.9), rf=(.7, -1.7, -1.3), mouth='o')
    for i, (x, z) in enumerate(((29, 0), (31, 7), (30, -8), (36, 3))): act(m, x, 3.6, z, 80, 1.15, w=('torch', 'spear')[i % 2], wv=(0, 1, -.4), rh=(1.3, 2.5, -1), lean=-6, **BU(i)); i % 2 == 0 and (E['fx'].append([x-1.7, 11.5, z, 9, 0xFF8A30, .6]), E.setdefault('pl', []).append([x-2, 11, z, 0xFF8A3A, 480, 40]))
    for q, z0 in ((-1, 130), (1, 160)): [m.b(q*(50+i*30)-10, -31, z0+r.uniform(-8, 20), 44, r.uniform(14, 34), 34, 0x1A2A3A, (0, 20*i, 0)) for i in range(5)]
    dust(E, [(-34, 36, 238, 120)], 0xA8C8FF, .45); E['rain'] = 260; E.update(cam=[-15, -7.5, -44], at=[12, 1.5, 0], fov=50, sun=[-60, 70, 90], sc=0xBCD0FF, si=3, amb=[0x54688E, 0x1A2430, 1.5], fog=[0x2A3C5C, 60, 330], sky=[0x0A1024, 0x4A6490], roll=5, disc=[-34, 36, 240, 15, 0xF0F6FF], fill=[0xB8CCFF, 1.2, [-40, 10, -60]]); return m, E
def s8():   # เช้า ลืมตาที่หมู่บ้าน
    m, E = new(); m.extend(v4(False)); r = random.Random(19)
    act(m, -2.3, .15, -29.6, -20, 1.1, c=0x5A3A6A, top=0xF1EBDC, band=0xC9A050, hair=0xC8C4BC, lean=-30, nod=-14, rh=(.7, .5, -2.3), lh=(-1, .5, -1.6), mouth='soft')      # ยายบัวหมอยา
    act(m, 2.7, .15, -29.4, 24, .85, c=0x2D6B5E, lean=-20, nod=-8, rh=(.8, -.3, -1.1), lh=(-.8, -.3, -1.1), mouth='soft'); small.dog(m, 7, -24, 35); wreck(m, 14, -29, 30)
    dust(E, [(r.uniform(-50, 50), r.uniform(1, 9), r.uniform(-6, 60), r.uniform(12, 24)) for _ in range(26)], 0xFFE8C0, .1); m.b(0, -1.4, -80, 400, .6, 80, WATER); m.b(0, -1.2, 150, 460, 1, 220, 0x93AE5A); [m.tree(r.uniform(-130, 130), r.uniform(62, 120), 2.6) for _ in range(34)]
    E.update(cam=[.4, 1.3, -37.6], at=[.4, 5.2, -24], fov=54, sun=[80, 60, 40], sc=0xFFDCA0, si=4, amb=[0xD8E8FF, 0x7A6A4A, 1.7], fog=[0xF4E4C0, 70, 260], sky=[0x86B8E0, 0xFFF0D0], roll=-6, fill=[0xFFF0DC, 2, [10, 10, -60]]); return m, E
def s9():   # ภาพประกอบหน้าดวงชะตา
    m, E = new(); ring(m, 0, 0, 7); act(m, 0, 1, 0, 14, 1.25, w='sword', wv=(.25, 1, -.2), rh=(1.5, .6, -.9), lh=(-1.3, .1, -.3), lf=(-.6, -2.1, -.2), rf=(.6, -2.1, .3), **HERO)
    for i in range(12): u, v_ = ang(i, 12); m.b(u*8.4, 0, v_*8.4, .6, .9, .6, 0xF1EBDC); m.b(u*8.4, .9, v_*8.4, .3, .6, .3, EMB)
    for i in range(24): a = i*2.4; m.bc(math.cos(a)*(3+i % 3), 1+i*.36, math.sin(a)*(3+i % 3), .22, .22, .22, 0xFFE08A, (45, 30*i, 45))
    dust(E, [(0, 5, 3, 20)], 0xFFB040, .5); E.update(cam=[0, 5.6, -21], at=[0, 4.6, 0], fov=32, sun=[-30, 40, -40], sc=0xFFD9A0, si=2.6, amb=[0x6A5A90, 0x3A2418, 1.4], fog=[0x1A1230, 30, 90], sky=[0x0C0820, 0x3A2450], roll=0, pl=[[0, 3, 5, 0xFFA040, 200, 24]]); E['stars'] = 1; return m, E
if __name__ == '__main__':
    glow = {EMB, FLA, 0xFFE08A, 0xFFF4C8, 0xF4F8FF, 0xFFD45A, 0xFFC458, 0xFF6A1E, CY, CY2}; out = []
    for f in (s1, s2, s3, s4, s5, s6, s7, s8, s9):
        m, E = f(); P = []
        for k, c, s, R, col in m: h = int(col[0]) << 16 | int(col[1]) << 8 | int(col[2]); P.append([k, *(round(float(v), 3) for v in (*c, *s, *R.flatten())), h, int(h in glow)])
        E['parts'] = P; out.append(E); print(f.__name__, len(P))
    json.dump(out, open(sys.argv[1], 'w'))
