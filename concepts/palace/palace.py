"""พระราชวังหลวง: ของจริงในเกมตอนนี้ (จาก extract.py) + แบบตกแต่งใหม่ -> json ให้ ../start_warp/story_shoot.js ถ่าย
python palace.py <วัง.json> <พื้น.npz> <ออก.json> [now|new]    พิกัดเป็นสตัดจริงของแมพ (ประตูหน้าวัง -78,-406 หันลงใต้ +Z)"""
import os, sys, json
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', 'scenery'))
from misc import *
RAW, TER, OUT = sys.argv[1:4]; TC = {2: 0x7FA24E, 5: 0xA8705A, 12: 0x4FA9A6, 14: 0xB08E66, 21: 0xD8CBAA}
PALW = (-244, -910, 156, -406)
def ground(paint=None):
    d = np.load(TER); S, x0, z0 = d['S'], int(d['x0']), int(d['z0']); m = M(); r = random.Random(1); nz, nx = S.shape; S = S.copy()
    for a, b, c, e, v in paint or (): S[(b-z0)//4:(e-z0)//4, (a-x0)//4:(c-x0)//4] = v
    for j in range(nz):
        i = 0
        while i < nx:
            k = i
            while k < nx and S[j, k] == S[j, i]: k += 1
            if S[j, i] != 12: m.b(x0+(i+k)*2, -8, z0+j*4+2, (k-i)*4, 8, 4, TC[int(S[j, i])], f=.985+.03*r.random())
            i = k
    m.b(x0+nx*2, -9, z0+nz*2, nx*4, 6.4, nz*4, WATER)
    for a, b, w, d in ((-900, 0, 1800-nx*4, 9000), (900, 0, 1800-nx*4, 9000), (0, -900, nx*4, 1800-nz*4), (0, 900, nx*4, 1800-nz*4)): m.b(x0+nx*2+(a and (abs(a)/a)*(nx*2+(1800-nx*4)/2)), -4, z0+nz*2+(b and (abs(b)/b)*(nz*2+(1800-nz*4)/2)), w, 3.8, d, 0x93AE6A)
    return m
def game(skip=lambda o: False):
    m = M(); Q = np.array([[0, 1, 0], [-1, 0, 0], [0, 0, 1.]])
    for o in json.load(open(RAW)):
        if float(o['tr']) > .6 or skip(o): continue
        v = o['v']; R = np.array(v[3:]).reshape(3, 3); s = np.array(o['s']); k = {'WedgePart': 'w', 'CornerWedgePart': 'k'}.get(o['c'], 'e' if o.get('ms') else {'0': 'e', '2': 'c'}.get(o['sh'], 'b')); c = int(o['col']) & 0xFFFFFF
        if k == 'c': R, s = R@Q, s[[1, 0, 2]]
        m.append((k, np.array(v[:3]), s, R, rgb(c)))
    return m
G1, G2 = 0xE0A62E, 0xF2C44E; TILE, EDGE = 0xD2602A, 0x2F7A52; MARB, PINKS = 0xF3EEE2, 0xD9A08A; HEDGE = 0x4F8A3A
COLS = (0xF09AB8, 0xF3C030, 0xE8541E, 0xE2DACB, 0xC4312B)
IN = lambda o: PALW[0]+3 < o['v'][0] < PALW[2]-3 and PALW[1]+3 < o['v'][2] < PALW[3]-3
def gone(o):
    """ของเดิมที่เอาออก: หญ้ารกกับหินเล็ก กระถางเก่า ต้นไม้กลางลาน พระที่นั่งองค์กลาง และเจดีย์เล็กสามองค์ (สร้างใหม่ใหญ่กว่า)"""
    n = o['n']; x, y, z = o['v'][:3]
    if not IN(o): return False
    return n.startswith('Map/Nature') or 'SanphetPrasat' in n or '/Chedi' in n or '/Lantern' in n or n == 'Map/Palace/P' and y < 6 and max(o['s']) < 6 and abs(x+78) < 24 or n.startswith('Map/Labels') and z < -600
class Trees:
    """ต้นไม้ดอกแบบบล็อก (สไตล์ ก. ที่เจ้าของเลือก) ฉบับชิ้นน้อย"""
    K = dict(golden=(0x86AC42, 0xF6C62E), frangipani=(0x5E9440, 0xF6B8CC), mango=(0x4F8A3A, None), flame=(0x5E9440, 0xE8541E))
    def put(s, m, k, x, z, a=0, g=1.):
        c, f = s.K[k]; g *= .82
        with m.at(x, 0, z, a, g):
            m.cy(0, 0, 0, 7, .7, MARB); m.cy(0, .3, 0, 7.3, .2, G1); m.path([(0, .4, 0), (.7, 5, 0), (0, 9, 0)], (1.8, 1.5), 0x8A7058)
            for i, (u, y, w, R) in enumerate(((-3.6, 11.5, .8, 3.6), (3.6, 12, -.8, 3.8), (0, 12.4, 3.4, 3.4), (.2, 15, -.6, 4.2))): m.path([(.3, 6.5, 0), (u, y, w)], (1,), 0x8A7058); B.leaves(m, u, y, w, R, R*.7, c, 9, 3.3, i, fl=f, nf=9 if f else 0)
def beds(m, x, z, w, d, seed=0, y=0, C=COLS, gap=2.):
    r = random.Random(seed); m.b(x, y, z, w, .9, d, HEDGE); m.b(x, y+.1, z, w+.8, .5, d+.8, MARB); n = 0
    for i in range(max(1, int(w/gap))):
        for j in range(max(1, int(d/gap))): m.bc(x-w/2+(i+.5)*w/max(1, int(w/gap)), y+1.15, z-d/2+(j+.5)*d/max(1, int(d/gap)), 1.25, .8, 1.25, C[(int((i+j)/2)+seed) % len(C)], (0, r.uniform(0, 90), 0), r.uniform(.94, 1.08))
def hedge(m, x, z, w, d, h=2.4): m.b(x, 0, z, w, h, d, HEDGE); m.b(x, h, z, w-.4, .3, d-.4, 0x6BA64A)
def tako(m, x, z, k=1., yaw=0, a=2.6):       # ไม้ดัดไทย
    with m.at(x, 0, z, yaw, k):
        m.cy(0, 0, 0, 4.4, .6, MARB); m.cy(0, .6, 0, 3.6, 1.2, 0x2E7A80); m.cy(0, 1.7, 0, 4, .3, GOLD); m.path([(0, 1.8, 0), (.8, 4.4, 0), (-.5, 7, 0), (.2, 10, 0)], (.8, .7, .6), 0x7A5A3E)
        for u, y, d in ((a, 5, 2.9), (-a, 6.6, 2.8), (a*.85, 8.4, 2.5), (-a*.6, 9.8, 2.2), (.3, 11.2, 2.9)): m.bar((0, y-1.4, 0), (u, y-.4, 0), .35, .35, 0x7A5A3E); m.ball(u, y+.2, 0, d, 0x4C8A3A, 1, d*.7)
def singha(m, x, z, yaw=180, k=1.):     # สิงห์ทอง
    with m.at(x, 0, z, yaw, k):
        m.b(0, 0, 0, 5, 1.4, 6, MARB); m.b(0, 1.4, 0, 4.4, .5, 5.4, G1); m.b(0, 1.9, 1, 2.8, 2.6, 3, G2); m.bar((0, 2.6, 1.2), (0, 6, -.6), 2.6, 2.4, G2); m.two(.9, 1.9, -1.5, .8, 3.2, .8, G2); m.b(0, 5.4, -.9, 3, 2.7, 2.6, G2); m.b(0, 5.5, -2.4, 1.8, 1.2, .8, G1); m.b(0, 5.5, -2.85, 1.3, .3, .1, 0x8C1D18); m.two(.7, 6.9, -2.25, .5, .5, .2, MARB); m.two(.7, 7, -2.36, .25, .3, .1, 0x15100D); m.b(0, 8, -.7, 2, .9, 2, G1); m.b(0, 8.9, -.7, 1, 1.4, 1, G2); m.path([(0, 3, 2.4), (0, 5, 3.4), (0, 7.4, 2.8)], (.8, .6), G1)
def tierspire(m, y, w, n=7, h=2.6, tip=22, c=TILE, e=EDGE):
    """ยอดปราสาทซ้อนชั้น ปลายแหลมทอง"""
    for i in range(n):
        W = w*(1-i/(n+.9)); m.b(0, y, 0, W, h*.42, W, G2 if i % 2 else G1); m.b(0, y+h*.42, 0, W*.86, h*.58, W*.86, c if i % 2 == 0 else e)
        if i < n-2: [m.bar((a*W*.49, y+h*.3, b*W*.49), (a*W*.56, y+h*.95, b*W*.56), .5, .5, G2) for a in (-1, 1) for b in (-1, 1)]; [m.b(u*W*.5, y+h*.3, v*W*.5, W*.2 if v else .5, h*.75, W*.2 if u else .5, G2) for u, v in ((1, 0), (-1, 0), (0, 1), (0, -1))]
        y += h
    d = w*.2
    for i in range(5): m.cy(0, y, 0, d*(1.25-.2*i), tip*.07, (G2, G1)[i % 2]); y += tip*.07
    for i in range(4): m.cy(0, y, 0, d*(.42-.09*i), tip*.16, G2 if i % 2 else G1); y += tip*.16
    m.ball(0, y+.4, 0, 1.1, 0xFFF0B0); return y
def cols(m, P, y, h, d=1.5, c=MARB):
    for x, z in P: m.b(x, y, z, d*1.5, .9, d*1.5, G1); m.cy(x, y+.9, z, d, h-2, c); m.b(x, y+h-1.6, z, d*1.35, .6, d*1.35, G1); m.b(x, y+h-1, z, d*1.8, 1, d*1.8, G2)
def terrace(m, w, L, n, h, y=0, step=5, sw=16):
    """ฐานหินอ่อนซ้อนชั้น มีลูกแก้วทอง พนัก และบันไดสี่ทิศ"""
    for i in range(n):
        a, b = w+2*step*(n-1-i), L+2*step*(n-1-i); yy = y+i*h; m.b(0, yy, 0, a, h, b, MARB, f=.95+.02*i); m.b(0, yy+h*.3, 0, a+.5, h*.16, b+.5, G1); m.b(0, yy+h-.5, 0, a+1, .5, b+1, 0xE8DCC0)
        for q in (-1, 1):
            for e in (-1, 1): m.b(e*(a/4+sw/4), yy+h, q*(b/2-.5), a/2-sw/2, .4, .6, G1); m.b(e*(a/4+sw/4), yy+h, q*(b/2-.5), a/2-sw/2, 1.6, .35, MARB); m.b(e*(a/4+sw/4), yy+h+1.6, q*(b/2-.5), a/2-sw/2, .35, .8, G1); m.b(q*(a/2-.5), yy+h, e*(b/4+sw/4), .35, 1.6, b/2-sw/2, MARB); m.b(q*(a/2-.5), yy+h+1.6, e*(b/4+sw/4), .8, .35, b/2-sw/2, G1)
    T_ = n*h
    for yaw, half in ((0, L/2), (180, L/2), (90, w/2), (-90, w/2)):
        with m.at(0, y, 0, yaw):
            z0 = half+step*(n-1); N = int(T_/.9)
            for i in range(N): m.b(0, 0, -(half+(N-i)*(step*(n-1)+7)/N-.6), sw-3, T_*(i+1)/N, (step*(n-1)+7)/N+.15, MARB if i % 2 else 0xE6D9C2)
            m.b(0, T_*.0+.02, -(z0+9), sw-5, .1, 4, RED)
            for q in (-1, 1):       # นาคราวบันได
                m.path([(q*(sw/2-.8), T_+1, -half+1), (q*(sw/2-.8), T_*.5+1.2, -(half+z0+7)/2), (q*(sw/2-.8), 1.2, -(z0+7)), (q*(sw/2-.8), 1.6, -(z0+9.6)), (q*(sw/2-.8), 5, -(z0+10.6))], (1.5, 1.5, 1.5, 1.3), 0x2F8A62); m.b(q*(sw/2-.8), 4.6, -(z0+11), 1.7, 1.6, 2.2, G2); [m.b(q*(sw/2-.8)+j*.8, 5.6, -(z0+10.4), .7, 2.4-abs(j)*.7, .6, G2, (0, 0, -j*14)) for j in (-1, 0, 1)]
def prasat(m, x, z):       # 1 พระที่นั่งสรรเพชญปราสาท องค์ใหม่
    with m.at(x, 0, z, 180):
        terrace(m, 58, 98, 3, 4); y = 12; H_ = 17
        for w, L in ((34, 84), (56, 32)):
            m.b(0, y, 0, w-8, H_, L-14, MARB); m.b(0, y, 0, w-7, 2, L-13, 0x8C2A22); m.b(0, y+H_-1.6, 0, w-6, 1.6, L-12, G1); cols(m, [(q*(w/2-1.4), -L/2+1.6+i*(L-3.2)/(5 if L > 40 else 3)) for q in (-1, 1) for i in range(6 if L > 40 else 4)]+[(q*(w/2-1.4)*.42, e*(L/2-1.6)) for q in (-1, 1) for e in (-1, 1)], y, H_)
        for q in (-1, 1):
            for i in range(5):
                zz = -28+i*14
                if abs(zz) > 14: m.b(q*13.2, y+3, zz, .6, 8.6, 4, G2); m.b(q*13.4, y+3.6, zz, .6, 7, 2.8, 0x5A1512); m.b(q*13.4, y+11.4, zz, .6, 2.2, 2.2, G2, (45, 0, 0))
        for yaw, d in ((0, 35.2), (180, 35.2), (90, 24.2), (-90, 24.2)):
            with m.at(0, y, 0, yaw): m.b(0, 0, -d, 9, 13, .7, G2); m.b(0, .4, -d-.2, 6.4, 11, .7, 0x8C1D18); m.b(0, .4, -d-.6, .4, 11, .2, G2); [m.bc(q*1.6, 3+j*3, -d-.6, 1.2, 1.2, .2, G2, (0, 0, 45)) for q in (-1, 1) for j in range(3)]; [m.b(0, 12.6+i*1.2, -d, 9-i*2, 1.2, .9, (G1, 0x8C1D18)[i % 2]) for i in range(4)]
        m.wat(y+H_, 42, 90, 24, TILE, EDGE, 4, trim=G2, k=1.5)
        with m.at(0, 0, 0, 90): m.wat(y+H_, 40, 66, 22, TILE, EDGE, 3, trim=G2, k=1.4)
        yy = y+H_+18; m.b(0, yy-6, 0, 19, 12, 19, MARB); m.b(0, yy+4.4, 0, 20.5, 1.6, 20.5, G1)
        for a in range(4):
            with m.at(0, 0, 0, a*90): m.b(0, yy-2, -9.8, 6, 6, .5, G2); m.b(0, yy-1.6, -10, 4.4, 4.8, .5, 0x5A1512)
        return tierspire(m, yy+6, 27, 8, 3.3, 36)
def mondop(m, x, z, k=1., w=20, spire=1, y=0, c=TILE, e=EDGE):    # ศาลาจตุรมุขยอดปราสาท
    with m.at(x, y, z, 0, k):
        cols(m, [(a*w*.32, b*w*.32) for a in (-1, 1) for b in (-1, 1)]+[(a*w*.32, b*w*.62) for a in (-1, 1) for b in (-1, 1)]+[(a*w*.62, b*w*.32) for a in (-1, 1) for b in (-1, 1)], 0, 12, 1.3, 0xB3281E); m.b(0, 11.6, 0, w*.8, .8, w*1.4, G1); m.b(0, 11.6, 0, w*1.4, .8, w*.8, G1)
        for a in (0, 90):
            with m.at(0, 0, 0, a): m.wat(12.4, w*1.0, w*1.5, w*.5, c, e, 2, trim=G2, k=.9)
        if spire: tierspire(m, 12.4+w*.46, w*.66, 6, 2, 16, c, e)
def pave(m, x0, z0, x1, z1, s, c1, c2, y=.03):
    nx, nz = round((x1-x0)/s), round((z1-z0)/s); w, d = (x1-x0)/nx, (z1-z0)/nz; m.b((x0+x1)/2, y, (z0+z1)/2, x1-x0, .08, z1-z0, c1)
    [m.b(x0+(i+.5)*w, y+.06, z0+(j+.5)*d, w*.94, .06, d*.94, c2) for i in range(nx) for j in range(nz) if (i+j) % 2]
def road(m, x0, z0, x1, z1, c=0xB4553A):
    m.b((x0+x1)/2, .02, (z0+z1)/2, x1-x0, .1, z1-z0, c); v = z1-z0 > x1-x0
    for q in (-1, 1): (m.b((x0+x1)/2+q*((x1-x0)/2-.8), .05, (z0+z1)/2, 1.6, .3, z1-z0, MARB), m.b((x0+x1)/2+q*((x1-x0)/2-2.4), .05, (z0+z1)/2, .7, .16, z1-z0, G1)) if v else (m.b((x0+x1)/2, .05, (z0+z1)/2+q*((z1-z0)/2-.8), x1-x0, .3, 1.6, MARB), m.b((x0+x1)/2, .05, (z0+z1)/2+q*((z1-z0)/2-2.4), x1-x0, .16, .7, G1))
    n = int(max(x1-x0, z1-z0)/14)
    for i in range(n): a = (i+.5)/n; m.b(*((x0+x1)/2, .06, z0+(z1-z0)*a) if v else (x0+(x1-x0)*a, .06, (z0+z1)/2), 5, .14, 5, 0xE8C9A0, (0, 45, 0)); m.b(*((x0+x1)/2, .1, z0+(z1-z0)*a) if v else (x0+(x1-x0)*a, .1, (z0+z1)/2), 2.6, .14, 2.6, G1, (0, 45, 0))
def kaew(m, x0, x1, z, gates):         # 2 กำแพงแก้วกับซุ้มประตูยอด
    E_ = [x0]+[v for g, w in gates for v in (g-w, g+w)]+[x1]
    for a, b in zip(E_[::2], E_[1::2]):
        L = b-a; m.b((a+b)/2, 0, z, L, 4.6, 1.6, MARB); m.b((a+b)/2, 0, z, L, 1, 2.4, 0xE0D3BA); m.b((a+b)/2, 4.6, z, L, .5, 2.4, G1); n = max(1, round(L/12))
        for i in range(n+1): x = a+L*i/n; m.b(x, 0, z, 2.4, 6, 2.6, MARB); m.b(x, 6, z, 3, .5, 3.2, G1); m.b(x, 6.5, z, 1.8, 1.4, 1.8, MARB); m.b(x, 7.9, z, 1, 1.8, 1, G2)
        for i in range(n): x = a+L*(i+.5)/n; m.b(x, 1.6, z+.9, L/n-4, 2.2, .3, 0x2F7A62); m.bc(x, 2.7, z+1.1, 1.5, 1.5, .3, G2, (0, 0, 45))
    for g, w in gates:
        big = w > 8; k = 1.35 if big else 1
        with m.at(g, 0, z, 0, k):
            for q in (-1, 1): m.b(q*6.2, 0, 0, 3.6, 13, 5, MARB); m.b(q*6.2, 0, 0, 4.4, 1.6, 5.8, 0xE0D3BA); m.b(q*6.2, 12, 0, 4.4, 1, 5.8, G1); m.b(q*6.2, 3, 2.6, 1.6, 7, .3, 0x2F7A62); m.bc(q*6.2, 6.5, 2.8, 1.6, 1.6, .3, G2, (0, 0, 45))
            m.b(0, 13, 0, 17, 1.6, 6.4, MARB); m.b(0, 14.6, 0, 18, .7, 7.2, G1)
            for i in range(5): m.b(0, 15.3+i*2, 0, 15-i*2.7, .8, 6.4-i*1, G2 if i % 2 else G1); m.b(0, 16.1+i*2, 0, 13.4-i*2.7, 1.2, 5.4-i*.9, (TILE, EDGE)[i % 2]); [m.bar((q*(7.4-i*1.35), 15.6+i*2, 0), (q*(8.4-i*1.35), 17+i*2, 0), .5, .6, G2) for q in (-1, 1)]
            m.cy(0, 25.3, 0, 1.7, 1.4, G1); m.cy(0, 26.7, 0, 1.1, 2.4, G2); m.cy(0, 29.1, 0, .5, 3.6, G1)
def bridge(m, a, b, z, w=9):
    n = 9; L = b-a; Y = [.4+2.8*math.sin(math.pi*min(1, i/n*1.0)) if 0 else .3+2.6*math.sin(math.pi*i/n) for i in range(n+1)]
    for i in range(n):
        p, q = (a+L*i/n, Y[i], z), (a+L*(i+1)/n, Y[i+1], z); m.bar(p, q, w, .9, MARB if i % 2 else 0xE6D9C2, 1, .2)
        for e in (-1, 1): m.bar((p[0], p[1]+2.2, z+e*w/2), (q[0], q[1]+2.2, z+e*w/2), .7, .5, G1, 1, .2); m.bar((p[0], p[1]+1.2, z+e*w/2), (q[0], q[1]+1.2, z+e*w/2), .35, 1.6, MARB, 1, .1)
    for e in (-1, 1): [(m.b(x, 0, z+e*w/2, 1.8, 4.4, 1.8, MARB), m.b(x, 4.4, z+e*w/2, 1.2, 1.6, 1.2, 0xFFC458), m.b(x, 6, z+e*w/2, 2, .5, 2, G1), m.b(x, 6.5, z+e*w/2, .7, 1.1, .7, G2)) for x in (a, b)]; [m.b(a+L*u, -6, z+e*2.6, 1.6, 7.6, 1.6, 0xD8CBB0) for u in (.3, .7)]
POND = (-64, -624, 24, -528); PC = (-20, -576)
def pond(m):         # 3 สระบัวหลวงกับพระที่นั่งกลางน้ำ
    x0, z0, x1, z1 = POND; r = random.Random(6); m.b((x0+x1)/2, -8, (z0+z1)/2, x1-x0, 7, z1-z0, 0x3FA0A6)
    for a, b, c, d in ((x0-1.5, z0, x0+1.5, z1), (x1-1.5, z0, x1+1.5, z1), (x0-1.5, z0-1.5, x1+1.5, z0+1.5), (x0-1.5, z1-1.5, x1+1.5, z1+1.5)): m.b((a+c)/2, -6, (b+d)/2, c-a, 6.8, d-b, MARB); m.b((a+c)/2, .8, (b+d)/2, c-a+.6, .3, d-b+.6, 0xE8DCC0)
    for i in range(13):
        for x, z in ((x0+(x1-x0)*i/12, z0), (x0+(x1-x0)*i/12, z1)): m.b(x, 1.1, z, 1.4, 1.5, 1.4, MARB); m.b(x, 2.6, z, 1, .8, 1, G2)
    m.b(PC[0], -7, PC[1], 42, 8.4, 42, MARB); m.b(PC[0], .3, PC[1], 42.6, .4, 42.6, G1); m.b(PC[0], 1.4, PC[1], 34, 1.4, 34, MARB); m.b(PC[0], 2, PC[1], 34.5, .3, 34.5, G1); mondop(m, *PC, 1.12, 20, 1, 2.8); m.b(PC[0], 2.8, PC[1], 7, .8, 7, G1); m.b(PC[0], 3.6, PC[1], 5, .8, 5, RED); m.b(PC[0], 4.4, PC[1]-2, 4, 4.4, .6, G2)
    for a in (-1, 1):
        for b in (-1, 1): tako(m, PC[0]+a*18, PC[1]+b*18, .8, 45)
    bridge(m, x0-3, PC[0]-20, PC[1], 9); bridge(m, PC[0]+20, x1+3, PC[1], 9)
    for i in range(80):
        x, z = r.uniform(x0+4, x1-4), r.uniform(z0+4, z1-4)
        if abs(x-PC[0]) < 25 and abs(z-PC[1]) < 25 or abs(z-PC[1]) < 8: continue
        padl(m, x, z, r.uniform(2, 3.8), -.98)
        if i % 3 == 0: lotus(m, x, z, r.uniform(1.8, 3.2), 1.5, (PINK, 0xFFF0F4, 0xE86AA0)[i % 9//3], -1)
    for x, z in ((-52, -540), (-50, -612), (10, -540), (12, -610)):    # น้ำพุ
        m.cy(x, -2, z, 6, 2, MARB); m.cy(x, 0, z, 6.6, .4, G1); m.cy(x, .4, z, 1.2, 3, MARB); m.cy(x, 3.4, z, 3.4, .5, G1); m.rod((x, 3.8, z), (x, 9, z), .6, 0xD8F4F4); [m.path([(x, 8.6, z), (x+u*1.6, 8.8, z+w*1.6), (x+u*2.8, 5, z+w*2.8), (x+u*3.3, 0, z+w*3.3)], (.34, .3, .26), 0xCDEFF0) for u, w in (ang(i, 8) for i in range(8))]
def goldpot(m, x, z, k=1., c=PINK, s=0): m.b(x, 0, z, 3*k, .8*k, 3*k, MARB); m.pot(x, z, 1.3*k, .8*k, (0x2E7A80, 0x2D3F8B, 0x8C2A22)[s % 3]); m.ball(x, 4.5*k, z, 3.6*k, 0x4C8A3A, 1, 2.8*k); [m.bc(x+math.cos(i*2.4)*1.75*k*q, (4.5+1.38*math.sqrt(1-q*q))*k, z+math.sin(i*2.4)*1.75*k*q, .5*k, .4*k, .5*k, c, (0, 40*i, 0)) for i in range(18) for q in (min(.98, .2+.05*i),)]
def fall(m, x, z, k=1.):         # 4 เขามอน้ำตก
    r = random.Random(12)
    with m.at(x, 0, z, 0, k):
        for i in range(64): a = i*2.4; t = i/64; R_ = 21*(1-t)**.8; h = 4+22*t; m.b(math.cos(a)*R_, -1, math.sin(a)*R_*.62-4, r.uniform(7, 11), h*r.uniform(.8, 1.08), r.uniform(6, 9), (0x9A9284, 0x8A8274, 0xA8A090)[i % 3], (r.uniform(-7, 7), r.uniform(0, 90), r.uniform(-7, 7)), r.uniform(.92, 1.08))
        for y, z_, w in ((20, 6, 5), (13, 10, 6.4), (6, 14, 7.6)): m.b(0, y-6.4, z_, w, 7, 1, 0xBFE8EC); m.b(0, y+.4, z_-2, w, .5, 4.6, 0x8FD4DA); [m.b(-w/2+(j+.5)*w/4, y-6.4, z_+.55, .5, 7, .2, 0xF0FBFB) for j in range(4)]; m.b(-w/2-1.6, y-7, z_, 3.6, 9, 4, 0x8A8274, (0, 20, 0)); m.b(w/2+1.6, y-7, z_, 3.6, 9, 4, 0x9A9284, (0, -20, 0))
        m.cy(0, -2, 22, 26, 2.4, 0x6FC4C8); [m.b(u*13.4, 0, 22+w*13.4, 3.6, 1.6, 3, (0x9A9284, 0xA8A090)[i % 2], (0, 30*i, 0)) for i, (u, w) in enumerate(ang(i, 18) for i in range(18)) if w > -.75]; [small.smoke(m, x_, .8, 15.6, 2, 0xF2FCFC) for x_ in (-2, 0, 2)]
        for i in range(26): a, q = r.uniform(0, 6.28), r.uniform(4, 19); m.ball(math.cos(a)*q, 26*(1-(q/21))**1.05+5.6, math.sin(a)*q*.6-4, r.uniform(3, 5.6), (0x4C8A3A, 0x6BA64A, 0x3F7A34)[i % 3])
        [padl(m, x_, z_, 2.4, .42) for x_, z_ in ((-7, 24), (6, 27), (-4, 31), (9, 20))]; lotus(m, -7, 24, 2, 1.2, y=.4); lotus(m, 6, 27, 2.4, 1.3, y=.4)
        mondop(m, -13, -6, .36, 20, 1, 15.5)
def deer(m, x, z, yaw=0, k=1.):
    with m.at(x, 0, z, yaw, k): c = 0xB5743C; m.b(0, 2.2, 0, 1.4, 1.5, 3.2, c); [m.b(a*.5, 0, b, .4, 2.3, .4, c, f=.9) for a in (-1, 1) for b in (-1.2, 1.2)]; m.bar((0, 3.4, -1.3), (0, 5.2, -2.2), .7, .7, c); m.b(0, 4.9, -2.8, .8, .8, 1.5, c, f=1.08); m.two(.5, 5.6, -2.3, .5, .4, .2, c); [m.b((i % 2-.5)*1.42, 2.9+.3*(i % 3), -.9+i*.4, .06, .22, .22, 0xF1EBDC) for i in range(6)]; m.two(.3, 5.7, -2.5, .16, 1.6, .16, 0x5A4030, (0, 0, -16))
def peacock(m, x, z, yaw=0, k=1.):
    with m.at(x, 0, z, yaw, k):
        m.b(0, 1, 0, 1, 1.1, 1.8, 0x1F5FA8); m.path([(0, 1.8, -.7), (0, 3.2, -1.1)], (.5,), 0x1F5FA8); m.b(0, 3.1, -1.2, .6, .6, .7, 0x1F5FA8); m.b(0, 3.7, -1.1, .1, .6, .4, 0x2FA08A); m.b(0, 3.2, -1.7, .2, .2, .4, G1); m.two(.25, 0, 0, .14, 1, .14, 0x4A3A2A)
        for i in range(11): a = math.radians(-75+15*i); m.bar((0, 1.6, .8), (4.2*math.sin(a), 1.6+4.2*math.cos(a), 1.6), .75, .12, 0x2F8A5A, .9+.12*(i % 2)); m.bc(3.9*math.sin(a), 1.6+3.9*math.cos(a), 1.4, .7, .7, .1, 0x2AA0C8, (0, 0, 45)); m.bc(3.9*math.sin(a), 1.6+3.9*math.cos(a), 1.32, .34, .34, .1, G2, (0, 0, 45))
def fountain(m, x, z, k=1.):
    with m.at(x, 0, z, 0, k):
        [m.bar((u*11, .9, w*11), (u2*11, .9, w2*11), 1.6, 1.9, MARB, .96+.05*(i % 2), .3) or m.bar((u*11, 1.95, w*11), (u2*11, 1.95, w2*11), 2.1, .35, G1, 1, .4) for i in range(16) for (u, w), (u2, w2) in ((ang(i, 16), ang(i+1, 16)),)]; m.cy(0, 0, 0, 21, 1.1, 0x6FC4C8); m.cy(0, 0, 0, 5, 3, MARB); m.cy(0, 3, 0, 9.6, .8, G1); m.cy(0, 3.7, 0, 8.8, .2, 0x8FD4DA); m.cy(0, 3.8, 0, 2.4, 3.4, MARB); m.cy(0, 7.2, 0, 5.4, .6, G1); m.cy(0, 7.8, 0, 1.2, 2, G2); m.rod((0, 9.8, 0), (0, 14, 0), .7, 0xD8F4F4)
        for i in range(10): u, w = ang(i, 10); m.path([(0, 13.4, 0), (u*1.6, 13.6, w*1.6), (u*2.9, 10.4, w*2.9), (u*3.4, 7.8, w*3.4)], (.3, .3, .3), 0xD8F4F4); m.path([(u*4.4, 3.8, w*4.4), (u*6, 4.6, w*6), (u*7.4, 1, w*7.4)], (.4, .4), 0xCDEFF0)
def salaoct(m, x, z, k=1.):         # ศาลาแปดเหลี่ยม
    with m.at(x, 0, z, 0, k):
        m.cy(0, 0, 0, 20, 1.2, MARB); m.cy(0, 1.2, 0, 18, .8, MARB); m.cy(0, 1, 0, 20.4, .25, G1); cols(m, [(7*u, 7*w) for u, w in (ang(i, 8, .5) for i in range(8))], 2, 10, 1, 0xB3281E); y = 12
        for d, h, c in ((20, .7, G1), (18.6, 1.4, EDGE), (15.8, 1.4, TILE), (13, .6, G1), (11.8, 1.6, EDGE), (9, 1.6, TILE), (6.2, .6, G1), (5, 1.8, TILE), (3, 1.6, G1), (1.8, 1.8, G2), (1, 3, G1)): m.cy(0, y, 0, d, h, c); y += h
        [m.bar((u*9.8, 12.4, w*9.8), (u*11.2, 14, w*11.2), .5, .5, G2) for u, w in (ang(i, 8, .5) for i in range(8))]; m.cy(0, 2, 0, 4.4, 1.4, 0xB3281E); m.cy(0, 3.4, 0, 5, .3, G1)
def stable(m, x, z, yaw=0):         # 6 โรงช้างเผือก
    with m.at(x, 0, z, yaw):
        m.b(0, 0, 0, 84, 1, 26, MARB); m.b(0, .4, 0, 84.6, .3, 26.6, G1); cols(m, [(-39+i*15.6, q*11) for i in range(6) for q in (-1, 1)], 1, 19, 1.7, 0xB3281E); m.b(0, 1, 11.6, 80, 9, .8, 0x9A3A22); [m.b(-31.2+i*15.6, 4, 11, 8, 3.4, .5, G1) for i in range(5)]; m.b(0, 19.6, 0, 84, 1, 27, G1)
        with m.at(0, 0, 0, 90): m.wat(20.6, 34, 88, 15, TILE, EDGE, 3, trim=G2, k=1.2, step=.12)
        for i, f in enumerate((beasts.e3, None, beasts.e6)):
            with m.at(-23.4+i*23.4, 1, 0, 0, .86):
                q = f() if f else beasts.ele(0xEFE4DA, 0xE7B9B0, nail=GOLD, tusk=1.1)
                if not f: beasts.ecloth(q, 0x8C1D18, GOLD, 6.6, 5); beasts.front(q, GOLD, RED); beasts.necklace(q, RED)
                for k, c, s, R, col in q: m.p(k, c, s, 0, R); m[-1] = m[-1][:4]+(col,)
        [guard(m, a, -17, 30*q, 1.05) for q, a in ((-1, -36), (1, 36))]; [m.cy(a, 0, -15, 4, 1.4, 0xC09A58) or m.ball(a, 1.8, -15, 3, 0x7FB04A, 1, 2) for a in (-12, 12)]
SOLD = lambda i: dict(c=0x8C1D18, top=0xB3281E, vest=G1, band=G1, mouth='smile')
SPEAR = dict(w='spear', rh=(1.5, 1.3, -.3), wv=(0, 1, 0))
def guard(m, x, z, yaw=180, k=1.1, i=0):
    act(m, x, .1, z, yaw, k, **SPEAR, **SOLD(i)); m.cy(x, .1+6*k, z, 1.75*k, .45*k, G1); m.cy(x, .1+6.4*k, z, 1.35*k, .6*k, RED); m.cy(x, .1+7*k, z, .8*k, .5*k, G1); m.cy(x, .1+7.4*k, z, .3*k, .9*k, G2)
def banner(m, x, z, c, h=19, q=1):       # เสาตุงแดงทอง
    m.b(x, 0, z, 2.8, 1.4, 2.8, MARB); m.rod((x, 0, z), (x, h, z), .6, 0xB3281E); m.ball(x, h+.5, z, 1.4, G2); m.rod((x-.4*q, h-1, z), (x+3.6*q, h-1, z), .3, G1)
    for i in range(6): m.b(x+2.2*q, h-3.2-i*1.9, z+.08*(i % 2), 2.4, 1.85, .16, c if i % 2 == 0 else G2)
    m.b(x+2.2*q, h-14, z, 1, 1.4, .16, c)
def flagp(m, x, z, c, h=20): m.b(x, 0, z, 3, 1.2, 3, MARB); m.rod((x, 1.2, z), (x, h, z), .5, G1); m.ball(x, h+.4, z, 1.1, G2); [m.b(x+.9+i*1.7, h-6.4+.25*(i % 2), z+.14*(i % 2), 1.75, 5.4-i*.5, .16, c if i % 3 != 1 else G2) for i in range(5)]
def parade(m):         # 7 ลานสวนสนาม
    pave(m, -48, -518, 34, -424, 9.4, 0xE2CFA8, 0xC98A68)
    for i in range(5):
        for j in range(3): guard(m, -26+i*10, -506+j*13, 180, 1.1, i)
    act(m, -6, .1, -458, 0, 1.15, w='sword', rh=(1.4, 3, -.6), wv=(.1, 1, 0), c=0x2D3F8B, top=0xF1EBDC, vest=G1, band=G1, hat=G1, mouth='smile'); [flagp(m, x, z, c) for x, z, c in ((-46, -520, RED), (32, -520, 0x2D3F8B), (-46, -428, 0x2D7B5E), (32, -428, RED))]; place(m, B.p13, 22, -442, 90, .95)
def corner(m, x, z):         # 8 ป้อมมุมวัง
    with m.at(x, 0, z):
        m.cy(0, -2, 0, 30, 5, 0xE0D3BA); m.cy(0, 3, 0, 26, 19, MARB); m.cy(0, 21, 0, 29, 1.4, G1); [m.b(u*13.2, 22.4, w*13.2, 3, 3.6, 1.6, MARB, (0, 90-math.degrees(math.atan2(w, u)), 0)) for u, w in (ang(i, 14) for i in range(14))]; [m.b(u*13, 9, w*13, 2, 4.6, 1, 0x5A1512, (0, 90-math.degrees(math.atan2(w, u)), 0)) for u, w in (ang(i, 8) for i in range(8))]; m.cy(0, 22, 0, 15, 9, MARB); [m.b(u*7.4, 24, w*7.4, 2.6, 5, .8, 0x5A1512, (0, 90-math.degrees(math.atan2(w, u)), 0)) for u, w in (ang(i, 6) for i in range(6))]; y = 31
        for d, h, c in ((21, .8, G1), (19, 2.2, EDGE), (15.4, 2.4, TILE), (12, .7, G1), (10.6, 2.6, EDGE), (7, 2.6, TILE), (4, .7, G1), (3, 2.6, G2), (1.6, 3, G1), (.8, 4, G2)): m.cy(0, y, 0, d, h, c); y += h
def ladies(m, P):
    for i, (x, z, a) in enumerate(P): act(m, x, 0, z, a, 1, **RUN(i), c=(0xC4312B, 0x2D7B5E, 0x7A3A8A, 0xE8912E)[i % 4], top=(0xF6C8D4, 0xF3E3A0, 0xBFE0E0, 0xF1EBDC)[i % 4], band=G1, mouth='smile'); i % 2 == 0 and (m.rod((x+1.6, 0, z), (x+1.6, 7.6, z), .16, G1), [m.cy(x+1.6, 7+j*.4, z, 6-j*1.6, .42, (PINK, G1)[j % 2]) for j in range(4)])
def chedis(m):         # 9 เจดีย์ทองสามองค์
    m.b(-38, 0, -868, 160, 2, 44, MARB); m.b(-38, 1, -868, 161, .4, 45, G1); m.b(-38, 2, -868, 150, 1.6, 36, 0xE8DCC0)
    for x, k in ((-88, 1.0), (-38, 1.25), (12, 1.0)): chedi(m, x, -868, k, G2, G1, 3.6)
def lamp2(m, x, z, k=1.25): lolamp(m, x, z, 5.4, k)
def new():
    m = ground(((*POND, 12), (-232, -644, -104, -580, 2), (-236, -480, -100, -412, 21), (24, -616, 28, -536, 21))); m.extend(game(gone)); n0 = len(m); T_ = Trees(); r = random.Random(3)
    prasat(m, -38, -752); chedis(m); kaew(m, -236, 148, -664, ((-172, 8), (-38, 11), (92, 8))); pond(m); fall(m, -176, -862, 1.05); stable(m, -168, -434, 0); parade(m)
    [corner(m, x, z) for x, z in ((-240, -906), (152, -906), (-240, -410), (152, -410))]
    road(m, -90, -634, -66, -404); road(m, 27, -588, 152, -564); road(m, -236, -656, 148, -634); [road(m, a-9, -696, a+9, -656) for a in (-172, 92)]; m.b(-38, .05, -672, 16, .12, 50, RED); [m.b(-38+q*7.4, .07, -672, .8, .14, 50, G2) for q in (-1, 1)]; pave(m, -96, -690, 20, -667, 7.7, MARB, PINKS)
    m.b(-38, .2, -676, 14, .1, 26, RED)
    for i in range(8):         # แนวถนนราชดำเนิน
        z = -424-i*28
        if z > -632: lamp2(m, -94, z); lamp2(m, -62.5, z) if -520 < z < -430 else None; beds(m, -96.5, z-14, 5, 20, i) if z > -600 else None
    [beds(m, -58, z, 5, 18, i) for i, z in enumerate((-466, -494))]
    for q in (-1, 1): yak(m, -38+q*22, -650, 180, 0x2E7A5A if q < 0 else 0xB04A3A, 1.7); [singha(m, g+q*13, -654, 180, 1.3) for g in (-172, 92)]; [chat(m, -38+q*(30+j*9), -680, 9, 5, (GOLD, WHITE)[j % 2]) for j in range(3)]; [goldpot(m, -38+q*(14+0*j), -692+j*8, 1, COLS[j], j) for j in range(2)]
    [guard(m, -38+q*12, -638) for q in (-1, 1)]; [guard(m, -78+q*9, -414) for q in (-1, 1)]
    for z in (-452, -520, -600): [banner(m, x, z, c, 19, q) for x, q, c in ((-100, 1, RED), (-55.5, -1, 0x2D3F8B))] if z > -524 else banner(m, -100, z, 0x2D7B5E)
    fountain(m, -168, -612, 1.15)         # 5 สวนน้ำพุตะวันตก
    for a in (-1, 1):
        for b in (-1, 1): beds(m, -168+a*38, -612+b*17, 26, 14, 2+a+b); tako(m, -168+a*56, -612+b*20, 1.1, 20); hedge(m, -168+a*38, -612+b*27, 34, 2); goldpot(m, -168+a*18, -612+b*20, 1, COLS[1+a+b], a+b)
        singha(m, -168+a*20, -612, a*-90, .9)
    [peacock(m, *q) for q in ((-146, -590, 150, 1.2), (-196, -588, 200, 1.2))]
    salaoct(m, 92, -852, 1.25)         # 10 สวนดอกไม้กับศาลาแปดเหลี่ยม
    for a in (-1, 1):
        for b in (-1, 1): beds(m, 92+a*33, -852+b*27, 24, 18, 3+a+2*b); tako(m, 92+a*17, -852+b*17, 1, 45); hedge(m, 92+a*33, -852+b*39, 28, 2)
        place(m, B.p15, 92, -852+a*32, 0 if a > 0 else 180, 1.2); goldpot(m, 92+a*24, -852, 1.2, COLS[a], a)
    for i in range(4): beds(m, 50+i*24, -604, 16, 12, i); beds(m, 50+i*24, -548, 16, 12, i+2); lamp2(m, 62+i*24, -594); lamp2(m, 62+i*24, -558)
    [tako(m, 62+i*24, -606, 1, 0) for i in range(3)]; [tako(m, 62+i*24, -546, 1, 0) for i in range(3)]; [deer(m, *q) for q in ((-214, -822, 60), (-206, -812, 140), (-132, -816, -50))]
    [T_.put(m, k, x, z, 25*x, g) for k, x, z, g in (('frangipani', -210, -876, 1.4), ('golden', -138, -884, 1.6), ('frangipani', -136, -846, 1.3), ('mango', -218, -846, 1.2))]; [beds(m, x, z, 14, 7, i) for i, (x, z) in enumerate(((-218, -806), (-150, -806), (-128, -806)))]; [tako(m, x, -808, 1, 30) for x in (-204, -163)]
    [m.b(-184+2.4*math.sin(i*1.1), .02, -802-i*4.4, 3.4, .3, 2.8, 0xCFC6B4, (0, 25*i, 0)) for i in range(5)]; [m.ball(-176+30*u, .9, -850+27*w, 3+(i % 3), HEDGE, .9+.1*(i % 3), 2.6) for i, (u, w) in enumerate(ang(i, 26) for i in range(26)) if w < .35]; peacock(m, 60, -822, 190, 1.2)
    for i in range(9): z = -878+i*52; [T_.put(m, ('golden', 'frangipani', 'mango')[(i+j) % 3], x, z, 40*i, 1.5) for j, x in enumerate((-230, 143)) if not (x > 0 and abs(z+576) < 24) and not (x < 0 and z > -470) and abs(z+660) > 20 and abs(z+906) > 24]
    for i, x in enumerate((-100, -62, -14, 34)): T_.put(m, 'frangipani', x, -900, 50*i, 1.5)
    for i, (k, x, z) in enumerate((('frangipani', -112, -760), ('golden', -112, -706), ('frangipani', 36, -760), ('golden', 36, -706), ('golden', -236, -700), ('flame', 52, -536), ('golden', 124, -536), ('mango', 124, -616))): T_.put(m, k, x, z, 30*i, 1.45)
    [hedge(m, x, -780, 3, 200) for x in (-222,) if 0]; ladies(m, ((-70, -590, 200), (-84, -566, 170), (60, -578, 90), (84, -572, -90), (-128, -646, 90), (40, -646, -90), (-84, -490, 180), (-60, -648, 60))); [goldpot(m, x, -630, 1.1, COLS[i % 5], i) for i, x in enumerate(range(-210, 140, 24)) if not -100 < x < -52 and not 0]
    print('ของใหม่ในวัง', len(m)-n0, 'ชิ้น  ของเดิมที่เอาออก', sum(gone(o) for o in json.load(open(RAW)))); return m
DAY = dict(fx=[], pts=[], sun=[230, 330, 260], sc=0xFFEBC8, si=3.4, amb=[0xDCE8FF, 0x8A7A5A, 1.6], fog=[0xDCE8EE, 700, 2200], sky=[0x4FA0E0, 0xE4ECEE], roll=0, shz=330)
NIGHT = dict(DAY, sun=[-160, 260, 200], sc=0x8AA0E0, si=1.1, amb=[0x5A6AA8, 0x3A2A2A, 1.5], fog=[0x3A3A62, 260, 1100], sky=[0x0E1430, 0x6A4A6E], stars=1)
TOP = dict(cam=[-44, 430, -262], at=[-44, 0, -634], fov=49)
VIEW = [TOP, dict(cam=[-79, 13, -433], at=[-60, 27, -660], fov=62), dict(cam=[27, 15, -521], at=[-30, 36, -690], fov=68), dict(cam=[14, 34, -632], at=[-42, 48, -752], fov=70), dict(cam=[-146, 17, -790], at=[-178, 13, -862], fov=66), dict(cam=[-108, 20, -566], at=[-180, 5, -624], fov=62), dict(cam=[-143, 11, -476], at=[-172, 12, -434], fov=74, fill=[0xFFF0D8, .9, [-90, 70, -620]]), dict(cam=[44, 17, -446], at=[-20, 7, -492], fov=66), dict(cam=[36, 26, -790], at=[100, 8, -864], fov=64)]
if __name__ == '__main__':
    a = ground(); a.extend(game()); b = new(); print('รวม', len(a), len(b)); L = [(a, {**DAY, **TOP})]+[(b, {**DAY, **c}) for c in VIEW]
    n = M(); n.extend(b); r = random.Random(9); [sky(n, r.uniform(-240, 160), r.uniform(50, 170), r.uniform(-900, -540), r.uniform(1.6, 3)) for _ in range(60)]
    PL = [[x, y, z, 0xFFB050, p, d] for x, y, z, p, d in ((-20, 12, -576, 900, 60), (-38, 24, -690, 1800, 90), (-38, 66, -700, 700, 90), (-38, 16, -640, 900, 60), (-66, 10, -520, 700, 50), (-94, 10, -560, 500, 50), (60, 14, -590, 260, 50), (-120, 20, -680, 900, 70), (50, 20, -680, 900, 70))]
    L.append((n, {**NIGHT, 'cam': [28, 14, -521], 'at': [-30, 40, -690], 'fov': 70, 'pl': PL})); dump(L, OUT)
