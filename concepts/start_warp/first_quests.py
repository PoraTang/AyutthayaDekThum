"""ภาพเควสช่วงแรก: ลุงเส็ง จับม้า มินิบอส 3 แบบ และรังโจร -> json ให้ story_shoot.js ถ่าย   python first_quests.py <people.json> <scenes.json>"""
import os, sys
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', 'scenery'))
from misc import *
import towns as TW
from cities import hut
FUR, FUR2, BLK = 0x5A3E28, 0x3E2A1C, 0x24222A
ST = dict(bob=0, pit=0, nod=0, lift=0, feet=[(0, 0)]*4, tail=30, curl=5, wag=4)
LAO = lambda i: dict(c=0x54305A, top=(0xD9A233, 0xC08A2A)[i % 2], band=0x54305A)
WP = lambda i: dict(w=('sword', 'spear')[i % 2], wv=((.2, 1, -.4), (0, 1, -.1))[i % 2], rh=((1.3, 1.6, -1.1), (1.3, 1.2, -.9))[i % 2])
YOU = dict(c=0x2D3F6B, top=0xF1EBDC)
def club(m, a, b, k=1.):   # กระบองหนาม
    a, b = V(*a), V(*b); d = (b-a)/np.linalg.norm(b-a); m.bar(tuple(a), tuple(a+(b-a)*.5), .42*k, .42*k, WOOD); m.bar(tuple(a+(b-a)*.42), tuple(b), 1.15*k, 1.15*k, 0x5E3F28); s = np.cross(d, (0, .3, 1)); s /= np.linalg.norm(s); t = np.cross(d, s)
    for i in range(3):
        for j in range(4): u = (s, t, -s, -t)[j]; p = a+(b-a)*(.52+.19*i); m.bar(tuple(p+u*.5*k), tuple(p+u*1.05*k), .24*k, .24*k, 0xB8C0C8)
def bear(m, x, z, yaw=0, k=1.4, y=0, ready=False):   # ไอ้หมี
    rh, lh, tip = ((1.7, 2.9, -.9), (-1.3, .8, -1.2), (2.8, 6.6, .2)) if ready else ((1.6, .5, -1), (-1.35, .9, -.9), (2.2, -2.1, -2.6))
    act(m, x, y, z, yaw, k, c=0x4A2E3E, lh=lh, rh=rh, lf=(-.75, -2.1, -.2), rf=(.75, -2.1, .3), hair=FUR, belt=0x8A5A1E)
    with m.at(x, y+2.1*k, z, yaw, k):
        m.b(0, .55, -.1, 2.1, 1.1, 1.35, SKN); m.b(0, .5, 0, 2.2, .4, 1.45, 0x6A4326); m.b(0, .45, -.75, .8, .55, .15, GOLD); m.bar((-1, 2.3, -.62), (.9, .8, -.72), .4, .16, 0x6A4326)
        m.b(0, .7, .75, 2.5, 1.9, .5, FUR); m.two(1.25, 1.75, 0, 1.15, .7, 1.7, FUR); m.two(1.3, 1.45, 0, 1, .4, 1.5, FUR2); [m.b(-1+i*.5, .2-.2*(i % 2), .8, .46, .6, .4, (FUR, FUR2)[i % 2]) for i in range(5)]
        m.b(0, 3.45, .15, 1.65, .75, 1.6, FUR); m.b(0, 2.6, .75, 1.6, 1.1, .5, FUR); m.b(0, 3.6, -.8, .95, .5, .7, 0x7A5638); m.b(0, 3.85, -1.15, .36, .26, .2, DARK); m.two(.42, 4, -.66, .2, .2, .12, 0xE8B22E); m.two(.62, 4.1, .1, .5, .5, .3, FUR2); [m.b(-.36+i*.24, 3.38, -1.05, .12, .26, .12, 0xF1EBDC) for i in range(4)]
        m.b(0, 2.42, -.62, 1, .42, .2, HAIR); m.b(0, 2.15, -.6, .6, .4, .2, HAIR); [m.two(1.3 if q else 1.3, .1, 0, .01, .01, .01, FUR) for q in (0,)]; club(m, rh, tip, 1.05)
def crow(m, x, z, yaw=0, k=1.12, y=0):   # อีกาดำ
    rh, lh = (1.5, 1.1, -1.5), (-1.6, 1.7, -1.1); act(m, x, y, z, yaw, k, c=BLK, top=0x2E2A36, lh=lh, rh=rh, lf=(-.8, -1.9, -1.1), rf=(.7, -2, .9), lean=-8, band=0x7E1F1A, belt=0x7E1F1A)
    with m.at(x, y+2.1*k, z, yaw, k):
        m.b(0, 2.5, -.5, 1.3, .5, .36, BLK); m.b(0, 2.5, -.72, .3, .3, .2, 0x3A3644); m.b(0, 2.25, .3, 1.5, .5, 1, 0x7E1F1A); m.b(0, 2, .75, .5, .3, 1.8, 0x7E1F1A, (20, 0, 0))
        for i in range(7): a = -60+i*20; u = math.sin(math.radians(a)); [m.bar((u*(1+.2*j), 2.3-j*.75, .55+.15*j), (u*(1.7+.25*j), 1-j*.8, 1.1+.2*j), .5, .12, (BLK, 0x34303E, 0x1A181E)[(i+j) % 3]) for j in range(3)]
        for q in (-1, 1): [m.bar((q*(.9+.25*i), 2.5+.1*i, .1), (q*(1.6+.3*i), 3-.35*i, .7), .42, .12, (BLK, 0x34303E)[i % 2]) for i in range(3)]
        for h, d in ((rh, V(.55, .75, -1)), (lh, V(-.75, .5, -1))): d = d/np.linalg.norm(d); h = V(*h); m.bar(tuple(h-d*.5), tuple(h+d*.5), .26, .26, 0x7E1F1A); m.bar(tuple(h+d*.4), tuple(h+d*2.2), .14, .5, 0xDCE4EA); m.bar(tuple(h+d*2.1), tuple(h+d*3.3+V(0, .55, 0)), .13, .4, 0xDCE4EA)
def flame(m, x, z, yaw=0, k=1.22, y=0):   # ไอ้เพลิง
    rh, lh = (1.5, 2.5, -.9), (-1.2, 1, -1.5); act(m, x, y, z, yaw, k, c=0x6A2A1A, vest=0xB3401E, lh=lh, rh=rh, lf=(-.7, -2.1, -.3), rf=(.7, -2.1, .3), band=0xE8541E, belt=0x3A2A24, w='torch', wv=(.15, 1, -.25))
    with m.at(x, y+2.1*k, z, yaw, k):
        with m.at(-1.2, 1, -1.9): m.rod((0, 0, 0), (0, 0, -.25), 3, 0x6A4326); m.rod((0, 0, -.2), (0, 0, -.32), 2.6, 0x8A5A34); m.rod((0, 0, -.25), (0, 0, -.55), .9, IRON); [m.b(u*1.2, w*1.2-.12, -.4, .26, .26, .16, IRON) for u, w in (ang(i, 8) for i in range(8))]
        [m.ball(x_, .25, -.75, .62, 0x7A3A22) or m.b(x_, .5, -.75, .24, .26, .24, 0xE8D8B0) for x_ in (.2, .9)]; m.two(.38, 2.75, -.62, .2, .5, .06, 0xE8541E); [m.b(-.4+i*.2, 3.55+.18*(i % 2), 0, .2, .6+.2*(i % 2), .8, (0xC4381E, 0xE8541E)[i % 2]) for i in range(5)]; m.b(0, 2.35, -.62, .5, .5, .16, 0x5A1F12)
def seng(m, x, z, yaw=0, k=1.3, y=0, hit=True):   # ลุงเส็ง
    rh, lh = ((2, 2.7, -.5), (-.75, .9, -1.7)) if hit else ((1.45, .3, -.7), (-1.4, .5, -.4)); act(m, x, y, z, yaw, k, c=0x3A3A48, rh=rh, lh=lh, hair=0x3A3634, lf=(-.7, -2.1, -.1), rf=(.7, -2.1, .2), band=0xB8A888, belt=0x4A2E1C, mouth='soft')
    with m.at(x, y+2.1*k, z, yaw, k):
        m.b(0, .6, 0, 2, 1.6, 1.12, SKN); m.b(0, -.95, -.62, 1.7, 2.1, .16, 0x6A4326); m.b(0, 1, -.62, 1.25, 1.1, .16, 0x6A4326); m.two(.5, 2, -.3, .22, .5, .8, 0x4A2E1C); m.b(0, .5, 0, 2.08, .3, 1.25, 0x4A2E1C); m.b(.45, -.4, -.74, .7, .6, .1, 0x5A3820)
        m.b(0, 2.32, -.55, 1.26, .5, .3, 0x3A3634); m.b(0, 1.95, -.6, .95, .5, .32, 0x3A3634); m.b(0, 1.68, -.62, .5, .35, .26, 0x5A5450); m.two(.33, 2.86, -.68, .56, .17, .16, 0x3A3634); m.two(.66, 2.5, -.2, .14, .7, .7, 0x3A3634); m.two(.33, 3.42, -.62, .42, .16, .12, 0x3A3634)
        [m.two(1.25, .02, 0, .01, .01, .01, SKN)]; [m.bar((q*1.15, 2.05, 0), (q*1.25, (rh if q > 0 else lh)[1]*.45+1, (rh if q > 0 else lh)[2]*.45), .86, .9, SKN, .97, .2) for q in (-1, 1)]; h = V(*rh); d = V(.5, .85, -.1) if hit else V(.1, -1, -.2); d = d/np.linalg.norm(d); m.bar(tuple(h-d*.5), tuple(h+d*1.9), .26, .26, WOOD); e = h+d*2; m.bar(tuple(e+V(0, .5, .6)), tuple(e+V(0, -.5, -.6)) if hit else tuple(e+V(0, 0, -.8)), .85, .85, 0x6A7076)
def p1():   # ลุงเส็งที่โรงตีเหล็ก
    m = P0(16, 12, 0x9A7A50); m.b(5, 0, 3, 5.4, 3, 3.4, BRICK); m.b(5, 3, 3, 4, .4, 2.4, EMB); [m.b(3.8+i*.8, 3.3, 2.6+(i % 2)*.7, .7, .9+.4*(i % 2), .6, (FLA, EMB)[i % 2]) for i in range(4)]; m.b(5, 5.6, 4, 4.6, 1.6, 2, BRICK, f=.9); m.b(5, 7.2, 4.2, 2.4, 2, 1.6, BRICK); [m.b(x, 3, 4.2, .6, 2.8, 1.6, BRICK) for x in (2.8, 7.2)]
    m.cy(-1, 0, -2.4, 2, 1.7, WOOD); m.b(-1, 1.7, -2.4, 1.6, .5, 1.1, 0x5A6066); m.b(-1, 2.2, -2.4, 3, .7, 1.4, 0x6A7076); m.b(-2.8, 2.35, -2.4, .9, .4, .8, 0x6A7076); m.bar((-2, 3, -2.6), (1.4, 3, -2.2), .16, .5, 0xC87438); m.bar((-.6, 3.02, -2.44), (.5, 3.02, -2.3), .2, .54, EMB)
    seng(m, -1.6, .7, -8, 1.45); m.cy(6.2, 0, -2.6, 2.4, 1.8, 0x8A5A34); m.cy(6.2, 1.7, -2.6, 2, .14, WATER); m.b(-6, 0, 3, .5, 5.4, .5, WOOD); m.b(-3.8, 0, 4.4, .5, 5.4, .5, WOOD); m.bar((-6, 4.8, 3), (-3.8, 4.8, 4.4), .4, .4, WOOD); [m.bar((-5.7+i*.7, 4.6, 2.9+i*.45), (-5.7+i*.7, 1.6, 2.9+i*.45), .14, .42, 0xC87438) for i in range(3)]; [m.b(-6+i*.9, 0, -3+(i % 2)*.8, .8, .6, .8, (0xC87438, 0x4A9A80, 0xA85A2E)[i % 3], (0, 30*i, 0)) for i in range(4)]; return m
def boss(f, *a, c=DIRT, **k):
    def g(): m = P0(11, 9, c); f(m, *a, **k); return m
    return g
PPL = [('ลุงเส็ง', '', p1), ('ไอ้หมี', '', boss(bear, 0, 0)), ('อีกาดำ', '', boss(crow, 0, 0)), ('ไอ้เพลิง', '', boss(flame, 0, 0))]
def prints(m, P, y=.12):   # รอยกีบม้า
    for i, (a, b) in enumerate(zip(P, P[1:])):
        n = max(1, int(math.hypot(b[0]-a[0], b[1]-a[1])/3.4))
        for j in range(n): t = j/n; q = (-1)**j*.8; m.b(a[0]+(b[0]-a[0])*t+q, y, a[1]+(b[1]-a[1])*t, .8, .05, .95, 0x6A4E30); m.b(a[0]+(b[0]-a[0])*t+q, y+.02, a[1]+(b[1]-a[1])*t+.3, .34, .05, .5, 0xB99460)
def village(m, x0=0, z=96):
    m.tree(x0+20, z+8, 4); [hut(m, x0+x, z+d, a, 1.5, (0x8A5A34, 0x7A4A2A)[i % 2], THATCH) for i, (x, d, a) in enumerate(((-34, 0, 20), (-14, 10, -10), (2, 0, 10), (40, 4, -20), (58, 16, 0)))]; small.smoke(m, x0-14, 18, z+8, 7)
def meadow(s=2):
    m, E = new(); field(m, 420, 420, 0x9ABB5A, 1500, s, lambda x, z: z > -40 and not (abs(x-6) < 7 and z < 30), 0x7FA648, 2.2); r = random.Random(s); [m.tree(r.choice((-1, 1))*r.uniform(38, 150), r.uniform(30, 180), r.uniform(1.8, 3)) for _ in range(46)]; [m.b(r.uniform(-60, 60), 0, r.uniform(-20, 60), .4, .6, .4, (0xF3C030, 0xF1EBDC, 0xE07A9A)[i % 3]) for i in range(150)]; E.update(SUNNY, roll=0); return m, E, r
def t1():   # ตามรอยเท้า ค่อย ๆ เข้าหา
    m, E, r = meadow(); road(m, (6, -60), (8, 6), 9, 0xCDB07E); prints(m, [(5, -44), (6, -20), (8, 2), (10, 9)]); village(m, -30)
    horse(m, 9, 16, 118, 1.15, 0, 0, S={**ST, 'nod': 4}, cloth_=0x7A3A2A); act(m, -9.5, 0, 9, -112, 1, rh=(.7, 1.6, -2), lh=(-1.1, .5, -.8), lean=-8, mouth='smile', lf=(-.5, -2, -.8), rf=(.5, -2, .8), **YOU)
    with m.at(-9.5, 2.1, 9, -112): [m.bar((.7, 1.6, -2.1), (.7+q*.5, 2.5, -2.9), .14, .1, 0x6FA83E) for q in (-1.4, -.7, 0, .7, 1.4)]
    E.update(cam=[-9, 8, -19], at=[1, 4.4, 13], fov=44); return m, E
def t2():   # ขี่กลับหมู่บ้าน
    m, E, r = meadow(5); road(m, (6, -70), (4, 90), 11, 0xCDB07E); village(m, -10); rider(m, 6, 0, 0, 1.1, .3, 0, cl=0x7A3A2A, lh=(-.4, 1, -1.6), rh=(1.6, 3, -.4), mouth='smile', lean=-8, w='sword', wv=(.2, 1, -.2), **YOU)
    dust(E, [(6+r.uniform(-3, 3), r.uniform(.5, 2.4), r.uniform(5, 16), r.uniform(5, 9)) for _ in range(12)], 0xE8D0A0, .22); E.update(cam=[-9, 5.6, -20], at=[4, 6.8, 6], fov=48); return m, E
def t3():   # รังโจรก่อนถึงลพบุรี
    m, E = new(); r = random.Random(3); field(m, 420, 420, 0x6E8A4A, 700, 3, lambda x, z: math.hypot(x, (z-16)*1.1) > 40, 0x5E7E3A, 2.6); m.cy(0, -.4, 18, 84, .5, 0xB4925E); road(m, (0, -70), (0, 0), 10, 0xB4925E)
    Q = [(40*math.sin(a), 18-36*math.cos(a)) for a in (.42+i*(2*math.pi-.84)/22 for i in range(23))]; TW.logs(m, Q, 8, 1.6, 0x86583A); [m.cy(q*15, 0, -16, 2, 13, 0x6A4328) or m.b(q*15, 13, -16, 1.6, 1.6, 1.6, 0xE8DCC4) for q in (-1, 1)]
    [hut(m, x, z, a, 1.35, 0x7A4A2A, THATCH, st=1) for x, z, a in ((-24, 34, -30), (24, 36, 30), (0, 46, 0))]; [m.tree(u*r.uniform(64, 130), 18+w*r.uniform(60, 120), r.uniform(2.4, 3.6)) for u, w in (ang(i, 40) for i in range(40)) if w > -.35]
    [m.bar((u*1.6, .3, 14+w*1.6), (0, 1.4, 14), .6, .6, WOOD) for u, w in (ang(i, 6) for i in range(6))]; small.fire(m, 0, 14, .6, 2.6); [m.b(x, 0, z, 3, 2.6, 2.6, TEAK, (0, a, 0)) for x, z, a in ((-15, 20, 15), (-18, 17, 40), (16, 22, -10))]; m.b(-15, 2.6, 20, 2.2, 2, 2.2, 0x9A6A3C, (0, 30, 0))
    bear(m, 0, 23, 0, 1.75, ready=True); [act(m, x, 0, z, a, 1.05, lean=-6, lf=(-.6, -2, -.7), rf=(.6, -2, .7), lh=(-1.2, .8, -.9), **WP(i), **LAO(i)) for i, (x, z, a) in enumerate(((-9, 8, -20), (9.5, 9, 20), (-14.5, 13, -40), (15, 15, 40), (-6.5, 17, -10)))]
    act(m, 3.4, 0, -7, 180, 1.05, w='sword', wv=(.9, 1, -.3), rh=(1.7, 1.4, -.8), lh=(-1.2, .7, -.9), lf=(-.7, -2, -.7), rf=(.7, -2, .8), lean=-6, **YOU)
    [m.bar((q*8, 0, 1), (q*8, 5, 1), .4, .4, WOOD) or small.fire(m, q*8, 1, 5, 1.1) for q in (-1, 1)]
    E.update(sun=[-80, 40, 60], sc=0xFFA860, si=2.6, amb=[0xD8B0A8, 0x5A4238, 1.35], fog=[0xE8A878, 90, 330], sky=[0x5A6AA8, 0xFFB070], roll=0, pl=[[0, 6, 12, 0xFF9A40, 320, 46], [0, 9, -8, 0xFFC890, 120, 40]], cam=[8, 9.5, -24], at=[-.5, 6, 14], fov=50); return m, E
if __name__ == '__main__': dump(list(items(PPL, {}, ())), sys.argv[1]); dump([f() for f in (t1, t2, t3)], sys.argv[2])
