"""ท่าแดช (Q) แบบเดิมเทียบกับแบบใหม่ 3 แบบ เป็นภาพเคลื่อนไหว   python dash.py [t]
ผู้เล่นวิ่งจากซ้ายไปขวา (ทิศ -X ในฉาก กล้องอยู่ด้าน -Z)"""
import os, sys
_D = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, os.path.join(_D, '..', 'skill_masters'))
from people import *
N, FPS, D = 26, 20, 11.   # เฟรม ภาพต่อวินาที ระยะทาง
sm = lambda u: u*u*(3-2*u); cl = lambda u: min(1., max(0., u)); mix = lambda a, b, u: tuple(np.array(a, float)*(1-u)+np.array(b, float)*u)
def key(K, u):
    """K = [(เวลา, ท่า)] ไล่ค่าระหว่างท่าแบบนุ่ม"""
    if u <= K[0][0]: return K[0][1]
    for (a, p), (b, q) in zip(K, K[1:]):
        if u <= b: v = sm((u-a)/(b-a)); return {k: (mix(p[k], q[k], v) if isinstance(p[k], tuple) else p[k]*(1-v)+q[k]*v) for k in p}
    return K[-1][1]
ST = dict(R=(1.5, 2.6, -1.0), L=(-1.4, 2.7, -1.1), fr=(.7, .5), fl=(-.7, -.6), pit=0., yaw=0., roll=0., y=0., sw=-20.)
P = lambda **k: {**ST, **k}
def body(S, x, z=0, c=None, k=.95, f=1.):
    """วางตัวละครตามท่า หมุนรอบกลางลำตัว"""
    m0 = player(R=S['R'], L=S['L'], fr=S['fr'], fl=S['fl'], face='angry', pr=(S['sw'], 0), wpn=lambda m: sword(m, 2.7))
    if c is not None: m0 = paint(m0, c, k, f)
    o = M(); Rg = rot(0, 90, 0)@rot(-S['pit'], 0, 0)@rot(0, S['yaw'], S['roll']); mid = V(0, 2.4, 0)
    for t, p, s, R, col in m0: o.append((t, Rg@(p-mid)+mid+V(x, S['y'], z), s, Rg@R, col))
    return o
def floor():
    m = M(); m.b(0, -1, 0, 17.4, 1, 6, 0xB59F6C); m.b(0, -1.6, 0, 17.4, .6, 6, 0x7A5E42); r = random.Random(3); [m.b(r.uniform(-7.6, 7.6), -.02, r.uniform(-2.4, 2.4), r.uniform(.8, 2), .05, r.uniform(.5, 1.2), 0xB59F6C, (0, r.uniform(0, 90), 0), r.uniform(.88, 1.1)) for _ in range(20)]
    m.b(0, 7.6, 0, .01, .01, .01, 0xB59F6C); return m
X = lambda e: D/2-D*e            # e 0..1 → ตำแหน่ง
def dust(m, x, a, n=5, k=1., seed=1, c=0xDCC79A):
    r = random.Random(seed)
    if 0 < a < 1: [m.ball(x+r.uniform(-.7, .7)+a*r.uniform(.3, 1.6), .25+a*r.uniform(.2, 1.0), r.uniform(-1, 1)*(1+a), k*(.35+.5*a)*(1-.75*a**3), c) for _ in range(n)]
T0, T1 = .16, .56                # ช่วงแดชในลูป
def old(t):     # ของเดิม: ก้มแล้วไถลไปข้างหน้า
    u = cl((t-T0)/(.72-T0)); S = key([(0, ST), (.2, P(pit=50, y=-1.0, fr=(.5, -.4), fl=(-.5, -.6), R=(1.4, 2.4, -1.0))), (.68, P(pit=50, y=-1.0, fr=(.5, -.4), fl=(-.5, -.6), R=(1.4, 2.4, -1.0))), (1, ST)], u); m = floor(); x = X(.1+.62*u); m += body(S, x); dust(m, X(.1), (t-T0)*2.2, 4); return m
def d1(t):      # 1 พุ่งเงา: ย่อ พุ่งต่ำทิ้งเงา เบรกฝุ่นตลบ
    u = cl((t-T0)/(T1-T0)); e = 1-(1-u)**2.6; m = floor()
    K = [(0, ST), (.10, P(pit=14, y=-.45, fr=(.75, 1.0), fl=(-.7, -.5), R=(1.6, 2.2, .3), L=(-1.5, 2.6, -1.0), sw=70)), (.17, P(pit=46, y=-.55, fr=(.6, 1.9), fl=(-.55, -1.2), R=(1.8, 2.7, 1.0), L=(-1.3, 2.9, -1.4), sw=120)), (.42, P(pit=42, y=-.6, fr=(.6, 1.8), fl=(-.55, -1.3), R=(1.8, 2.7, 1.0), L=(-1.3, 2.9, -1.4), sw=120)), (.56, P(pit=-14, y=-.5, fr=(.85, .9), fl=(-.8, -1.4), R=(2.0, 2.8, .2), L=(-1.8, 2.4, -.8), sw=40)), (.8, ST)]
    S = key(K, t); x = X(e)
    for i in range(1, 4):
        tt = t-.06*i
        if T0+.02 < t < T1+.12 and tt > T0: uu = cl((tt-T0)/(T1-T0)); m += body(key(K, tt), X(1-(1-uu)**2.6)+.05*i, .5+.02*i, (0xFFD24A, 0xFFA83A, 0xE07A2E, 0xB5562A)[i-1], .97, 1.)
    if .02 < u < .95: [m.bar((x+1.0, y, z), (x+2.4+3*(1-u), y, z), .07, .07, WH, 1.2) for y, z in ((3.4, -.9), (2.2, .9), (1.2, -.7), (4.2, .5))]
    m += body(S, x, 0); dust(m, X(0), (t-T0)*2.4, 7, 1.3, 2); dust(m, X(1)+.6, (t-.48)*2.6, 6, 1.1, 4); return m
def d2(t):      # 2 หมุนหลบ: หมุนตัวเฉียงรอบดาบ จบด้วยท่าพร้อมฟัน
    u = cl((t-T0)/(T1+.04-T0)); e = sm(u)*.75+u*.25; m = floor(); x = X(e*.86+.07); z = 1.5*math.sin(math.pi*e)
    K = [(0, ST), (.14, P(yaw=-34, pit=8, y=-.4, R=(1.2, 2.6, -1.3))), (.3, P(pit=16, y=.15, R=(2.1, 3.2, -.1), L=(-2.1, 3.3, 0), fr=(.35, .2), fl=(-.35, -.4), sw=-80)), (.46, P(pit=16, y=.1, R=(2.1, 3.2, -.1), L=(-2.1, 3.3, 0), fr=(.35, .2), fl=(-.35, -.4), sw=-80)), (.62, P(yaw=0, pit=10, y=-.55, fr=(.95, .8), fl=(-.9, -1.0), R=(1.6, 3.2, .4), sw=30)), (.86, ST)]
    S = dict(key(K, t)); S['yaw'] = S['yaw']+360*sm(cl((t-T0)/(.56-T0))); 
    if .05 < u < 1: a = -math.degrees(0)+S['yaw']; circ(m, x, 2.4, z, 2.9, BL, .16, 20, -a-10, -a+200*min(1, u*2)); circ(m, x, 2.9, z, 2.6, WH, .1, 16, -a, -a+150*min(1, u*2))
    m += body(S, x, z); dust(m, X(.07), (t-T0)*2.4, 5, 1, 5); dust(m, X(.93), (t-.54)*2.6, 6, 1.1, 6); return m
def d3(t):      # 3 ตีลังกา: ม้วนหน้าลอยตัว ลงแล้วลุกพร้อมสวน
    u = cl((t-T0)/(.62-T0)); e = u*.7+sm(u)*.3; m = floor(); tk = dict(R=(1.1, 1.9, -1.1), L=(-1.1, 1.9, -1.1), fr=(.45, -1.2), fl=(-.45, -1.3))
    K = [(0, ST), (.14, P(pit=18, y=-.6, R=(1.5, 2.2, .4), L=(-1.5, 2.2, .4))), (.24, P(pit=0, y=1.5, sw=-20, **tk)), (.42, P(pit=0, y=1.3, sw=-20, **tk)), (.58, P(pit=0, y=-.75, fr=(.95, .7), fl=(-.9, -.9), R=(1.7, 2.2, -.8), L=(-1.5, 1.6, -.9), sw=10)), (.84, ST)]
    S = dict(key(K, t)); S['pit'] = S['pit']+360*sm(cl((t-.17)/(.54-.17))); x = X(e)
    if .1 < u < .95: [m.bar((X(max(0, e-.05*(i+1))), 2.4+S['y']+.8*math.cos(i), .3), (X(max(0, e-.05*i)), 2.4+S['y']+.8*math.cos(i-1), .3), .3-.05*i, .1, (LG, OR, OR, CR)[i], 1.2) for i in range(4) if e > .05*(i+1)]
    m += body(S, x); dust(m, X(0), (t-T0)*2.4, 5, 1, 7); dust(m, X(1), (t-.54)*2.6, 8, 1.3, 8); return m
L = [('ตอนนี้', 'ก้มแล้วไถลไปข้างหน้า', old), ('แบบ 1 พุ่งเงา', 'พุ่งต่ำเร็วมาก ทิ้งเงาไว้ข้างหลัง', d1), ('แบบ 2 หมุนหลบ', 'หมุนตัวเฉียงออก จบด้วยท่าพร้อมฟัน', d2), ('แบบ 3 ตีลังกา', 'ม้วนลอยตัวข้ามการโจมตี แล้วลุกสวน', d3)]
def job(a):
    i, n, w, h, ss = a; t = n/N; P0 = L[i][2](t)
    import k3; box = floor(); W2, H2 = 9.0, 7.0
    P0 += [('b', V(q*W2, y, 0), V(1, 1, 1)*1e-5, np.eye(3), rgb(0)) for q in (-1, 1) for y in (-1.6, H2)]
    P0 = [p for p in P0 if abs(p[1][0]) < 9.1+p[2][0]]
    return shot(P0, w, h, -10, 13, (.84, .82, .92), ss, .99)
if __name__ == '__main__':
    from multiprocessing import Pool
    F = lambda s, b=0: ImageFont.truetype(r'C:\Windows\Fonts\%s.ttf' % ('LeelaUIb' if b else 'LeelawUI'), s)
    if 't' in sys.argv:
        J = [(i, n, 330, 190, 1) for i in range(4) for n in (2, 5, 7, 9, 12, 15, 18)]
        with Pool(8) as p: o = p.map(job, J, 1)
        I = Image.new('RGB', (330*7, 190*4)); [I.paste(im, (k % 7*330, k//7*190)) for k, im in enumerate(o)]; I.save('test_dash.png')
    else:
        w, h = 700, 380
        with Pool(8) as p: o = p.map(job, [(i, n, w, h, 1) for i in range(4) for n in range(N)], 2)
        fr = []
        for n in range(N):
            I = Image.new('RGB', (2*w+30, 2*(h+84)+30), '#3a2415'); d = ImageDraw.Draw(I)
            for i, (a, b, _) in enumerate(L): x, y = 10+i % 2*(w+10), 10+i//2*(h+94); I.paste(o[i*N+n], (x, y)); d.rectangle((x, y+h, x+w-1, y+h+83), fill='#f3ebd9' if i else '#d9cdb4'); label(d, x+16, y+h+4, a, F(34, 1), '#3a2415'); label(d, x+16, y+h+46, b, F(23), '#6b513a')
            fr.append(I)
        A = Image.new('RGB', (fr[0].width, fr[0].height*5)); [A.paste(fr[k], (0, j*fr[0].height)) for j, k in enumerate((0, 6, 9, 12, 16))]; q = A.quantize(256, 0); G = [f.quantize(palette=q, dither=0) for f in fr]; G[0].save('dash.gif', save_all=True, append_images=G[1:], duration=[int(1000/FPS)]*(N-1)+[450], loop=0); fr[9].save('dash_still.png')
