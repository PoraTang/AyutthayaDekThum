"""ไฟล์ลองสู้บอส แยกจากเกมจริง: python demo/boss/build_demo.py [out.rbxlx] [test]   ->  demo/เสือคำ-ลองสู้.rbxlx"""
import sys, os, math, random
import numpy as np
HERE = os.path.dirname(os.path.abspath(__file__)); ROOT = os.path.dirname(os.path.dirname(HERE)); sys.path[:0] = [os.path.join(ROOT, 'concepts', 'boss_tiger')]
import panther as pan, body
from k3 import V, rgb as rgb_, lerp
sys.path.insert(0, os.path.join(ROOT, 'tools'))
import rbx
from rbx import Inst, B, C3, V3, Src, Tok, MAT, cfxml
S, S2 = 2.6, 2.3
class Rec(pan.M):
    def __init__(s): super().__init__(); s.tag = 'torso'; s.out = []
    def p(s, k, c, size, col, r=(0, 0, 0), f=1):
        R, t, q = s.F[-1]; Q = R@(r if isinstance(r, np.ndarray) else body.rot(*r)); h = col if isinstance(col, (int, np.integer)) else 0; glow = f == 1.2 and sum(rgb_(h)) > 300
        s.out.append(dict(tag=s.tag, k=k, c=R@V(*c)*q+t, s=np.maximum(V(*size)*q, .02), R=Q, col=rgb_(col, 1 if glow else f), glow=glow)); s.append(None)
pan.M = Rec
def frame(o, y, N): y = y/np.linalg.norm(y); x = N-(N@y)*y; x /= np.linalg.norm(x); return np.stack([x, y, np.cross(x, y)], 1), V(*o)
ID = np.eye(3)
def wrap(calls, tail):
    """ป้ายชื่อชิ้นที่เกิดจาก panther.limb ตามลำดับ และ tail ชิ้นถัดไป"""
    real = body.limb; i = [0]
    def f(m, *a, **k): m.tag = calls[i[0]]; i[0] += 1; real(m, *a, **k); m.tag = tail.get(i[0], 'torso')
    return f
def human():
    P = pan.BIG; w = 1.42; keep = {n: getattr(pan, n) for n in ('limb', 'fig', 'cape', 'head')}; info = {}
    def fig(m, *a, **k):
        H = keep['fig'](m, *a, **k); T = ['ul', 'll', 'ft', 'll', 'll', 'ul', 'ul']; n = len(m.out); assert n == 28, n
        for i, t in enumerate([x+'R' for x in T]+[x+'L' for x in T]): m.out[i]['tag'] = t
        for i, t in enumerate(('uaR', 'laR', 'laR', 'uaL', 'laL', 'laL')): m.out[22+i]['tag'] = t
        info['H'] = H; return H
    def cape(m, *a, **k): m.tag = 'cape'; keep['cape'](m, *a, **k); m.tag = 'torso'
    def head(m, *a, **k): m.tag = 'head'; keep['head'](m, *a, **k)
    pan.fig, pan.cape, pan.head = fig, cape, head; pan.limb = wrap(['laR']*4+['laL']*4+['llR', 'llL'], {9: 'llR', 10: 'llL'}); m = pan.big(axes=False)
    for n, f in keep.items(): setattr(pan, n, f)
    F = {'torso': (ID, V(0, 0, 0)), 'head': (ID, V(0, 3.95, 0)), 'hips': (ID, V(0, 2.2, 0))}
    cj = lambda i: V(0, 3.95-.971*i*math.cos(math.radians(9)), .72+.971*i*math.sin(math.radians(9)))
    for i in range(4): F['cape%d' % (i+1)] = (ID, cj(i))
    for o in m.out:      # แยกสะโพกออกจากอก และผ้าคลุมเป็น 4 ท่อน ให้บิดและพลิ้วได้
        if o['tag'] == 'cape': o['tag'] = 'cape%d' % (min(3, max(0, int((3.95-o['c'][1])/math.cos(math.radians(9))/.971)))+1)
        elif o['tag'] == 'torso' and o['c'][1] < 2.4 and not (abs(o['s'][0]-.1) < .005 and abs(o['s'][2]-.1) < .005): o['tag'] = 'hips'
    for q, s, h, hint, ft in ((1, 'R', P['R'], (1, -.4, .4), P['fr']), (-1, 'L', P['L'], (-1, -.4, .4), P['fl'])):
        a = V(q*(w+.42), 3.55, 0); el, hn = body.ik(a, h, .85, .85, hint); N = np.cross(hn-a, V(*hint)); F['ua'+s] = frame(a, el-a, N); F['la'+s] = frame(el, hn-el, N)
        a = V(q*.5, 2.05, 0); hint = V(q*.12, 0, -1); kn, an = body.ik(a, (ft[0], .22, ft[1]), .95, .95, hint); N = np.cross(an-a, hint); F['ul'+s] = frame(a, kn-a, N); F['ll'+s] = frame(kn, an-kn, N); F['ft'+s] = (ID, V(*an))
    ax = Rec(); ax.tag = 'axR'; F['axR'] = (ID, V(0, 0, 0))
    with ax.at(0, 0, 0, 0, 1.12): pan.waraxe(ax)
    return m.out+ax.out, F
def cat():
    keep = pan.limb; T = ['fR', 'fL', 'bR', 'bL']; seq = [x for t in T for x in ('u'+t, 'l'+t)]; real_bar, real_th = pan.M.path, pan.tigerhead
    pan.limb = wrap(seq, {2*(i+1): 'p'+t for i, t in enumerate(T)})
    def th(m, *a, **k): m.tag = 'head'; real_th(m, *a, **k)
    pan.tigerhead = th; m = pan.beast(); pan.limb, pan.tigerhead = keep, real_th
    i = max(j for j, o in enumerate(m.out) if o['tag'] == 'pbL'); 
    n = [j for j, o in enumerate(m.out) if o['tag'] == 'pbL']; [m.out[j].update(tag='tail') for j in n[4:]]
    F = {'torso': (ID, V(0, 0, 0)), 'head': (ID, V(0, 4.4, -3.3)), 'tail': (ID, V(0, 4.2, 2.7)), 'rump': (ID, V(0, 3.6, .2))}
    for o in m.out:
        if o['tag'] == 'torso' and o['c'][2] > .3: o['tag'] = 'rump'
    for t, (x, z, fz) in zip(T, ((1.05, -2.2, -3.0), (-1.05, -2.2, -1.4), (1.0, 2.0, 2.9), (-1.0, 2.0, 1.5))):
        a = V(x, 3.3, z); hint = V(0, 0, -1 if z > 0 else 1); kn, ft = body.ik(a, (x*1.12, .45, fz), 1.75, 1.7, hint); N = V(1, 0, 0) if True else None; F['u'+t] = frame(a, kn-a, N); F['l'+t] = frame(kn, ft-kn, N); F['p'+t] = (ID, V(*ft))
    return m.out, F
def rig(parent, name, out, F, k):
    top = Inst('Model', name, parent); G = {g: Inst('Folder', g, top) for g in F}
    for o in out:
        R, t = F[o['tag']]; c = R.T@(o['c']-t)*k; Q = R.T@o['R']; s = o['s']*k; sh = None
        if o['k'] == 'c': s = (s[1], s[0], s[2]); Q = Q@body.rot(0, 0, 90); sh = 2
        if o['k'] == 'e': sh = 0
        b = B(G[o['tag']], *c, R=tuple(Q.flatten())); b.part(0, 0, 0, *s, tuple(int(v) for v in o['col']), 'Neon' if o['glow'] else 'SmoothPlastic', solid=False, shape=sh, shadow=max(s) > .8)
    print(name, len(out), 'parts')
def arena(ws):
    r = random.Random(7); f = Inst('Folder', 'Arena', ws); b = B(f); b.cyl(0, -4, 0, 190, 4, 0x8C9C56, 'Grass', name='Floor'); b.cyl(0, -3.92, 0, 104, 4, 0xCDB896, 'Ground')
    for i in range(46): a = r.uniform(0, 6.28); d = r.uniform(8, 78); s = r.uniform(2, 6); b.part(d*math.cos(a), .06, d*math.sin(a), s, .22, s*.7, r.choice((0x5E5A50, 0x6E6858, 0x59613A)), 'Slate', r=(0, r.uniform(0, 180), 0), solid=False)
    for i in range(30):
        a = 2*math.pi*i/30; d = 88+r.uniform(-2, 4); h = r.uniform(26, 52); b.part(d*math.cos(a), h/2-2, d*math.sin(a), 21, h, 16, r.choice((0x4E4650, 0x5A505A, 0x453E48)), 'Slate', r=(r.uniform(-3, 3), 90-math.degrees(a)+r.uniform(-9, 9), 0))
        h2 = r.uniform(5, 15); b.part((d-9)*math.cos(a+.09), h2/2-1, (d-9)*math.sin(a+.09), r.uniform(7, 12), h2, 8, 0x5E545E, 'Slate', r=(0, r.uniform(0, 90), r.uniform(-6, 6)))
    for i in range(8):
        a = 2*math.pi*(i+.5)/8; x, z = 75*math.cos(a), 75*math.sin(a); b.box(x, 0, z, 2, 16, 2, 0x2A2024, 'Wood'); [b.box(x, 2+3.4*j, z, 2.2, .7, 2.2, 0xFFB52E, 'Neon') for j in range(4)]; b.ball(x, 17.4, z, 3.6, 0xE9DEC2)
        x, z = 74*math.cos(a+.2), 74*math.sin(a+.2); b.cyl(x, 0, z, 1.2, 6, 0x5E5A56, 'Slate'); b.cyl(x, 6, z, 4, 1.4, 0x34302E, 'Metal'); p = b.part(x, 7.6, z, 2.2, .6, 2.2, 0xFF7A1E, 'Neon', solid=False); Inst('Fire', 'Fire', p, size=9.0, heat=12.0); Inst('PointLight', 'L', p, Color=C3(0xFFA24A), Range=26.0, Brightness=1.5)
    for i in range(26): a = r.uniform(0, 6.28); d = r.uniform(94, 125); h = r.uniform(18, 30); b.box(d*math.cos(a), 20, d*math.sin(a), 2.4, h, 2.4, 0x3A2E2A, 'Wood'); [b.ball(d*math.cos(a)+r.uniform(-4, 4), 20+h+r.uniform(-3, 4), d*math.sin(a)+r.uniform(-4, 4), r.uniform(9, 15), r.choice((0x3E5230, 0x4A5E34)), 'Grass') for _ in range(3)]
    s = b.part(0, .1, 34, 6, .2, 6, 0x888888, cls='SpawnLocation', name='Spawn', tr=1.0, solid=False); s.set('Neutral', True).set('Duration', 0)
def main(out, test):
    top = []
    def svc(c): i = Inst(c, c); top.append(i); return i
    ws = svc('Workspace'); ws.set('StreamingEnabled', False)
    if test: ws.attr(Test=test)
    arena(ws); li = svc('Lighting'); li.set('ClockTime', 17.3).set('Brightness', 2.4).set('GeographicLatitude', 14.3).set('GlobalShadows', True).set('EnvironmentDiffuseScale', .6).set('EnvironmentSpecularScale', .4).set('Ambient', C3(0x8C8090)).set('OutdoorAmbient', C3(0xB8AAB4)).set('ExposureCompensation', .3)
    Inst('Atmosphere', 'Atmosphere', li, Density=.3, Offset=.1, Haze=1.6, Glare=.2, Color=C3(0xE0BFB0), Decay=C3(0x8A6A80)); Inst('BloomEffect', 'Bloom', li, Intensity=.35, Size=16.0, Threshold=1.4); Inst('ColorCorrectionEffect', 'Warm', li, TintColor=C3(0xFFF2E4), Saturation=.08, Contrast=.1)
    rs = svc('ReplicatedStorage'); g = Inst('Folder', 'Rigs', rs); o, F = human(); rig(g, 'Boss', o, F, S); o, F = cat(); rig(g, 'Cat', o, F, S2); Inst('RemoteEvent', 'Net', rs)
    rd = lambda f: Src(open(os.path.join(HERE, f), encoding='utf8').read())
    Inst('Script', 'Server', svc('ServerScriptService'), Source=rd('server.lua')); sp = svc('StarterPlayer'); sp.set('CameraMaxZoomDistance', 90.0).set('CharacterWalkSpeed', 18.0); q = Inst('StarterPlayerScripts', 'StarterPlayerScripts', sp)
    Inst('ModuleScript', 'Rig', q, Source=rd('rig.lua')); Inst('ModuleScript', 'Fx', q, Source=rd('fx.lua')); Inst('LocalScript', 'Demo', q, Source=rd('demo.lua')); w = []; [i.write(w) for i in top]
    open(out, 'w', encoding='utf8').write('<roblox version="4">\n'+''.join(w)+'</roblox>'); print(out, os.path.getsize(out))
if __name__ == '__main__':
    a = sys.argv[1:]; main(a[0] if a else os.path.join(ROOT, 'demo', 'เสือคำ-ลองสู้.rbxlx'), a[1] if len(a) > 1 else None)
