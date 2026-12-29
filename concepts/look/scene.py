"""ฉากริมน้ำกรุงศรีฯ มุมมองตอนเล่น ใช้เทียบแสง ท้องฟ้า พื้น หญ้า น้ำ (ภาพเท่านั้น ยังไม่อยู่ในเกม)"""
import os, sys
D = os.path.dirname(os.path.abspath(__file__)); [sys.path.insert(0, os.path.join(D, '..', p)) for p in ('horse_models', 'elephant_buffalo', 'npcs', 'war_gate', 'class_yant', 'world_models')]
from fx import *
import k3, temples, houses, boats, cities
from scipy.ndimage import map_coordinates, gaussian_filter
WY = -1.8       # ระดับน้ำ
def shore(x): return 7+4*np.sin(x*.045+.6)+1.6*np.sin(x*.13)          # ขอบฝั่งใกล้
def far(x): return 66+5*np.sin(x*.03+2)+1.5*np.sin(x*.11)             # ขอบฝั่งไกล
def pathx(z): return 1.5+4.5*np.sin(z*.07+.5)                          # ทางเดิน
def leaf(m, x, z, k=1., c=0x5C8F43, seed=0, y=0):
    r = random.Random(seed*7+int(x*3+z*5))
    with m.at(x, y, z, r.uniform(0, 360), k):
        m.path([(0, -.5, 0), (.4, 4, .1), (.1, 7.6, .3)], (1.5, 1.1, .8), WOOD, rod=True); [m.rod((.2, 5, 0), (3*math.cos(a), 8, 3*math.sin(a)), .55, WOOD) for a in (0, 2.1, 4.2)]
        for i in range(15): a = r.uniform(0, 6.28); d = r.uniform(0, 4.6); h = 8.2+r.uniform(-1, 4.4)*(1-d/7); m.ball(d*math.cos(a), h, d*math.sin(a), r.uniform(3.4, 5.4), c, r.uniform(.84, 1.14), r.uniform(2.6, 3.8))
def build():
    m = M()
    # ฝั่งไกล: กำแพงเมือง วัด วัง เรือน
    m.wall((-150, 84), (-9, 84), 8, 2.6); m.wall((9, 84), (150, 84), 8, 2.6); cities.gatehouse(m, 0, 84, 0, 1.5); [cities.tower(m, x, 84, 1.25) for x in (-120, -78, -38, 38, 78, 120)]
    put(m, temples.w2, 40, 124, .72, 90, 0, 2); put(m, temples.w3, -44, 138, .8, 20, 0, 2); put(m, temples.w1, 2, 126, .62, 0, 0, 2); cities.hall(m, 80, 118, 60, .8); cities.hall(m, -88, 122, -50, .8)
    for i, x in enumerate((-104, -90, -64, -50, 54, 66, 92, 106)): cities.hut(m, x, 73+(i % 3), 180*(i % 2), 1.05, r=(CLAY, THATCH, 0x9C4A34)[i % 3])
    r = random.Random(4)
    for i in range(30): x = r.uniform(-150, 150); z = r.uniform(72, 80) if i % 2 else r.uniform(92, 112); leaf(m, x, z, r.uniform(.7, 1.25), 0x5C8F43, i) if abs(x) > 14 else None
    [m.palm(x, z, 1.25) for x, z in ((-28, 72), (24, 73), (34, 71), (-72, 72), (76, 73), (-118, 74), (118, 75))]
    for i in range(16): x = -330+i*44; m.p('e', (x, -6, 330+40*math.sin(i*2.1)), (120+30*math.sin(i*3), 70+34*math.sin(i*1.7+1), 60), 0x6C8A68)
    cities.boat(m, 1, 26, 40, .62, 80); cities.boat(m, 4, -6, 50, .55, 94); cities.boat(m, 0, -34, 30, .62, 70); cities.boat(m, 6, -66, 54, .7, 85)
    for t in m: t[1][1] += 0
    # ฝั่งใกล้: เรือน ท่าน้ำ ม้า คน
    cities.hut(m, -33, 1, 30, 1.3, W=9, L=12); m.b(-26.5, 0, -7, 2.4, 1.9, 2.4, 0x8A5A34, (0, 20, 0)); m.pot(-23.4, -8.4, 1.1); m.pot(-29, -9.4, .9, 0, 0x8E4A2E); m.b(1, -.5, 11, 5, .5, 16, TEAK); [m.b(1+q*2.2, -4, 5+i*4.4, .6, 5, .6, WOOD) for q in (-1, 1) for i in range(4)]; [m.b(1, 0, 3.4+i*1.0, 5, .1, .08, DARK) for i in range(16)]
    leaf(m, 27, -4, 1.35, 0x5C8F43, 3); leaf(m, 40, 3, 1.1, 0x5C8F43, 5); m.palm(20, 4, 1.1); m.palm(-17, 6, 1.05)
    for q, z in ((1, -6), (-1, 1)):      # เสาโคมข้างทาง
        x = float(pathx(z))+q*5; m.b(x, 0, z, .5, 6.4, .5, WOOD); m.b(x-q*.8, 6.1, z, 2, .35, .35, WOOD); m.b(x-q*1.5, 4.5, z, .95, 1.3, .95, 0xFFC46A, f=1.0); m.b(x-q*1.5, 5.8, z, 1.3, .3, 1.3, DARK)
    for x, z, s in ((12, -14, 1.2), (14.2, -12.6, .8), (-11, -16, .9), (22, -17, 1.3)): m.ball(x, .2*s, z, 2.4*s, 0x9A958A, 1, 1.6*s)
    n0 = len(m); from beasts import b1 as buf
    with m.at(15.5, .3, 1, 60, .8):
        for k, c, s, R, col in buf(): m.p(k, c, s, 0, R); m[-1] = m[-1][:4]+(col,)
    p, H = body_(SK, ('chong', 0x7A1F1C, GOLD), 0x24405F, (1.5, 2.1, -.3), (-1.5, 2.1, .1), None, 1., fr=(.7, -.6), fl=(-.7, .6), hair='tail', sashc=GOLD); sl = M(); sl += p; add(m, p, -.4, -16, 176, .95)
    with m.at(-.4, 0, -16, 176, .95): m.bar((1.0, 4.4, .75), (-1.1, 1.7, .85), .34, .22, DARK); m.bar((1.0, 4.4, .75), (1.55, 5.2, .72), .22, .22, GOLD)
    return m
def praster(P, eye, R, fl, W, H):
    """วาดแบบมีระยะใกล้ไกล คืนระยะ แนวผิว หมายเลขชิ้น"""
    T = np.full((H, W), 1e9, np.float32); I = np.full((H, W), -1, np.int32); N = np.zeros((H, W, 3), np.float32); r, u, f = R; gx = (np.arange(W)+.5-W/2)/fl; gy = (H/2-np.arange(H)-.5)/fl
    S = np.array([[a, b, c] for a in (-.5, .5) for b in (-.5, .5) for c in (-.5, .5)])
    for i, (k, c, s, Q, _) in enumerate(P):
        C = c+(S*s)@Q.T-eye; z = C@f
        if z.max() < .5: continue
        if z.min() < .3: x0, x1, y0, y1 = 0, W, 0, H
        else: a = C@r/z*fl+W/2; b = H/2-C@u/z*fl; x0, x1, y0, y1 = max(0, int(a.min())), min(W, int(a.max())+2), max(0, int(b.min())), min(H, int(b.max())+2)
        if x1 <= x0 or y1 <= y0: continue
        h = s/2; X, Y = np.meshgrid(gx[x0:x1], gy[y0:y1]); d = (f+X[..., None]*r+Y[..., None]*u)@Q/h; d = np.where(np.abs(d) < 1e-9, 1e-9, d); o = (eye-c)@Q/h
        with np.errstate(all='ignore'):
            if k in 'bw':
                p, q = (-1-o)/d, (1-o)/d; lo = np.minimum(p, q); hi = np.maximum(p, q).min(-1); t = lo.max(-1); w = lo.argmax(-1); nn = np.zeros(d.shape); np.put_along_axis(nn, w[..., None], -np.sign(np.take_along_axis(d, w[..., None], -1)), -1)
                if k == 'w': mm = d[..., 1]-d[..., 2]; v = (o[2]-o[1])/np.where(np.abs(mm) < 1e-9, 1e-9, mm); g = (mm < 0) & (v > t); t = np.where(g, v, t); nn[g] = V(0, 1, -1); hi = np.where(mm >= 0, np.minimum(hi, v), hi)
                ok = (t <= hi) & (t > .3)
            else:
                m = V(1, 1, 1) if k == 'e' else V(1, 0, 1); A = (d*d*m).sum(-1); B = (d*o*m).sum(-1); q = B*B-A*((o*o*m).sum()-1); ok = q >= 0; t = (-B-np.sqrt(np.maximum(q, 0)))/A; nn = (o+t[..., None]*d)*m
                if k == 'c': side = ok & (np.abs(o[1]+t*d[..., 1]) <= 1); t2 = (-np.sign(d[..., 1])-o[1])/d[..., 1]; pp = o+t2[..., None]*d; cap = (pp[..., 0]**2+pp[..., 2]**2 <= 1) & ~side; t = np.where(cap, t2, t); nn[cap] = 0; nn[..., 1] = np.where(cap, -np.sign(d[..., 1]), nn[..., 1]); ok = side | cap
                ok &= t > .3
        Z = T[y0:y1, x0:x1]; g = ok & (t < Z); Z[g] = t[g]; I[y0:y1, x0:x1][g] = i; v = nn[g]/h@Q.T; N[y0:y1, x0:x1][g] = v/np.maximum(np.linalg.norm(v, axis=-1, keepdims=True), 1e-9)
    return T, N, I
EYE = V(3, 10.5, -43); AIM = V(0, 6.2, 60)
def cam(eye=EYE, aim=AIM): f = aim-eye; f = f/np.linalg.norm(f); r = np.cross(f, [0, 1, 0]); r /= np.linalg.norm(r); return r, np.cross(r, f), f
def dirs(R, fl, W, H): X, Y = np.meshgrid((np.arange(W)+.5-W/2)/fl, (H/2-np.arange(H)-.5)/fl); return (R[2]+X[..., None]*R[0]+Y[..., None]*R[1]).astype(np.float32)
if __name__ == '__main__':
    import time; t = time.time(); P = build(); print(len(P), 'ชิ้น', round(time.time()-t, 1)); W, H = 960, 540; T, N, I = praster(P, EYE, cam(), W*.82, W, H); print(round(time.time()-t, 1), 's')
    C = np.array([q[4] for q in P]+[V(130, 170, 210)])[I]; L = .55+.45*np.clip(N@V(.4, .7, -.5), 0, 1); Image.fromarray(np.clip(C*np.where(I < 0, 1, L)[..., None], 0, 255).astype(np.uint8)).save(sys.argv[1])
