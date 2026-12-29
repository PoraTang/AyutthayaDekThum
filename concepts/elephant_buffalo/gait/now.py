"""ท่าเดิน/วิ่งของช้างและควายที่ใช้ในเกมตอนนี้ (สูตรจาก src/client/HorseAnim.lua) เส้นบนพื้นเลื่อนตามความเร็วจริง   python now.py -> now.gif now.png"""
import os, sys, math, numpy as np
R_ = os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', '..', '..'); [sys.path.insert(0, os.path.join(R_, p)) for p in ('tools', 'concepts/world_models', 'concepts/horse_models')]
import animals as A
from k3 import render, rgb, label, V, rot
from PIL import Image, ImageDraw, ImageFont
sin, cos, pi, rad = math.sin, math.cos, math.pi, math.radians; clamp = lambda v, a, b: max(a, min(b, v))
RIG = dict(E=dict(up=3, lo=2.84, ank=.8, foot=.35, hipY=6.6, hx=2.25, hz=(-3.3, 3.7), body=V(0, 8.6, .2), knee=(1, 1, 1, 1), k=1.7, drop=.2, cap=1.5, nod=.5),
           B=dict(up=1.65, lo=1.65, ank=.5, foot=.25, hipY=3.7, hx=.98, hz=(-2.15, 2.55), body=V(0, 4.35, .3), knee=(1, 1, -1, -1), k=.78, drop=.1, cap=3, nod=.7))
def curve(K, u):
    n = len(K)-1; i = next(i for i in range(n) if u <= K[i+1][0]); a, b = K[i], K[i+1]; h = b[0]-a[0]; x = (u-a[0])/h; P = K[i-1] if i else (K[n-1][0]-1, *K[n-1][1:]); N = K[i+2] if i+2 <= n else (K[1][0]+1, *K[1][1:]); o = []
    for j in range(1, len(a)):
        q = (b[j]-a[j])/h; r = (a[j]-P[j])/(a[0]-P[0]); s = (N[j]-b[j])/(N[0]-b[0]); m0 = 2*q*r/(q+r) if q*r > 0 else 0; m1 = 2*q*s/(q+s) if q*s > 0 else 0
        o.append((2*x**3-3*x*x+1)*a[j]+(x**3-2*x*x+x)*m0*h+(3*x*x-2*x**3)*b[j]+(x**3-x*x)*m1*h)
    return o
FORE = ((0, 1.45, 0), (.125, -.1, 0), (.25, -1.65, 0), (.38, -1.75, 1.2), (.52, -.9, 2.35), (.68, .6, 2.3), (.86, 1.85, 1.0), (1, 1.45, 0)); HIND = ((0, 1.35, 0), (.125, -.2, 0), (.25, -1.75, 0), (.38, -2.0, .95), (.52, -1.3, 1.65), (.7, .3, 1.35), (.87, 1.6, .5), (1, 1.35, 0))
def gallop(t):
    bob = .34*max(0, sin(((t+1 if t < .04 else t)-.62)/.42*pi)) if t > .62 or t < .04 else 0; o = [bob, 4.5*sin(2*pi*(t+.12)), 6*sin(2*pi*(t+.05))]
    for i, s in enumerate((.30, .42, 0, .11)): f, h = curve(FORE if i < 2 else HIND, (t-s) % 1); o += [f, max(0, h)]
    return o
def walk(t, q):
    tr = clamp((q-1.05)/.3, 0, 1); o = [.4-.34*(q-1)+(.05+.05*tr)*cos(4*pi*(t-.06)), 1.1*sin(4*pi*(t+.05)), 4+3.5*sin(4*pi*(t+.1))]
    for i, s in enumerate((.25+.25*tr, .75+.25*tr, 0, .5)):
        p = (t-s) % 1; r = (1.05 if i < 2 else 1)*q; h = 0
        if p < .62: f = r-2*r*p/.62
        else: u = (p-.62)/.38; f = -r+2*r*(3*u*u-2*u**3); h = (.95 if i < 2 else .7)*max(0, sin(pi*u))**1.3
        o += [f, h]
    return o
Rx = lambda a: rot(math.degrees(a))
def pose(kind, rg, S, clock, w=1.):
    P, J, _ = A.parts(kind); k = rg['k']; B = rg['body']; pit = rad(S[1]*rg['nod']); T = (Rx(pit), B+V(0, (S[0]-.45)*k, 0)); F = {'Body': (np.eye(3), B, *T)}   # ชื่อ -> (R เดิม, จุดเดิม, R ใหม่, จุดใหม่)
    at = lambda f, p: f[2]@f[0].T@(p-f[1])+f[3]
    F['HNeck'] = (np.eye(3), J['HNeck'], T[0]@Rx(rad(S[2]*rg['nod'])), at(F['Body'], J['HNeck'])); rest = {t: (R, c) for _, c, _, R, _, t, _ in P if t and t[0] == 'H'}
    for i in range(4):
        n = i+1; hip = V(-rg['hx'] if i % 2 == 0 else rg['hx'], rg['hipY'], rg['hz'][i//2])-B; f, h = S[3+2*i]*k, S[4+2*i]*k; tgt = V(hip[0]+B[0], h+rg['ank'], hip[2]+B[2]-f); d = T[0].T@(tgt-T[1])-hip; L = clamp(math.hypot(d[1], d[2]), .6*k, rg['up']+rg['lo']-.02); base = math.atan2(-d[2], -d[1])
        up = base+math.acos(clamp((rg['up']**2+L*L-rg['lo']**2)/(2*rg['up']*L), -1, 1))*rg['knee'][i]; ay, az = -cos(base)*L+cos(up)*rg['up'], -sin(base)*L+sin(up)*rg['up']; lo = math.atan2(-az, -ay); sw, wd = min(1, h/k), lo+pit; hf = wd*.12*(1-sw)+sw*(wd-rad(35))
        p = T[0]@hip+T[1]; R1 = T[0]@Rx(up); R2 = T[0]@Rx(lo); R3 = T[0]@Rx(lo+hf-wd); q = p+R1@V(0, -rg['up'], 0); a = q+R2@V(0, -rg['lo'], 0)
        for nm, R, c in (('HUp%d' % n, R1, p+R1@V(0, -rg['up']/2, 0)), ('HLo%d' % n, R2, q+R2@V(0, -rg['lo']/2, 0)), ('HHoof%d' % n, R3, a+R3@V(0, -rg['foot'], 0))): F[nm] = (*rest[nm], R, c)
    for nm in sorted((x for x in J if x[:2] == 'HS'), key=lambda x: (x[:3], int(x[3:]))):
        c, n = nm[2], int(nm[3:]); par = F[nm[:3]+str(n-1)] if n > 1 else F['Body'] if c == 'D' else F['HNeck']; amp = (.07 if c == 'D' else .035)*(1+w); ph = clock*(1.3+1.2*w)-n*.55+ord(c)
        F[nm] = (np.eye(3), J[nm], par[2]@par[0].T@rot(math.degrees(amp*sin(ph)), 0, math.degrees((1.6 if c == 'D' else .8)*amp*sin(ph*.7+1))), at(par, J[nm]))
    out = []
    for kd, c, z, R, col, t, _ in P:
        t = (t or 'P').replace('W:', ''); f = F.get(t, F['Body']); D = f[2]@f[0].T; out.append((kd, D@(c-f[1])+f[3], z, D@R, col))
    return out
ROW = (('ช้างเดิน', 'Elephant1', 'E', 27, 0), ('ควายเดิน', 'Buffalo1', 'B', 16, 0), ('ควายวิ่ง (กด Shift)', 'Buffalo1', 'B', 32, 1)); N = 16
def job(a):
    j, i, yaw = a; _, kind, rk, sp, g = ROW[j]; rg = RIG[rk]; q = clamp(sp/10.5, 1, 1.5) if rk == 'B' else 1; rate = clamp(sp/18, 1.7, 2.6) if g else min(sp/(3.4*rg['k']*q), rg['cap'])
    cyc = 2 if j == 1 else 1; t = i*cyc/N % 1; S = gallop(t) if g else walk(t, q); S[0] -= 0 if g else rg['drop']; m = pose(kind, rg, S, i/N*2*pi/2.5)
    e = rk == 'E'; X, Y, Z = (7, 15, 12) if e else (4.2, 8.6, 8); dist = sp/rate; gap = dist/max(1, round(dist/6)); off = i/N*cyc*dist % gap
    for n in range(-6, 7):
        z = n*gap+off
        if abs(z) < Z-.3: m.append(('b', V(0, -.06, z), V(X*1.6, .06, .35), np.eye(3), rgb(0x9A8458)))
    m += [('b', V(x, y, z), V(.02, .02, .02), np.eye(3), rgb(0xD8C7A0)) for x in (-X, X) for y in (0, Y) for z in (-Z, Z)]; return render(m, 520, 390, yaw, 9, 2, .97)
if __name__ == '__main__':
    from multiprocessing import Pool
    with Pool(6) as p: o = p.map(job, [(j, i, 62) for i in range(N) for j in range(3)], 2)
    F = ImageFont.truetype(r'C:\Windows\Fonts\LeelaUIb.ttf', 24); fr = []
    for i in range(N):
        im = Image.new('RGB', (1580, 440), '#f3ebd9'); d = ImageDraw.Draw(im)
        for j in range(3): im.paste(o[i*3+j], (5+j*525, 45)); label(d, 15+j*525, 6, ROW[j][0], F, '#3a2415')
        fr.append(im)
    fr[0].save('now.gif', save_all=True, append_images=fr[1:], duration=40, loop=0)
    s = Image.new('RGB', (1580, 440*4)); [s.paste(fr[k], (0, 440*n)) for n, k in enumerate((0, 4, 8, 12))]; s.save('now.png')
