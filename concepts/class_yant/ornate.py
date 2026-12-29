"""ขั้นตกแต่งลายยันต์: จัดเต็มผืน เส้นนอกหนาเส้นในบาง เส้นคู่รอบรูป และจุดแรเงาแบบเข็มสัก   python ornate.py <โฟลเดอร์> = แผ่นรวม"""
import sys, os
import yantreal as Y, yantart as A
import numpy as np
from PIL import Image
from scipy import ndimage as nd
def fit(L, half=205):
    P = np.array([p for q, w, f in L if w >= .1 for p in q]); lo, hi = P.min(0), P.max(0); c = (lo+hi)/2; s = min(1.45, 2*half/max(hi-lo)); g = s**.6
    return [([((x-c[0])*s, (z-c[1])*s) for x, z in q], w*g if w >= .1 else w, f) for q, w, f in L]
def _disc(img, x, y, r):
    a, b = int(r+2), img.shape[0]; x0, x1, y0, y1 = max(0, int(x)-a), min(b, int(x)+a+1), max(0, int(y)-a), min(b, int(y)+a+1)
    if x1 <= x0 or y1 <= y0: return
    yy, xx = np.mgrid[y0:y1, x0:x1]; img[y0:y1, x0:x1] = np.maximum(img[y0:y1, x0:x1], np.clip(r+.5-np.hypot(xx-x, yy-y), 0, 1))
def finish(fn, size=1024, seed=0, shade=1.):
    N = 1536; u = N/430; base = np.asarray(A.draw(fit(fn()), N, (255, 255, 255, 255), 1, ss=2).getchannel('A')).astype(np.float32)/255; ink = base > .5; rnd = np.random.default_rng(seed)
    lab, n = nd.label(ink, np.ones((3, 3))); ob = nd.find_objects(lab); ext = np.array([max(o[0].stop-o[0].start, o[1].stop-o[1].start) for o in ob])/u
    small = np.isin(lab, 1+np.nonzero(ext < 19)[0]); big = np.isin(lab, 1+np.nonzero(ext >= 60)[0]); keep = nd.distance_transform_edt(~small) if small.any() else np.full(ink.shape, 1e3)
    # เส้นรอบนอกหนาขึ้น และมีเส้นบางล้อมอีกชั้น
    sil = nd.binary_fill_holes(big); r = nd.distance_transform_edt(sil) > 7*u; body = (nd.distance_transform_edt(~r) < 8.5*u) & sil  # ตัดยอดแหลมออก ให้ปลายเรียวเหมือนเดิม
    bl, bn = nd.label(body); bs = np.bincount(bl.ravel()); body &= bs[bl] > 900*u*u; near = nd.distance_transform_edt(~body) if body.any() else np.full(ink.shape, 1e3); out = nd.distance_transform_edt(~sil); al = base.copy()
    al = np.maximum(al, np.clip(1.0*u-out+.5, 0, 1)*(near < 2.5*u)*(out > 0))
    echo = np.clip(.62*u-np.abs(out-5.0*u)+.5, 0, 1); other = nd.distance_transform_edt(~(ink & ~sil)); echo[(other < 2.8*u) | (near > 6.2*u)] = 0
    el, m = nd.label(echo > .3, np.ones((3, 3))); sz = np.bincount(el.ravel()); echo[(sz[el] < 45*u*u*.6) & (el > 0)] = 0; al = np.maximum(al, echo*.92)
    # จุดเข็มสักไล่น้ำหนักด้านล่างขวาของแต่ละช่อง
    hole, h = nd.label(~ink); edge = np.unique(np.r_[hole[0], hole[-1], hole[:, 0], hole[:, -1]]); area = np.bincount(hole.ravel())/(u*u); ok = area > 70; ok[edge] = False; ok[0] = False; room = ok[hole]
    dt = nd.distance_transform_edt(~ink); S = nd.shift(nd.gaussian_filter(ink.astype(np.float32), 5.2*u), (-3.4*u, -2.6*u), order=1); T = nd.gaussian_filter(ink.astype(np.float32), 2.4*u)
    den = np.clip((S-.10)*2.3, 0, 1)*.85+np.clip(T-.2, 0, 1)*.35; den[~room | (keep < 3.4*u) | (dt < 1.15*u)] = 0
    sp = 2.75*u; dots = np.zeros_like(al)
    for j in range(int(N/(sp*.866))):
        for i in range(int(N/sp)):
            x, y = (i+.5*(j % 2)+rnd.normal(0, .13))*sp, (j*.866+rnd.normal(0, .13))*sp
            if 0 <= x < N and 0 <= y < N:
                d = den[int(y), int(x)]*shade
                if d > .10+rnd.random()*.22: _disc(dots, x, y, u*(.42+.62*min(1, d)))
    al = np.maximum(al, dots*.95)
    return Image.fromarray((al*255).astype(np.uint8)).resize((size, size), Image.LANCZOS)
FN = [('white', i, f) for i, f in enumerate(Y.WHITE_)]+[('dark', i, f) for i, f in enumerate(Y.BLACK_)]
def job(a): k, d, size = a; p, i, f = FN[k]; q = os.path.join(d, f'{p}_{i+1:02d}.png'); finish(f, size, k).save(q); return q
if __name__ == '__main__':
    from multiprocessing import Pool
    d = sys.argv[1]; os.makedirs(d, exist_ok=True)
    with Pool(6) as p: p.map(job, [(k, d, 1024) for k in range(30)], 1)
    for s, a in enumerate(('white', 'dark')):
        I = Image.new('RGB', (5*400, 3*400), (60, 40, 25))
        for i in range(15): m = Image.open(f'{d}/{a}_{i+1:02d}.png').resize((392, 392), Image.LANCZOS); t = Image.new('RGB', m.size, (26, 18, 28) if s else (240, 229, 200)); t.paste((244, 84, 70) if s else (138, 22, 18), (0, 0), m); I.paste(t, (i%5*400+4, i//5*400+4))
        I.save(f'{d}/sheet_{a}.png')
