"""ต้นไม้ สะพาน โคม ปั้นใน Blender สองแบบ: low = เหลี่ยมน้อย  fine = ละเอียด    blender -b -P blend.py -- bodhi low"""
import sys, os; sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', 'blender'))
from bk import *
import bk
name, st = sys.argv[-2:]; low = st == 'low'; OUT = os.path.join(os.path.dirname(os.path.abspath(__file__)), f'bl_{name}_{st}.png')
for k, c in dict(lf0=0x27601C, lf1=0x357A24, lf2=0x4C9430, grass=0x5C9A34, bark=0x7A6048, barkd=0x5A4634, bricks=0xB0603F, sand=0xDCC592, tleaf=0x6E9E48, dry=0xA99556, nut=0x3E2A2A, wat=0x4FA9A6).items(): MATS[k] = (c, 0, .8 if k != 'wat' else .15, .12 if low else .2, None if low or k[:2] == 'lf' else 'wood' if k[:4] == 'bark' else None)
def glow(): m = bpy.data.materials.new('glow'); m.use_nodes = True; b = m.node_tree.nodes['Principled BSDF']; b.inputs['Base Color'].default_value = (*lin(0xFFC458), 1); b.inputs['Emission Color'].default_value = (*lin(0xFFB040), 1); b.inputs['Emission Strength'].default_value = 2.2
def brickmat(n, rx):
    m = bpy.data.materials.new(n); m.use_nodes = True; T = m.node_tree; N, L = T.nodes, T.links; b = N['Principled BSDF']; b.inputs['Roughness'].default_value = .85; c = N.new('ShaderNodeTexCoord'); mp = N.new('ShaderNodeMapping'); mp.inputs['Rotation'].default_value = (rx, 0, 0); q = N.new('ShaderNodeTexBrick'); L.new(c.outputs['Object'], mp.inputs[0]); L.new(mp.outputs[0], q.inputs['Vector'])
    q.inputs['Color1'].default_value = (*lin(0xB8694A), 1); q.inputs['Color2'].default_value = (*lin(0x964A30), 1); q.inputs['Mortar'].default_value = (*lin(0xCBB08A), 1); q.inputs['Scale'].default_value = 1; q.inputs['Brick Width'].default_value = 1.3; q.inputs['Row Height'].default_value = .5; q.inputs['Mortar Size'].default_value = .04; L.new(q.outputs[0], b.inputs['Base Color']); bu = N.new('ShaderNodeBump'); bu.invert = True; bu.inputs['Strength'].default_value = .5; bu.inputs['Distance'].default_value = .08; L.new(q.outputs[1], bu.inputs['Height']); L.new(bu.outputs[0], b.inputs['Normal'])
glow()
if not low: brickmat('bw', math.pi/2); brickmat('bt', 0)
else: MATS['bw'] = MATS['bt'] = MATS['bricks']
def clump(p, R, H, m, seed, sub=2, rough=.32):
    bm = bmesh.new(); bmesh.ops.create_icosphere(bm, subdivisions=sub, radius=1); vs = []
    for v in bm.verts: q = v.co.copy(); k = 1+rough*noise.noise(q*1.7+V((seed*7.1, seed*3.3, 0))); vs.append((p[0]+q.x*R*k, p[1]+q.y*R*k, p[2]+(q.z if q.z > -.35 else -.35)*H*k))
    fs = [tuple(v.index for v in f.verts) for f in bm.faces]; bm.free(); return obj('clump', vs, fs, m, 0 if low else 80)
def leafy(p, R, H, seed, n=420, s=.95):
    """พุ่มละเอียด: แกนทึบ + ใบเล็กจริงทุกใบ"""
    r = random.Random(seed); clump(p, R*.86, H*.86, 'lf0', seed, 3)
    for mi in range(3):
        vs, fs = [], []
        for i in range(n//3):
            z = r.uniform(-.4, 1); a = r.uniform(0, 6.283); q = math.sqrt(1-min(1, z*z)); d = V((q*math.cos(a), q*math.sin(a), z)); c = V(p)+V((d.x*R, d.y*R, d.z*H))*r.uniform(.86, 1.06); t = V((-d.y, d.x, 0)); t = t.normalized() if t.length > .01 else V((1, 0, 0)); o = (d+V((0, 0, -.9 if z < .3 else -.2))+V([r.uniform(-.4, .4) for _ in range(3)])).normalized(); k = s*r.uniform(.7, 1.2); b = len(vs); vs += [c, c+t*k*.42+o*k*.45, c+o*k*1.25, c-t*k*.42+o*k*.45]; fs.append((b, b+1, b+2, b+3))
        obj('leaves', vs, fs, 'lf%d' % mi, 0)
def ground(R, m='grass'): lathe([(.001, -1.2), (R, -1.2), (R, -.2), (R-.2, 0), (.001, 0)], m, 48 if not low else 20, smooth=30)
def tufts(R0, R1, n, seed=1):
    r = random.Random(seed); vs, fs = [], []
    for i in range(n):
        a = r.uniform(0, 6.28); q = r.uniform(R0, R1); x, y = q*math.cos(a), q*math.sin(a)
        for k in range(4): b = len(vs); u = r.uniform(0, 6.28); h = r.uniform(.8, 1.7); dx, dy = math.cos(u), math.sin(u); vs += [V((x-dy*.13, y+dx*.13, 0)), V((x+dy*.13, y-dx*.13, 0)), V((x+dx*h*.45, y+dy*h*.45, h))]; fs.append((b, b+1, b+2))
    obj('grass', vs, fs, 'lf2', 0)
def trunkm(P, W, m='bark', roots=7, rr=5, rh=4):
    n, sub = (7, 1) if low else (24, 5); o = tube(P, W, m, n, sub); o['smooth'] = 0 if low else 60
    for i in range(roots):
        a = 2*math.pi*i/roots+.3; c, s = math.cos(a), math.sin(a); w = W[0]; o = tube([(c*w*.45, s*w*.45, rh), (c*rr*.55, s*rr*.55, rh*.32), (c*rr, s*rr, -.3)], [w*.32, w*.3, w*.13], m, 5 if low else 12, 1 if low else 4); o['smooth'] = 0 if low else 60
def bodhi():
    ground(13); n = 10 if low else 28
    for i in range(n):
        a = 2*math.pi*i/n; L = 2*math.pi*8.6/n
        for k in range(1 if low else 3): box((L-.06, 1.1, 1.7 if low else .54), (8.6*math.cos(a+k*math.pi/n), 8.6*math.sin(a+k*math.pi/n), .85 if low else .28+k*.57), 'bricks', (0, 0, math.degrees(a+k*math.pi/n)+90), b=.06, seg=1)
    lathe([(7.8, 1.68), (9.4, 1.68), (9.4, 2.02), (7.8, 2.02)] if low else [(7.8, 1.7), (9.3, 1.7), (9.45, 1.8), (9.45, 1.95), (9.3, 2.08), (7.8, 2.08)], 'sand', n if low else 64, smooth=25); lathe([(.001, 1.3), (8.2, 1.3), (8.2, 0)], 'dirt' if 'dirt' in MATS else 'barkd', 24); trunkm([(0, 0, .8), (.3, .1, 5), (0, 0, 10)], [2.4, 2, 1.7], roots=9, rr=5.6, rh=5)
    for z, c in ((4.3, 'gold2'), (5.5, 'red'), (6.7, 'cream')): o = lathe([(2.15, 0), (2.45, .1), (2.45, 1.0), (2.15, 1.1)], c if c in MATS else 'gold', 9 if low else 40, p=(.25, .1, z)); low or [ring((.25, .1, z+.2+.25*k), 2.44, .07, c if c in MATS else 'gold', n=40, k=6) for k in range(4)]
    for c, x in (('red', 1.0), ('cream', 1.7)): sheet(lambda u, v, x=x: V((x+(u-.5)*.7, -2.35-.25*math.sin(v*2.5), 5.6-2.4*v)), 2 if low else 6, 3 if low else 12, c, .06)
    for i, (x, y, z, R) in enumerate(((-8, 2, 16, 6.4), (8, -1, 16.5, 6.4), (1, 6.5, 19, 6.2), (-1, -6.5, 18.4, 6), (0, 0, 22.5, 7))):
        o = tube([(0, 0, 8.5), (x*.55, y*.55, z-4.5), (x, y, z)], [1.1, .8, .5], 'bark', 6 if low else 14, 1 if low else 4); o['smooth'] = 0 if low else 60
        if low:
            clump((x, y, z), R*.86, R*.62, 'lf0', i)
            for j in range(11): t = 1-(j+.5)/11*1.25; q = math.sqrt(1-t*t); a = j*2.4+i; clump((x+math.cos(a)*q*R*.72, y+math.sin(a)*q*R*.72, z+t*R*.5), R*.42, R*.34, 'lf2' if t > .35 else 'lf1', i*20+j, 1, .5)
        else: leafy((x, y, z), R, R*.72, i, 1100, 1.15)
    for x in (-2.4, 0, 2.4): lathe([(.001, 2), (.35, 2), (.45, 2.5), (.001, 2.5)], 'brass', 8 if low else 20, p=(x, -7.6, 0)); [beam((x+d, -7.6, 2.4), (x+d*1.6, -7.6, 3.8), .06, .06, 'red', .01) for d in (-.15, 0, .15)]
    tufts(10, 12.6, 40 if low else 150); return (0, 0, 13), 112, 13
def tan():
    ground(11); r = random.Random(4)
    for x, y, h in ((0, 0, 22), (5.6, 3, 17), (-5.2, 2, 14)):
        n = int(h/1.3)
        if low: lathe([(1.5, 0), (1.05, 1.4), (.8, h)], 'barkd', 8, p=(x, y, 0), smooth=0)
        else: lathe([q for i in range(n) for t in [i/n] for q in ((1.05-.3*t+(.5 if i == 0 else 0), i*h/n), (1.17-.3*t+(.3 if i == 0 else 0), i*h/n+.9*h/n), (1.02-.3*t, i*h/n+.96*h/n))], 'barkd', 28, p=(x, y, 0), smooth=30)
        for i in range(18):
            t = r.uniform(-.45, 1); a = i*2.4; q = math.sqrt(1-t*t); d = V((math.cos(a)*q, math.sin(a)*q, t)); p0 = V((x, y, h)); p1 = p0+d*3; S = V((-math.sin(a), math.cos(a), 0)); U = d.cross(S); mt = 'dry' if t < -.15 else ('lf1', 'tleaf')[i % 2]; beam(p0, p1, .22, .16, 'dry', .02); K = 9 if low else 22; vs = [p1]; fs = []
            for k in range(K*2+1): b = math.radians(-125+250*k/(K*2)); R = 3.3*(1 if k % 2 else .8 if low else .72); vs.append(p1+(d*math.cos(b)+S*math.sin(b))*R+U*(.35 if k % 2 else -.1)-V((0, 0, .25*R*abs(math.sin(b))*.5)))
            obj('fan', vs, [(0, k, k+1) for k in range(1, K*2+1)], mt, 0, [('SOLIDIFY', dict(thickness=.05))])
        for i in range(7): a = i*.9; ball((x+1.25*math.cos(a), y+1.25*math.sin(a), h-.9-.4*(i % 2)), .72, 'nut', n=8 if low else 20)
    tufts(2, 10.4, 60 if low else 220); return (0, 0, 12.8), 98, 11
def bridge():
    H = lambda x: 6.2*(.5+.5*math.cos(math.pi*max(-1, min(1, x/21))))+.5; W = 5.2; n = 28 if low else 126; GROUP.append('stage'); box((60, 26, .3), (0, 0, -2.2), 'wat', b=.01); GROUP.pop()
    def under(x):
        o = -4
        for c in (-9.2, 0, 9.2):
            R = 3.5 if c else 4.9; top = 2 if c else 4.7; u = abs(x-c)/R
            if u < 1: o = max(o, -2.2+(top+2.2)*(1-u**1.7)**.8)
        return min(o, H(x)-.8)
    X = sorted(set([-21+42*i/n for i in range(n+1)]+[c+q*R for c, R in ((-9.2, 3.5), (0, 4.9), (9.2, 3.5)) for q in (-1, 1, -.999, .999, 0)]))
    for a, b in zip(X, X[1:]): pass
    vs = [(x, y, z) for x in X for y, z in ((-W, under(x)), (W, under(x)), (W, H(x)), (-W, H(x)))]; m = len(X); side = [(i*4, i*4+4, i*4+7, i*4+3) for i in range(m-1)]+[(i*4+1, i*4+2, i*4+6, i*4+5) for i in range(m-1)]; rest = [(i*4, i*4+1, i*4+5, i*4+4) for i in range(m-1)]+[(0, 3, 2, 1), ((m-1)*4, (m-1)*4+1, (m-1)*4+2, (m-1)*4+3)]
    obj('side', vs, side, 'bw', 20); obj('und', vs, rest, 'bw', 20); obj('top', [(x, y, H(x)) for x in X for y in (-W, W)], [(i*2, i*2+2, i*2+3, i*2+1) for i in range(m-1)], 'bt', 30)
    for q in (-1, 1):
        k = 14 if low else 42
        for i in range(k): a, b = -21+42*i/k, -21+42*(i+1)/k; beam((a, q*W, H(a)+.7), (b, q*W, H(b)+.7), .8, 1.7, 'bw', .02, over=.05); beam((a, q*W, H(a)+1.7), (b, q*W, H(b)+1.7), 1.3, .35, 'sand', .05 if not low else .02, over=.05)
        for x in (-21, -7, 7, 21): h = H(x); box((1.8, 1.8, 3.6), (x, q*W, h+1), 'bw', b=.05); lathe([(.001, 0), (1.3, 0), (1.3, .35), (.7, .5), (.95, 1.1), (.75, 1.6), (.25, 1.9), (.3, 2.2), (.001, 2.8)], 'sand', 8 if low else 32, p=(x, q*W, h+2.8), smooth=0 if low else 40)
        for c, R in ((-9.2, 3.5), (0, 4.9), (9.2, 3.5)):
            k = 8 if low else 22; P = [(c+R*(-1+2*i/k)*.999, under(c+R*(-1+2*i/k)*.999)) for i in range(k+1)]
            for i, (a, b) in enumerate(zip(P, P[1:])): beam((a[0], q*(W+.1), a[1]), (b[0], q*(W+.1), b[1]), .3, .75, 'sand' if low or i % 2 else 'bricks', .03, over=.05 if low else -.05)
    for q in (-1, 1): box((9, 26, 4), (q*25.5, 0, -1.9), 'grass', b=.15); [box((1.1, 2.7, 4.4), (q*21, y, -1.9), 'bricks', b=.08) for y in (-11.5, -8.6, 8.6, 11.5)]
    if not low: [ball((x+.3*random.random(), -W-.45, under(x)+.1), .4, 'lf1', (1.6, .5, .6), 8) for x in (-13.2, -5.2, 5.2, 13)]
    return (0, 0, 2.2), 118, 17
def lamp():
    ground(5); n = 6 if low else 28; sm = 0 if low else 35; lathe([(.001, 0), (1.5, 0), (1.5, .5), (1.2, .6), (1.2, 1), (.7, 1.2), (.001, 1.2)], 'sand', 8 if low else 40, smooth=sm)
    lathe([(.42, 1), (.3, 1.6), (.26, 8), (.4, 8.2), (.001, 8.3)] if low else [(.5, 1), (.55, 1.3), (.36, 1.7), (.3, 2), (.28, 4), (.4, 4.1), (.4, 4.3), (.28, 4.4), (.25, 7.7), (.42, 7.9), (.5, 8.15), (.001, 8.3)], 'dwood', n, smooth=sm)
    def lan(x, z, k):
        with at((x, 0, z), (0, 0, 0), k):
            lathe([(.45, 0), (.72, .3), (.8, .9), (.62, 1.6), (.45, 1.8)], 'glow', n, smooth=sm if low else 60); lathe([(.001, -.25), (.55, -.2), (.6, 0), (.45, .06)], 'red', n, smooth=sm); lathe([(1.15, 1.75), (1.15, 1.9), (.6, 2.3), (.25, 2.75), (.001, 2.8)] if low else [(1.2, 1.72), (1.25, 1.85), (.85, 2.0), (.55, 2.3), (.3, 2.7), (.2, 2.95), (.28, 3.05), (.001, 3.4)], 'red', n, smooth=sm); lathe([(.12, -.25), (.2, -.6), (.05, -1.3), (.001, -1.4)], 'gold', n if low else 14)
            for i in range(6): a = i*math.pi/3; o = tube([(.5*math.cos(a), .5*math.sin(a), 0), (.86*math.cos(a), .86*math.sin(a), .85), (.5*math.cos(a), .5*math.sin(a), 1.8)], .05, 'gold', 4 if low else 8, 1 if low else 5)
            if not low: ring((0, 0, 1.78), 1.22, .07, 'gold')
    lan(0, 8.5, 1.15)
    for q in (-1, 1): tube([(0, 0, 6), (q*1.4, 0, 6.1), (q*2.4, 0, 6.9), (q*2.9, 0, 7.8), (q*2.6, 0, 8.1)], [.18, .16, .14, .1, .05], 'dwood' if low else 'brass', 5 if low else 12, 1 if low else 5); tube([(q*2.4, 0, 6.9), (q*2.4, 0, 6.3)], .04, 'brass', 5, 1); lan(q*2.4, 3.8, .85)
    tufts(1.8, 4.6, 22 if low else 90); return (0, 0, 5.9), 44, 10
reset(); glow()
if not low: brickmat('bw', math.pi/2); brickmat('bt', 0)
(t, d, p) = globals()[name](); shot(OUT, t, d, 32, p, 85, (760, 620), 64, floor=False)
