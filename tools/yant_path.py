"""เลือกเส้นหลัก 4-6 เส้นของแต่ละลายยันต์ให้มินิเกม "ลงเส้น" ลากตาม -> src/client/YantPath.lua   python tools/yant_path.py [รูปตรวจ.png]"""
import sys, os
import numpy as np
from PIL import Image, ImageDraw
R = os.path.dirname(os.path.dirname(os.path.abspath(__file__))); D = os.path.join(R, 'concepts', 'class_yant'); OUTP = os.path.abspath(sys.argv[1]) if len(sys.argv) > 1 else None
sys.path.insert(0, D); os.chdir(D)
import ornate as O
STEP, MAXL, WANT = 13, 235, 1080      # ระยะจุด ความยาวเส้นเดียว ความยาวรวม (ลายกว้าง 430)
def resample(P, s=STEP):
    d = np.r_[0, np.cumsum(np.hypot(*np.diff(P, axis=0).T))]; n = max(3, int(round(d[-1]/s))+1); t = np.linspace(0, d[-1], n); return np.c_[np.interp(t, d, P[:, 0]), np.interp(t, d, P[:, 1])]
def turn(P): v = np.diff(P, axis=0); a = np.arctan2(v[:, 1], v[:, 0]); return np.abs((np.diff(a)+np.pi) % (2*np.pi)-np.pi).sum()
def pick(k):
    al = np.asarray(Image.open(os.path.join(R, 'upload', 'yantra', f'{O.FN[k][0]}_{O.FN[k][1]+1:02d}.png')).getchannel('A')).astype(float)/255; N = al.shape[0]
    from scipy.ndimage import maximum_filter; al = maximum_filter(al, 7)
    def on(P): q = np.clip(((P/430+.5)*N).astype(int), 0, N-1); return al[q[:, 1], q[:, 0]] > .5
    C = []
    for q, w, f in O.fit(O.FN[k][2]()):
        if w < 1.9 or len(q) < 2: continue
        P = resample(np.array(q, float), 5); L = 5*(len(P)-1)
        if L < 70: continue
        m = on(P); i = 0                                      # ตัดเอาเฉพาะช่วงที่มองเห็นจริง
        while i < len(P):
            if not m[i]: i += 1; continue
            j = i
            while j < len(P) and m[j:j+3].any(): j += 1
            A = P[i:j]; n = int(MAXL/5)
            parts = [A] if len(A) <= n*1.25 else np.array_split(A, int(np.ceil(len(A)/n)))
            for a in parts:
                if len(a) >= 14: s = resample(a); C.append((5*len(a), turn(s), w, s))
            i = j+1
    C = [c for c in C if c[1] < 4.2]
    got, total = [], 0
    while C and total < WANT and len(got) < 6:
        def score(c):
            s = c[0]*(1+.1*c[2])/(1+.25*c[1])
            for g in got: d = np.hypot(*(c[3][:, None]-g[None]).transpose(2, 0, 1)).min(1); s *= .1 if (d < 16).mean() > .4 else 1; s *= min(1, .55+np.linalg.norm(c[3].mean(0)-g.mean(0))/260)
            return s
        b = max(range(len(C)), key=lambda i: score(C[i])); c = C.pop(b); got.append(c[3]); total += c[0]
    out = []
    for P in got:
        a, b = P[0], P[-1]
        if (abs(a[0]-b[0]) > abs(a[1]-b[1]) and a[0] > b[0]) or (abs(a[0]-b[0]) <= abs(a[1]-b[1]) and a[1] > b[1]): P = P[::-1]
        out.append(P)
    out.sort(key=lambda P: P[:, 1].mean()); return [np.clip(np.round((P/430+.5)*999), 0, 999).astype(int) for P in out]
if __name__ == '__main__':
    from multiprocessing import Pool
    with Pool(6) as p: S = p.map(pick, range(30))
    L = ['-- สร้างโดย tools/yant_path.py: เส้นที่มินิเกมลงยันต์ให้ลากตาม (x,y สลับกัน 0-999 บนภาพลาย)', 'return {']
    for k, st in enumerate(S): L.append('%s%d = { %s },' % ('w' if k < 15 else 'd', k % 15+1, ', '.join('{ %s }' % ', '.join(map(str, P.ravel())) for P in st)))
    open(os.path.join(R, 'src', 'client', 'YantPath.lua'), 'w', encoding='utf8', newline='\n').write('\n'.join(L+['}', '']))
    print([(len(s), sum(len(p) for p in s)) for s in S])
    if OUTP:
        I = Image.new('RGB', (10*200, 600), (240, 228, 200)); d = ImageDraw.Draw(I)
        for k, st in enumerate(S):
            m = Image.open(os.path.join(R, 'upload', 'yantra', f'{O.FN[k][0]}_{O.FN[k][1]+1:02d}.png')).resize((196, 196)); x, y = k % 10*200, k//10*200; I.paste((170, 150, 130), (x, y), m)
            for i, P in enumerate(st): q = [(x+a*196/999, y+b*196/999) for a, b in P]; d.line(q, fill=('#d00000', '#0050d0', '#008030', '#b000b0', '#d07000', '#008a9a')[i], width=3); d.ellipse((q[0][0]-4, q[0][1]-4, q[0][0]+4, q[0][1]+4), fill='#000')
        I.save(OUTP)
