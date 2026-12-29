"""ชุดเครื่องมือวาดลายสักแบบโบราณ: อักขระขอมจริง (khom.json) เส้นยอด กระหนก ลำตัว แขนขา"""
from yantart import *
from yant15 import tr
R_ = math.radians
import json, os
KH = json.load(open(os.path.join(os.path.dirname(os.path.abspath(__file__)), 'khom.json')))
ITI, NINE, NAMO, ABC = range(56), range(56, 65), range(65, 70), range(70, 102)   # อิติปิโส 56 คำ, นวหรคุณ, นะโมพุทธายะ, พยัญชนะขอมเรียงตัว
TX = {'t': ITI, 'i': 0}
def text(t): TX['t'] = t; TX['i'] = 0
def nxt(): g = KH[TX['t'][TX['i'] % len(TX['t'])]]; TX['i'] += 1; return g
def st(y, P, w=4, k=3, n=8): y.l(curve(P, n), w, k)              # เส้นเข็มสัก
def so(y, P, w=2, n=8): y.l(curve(P, n, True), w, 1)              # ถมทึบ
def sh(y, P, w=4, n=10): y.l(curve(P, n, True), w, 2)             # รูปปิด บังด้านหลัง
def glyph(y, z, i=0, w=None, marks=1, g=None, lim=1.7):
    W, C_ = g or nxt(); w = w or max(1.4, z*.23); q = min(1, lim/W)
    for c in C_: y.l(curve([(a*z*q, b*z) for a, b in c], 3) if len(c) > 2 else [(a*z*q, b*z) for a, b in c], w, 0)
def G(y, x, z_, z, i, w=None, a=0, marks=1, g=None, lim=1.7): t = Y(); glyph(t, z, i, w, marks, g, lim); tr(y, t, x, z_, 1, a, 1, 1)
def zig(L=60, w=3.4, amp=7, curl=1):
    """เส้นยอด: ก้นหอย แล้วหยักถี่สอบขึ้นจนเป็นปลายแหลม โคนที่ (0,0) ชี้ขึ้น"""
    y = Y(); z = 0
    if curl: st(y, [(1+(1.2+6*t)*C(t*10-1), -7+(1.2+6*t)*S_(t*10-1)) for t in np.linspace(0, 1, 12)]+[(0, -15)], w*.9, 3, 4); z = -14
    n = max(6, int(L/5)); H = L*.62; P = [(0, z)]+[((-1)**i*amp*(1-i/n)**.8, z-H*(i+.7)/n) for i in range(n)]+[(0, z-H-L*.12), (0, z-H-L*.36)]; st(y, P, w, 4, 5); return y
def una(L=80, w=3.6, k=1.):
    """องค์พระซ้อนสามชั้นกับยอดหยัก"""
    y = Y(); z = 0
    for r, q in ((15, 6), (11, 5.4), (7, 5)): r, q = r*k, q*k; y.o(0, z-q, r, w, 2, q); st(y, [(-r*.5, z-q), (0, z-q+1.5), (r*.5, z-q)], w*.6); z -= 1.8*q
    y.o(0, z-4*k, 4*k, w*.9, 2); z -= 8*k; t = zig(max(12, L+z), w, 6*k, 0); tr(y, t, 0, z, 1, 0, 1, 1); return y
def flame(y, x, z, a, s, w=3):       # กระหนกเปลว
    t = Y(); sh(t, [(0, 2), (-7, -2), (-9, -12), (-3, -21), (2, -34), (4, -21), (9, -12), (7, -1)], w/s**.5); st(t, [(0, -2), (-3.4, -9), (1.4, -14), (3, -8), (.5, -7)], w*.8/s**.5); tr(y, t, x, z, s, a, 1)
def flames(y, P, s, w=3, da=0, n=None, s1=None):   # แถวกระหนกตามเส้น ตั้งฉากกับเส้น
    P = curve(P, 12); n = n or 5
    for i in range(n): t = i/(n-1) if n > 1 else .5; j = min(len(P)-2, int(t*(len(P)-1))); (a, b), (c, d) = P[j], P[j+1]; flame(y, a, b, math.degrees(math.atan2(d-b, c-a))+da, s+((s1 or s)-s)*t, w)
def tube(y, P, wf, w=4, o0=1, o1=0):
    """ลำตัวหรือแขนขา หนาไม่เท่ากัน  o0/o1 = ปลายเปิด ต่อกับลำตัว  คืนฟังก์ชันหาจุดบนตัว"""
    wf = (wf, wf) if isinstance(wf, (int, float)) else wf; P = curve(P, 12); n = len(P)-1; f = wf if callable(wf) else (lambda t: np.interp(t, np.linspace(0, 1, len(wf)), wf)); L, R, N = [], [], []
    for i, (x, z) in enumerate(P): (a, b), (c, d) = P[max(i-1, 0)], P[min(i+1, n)]; q = math.hypot(c-a, d-b) or 1; N.append((-(d-b)/q, (c-a)/q)); k = f(i/n); L.append((x+N[i][0]*k, z+N[i][1]*k)); R.append((x-N[i][0]*k, z-N[i][1]*k))
    def cap(i, s):
        (x, z), (a, b), k = P[i], N[i], f(i/n); return [(x+k*(a*C(t)+s*b*S_(t)), z+k*(b*C(t)-s*a*S_(t))) for t in np.linspace(0, PI, 9)]
    E1 = cap(n, 1); E0 = cap(0, -1); y.l(L+(E1 if not o1 else [])+R[::-1]+(E0[::-1] if not o0 else []), .01, 2)
    if o0 and o1: y.l(L, w, 3); y.l(R, w, 3)
    else: y.l((L if o0 else E0[::-1][-1:]+L)+(E1 if not o1 else [])+R[::-1]+(E0[::-1] if not o0 else []), w, 0)
    def at(t, s=0): i = min(n, max(0, t*n)); j = int(min(i, n-1)); u = i-j; k = f(t); return (P[j][0]*(1-u)+P[j+1][0]*u+N[j][0]*k*s, P[j][1]*(1-u)+P[j+1][1]*u+N[j][1]*k*s)
    return at
def bands(y, at, ts, w=3): [st(y, [at(t, -1), at(t+.035, 0), at(t, 1)], w) for t in ts]
def cuff(y, at, t, d=.07, w=3.2):    # กำไล
    y.l([at(t, -1.12), at(t, 0), at(t, 1.12), at(t+d, 1.12), at(t+d, 0), at(t+d, -1.12), at(t, -1.12)], w, 2); [y.o(*at(t+d/2, s), 2, 2.2) for s in (-.6, 0, .6)]
def stripes(y, at, n, a=.04, b=.96, th=.026, deep=.35, lean=.05):    # ลายเสือถมทึบ
    for i in range(n):
        t = a+(b-a)*(i+.5)/n
        for s in (1, -1): u = t+(.5*(b-a)/n if s < 0 else 0); so(y, [at(u-th, s), at(u+lean*.5, s*.55), at(u+lean, -s*deep*.4), at(u+lean*.5+th*.9, s*.5), at(u+th, s)], 1.5, 5)
def spiral(y, x, z, r, w=3.4, d=1, turns=2.1, a0=0): st(y, [(x+d*r*t*C(a0+t*turns*2*PI), z+r*t*S_(a0+t*turns*2*PI)) for t in np.linspace(.06, 1, 26)], w, 3, 3)
def paw(y, x, z, a=0, k=1., m=1, w=4):
    t = Y(); sh(t, [(8, -9), (-6, -12), (-20, -8), (-24, 1), (-18, 9), (4, 9), (10, 2)], w)
    for i in range(3): u = -21+i*8; st(t, [(u+4, -6+i), (u+1, 1), (u+3, 7)], w*.7); so(t, [(u-3, 5), (u-7, 12), (u-9, 19), (u-1, 13), (u+3, 7)], 1.4, 5)
    tr(y, t, x, z, k, a, m, 1)
def fist(y, x, z, a=0, k=1., m=1, w=3.6):
    t = Y(); sh(t, [(-9, -9), (6, -11), (12, -2), (9, 10), (-7, 11), (-12, 2)], w); [st(t, [(-10+i*.5, -4+i*5), (0, -5+i*5), (4, -4+i*5)], w*.7) for i in range(3)]; tr(y, t, x, z, k, a, m, 1)
def palm(y, x, z, a=0, k=1., m=1, w=3.4, claw=0):   # มือแบ นิ้วชี้ขึ้น
    t = Y(); 
    for i, (b, L) in enumerate(((-24, 17), (-8, 21), (8, 20), (22, 16))): tube(t, [((i-1.5)*5, -6), ((i-1.5)*5+L*S_(R_(b))*.6, -6-L*.6), ((i-1.5)*5+L*S_(R_(b)), -6-L)], (3.6, 3.2, 2.2), w*.8); so(t, [((i-1.5)*5+L*S_(R_(b))-2, -5-L), ((i-1.5)*5+L*S_(R_(b))*1.5, -18-L), ((i-1.5)*5+L*S_(R_(b))+2, -5-L)], 1.2, 4) if claw else None
    sh(t, [(-10, 8), (-12, -4), (-4, -9), (8, -8), (12, 0), (9, 9), (0, 12)], w); tube(t, [(9, 3), (17, -3), (20, -11)], (4, 3.4, 2.4), w*.8); spiral(t, 0, 0, 5, w*.6); tr(y, t, x, z, k, a, m, 1)
def foot(y, x, z, a=0, k=1., m=1, w=3.6):  # ปลายเท้าชี้ซ้าย
    t = Y(); sh(t, [(9, -8), (-4, -9), (-20, -1), (-30, 4), (-28, 10), (8, 10), (12, 2)], w); [st(t, [(-24+i*5, 2-i), (-22+i*5, 9)], w*.65) for i in range(3)]; tr(y, t, x, z, k, a, m, 1)
def lat(y, box, d=9, w=2, dots=1):   # ลายตาราง ใช้กับผ้านุ่ง
    x0, z0, x1, z1 = box
    for i in range(int((x1-x0+z1-z0)/d)): 
        a = x0+i*d; y.l([(min(a, x1), z0+max(0, a-x1)), (max(x0, a-(z1-z0)), min(z1, z0+a-x0))], w); b = x1-i*d; y.l([(max(b, x0), z0+max(0, x0-b)), (min(x1, b+(z1-z0)), min(z1, z0+x1-b))], w)
def eyes(y, x, z, r, sl=0, w=4):
    for q in (1, -1): sh(y, [(q*(x-r), z+sl), (q*x, z-r*.8), (q*(x+r), z-sl), (q*x, z+r*.7)], w); y.l([(q*x+r*.38*C(a), z+r*.38*S_(a)) for a in np.linspace(0, 6.3, 12)], w*.6, 1)
def mir(y, f):                      # วาดสองข้าง
    for q in (1, -1): t = Y(); f(t); tr(y, t, 0, 0, 1, 0, q, 1)
def mask(Y_, pad=7, n=400):
    I = Image.new('L', (n, n), 0); d = ImageDraw.Draw(I)
    for P, w, f in Y_:
        Q = [(x+n/2, z+n/2) for x, z in P]
        if f in (1, 2) and len(Q) > 2: d.polygon(Q, fill=255)
        d.line(Q, fill=255, width=int(max(1, w)+pad*2))
    return np.asarray(I)
def free(M, x, z, r):
    x0, x1, z0, z1 = int(x-r+200), int(x+r+201), int(z-r+200), int(z+r+201)
    return x0 >= 2 and z0 >= 2 and x1 <= 398 and z1 <= 398 and not M[z0:z1, x0:x1].any()
def run(y, pt, L, ro, z, M, gap=.5):
    """วางอักขระต่อเนื่องตามเส้น อ่านตามลำดับจริง เว้นช่วงที่มีรูป"""
    n = int(L/2)+1; ok = [M is None or free(M, *pt(i/n), z*1.05) for i in range(n+1)]; i = 0
    while i <= n:
        if not ok[i]: i += 1; continue
        j = i
        while j < n and ok[j+1]: j += 1
        a, b = i*L/n, j*L/n; S = []; W = 0
        while 1:
            w = (KH[TX['t'][TX['i'] % len(TX['t'])]][0]+gap)*z
            if W+w > b-a+z*.8: break
            S.append((nxt(), w)); W += w
        if len(S) < 2: TX['i'] -= len(S)
        else:
            e = (b-a-W)/len(S) if (b-a-W)/len(S) < z*.6 else 0; u = a+(b-a-W-e*len(S))/2
            for g, w in S: u += (w+e)/2; t = min(1, max(0, u/L)); G(y, *pt(t), z, 0, None, ro(t), 1, g, 9); u += (w+e)/2
        i = j+1
def ringtext(y, M, cx, cz, r, a0, a1, z, seed=0, ends=1, ky=1., up=0):
    """แถวอักขระตามโค้ง ปลายแถวเป็นเส้นหยัก"""
    d = 1 if a1 > a0 else -1; pt = lambda t: (cx+r*C(R_(a0+(a1-a0)*t)), cz+ky*r*S_(R_(a0+(a1-a0)*t)))
    run(y, pt, abs(R_(a1-a0))*r, lambda t: a0+(a1-a0)*t+(90 if up else -90), z, M)
    if ends:
        for t, e in ((0, -1), (1, 1)):
            b = a0+(a1-a0)*t+90*d*e+90; x, q = pt(t)
            if M is None or free(M, x, q, 5): tr(y, zig(44, 3, 5.5), x, q, 1, b-d*e*9, 1, 1)
def rowtext(y, M, x0, x1, q, z, seed=0): run(y, lambda t: (x0+(x1-x0)*t, q), x1-x0, lambda t: 0, z, M)
def coltext(y, M, x, z0, z1, z, seed=0): run(y, lambda t: (x, z0+(z1-z0)*t), z1-z0, lambda t: 90, z, M)    # แถวตั้ง ตัวอักษรตะแคงตามแนวแถว
def sak(fig, rows=((132, -30, 210), (152, -8, 188), (172, 12, 168)), rays=(-150, -30, 9), rr=138, L=56, z=7.4, cx=0, cz=12, dx=0, dz=0, k=1., tops=1, seed=0, fill=1):
    """จัดผืนสัก: รูปกลาง อักขระโอบรอบสามแถว ยอดเส้นหยักแผ่ด้านบน"""
    f = Y(); tr(f, fig, dx, dz, k, 0, 1, 1 if k > .9 else k**.4); M = mask(f).copy(); y = Y()
    n = rays[2]
    for i in range(n):
        a = rays[0]+(rays[1]-rays[0])*i/(n-1); big = abs(i-(n-1)/2) < 1.1; r = rr
        while r < 178 and not all(free(M, cx+(r+u)*C(R_(a)), cz+(r+u)*S_(R_(a)), 5) for u in (0, 12, 24)): r += 4
        lim = min((196-abs(cx+0))/max(.01, abs(C(R_(a)))), (196+cz)/max(.01, -S_(R_(a)))); l = min(L*(1.15 if big else 1), lim-r)
        if l > 22: tr(y, una(l, 3, .62) if big and tops else zig(l, 3.2, 6), cx+r*C(R_(a)), cz+r*S_(R_(a)), 1, a+90, 1, 1)
    M2 = np.maximum(M, mask(y, 3))
    for i, (r, a0, a1) in enumerate(rows): ringtext(y, M2, cx, cz, r, a1, a0, z, seed+i)
    for t in f: list.append(y, t)
    return y
