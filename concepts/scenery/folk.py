"""เปลี่ยนคนในภาพของตกแต่งให้ใช้หุ่นตัวป้อมชุดเดียวกับคนให้เควส แทนหุ่นที่ใช้วาดฉากเปิดเรื่อง   use(โมดูล...)"""
import os, sys
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', 'npcs'))
import body as BD
from body import V, RED, GOLD, SK, SK2, PALE, BLK, LTH
def act(m, x, y, z, yaw=0, k=1., c=0x7E1F1A, top=None, band=None, lh=None, rh=None, lf=None, rf=None, lean=0, roll=0, nod=0, turn=0, w=None, wv=None, hat=None, mouth='smile', vest=None, hair=BLK, armor=False, belt=None):
    P = lambda h, q: (q*1.7, 1.95, -.2) if h is None else (h[0]*1.3+q*.12, 2.1+h[1]*.8, h[2]*.95-.1); lf, rf = lf or (-.5, -2.1, 0), rf or (.5, -2.1, 0); sit_ = max(lf[1], rf[1]) > -1.4
    child = k < .85; sk = (SK, SK2, PALE)[c % 3]
    with m.at(x, y, z, yaw, k):
        n = len(m); H = BD.fig(m, sk, ('chong', c, GOLD), top, 1 if top is not None else 0, P(rh, 1), P(lh, -1), (rf[0]*1.2, rf[2]*.6), (lf[0]*1.2, lf[2]*.6), w=1.02 if not child else .94, hr=(1, -.6, .3), hl=(-1, -.6, .3))
        if sit_:   # นั่ง: ตัดขายืนออก ใส่ขาพับ
            keep = [p for p in m[n:] if (m.F[-1][0].T@(p[1]-m.F[-1][1])/m.F[-1][2])[1] > 1.72]; m[n:] = keep; [(BD.limb(m, (q*.5, 1.95, 0), (q*.85, 1.75, -1.35), 1.08, 1.05, c, over=.1), BD.limb(m, (q*.85, 1.8, -1.3), (q*.6, 1.42 if mouth else 1.4, -1.7), .9, .9, sk, over=.1)) for q in (-1, 1)]
        BD.sash(m, band or GOLD, None, 1.02, 0 if sit_ else 1)
        if vest: BD.vest(m, vest, GOLD, 1.02)
        g = hair not in (BLK, 0x1E1512); f = (lambda m: BD.ngop(m)) if hat else BD.band(band) if band and band not in (GOLD,) else None
        BD.head(m, sk, 'crew' if child or c % 5 else 'knot', hair if g else BLK, 'goat' if g else (None, 'curl', None)[c % 3] if not child else None, face='old' if g else {'o': 'angry', 'grit': 'angry'}.get(mouth, 'smile'), hat=f, hd=1.12 if child else 1., tilt=-nod*.6, yaw=turn)
        if w: 
            with BD.hold(m, H['R'], -20, -6): {'sword': BD.sword, 'spear': BD.spear, 'torch': BD.torch}.get(w, BD.sword)(m)
def use(*M_):
    for q in M_: q.act = act
