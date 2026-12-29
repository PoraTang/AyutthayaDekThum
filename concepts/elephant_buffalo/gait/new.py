"""ท่าใหม่ของช้างและควาย (ภาพให้เลือก ยังไม่อยู่ในเกม)   python new.py p = ดูทีละจังหวะ   python new.py = ภาพเคลื่อนไหว
จังหวะก้าวคิดจากความเร็วจริง เท้าจึงไม่ไถล: รอบต่อวินาที = ความเร็ว * D / ระยะที่เท้ากวาด (2r)"""
from now import *
sm = lambda u: u*u*(3-2*u)
def foot(t, s, r, D, H, toe=35, back=0., pw=1.):
    """เท้าหนึ่งข้าง: (ไปหน้า, สูง, มุมเท้า)  p < D = แตะพื้น เลื่อนถอยเท่าความเร็วตัวพอดี"""
    p = (t-s) % 1
    if p < D: u = p/D; e = max(0, (u-.72)/.28); return r-2*r*u+back, .16*e*e, -14*e*e
    u = (p-D)/(1-D); return -r+2*r*sm(u)+back, .16*(1-u)**4+H*sin(pi*u**pw)**1.15, -14-(toe-14)*sin(pi*min(1, u*1.35)) if u < .74 else -14*(1-(u-.74)/.26)+10*sin(pi*(u-.74)/.26)
def pose2(kind, rg, S):
    P, J, _ = A.parts(kind); B = rg['body']; T = (rot(S['pit'], S['yaw'], S['roll']), B+V(S.get('x', 0), S['y'], 0)); F = {'Body': (np.eye(3), B, *T)}; at = lambda f, p: f[2]@f[0].T@(p-f[1])+f[3]
    F['HNeck'] = (np.eye(3), J['HNeck'], T[0]@rot(S['neck'], S.get('nyaw', 0), S.get('nroll', 0)), at(F['Body'], J['HNeck'])); rest = {t: (R, c) for _, c, _, R, _, t, _ in P if t and t[0] == 'H'}
    for i, (f, h, toe) in enumerate(S['feet']):
        n = i+1; hip = V(-rg['hx'] if i % 2 == 0 else rg['hx'], rg['hipY'], rg['hz'][i//2])-B; d = T[0].T@(V(hip[0], h+rg['ank'], hip[2]+B[2]-f)-T[1])-hip; L = clamp(math.hypot(d[1], d[2]), .5*rg['up'], rg['up']+rg['lo']-.02); base = math.atan2(-d[2], -d[1])
        up = base+math.acos(clamp((rg['up']**2+L*L-rg['lo']**2)/(2*rg['up']*L), -1, 1))*rg['knee'][i]; ay, az = -cos(base)*L+cos(up)*rg['up'], -sin(base)*L+sin(up)*rg['up']; lo = math.atan2(-az, -ay)
        p = T[0]@hip+T[1]; R1 = T[0]@Rx(up); R2 = T[0]@Rx(lo); R3 = rot(toe); q = p+R1@V(0, -rg['up'], 0); a = q+R2@V(0, -rg['lo'], 0)
        for nm, R, c in (('HUp%d' % n, R1, p+R1@V(0, -rg['up']/2, 0)), ('HLo%d' % n, R2, q+R2@V(0, -rg['lo']/2, 0)), ('HHoof%d' % n, R3, a+R3@V(0, -rg['foot'], 0))): F[nm] = (*rest[nm], R, c)
    for nm in sorted((x for x in J if x[:2] == 'HS'), key=lambda x: (x[:3], int(x[3:]))):
        c, n = nm[2], int(nm[3:]); par = F[nm[:3]+str(n-1)] if n > 1 else F['Body'] if c == 'D' else F['HNeck']; a = S['tail' if c == 'D' else 'trunk'](n); F[nm] = (np.eye(3), J[nm], par[2]@par[0].T@rot(a[0], 0, a[1]), at(par, J[nm]))
    out = []; ne = F['HNeck']
    for kd, c, z, R, col, t, _ in P:
        t = (t or 'P').replace('W:', ''); t = 'HNeck' if t[:4] == 'HEar' else t
        if kind[0] == 'E' and t == 'HNeck' and abs(c[0]) > 3.3 and c[2] > -6.2:      # หู: บานจากขอบหน้า
            q = 1 if c[0] > 0 else -1; hg = V(q*3.3, 11, -7.1); E = rot(0, q*S['ear'], 0); c, R = E@(c-hg)+hg, E@R
        f = F.get(t, F['Body']); D = f[2]@f[0].T; out.append((kd, D@(c-f[1])+f[3], z, D@R, col))
    return out
s2 = lambda t, a=0.: sin(2*pi*(t+a)); s4 = lambda t, a=0.: sin(4*pi*(t+a)); TRI = (.25, .75, 0, .5)      # ลำดับก้าว: หลังซ้าย หน้าซ้าย หลังขวา หน้าขวา
def e_walk(t):
    return dict(y=-.6+.1*s4(t, .1), pit=1*s4(t, .05), roll=3.2*s2(t, .08), yaw=2.4*s2(t, .3), x=.22*s2(t, .58), neck=1.5+2.6*s4(t, .02), nroll=-2.2*s2(t, .05), nyaw=-2*s2(t, .3), ear=17+15*s2(t, .15), feet=[foot(t, s, 2.6, .62, 1.25) for s in TRI],
        trunk=lambda n: (3+5*s2(t, -.09*n), 6*s2(t, .2-.08*n)), tail=lambda n: (-6, 13*s2(t, -.12*n)))
def e_run(t, B):
    o = dict(y=-.95+.22*s4(t, .12), pit=-1.5+2.4*s4(t, .02), roll=2*s2(t, .08), yaw=1.8*s2(t, .3), x=.12*s2(t, .58), feet=[foot(t, s, 3.0, .40, 1.7, 50) for s in TRI], tail=lambda n: (-52 if n == 1 else -8+6*s4(t, .1), 7*s2(t, -.1*n)))
    if not B: UP = (74, 34, 22, 10, -12, -22, -16); o.update(neck=9+3*s4(t, .0), ear=52+9*s4(t, .1), trunk=lambda n: (UP[min(n, 7)-1]+3.5*s4(t, -.05*n), 3*s2(t, -.07*n)))        # ชูงวง
    else: IN = (16, -8, -26, -40, -46, -44, -30); o.update(neck=-10+3.4*s4(t, .0), ear=66+6*s4(t, .1), trunk=lambda n: (IN[min(n, 7)-1]+2*s4(t, -.05*n), 2*s2(t, -.07*n)))        # ม้วนงวง พุ่งชน
    return o
def b_walk(t):
    return dict(y=-.45+.05*s4(t, .1), pit=.8*s4(t, .05), roll=2.4*s2(t, .08), yaw=2.2*s2(t, .3), x=.1*s2(t, .58), neck=-7+5*s4(t, .04), nroll=-2*s2(t, .05), nyaw=-2*s2(t, .3), ear=0, feet=[foot(t, s, 1.75, .56, .75, 45) for s in TRI], trunk=None, tail=lambda n: (-5, 20*s2(t, -.12*n)))
def b_run(t, B):
    sp = .5-.5*cos(2*pi*clamp(((t-.70) % 1)/.34, 0, 1)); a = 9.5 if B else 5.5; ph = (0, .11, .40, .51); f = [foot(t, ph[(2, 3, 0, 1)[i]], 2.0, .25, (1.35 if i < 2 else 1.1)+.2*B, 65, 0, .85) for i in range(4)]
    return dict(y=-.62+(.62 if B else .42)*sp, pit=(1.5 if B else -2.5)+a*sin(2*pi*(t+.22)), roll=1.5*s2(t, .1), yaw=0, neck=(4 if B else -27)-(9 if B else 6)*sin(2*pi*(t+.14)), ear=0, feet=f, trunk=None, tail=(lambda n: (-112 if n == 1 else -10+16*s2(t, .1), 10*s2(t, -.1*n))) if B else lambda n: (-58 if n == 1 else -10+10*s2(t, .1), 8*s2(t, -.1*n)))
# ชื่อ, ตัว, โครง, ความเร็ว, รอบต่อวินาที, ท่า, จุดเริ่มแตะพื้นของเท้า (ฝุ่น)
def old(rk, sp, g):
    rg = RIG[rk]; q = clamp(sp/10.5, 1, 1.5) if rk == 'B' else 1
    def f(t): S = gallop(t) if g else walk(t, q); S[0] -= 0 if g else rg['drop']; return S
    return f
C_ = dict(E=[('เดิม: เดินอย่างเดียว', 'Elephant1', 'E', 27, 1.5, old('E', 27, 0), 0), ('ใหม่: เดิน', 'Elephant1', 'E', 12.6, 1.5, e_walk, 0), ('ใหม่: วิ่ง A ชูงวง', 'Elephant1', 'E', 30, 2, lambda t: e_run(t, 0), 1), ('ใหม่: วิ่ง B ม้วนงวงพุ่งชน', 'Elephant1', 'E', 30, 2, lambda t: e_run(t, 1), 1)],
          B=[('เดิม: เดิน', 'Buffalo1', 'B', 16, 3, old('B', 16, 0), 0), ('ใหม่: เดิน', 'Buffalo1', 'B', 12.5, 2, b_walk, 0), ('เดิม: วิ่ง', 'Buffalo1', 'B', 32, 2, old('B', 32, 1), 0), ('ใหม่: วิ่ง A ก้มหัวพุ่งชน', 'Buffalo1', 'B', 32, 2, lambda t: b_run(t, 0), 1), ('ใหม่: วิ่ง B ชูหาง กระโจน', 'Buffalo1', 'B', 32, 2, lambda t: b_run(t, 1), 1)])
FT = .06; N1 = 17
def frame(a, slip=False):
    an, j, tm, w, h = a; name, kind, rk, sp, rate, fn, dust = C_[an][j]; rg = RIG[rk]; t = tm*rate % 1; S = fn(t); isold = isinstance(S, list)
    m = pose(kind, rg, S, tm*2*pi/1.02/1.3) if isold else pose2(kind, rg, S); e = rk == 'E'; X, Y, Z = (6.6, 16.5, 12.6) if e else (4, 8.8, 7.8); L = sp*1.02*(2 if rate == 1.5 else 1); gap = L/max(1, round(L/6)); off = tm*sp % gap
    if slip: return m
    for n in range(-6, 7):
        z = n*gap+off
        if abs(z) < Z-.3: m.append(('b', V(0, -.06, z), V(X*1.6, .06, .35), np.eye(3), rgb(0x9A8458)))
    if dust:
        D, r = (.40, 3.0) if e else (.25, 2.0); ph = TRI if e else (.40, .51, 0, .11); k = 1 if e else .55
        for i in range(4):
            for b in range(2 if rate*.5 > 1 else 1):
                age = ((t-ph[i]) % 1+b)/rate
                if age < .42:
                    u = age/.42; z0 = rg['hz'][i//2]-r+sp*age
                    for q in range(4): sz = k*(.5+1.5*u)*(1-.75*u*u)*(.7+.15*q); z = z0+(q-1.5)*.7*k*(1+u); (abs(z) < Z-.4) and m.append(('b', V((-1 if i % 2 == 0 else 1)*rg['hx']*(1+.35*u*(q % 2+.4)), .2+k*(.3+1.3*u*(1+q % 3*.3)), z), V(sz, sz, sz), rot(20*q, 40*q+60*u, 15*q), rgb(0xE2D2AC)))
    m += [('b', V(x, y, z), V(.02, .02, .02), np.eye(3), rgb(0xD8C7A0)) for x in (-X, X) for y in (0, Y) for z in (-Z, Z)]; return render(m, w, h, 62, 9, 2, .97)
def feet_slip():
    """วัดการไถล: ระยะที่เท้าขยับเทียบพื้นตอนแตะ หารด้วยระยะที่ตัวไป"""
    for an, L in C_.items():
        for j, (name, kind, rk, sp, rate, *_) in enumerate(L):
            n = 240; dt = 1/rate/n; P = A.parts(kind)[0]; idx = [next(i for i, q in enumerate(P) if q[5] == 'HHoof%d' % k) for k in (1, 2, 3, 4)]; Q = np.array([[frame((an, j, i*dt, 0, 0), True)[k][1] for k in idx] for i in range(n+1)]); y = Q[..., 1]; low = y.min(0); on = (y[1:] < low+.09) & (y[:-1] < low+.09); v = np.diff(Q[..., 2], axis=0)/dt
            print(an, name, '| ความเร็ว', sp, '| เท้าถอย', round(float(np.median(v[on])), 1), '| พื้นต่ำสุด', round(float(low.min()), 2), '| ลอยทั้งสี่เท้า %.0f%%' % (100*np.mean(~on.any(1))))
if __name__ == '__main__':
    from multiprocessing import Pool
    F = ImageFont.truetype(r'C:\Windows\Fonts\LeelaUIb.ttf', 22); prev = 'p' in sys.argv; W, H = (380, 300) if prev else (460, 360)
    if prev: feet_slip()
    J = [(an, j, (i/5/C_[an][j][4] if prev else i*FT), W, H) for an in C_ for j in range(len(C_[an])) for i in range(5 if prev else 34 if C_[an][j][4] == 1.5 else 17)]
    with Pool(6) as p: R = dict(zip([(a[0], a[1], round(a[2], 4)) for a in J], p.map(frame, J, 3)))
    if prev:
        for an in C_:
            n = len(C_[an]); im = Image.new('RGB', (5*(W+4), n*(H+30)), '#f3ebd9'); d = ImageDraw.Draw(im); K = [k for k in R if k[0] == an]
            for q, k in enumerate(K): im.paste(R[k], (q % 5*(W+4), q//5*(H+30)+30)); q % 5 == 0 and label(d, 8, q//5*(H+30)+3, C_[an][k[1]][0], F, '#3a2415')
            im.save('prev_%s.png' % an)
    else:
        for an, cols, ord_ in (('E', 2, (0, 1, 2, 3)), ('B', 3, (0, 1, None, 2, 3, 4))):
            fr = []; rows = -(-len(ord_)//cols); n = 34 if an == 'E' else 17
            for i in range(n):
                im = Image.new('RGB', (cols*(W+8)+8, rows*(H+44)+8), '#f3ebd9'); d = ImageDraw.Draw(im)
                for c, j in enumerate(ord_):
                    if j is None: continue
                    x, y = 8+c % cols*(W+8), c//cols*(H+44); new = C_[an][j][0][:4] == 'ใหม่'; label(d, x+8, y+6, C_[an][j][0], F, '#9c1f1b' if new else '#7a6a58'); im.paste(R[(an, j, round(i % (34 if C_[an][j][4] == 1.5 else 17)*FT, 4))], (x, y+40))
                fr.append(im)
            fr[0].save({'E': 'elephant_new.gif', 'B': 'buffalo_new.gif'}[an], save_all=True, append_images=fr[1:], duration=int(FT*1000), loop=0)
