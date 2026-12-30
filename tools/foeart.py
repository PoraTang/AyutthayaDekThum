"""แปลงโมเดลศัตรูและผีจาก concepts/npcs (foes.py, ghosts.py) เป็น src/shared/FoeArt.lua และอาวุธเฉพาะศัตรู
รันเมื่อแก้ภาพออกแบบ: python tools/foeart.py"""
import os, sys, math, json
import numpy as np
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__))); sys.path.insert(0, os.path.join(ROOT, 'concepts', 'npcs'))
import body, foes, ghosts, quest, town, masters
from body import V, rgb
GLOW = {0x49E8A0, 0x6BFFC8, 0x9FF2D0, 0xFF7A2E, 0xFF7A1E, 0xFFC23A, 0xFFA23C, 0xFF6A1E, 0xFFA82E, 0xFFD24A, 0x9BFF7A, 0xFFC83C, 0xFF3A20, 0xFF2A1A, 0xFFD23A, 0xFF8A1E, 0xD8FF7A, 0xC8FF6A, 0xFF5A2A, 0xE0261C, 0x7FDCFF, 0xE8FBFF, 0x3CFFB0, 0xFFC860}
Base = body.M
class Rec(Base):
    """M ที่จำว่าแต่ละชิ้นเป็นของส่วนไหน"""
    def __init__(s): super().__init__(); s.tag = None; s.out = []; s.meta = {}
    def p(s, k, c, size, col, r=(0, 0, 0), f=1):
        R, t, q = s.F[-1]; Q = R@(r if isinstance(r, np.ndarray) else body.rot(*r))
        s.out.append(dict(tag=s.tag, k=k, c=R@V(*c)*q+t, s=np.maximum(V(*size)*q, .03), R=Q, col=rgb(col, f), glow=col in GLOW))
    def man(s, *a, **k): pass
def tagged(fn, tag):
    def g(m, *a, **k):
        old = m.tag; m.tag = tag if old is None else old
        try: return fn(m, *a, **k)
        finally: m.tag = old
    return g
real = {n: getattr(body, n) for n in ('fig', 'head', 'arms', 'hold', 'limb', 'base')}
def euler(R):       # CFrame.Angles(x, y, z)
    y = math.asin(max(-1, min(1, R[0, 2]))); return (math.degrees(math.atan2(-R[1, 2], R[2, 2])), math.degrees(y), math.degrees(math.atan2(-R[0, 1], R[0, 0])))
def n(v, d=3): t = ('%.*f' % (d, v)).rstrip('0').rstrip('.'); return '0' if t in ('-0', '') else t
def row(limb, o, c, s, R):
    if o['k'] == 'c': s = (s[1], s[0], s[2]); R = R@body.rot(0, 0, 90)          # ทรงกระบอกของ Roblox วางตามแกน X
    e = euler(R); return '{"%s","%s",%s,%s,%s,"%02X%02X%02X"%s}' % (limb, {'b': 'B', 'c': 'C', 'e': 'E', 'w': 'W'}[o['k']], ','.join(n(v) for v in c), ','.join(n(v) for v in s), ','.join(n(v, 1) for v in e), *(int(round(x)) for x in o['col']), ',1' if o['glow'] else '')
# ---------------- คน: ชิ้นส่วนเกาะหุ่น R15 (ใช้ทั้งกองโจรและชาวเมือง) ----------------
REST = {'Head': (0, 4.6, 0), 'UpperTorso': (0, 3.2, 0), 'LowerTorso': (0, 2.2, 0), 'RightUpperArm': (1.5, 3.41, 0), 'LeftUpperArm': (-1.5, 3.41, 0)}
Q_ = np.array([[1, 0, 0], [0, 0, 1], [0, -1, 0]], float)      # ของในมือ: ยาวไปทาง +Y ในภาพ -> -Z ในเกม
MODS = (foes, quest, town, masters, body)
def seg(p, a, b): d = b-a; t = float(np.clip((p-a)@d/(d@d), 0, 1)); return t, np.linalg.norm(p-a-d*t)
def person(fn, foe=False, fix=None, side=False, items=True):
    from contextlib import contextmanager
    M = Rec(); info = dict(hd=1., k=1., arms=[], held={}); rows = []; H = {}
    def add(limb, c, s, col, R=np.eye(3), f=1, k='b'): rows.append(row(limb, dict(k=k, col=rgb(col, f), glow=False), V(*c), V(*s), R))
    def fig(m, sk=body.SK, bot=('chong', body.RED, body.GOLD), top=None, sl=0, R=(1.7, 1.9, -.2), L=(-1.7, 1.9, -.2), fr=(.58, -.08), fl=(-.58, .1), w=1., shoe=None, boot=None, sc=None, hr=(.4, -.5, .8), hl=(-.4, -.5, .8), belly=0, cuff=None, limbs=True):
        info.update(gown=bot[0] in ('sarong', 'robe'), skin=sk, top=top, sl=sl, w=w, boot=boot, shoe=shoe, sc=sc if sc is not None else top); m.tag = 'skip'; H.update(real['fig'](m, sk, bot, top, sl, R, L, fr, fl, w, shoe, boot, sc, hr, hl, belly, cuff)); m.tag = None
        k, c, c2 = (*bot, None, None)[:3]; h2 = c if c2 is None else c2; hf = 1 if c2 is not None else .85
        def leg(part, a, b, x, z, col, f=1): top_, ln = (.42, .82) if part == 'Upper' else (.38, .93); [add(q+part+'Leg', (0, top_-ln*(a+b)/2, 0), (x, ln*(b-a), z), col, f=f) for q in ('Left', 'Right')]
        if k == 'chong': leg('Upper', -.06, .98, 1.14, 1.16, c, 1.04); leg('Upper', .84, 1.12, 1.2, 1.22, h2, .92)
        if k == 'wrap': leg('Upper', -.06, .7, 1.08, 1.1, c); leg('Upper', .58, .72, 1.11, 1.13, h2, .9)
        if k in ('long', 'short'): leg('Upper', -.06, 1.06, 1.07, 1.08, c)
        if k == 'long': leg('Lower', -.08, 1.0, 1.06, 1.07, c, .97)
        if k in ('sarong', 'robe'):
            for i in range(4): hh = .43 if k == 'sarong' else .51; add('LowerTorso', (0, .42-.3*(k == 'robe')+i*(.42 if k == 'sarong' else .5)+hh/2-2.2, 0), (2.12+.02*i, hh, 1.24+.02*i), c, f=1+.03*(i % 2))
            y = .42 if k == 'sarong' else .12; add('LowerTorso', (0, y+.1-2.2, 0), (2.16, .22, 1.3), h2, f=hf); add('LowerTorso', (.3, y+.85-2.2, -.66), (.5, 1.7, .06), c, f=.86); c2 is not None and add('LowerTorso', (.3, y+.85-2.2, -.7), (.12, 1.7, .04), c2)
        if k == 'chong': add('LowerTorso', (0, 1.75-2.2, .58), (.5, .9, .2), c, f=.88); add('LowerTorso', (0, 1.57-2.2, -.6), (.42, .95, .12), c, f=.86)
        info['pel'] = rgb(c, 1.02); add('LowerTorso', (0, 2.05-2.2, 0), (2.09, .55, 1.15), c, f=1.02)
        if boot is not None: leg('Lower', .2, 1.02, 1.08, 1.08, boot); leg('Lower', .16, .34, 1.16, 1.16, boot, 1.2)
        if cuff is not None: leg('Lower', .78, .95, 1.1, 1.1, cuff)
        ft = boot if boot is not None else shoe
        if ft is not None: [add(q+'LowerLeg', (0, -.72, -.1), (1.08, .36, 1.3), ft) for q in ('Left', 'Right')]
        if belly: add('UpperTorso', (0, -.45+belly*.0, -.38), (1.9, 1.7, belly), top if top is not None else sk, k='e'); 
        if top is None: [add('UpperTorso', (q*.47, -.08+.275-.0, -.49), (.74, .55, .1), sk, f=1.05) for q in (-1, 1)]; add('UpperTorso', (0, -.5, -.5), (.7, .7, .06), sk, f=.94)
        if sl == 1: [add(q+'UpperArm', (0, -.34, 0), (1.12, .2, 1.13), info['sc'], f=.82) for q in ('Left', 'Right')]
        if sl == 2: [add(q+'LowerArm', (0, -.4, 0), (1.12, .2, 1.13), info['sc'], f=.82) for q in ('Left', 'Right')]
        return H
    def head(m, sk, hair='crew', hc=body.BLK, beard=None, bc=None, face='calm', hat=None, hd=1., wrap=None, y=4., eye=0x15100E, z=0, tilt=0, yaw=0):
        info['hd'] = hd; info.setdefault('skin', sk); old, m.tag, F = m.tag, 'Head', m.F; m.F = [(np.eye(3), V(0, 0, 0), 1)]; real['head'](m, sk, hair, hc, beard, bc, face, hat, 1., wrap, 4., eye)
        if hair in ('crew', 'bun', 'long', 'wavy', 'tail', 'knot', 'wrap'): m.cy(0, 4.3, .07, 1.36, .62, hc)      # ผมด้านหลังโค้งตามหัว
        m.F, m.tag = F, old
    def arms(m, H, c, k=(.35, .85), which='RL', d=.94, f=1): info['arms'].append((c, k, which, d, f))
    @contextmanager
    def hold(m, h, *a, **k):
        q = 'R' if np.linalg.norm(V(*h)-V(*H['R'])) < .02 else 'L'
        with real['hold'](m, h, *a, **k):
            old, m.tag = m.tag, 'skip' if foe else 'Held'+q; R, t, z = m.F[-1]; info['held'][q] = (R, t, z); yield m
        m.tag = old
    def limb(m, *a, **k): i = len(m.out); real['limb'](m, *a, **k); [o.update(limb=1) for o in m.out[i:]]
    keep = [(mod, nm, getattr(mod, nm)) for mod in MODS for nm in ('M', 'fig', 'head', 'arms', 'hold', 'base', 'limb', 'basket', 'gun', 'shield') if hasattr(mod, nm)]
    for mod in MODS: mod.M = lambda: M; mod.fig, mod.head, mod.arms, mod.hold = fig, head, arms, hold; mod.base = tagged(real['base'], 'skip')
    for mod in (foes, quest, town): mod.limb = limb; mod.basket = tagged(BASKET, 'Side'); mod.gun = tagged(GUN, 'CarryR'); mod.shield = tagged(SHIELD, 'CarryL')
    foes.wp = lambda *a, **k: None; foes.wisp = lambda m: None; foes.mask = tagged(MASK, 'Head')
    def kid(f, k=.74): info['k'] = k; f(M); return M
    town.kid = kid
    try: fn()
    finally:
        for mod_, n_, v_ in keep: setattr(mod_, n_, v_)
    w = info.get('w', 1.); info['w'] = w
    cape = any(o['s'][1] > 1.9 and o['s'][0] > 1 and o['c'][2] > .5 and o['tag'] != 'skip' for o in M.out)
    def arm(q): sx = 1 if q == 'R' else -1; el, hn = H['e'+q]; return V(sx*(w+.42), 3.55, 0), V(*el), V(*hn)
    for o in M.out:
        c, s, R, t = o['c'], o['s'], o['R'], o['tag']; x = abs(c[0])
        if fix: t = fix(o, t) or t; c, s = o['c'], o['s']; x = abs(c[0])
        if t == 'skip' or max(s) < .035: continue
        if cape and c[2] > .5 and c[1] < 2.6 and s[0] < .7 and s[1] < 1.3 and t is None: continue
        if t and t[:4] == 'Held':
            if items: Rh, th, zh = info['held'][t[4]]; rows.append(row(t, o, Q_@(Rh.T@(c-th)/zh), s/zh, Q_@Rh.T@R))
            continue
        if t is None and foe:
            if fn is foes.e16 and c[0] < -1.2 and c[2] < -.6: t = 'Flame'
            if fn is foes.e15 and (c[2] < -1 or s[1] > 1.9 and s[0] < .2): continue
            if fn is foes.e5 and c[2] < -1.2 and c[0] < -.5 or fn is foes.e14 and c[2] < -1.2 and c[0] < -.5: t = 'CarryL'
        if t == 'Flame': rows.append(row('LeftHand', o, c-V(-1.9, 2.1, -1.05), s, R)); continue
        if t is None and H and not foe:
            best = None
            for q in 'RL':
                A, E, N = arm(q); hand = V(*H[q])
                if o.get('limb'):
                    for part, a, b, top_, ln in (('UpperArm', A, E, .4, .8), ('LowerArm', E, N, .3, .85)):
                        tt, d = seg(c, a, b)
                        if d < .3 and min(s[0], s[2]) > .6: best = (q, part, a, b, top_, ln, tt)
                if best: break
                if np.linalg.norm(c-hand) < .3 and min(s) > .05 and max(s) < .95: t = ('Right' if q == 'R' else 'Left')+'Hand'; rows.append(row(t, o, (0, 0, 0) if s[1] > .3 else (0, c[1]-hand[1], 0), s*1.15, np.eye(3))); break
            if best:
                q, part, a, b, top_, ln, tt = best; rows.append(row(('Right' if q == 'R' else 'Left')+part, o, (0, top_-ln*tt, 0), (s[0]*1.12, s[1], s[2]*1.12), np.eye(3))); continue
            if t: continue
            near = min('RL', key=lambda q: np.linalg.norm(c-V(*H[q])))
            if 3.3 < c[1] < 5.2 and c[2] > -.7 and x/w > 1.12: t = 'RightUpperArm' if c[0] > 0 else 'LeftUpperArm'
            elif c[1] < 1.75 and (x > 1.45 or c[1] < .9 and x > 1.2 or c[2] < -1.15): t = 'Side'
            elif (x > 1.12*w+.1 or c[2] < -.95) and np.linalg.norm(c-V(*H[near])) < 2.4 and c[1] < 6.2: t = 'Carry'+near if abs(H[near][0]) > 1.15 else 'UpperTorso'
        if t == 'Side':
            if side: rows.append(row('Side', o, c, s, R))
            continue
        if t in ('CarryR', 'CarryL'):
            if not items: continue
            b = V(*((-1.35, 2.6, -1.5) if fn is foes.e5 else (-1.45, 2.6, -1.45))) if foe else V(*H[t[5]]); rows.append(row(t, o, c-b, s, R)); continue
        if t is None:
            if x/w > 1.12 and 3.3 < c[1] < 5.2: t = 'RightUpperArm' if c[0] > 0 else 'LeftUpperArm'
            elif c[1] > 4.2: t = 'Head'
            elif c[1] < 2.5 and s[1] < 2 or c[1] < 1.4: t = 'LowerTorso'
            else: t = 'UpperTorso'
        c = c-V(*REST[t])
        if t != 'Head':
            if 'Arm' in t: c[0] -= np.sign(REST[t][0])*(w-1)
            else: c[0] /= w; s = V(*[s[i]*np.linalg.norm(R[:, i]*V(1/w, 1, 1)) for i in range(3)])
        rows.append(row(t, o, c, s, R))
    for c, k, which, d, f in info['arms']:
        for q in which: add(('Right' if q == 'R' else 'Left')+'LowerArm', (0, .5-(k[0]+k[1])/2, 0), (d/.8, k[1]-k[0], (d+.04)/.82), c, f=f)
    # ท่ายืนตามภาพ: มือเทียบกับกลางอก, ทิศของในมือ (หัน, เงย, เอียง)
    pose = []
    for q in 'RL':
        if q not in H or foe: continue
        p = V(*H[q])-V(0, 3.2, 0); e = ''
        if items and q in info['held']: Rw = info['held'][q][0]@Q_.T; e = ', aim = { %s }' % ', '.join(n(math.degrees(v), 1) for v in (math.atan2(Rw[0, 2], Rw[2, 2]), math.asin(max(-1, min(1, -Rw[1, 2]))), math.atan2(Rw[1, 0], Rw[1, 1])))
        pose.append('%s = { at = { %s }%s }' % (q, ', '.join(n(v) for v in p), e))
    h = lambda c: '"%06X"' % c if c is not None else 'nil'
    return ('{ gown = true, ' if info.get('gown') else '{ ')+'pel = %s, skin = %s, top = %s, sc = %s, sl = %d, w = %s, h = %s, hd = %s, shoe = %s, %sp = {\n%s } }' % ('"%s"' % ('%02X%02X%02X' % tuple(int(round(v)) for v in info['pel']) if not isinstance(info['pel'], str) else info['pel']) if 'pel' in info else 'nil', h(info['skin']), h(info.get('top')), h(info.get('sc')), info.get('sl', 0), n(w*info['k']), n(info['k']), n(info['hd']*info['k']), h(info.get('boot') if info.get('boot') is not None else info.get('shoe')), 'pose = { %s }, ' % ', '.join(pose) if pose else '', ',\n'.join(rows))
MASK, BASKET, GUN, SHIELD = foes.mask, body.basket, body.gun, body.shield
# ---------------- ผี: แบ่งเป็นกระดูกไม่กี่ชิ้น ขยับเองใน Ghosts.client.lua ----------------
def ghost(fn, kind, scale):
    M = Rec(); st = [0]
    def head(m, *a, **k): old, m.tag = m.tag, 'head'; real['head'](m, *a, **k); m.tag = old
    def path(P, W, c, f=(1, .93), rod=False, over=.1):
        old = M.tag
        if rod and M.tag == 'guts': M.tag = 'g%d' % (st[0] % 8); st[0] += 1
        Base.path(M, P, W, c, f, rod, over); M.tag = old
    M.path = path
    for mod in (ghosts, body): mod.M = lambda: M; mod.head = head; mod.base = lambda *a, **k: None; mod.fig = real['fig']; mod.arms = real['arms']; mod.hold = real['hold']
    ghosts.banana = lambda *a, **k: None; ghosts.guts = tagged(GUTS, 'guts')
    fn(); rows = []; piv = ghosts.SPIV.get(fn.__name__) or PIV[kind]; more = ''.join('%s = true, ' % k for k in ('walk', 'hop') if getattr(fn, k, 0))
    for o in M.out:
        c, t = o['c'], o['tag']; x, y, z = c; q = 'R' if x > 0 else 'L'
        if t in ('head', 'body', 'orbit', 'armR', 'armL', 'legR', 'legL'): pass      # ผีชุดใหม่บอกส่วนมาเอง
        elif kind == 'krasue':
            if t is None: t = 'skip' if y < 2 and abs(o['s'][0]-.12) < .001 else 'orbit' if o['glow'] and o['s'][0] < .17 else 'head'
        elif kind in ('tani', 'takian'):
            if y < .2 and o['s'][1] < .1 and kind == 'tani' and z < -.7: t = 'skip'
            elif kind == 'takian' and (np.allclose(o['col']/max(o['col']), rgb(0x5A3E28)/90, atol=.04) or z > .95 or x > .55 and z > .65 or y > 6.2): t = 'skip'
            elif kind == 'takian' and o['s'][1] < .07 and abs(o['s'][0]-.2) < .001: t = 'orbit'
            elif t is None: t = 'arm'+q if (abs(x) > 1.0 and 1.7 < y < 4.05 and z < .5) or z < -.95 and y > 1.6 else 'body'
        elif kind == 'krahang':
            if t is None: t = 'arm'+q if abs(x) > 1.2 and y > 3.2 else 'body'
        else:
            if t is None:
                if y > 7.25 and abs(x) < .8: t = 'head'
                elif y < 1.0 and o['glow']: t = 'orbit'
                elif abs(x) > .93 and y < 6.85: t = 'arm'+q
                elif y < 3.95 and .35 < abs(x) < .95 and o['s'][0] < .7: t = 'leg'+q
                else: t = 'body'
        if t == 'skip': continue
        if t == 'guts': t = 'g8'
        rows.append(row(t, o, (c-V(*piv.get(t[:1] if t[0] == 'g' else t, (0, 0, 0))))*scale, o['s']*scale, o['R']))
    P = ', '.join('%s = { %s }' % (k if len(k) > 1 else 'g', ', '.join(n(v*scale) for v in p)) for k, p in piv.items())
    return '{ kind = "%s", %sscale = %s, pivot = { %s }, p = {\n%s } }' % (kind, more, n(scale), P, ',\n'.join(rows))
GUTS = ghosts.guts
HUM = dict(head=(0, 4, 0), armR=(1.34, 3.55, 0), armL=(-1.34, 3.55, 0))
PIV = dict(storm=dict(HUM, legR=(.45, 2.0, 0), legL=(-.45, 2.0, 0)), krasue=dict(head=(0, 4.7, 0), g=(0, 4.3, 0)), tani=HUM, takian=HUM, krahang=dict(head=(0, 5.5, 0), armR=(1.5, 5.05, 0), armL=(-1.5, 5.05, 0)), pret=dict(head=(0, 7.4, -.2), armR=(1.0, 6.6, -.05), armL=(-1.0, 6.6, -.05), legR=(.42, 3.9, .1), legL=(-.42, 3.9, .1)))
# ---------------- อาวุธเฉพาะศัตรู: ยาวไปทาง +Y ในภาพ -> -Z ในเกม ----------------
def weapon(fn):
    M = Rec(); fn(M); Q = np.array([[1, 0, 0], [0, 0, 1], [0, -1, 0]], float); out = []
    for o in M.out:
        s, R = o['s'], Q@o['R']; k = o['k']
        if k == 'c': s = (s[1], s[0], s[2]); R = R@body.rot(0, 0, 90)
        out.append([k, [round(float(v), 4) for v in Q@o['c']], [round(float(v), 4) for v in s], [round(float(v), 5) for v in R.reshape(9)], '%02X%02X%02X' % tuple(int(round(x)) for x in o['col']), o['glow']])
    return out
def axe(m):
    m.cy(0, -2.6, 0, .26, 5.6, 0x4A2E1A); m.b(0, 2.2, -.5, .16, .9, 1.0, body.IRON); m.b(0, 1.9, -1.05, .12, 1.6, .36, body.STEEL); m.b(0, 2.3, .5, .16, .5, .6, body.IRON); m.cy(0, 3.0, 0, .34, .3, 0xC98A3A)
def trident(m):
    m.cy(0, -2.6, 0, .24, 5.4, foes.NG); m.cy(0, 2.7, 0, .4, .24, body.GOLD); m.b(0, 2.9, 0, .16, 1.5, .34, foes.GR, f=1.15); [m.path([(q*.1, 2.9, 0), (q*.6, 3.1, 0), (q*.55, 4.0, 0)], (.2, .16), foes.GR, (1.15, 1.05)) for q in (-1, 1)]
def arrow(m): m.cy(0, -.2, 0, .1, 2.4, foes.GR); m.b(0, 2.2, 0, .2, .4, .2, foes.EY); [m.bc(x, -.05, z, .22, .5, .04 if x else .22, foes.EY) for x, z in ((.0, .0),)]
def torch(m): body.torch(m)
if __name__ == '__main__':
    out = ['-- สร้างจาก tools/foeart.py (อย่าแก้ตรงนี้): หน้าตาศัตรู e1-e16 และผี x1-x8 ตามภาพที่เลือกไว้ใน concepts/npcs', '-- ชิ้น = { ส่วนที่เกาะ, ทรง, x, y, z, กว้าง, สูง, ลึก, หมุน x y z, สี, 1 = เรืองแสง }', 'local A = {}']; cnt = {}
    for i in range(1, 17): t = person(getattr(foes, 'e%d' % i), foe=True); cnt['e%d' % i] = t.count('\n'); out.append('A.e%d = %s' % (i, t))
    for i, (k, s) in enumerate((('krasue', 1.35), ('krasue', 1.45), ('krahang', 1.4), ('tani', 1.45), ('tani', 1.75), ('takian', 1.6), ('pret', 1.6), ('pret', 1.75), ('pret', 6), ('storm', 1.55), ('storm', 1.6), ('storm', 1.6), ('storm', 1.6), ('storm', 1.55), ('storm', 2.1)), 1): t = ghost(getattr(ghosts, 'x%d' % i), k, s); cnt['x%d' % i] = t.count('\n'); out.append('A.x%d = %s' % (i, t))
    out.append('A.torch = {\n%s }' % ',\n'.join(row('LeftHand', o, o['c'], o['s'], o['R']) for o in (lambda m: (body.torch(m), m.out)[1])(Rec())))
    open(os.path.join(ROOT, 'src', 'shared', 'FoeArt.lua'), 'w', encoding='utf8', newline='\n').write('\n'.join(out+['return A', '']))
    # ---- ชาวเมือง: รหัส = (แบบ, ค่าเพิ่ม) ----
    def drop(test): return lambda o, t: 'skip' if t != 'Head' and test(o) else None
    def coat3(o, t):    # ครุยกว้างขึ้น ต้นขาจะได้ไม่ทะลุ
        if t is None and 1.2 < o['s'][2] < 1.32 and o['c'][1] < 1.75: o['s'] = V(o['s'][0]*1.03, o['s'][1], o['s'][2]+.26); o['c'] = V(o['c'][0], o['c'][1], .13)
        elif t is None and o['s'][0] > 1.9 and abs(o['s'][2]-.3) < .02 and o['c'][2] > .4: o['c'] = V(o['c'][0], o['c'][1], .72)
    P = dict(market=(quest.q1, {}), smith=(quest.q2, dict(fix=lambda o, t: 'skip' if t == 'HeldL' else None)), palace=(quest.q3, dict(fix=coat3)), fort=(quest.q5, dict(side=True)),
        japan=(quest.q6, dict(fix=lambda o, t: 'LowerTorso' if t is None and o.get('limb') and o['c'][2] > .1 and o['c'][1] < 2.6 else None)), dutch=(quest.q7, dict(side=True)), portugal=(quest.q8, dict(side=True)), priest=(quest.q9, dict(side=True, fix=lambda o, t: 'Side' if t is None and abs(o['c'][0]-1.75) < .3 and abs(o['c'][2]-.2) < .3 and (o['s'][0] < .5 or o['c'][1] > 5) else None)), lopburi=(quest.q10, dict(side=True)),
        bang=(quest.q11, dict(fix=drop(lambda o: o['c'][2] < -.95 or max(o['s']) > 3))), mahout=(quest.q12, dict(side=True, fix=lambda o, t: 'LowerTorso' if t is None and o['c'][2] > -.6 and .9 < o['c'][0] < 1.6 and o['c'][1] < 2.2 else None)), north=(quest.q13, dict(side=True)), shaman=(quest.q14, dict(side=True)), stable=(quest.q15, dict(side=True)))
    def carry(o, t): return 'UpperTorso' if t == 'Side' or t is None and (o.get('limb') and o['s'][0] < .3 or abs(o['c'][2]) > 1.3) else None
    for i in range(1, 17): P['t%d' % i] = (getattr(town, 't%d' % i), {})
    P['t6'] = (town.t6, dict(fix=drop(lambda o: o['c'][2] > .9))); P['t5'] = (town.t5, dict(fix=drop(lambda o: o['c'][0] > 1.2 and o['c'][1] < 2.1)))
    P['t1'] = (town.t1, dict(fix=carry)); P['t11'] = (town.t11, dict(fix=drop(lambda o: o['c'][2] < -.95 or o['c'][1] < .3)))
    P['c6'] = (town.t6, dict(items=False, fix=drop(lambda o: o['c'][2] > .9 or o['c'][2] < -.95))); P['c3'] = (town.t3, dict(items=False, fix=drop(lambda o: o['c'][2] < -1.2))); P['c5'] = (town.t5, dict(items=False, fix=drop(lambda o: o['c'][2] < -.95 or o['c'][0] > 1.2 and o['c'][1] < 2.1))); P['c12'] = (town.t12, dict(items=False))
    P['hermit'] = (masters.m1, {}); P['tigerman'] = (masters.m2, {})      # ครูในพิธีลงยันต์
    fo = ['-- สร้างจาก tools/foeart.py (อย่าแก้ตรงนี้): หน้าตาคนให้เควสและชาวเมืองตามภาพใน concepts/npcs', 'local A = {}']
    for k, (fn, kw) in P.items(): t = person(fn, **kw); cnt[k] = t.count('\n'); fo.append('A.%s = %s' % (k, t))
    def sit(o, t):      # พระนั่ง: เอาเฉพาะหัว ลูกประคำ และตาลปัตร
        c = o['c']
        if t == 'Head': return
        if c[0] > 1.6 and abs(c[2]-.5) < .2: return 'Side'
        if o['k'] == 'e' and c[1] > 1.5 or c[2] < -.35 and abs(c[0]) < .05 and 1.6 < c[1] < 2.3 and max(o['s']) < .4: o['c'] = V(c[0], c[1]+.97, c[2]-.33); return 'UpperTorso'
        return 'skip'
    hh = person(quest.q4, fix=sit, side=True); fo.append('A.monk = %s' % hh)
    open(os.path.join(ROOT, 'src', 'shared', 'FolkArt.lua'), 'w', encoding='utf8', newline='\n').write('\n'.join(fo+['return A', ''])); print('folk', sum(map(len, fo)))
    W = dict(foe_axe=dict(Main=weapon(axe)), foe_trident=dict(Main=weapon(trident)), foe_jade_spear=dict(Main=weapon(lambda m: body.spear(m, 3.4, 2.6, foes.NG, foes.GR, body.GOLD))), foe_jade_sword=dict(Main=weapon(lambda m: body.sword(m, 2.8, body.GOLD, foes.NG, .35, 0x9FF2D0))), foe_bow=dict(Main=weapon(arrow), Off=weapon(lambda m: body.bow(m, foes.NG))))
    json.dump(W, open(os.path.join(ROOT, 'tools', 'foe_weapons.json'), 'w')); print(cnt, {k: sum(map(len, v.values())) for k, v in W.items()}, sum(map(len, out)))
