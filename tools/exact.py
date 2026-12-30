"""คนที่ต้องเหมือนแบบทุกชิ้น: เอาก้อนจากภาพออกแบบมาทั้งตัว (ไม่วาดทับหุ่น Roblox) แล้วบอกว่าแต่ละก้อนเกาะกระดูกท่อนไหน
ใช้โดย sitaart.py monkeyart.py introart.py   กระดูกและสูตรข้อต่อต้องตรงกับ Parts.rig ใน src/client/FoeParts.lua กับ Poses.lua
ตรวจ: python tools/exact_check.py (ต่อตัวด้วยโค้ดเกมจริงแล้ววัดทุกก้อนเทียบแบบ)"""
import sys, math, re
import numpy as np
import foeart as FA, body
from body import V, rgb
from contextlib import contextmanager
WHO = dict(Head='ape hood khon bufhead cockhead crochead mask spike', UpperTorso='cape cape2 cloak capeN vest plate beads ruff tattoo drape sabai collar sang cross strap scarf apron coat', LowerTorso='tail loin belt sash tass skirt torn', Shin='shin shin2', Cuff='cuffs', skip='base')
WHO = {n: t for t, q in WHO.items() for n in q.split()}
Q_ = FA.Q_; I3 = np.eye(3); unit = lambda v: v/np.linalg.norm(v)
def frame(a, b, h):      # แกน X = h, แกน -Y = ทิศ a -> b (สูตรเดียวกับ orient ใน Poses.lua)
    U = unit(b-a); h = unit(h-U*(U@h)); return a, np.stack([h, -U, -np.cross(h, U)], 1)
def bend(a, b, hint): d = unit(b-a); return unit(hint-d*(d@hint))
def joints(H, kw):
    """กระดูกในท่าของแบบ: ชื่อ -> (จุดหมุน, แกน)"""
    B = {'Head': (V(0, 4, 0), I3), 'UpperTorso': (V(0, 3.2, 0), I3), 'LowerTorso': (V(0, 2.2, 0), I3)}; seg = {}
    for q, S, n in ((1, 'Right', 'R'), (-1, 'Left', 'L')):
        a = V(q*(kw['w']+.42), 3.55, 0); el, hn = H['e'+n]; g = V(*H[n]); p = bend(a, g, V(*kw['h'+n.lower()]))
        B[S+'UpperArm'], B[S+'LowerArm'], B[S+'Hand'] = frame(a, el, p*q), frame(el, hn, p*q), (g, I3); seg[S+'UpperArm'], seg[S+'LowerArm'] = (a, el), (el, hn)
        x, z = kw['f'+n.lower()]; a = V(q*.5, 2.05, 0); t = V(x, .22, z); kn, an = body.ik(a, t, .95, .95, (q*.12, 0, -1)); p = bend(a, an, V(q*.12, 0, -1)); h = -np.cross(p, unit(an-a))
        B[S+'UpperLeg'], B[S+'LowerLeg'], B[S+'Foot'] = frame(a, kn, h), frame(kn, an, h), (V(x, .15, z), I3); seg[S+'UpperLeg'], seg[S+'LowerLeg'] = (a, kn), (kn, an); kw['gap'] = max(kw.get('gap', 0), np.linalg.norm(t-an))
    return B, seg
class Rec(FA.Rec):
    def p(s, k, c, size, col, r=(0, 0, 0), f=1):
        n = len(s.out); super().p(k, c, size, col, r, f); R, t, q = s.F[-1]; o = s.out[n]; o['s'] = np.maximum(V(*size)*q, .01); o['f'] = f; o['raw'] = col
def record(fn):
    """รันแบบหนึ่งตัว คืนก้อนทั้งหมด ตำแหน่งมือ และค่าที่ใช้ตั้งหุ่น"""
    M = Rec(); info = dict(hd=1., held={}, skin=body.SK); H = {}; mods = [m for m in list(sys.modules.values()) if str(getattr(m, '__file__', '') or '').replace('\\', '/').find('/concepts/') >= 0 or getattr(m, '__name__', '').endswith('art') or m is sys.modules['__main__']]; keep = []
    import inspect; real = {n: getattr(body, n) for n in ('fig', 'head', 'hold', 'limb')}; sig = inspect.signature(real['fig'])
    def fig(m, *a, **k):
        q = sig.bind(m, *a, **k); q.apply_defaults(); q = q.arguments; info.update({n: q[n] for n in ('w', 'hr', 'hl', 'fr', 'fl')}, skin=q['sk'], gown=q['bot'][0] in ('sarong', 'robe'))
        if info['gown']: info['fr'], info['fl'] = (.5, 0), (-.5, 0)
        n = len(m.out); H.update(real['fig'](m, *a, **k)); [o.update(fig=1) for o in m.out[n:]]; return dict(H)
    def limb(m, a, b, *r, **k):
        n = len(m.out); real['limb'](m, a, b, *r, **k)
        if m.F[-1][2] == 1 and np.allclose(m.F[-1][0], I3): [o.update(ab=(V(*a)+m.F[-1][1], V(*b)+m.F[-1][1])) for o in m.out[n:]]
    @contextmanager
    def hold(m, h, *a, **k):
        q = 'R' if np.linalg.norm(V(*h)-V(*H['R'])) < .02 else 'L'
        with real['hold'](m, h, *a, **k): old, m.tag = m.tag, 'Held'+q; info['held'][q] = m.F[-1][0]; yield m
        m.tag = old
    def head(m, *a, **k): info['hd'] = k.get('hd', 1.); old, m.tag = m.tag, 'Head'; real['head'](m, *a, **k); m.tag = old
    def put(mod, n, v): keep.append((mod, n, getattr(mod, n))); setattr(mod, n, v)
    for mod in mods:
        for n, v in dict(fig=fig, limb=limb, hold=hold, head=head).items():
            if getattr(mod, n, None) is real[n]: put(mod, n, v)
            elif n == 'head' and callable(getattr(mod, n, None)) and getattr(getattr(mod, n), 'bare', 0): pass
        for n, t in WHO.items():
            f = getattr(mod, n, None)
            if callable(f) and getattr(f, '__module__', '') and not isinstance(f, type): put(mod, n, FA.tagged(f, t))
        if isinstance(getattr(mod, 'M', None), type): put(mod, 'M', lambda: M)
    try: fn()
    finally:
        for mod, n, v in reversed(keep): setattr(mod, n, v)
    return M.out, H, info
def bone(o, H, w, B, seg, rule):
    """ก้อนนี้ขยับตามกระดูกท่อนไหน"""
    c, s, t = o['c'], o['s'], o['tag']; x = abs(c[0]); q = 'Right' if c[0] > 0 else 'Left'
    if rule: t = rule(o) or t
    if t and t[:4] == 'Held' or t == 'skip': return t
    if t == 'Shin': return q+'LowerLeg'
    if 'ab' in o and t in (None, 'LowerTorso', 'UpperTorso', 'Cuff'):      # แขนขา ปลอก สนับ: ขนานและทับกับกระดูก
        a, b = o['ab']; best = None
        for k, (p, r) in seg.items():
            u = unit(r-p); L = np.linalg.norm(r-p); d = sum(np.linalg.norm(v-p-u*((v-p)@u)) for v in (a, b)); mid = ((a+b)/2-p)@u
            lim = .9 if 'Leg' in k and s[1] < 1.4 and not o.get('fig') else .12
            if d < lim and -.35 < mid/L < 1.42 and abs(unit(b-a)@u) > (.93 if lim > .5 else .995): e = d+max(0, -mid, mid-L); best = min(best or (9, k), (e, k))
        if best: return best[1]
    if t == 'Cuff': return 'Carry'+q[0]      # โซ่ห้อยจากข้อมือ
    if t: return t
    for k in ('Right', 'Left'):
        f, g = B[k+'Foot'][0], B[k+'Hand'][0]
        if c[1] < .55 and abs(c[0]-f[0]) < .75 and -1.25 < c[2]-f[2] < .75 and max(s) < 1.5: return k+'Foot'
        if np.linalg.norm(c-g) < .3 and max(s) < 1.1: return k+'LowerArm'
    for k in ('R', 'L'):
        g = V(*H[k])
        if not o.get('fig') and np.linalg.norm(c-g) < 1.35 and (c[2] < -.95 or x > w+.75) and c[1] < 3.6: return 'Carry'+k
    if x > 1.12*w and 3.0 < c[1] < 5.2 and c[2] > -.75: return q+'UpperArm'
    if c[1] > 4.2 and x < 1.1: return 'Head'
    return 'LowerTorso' if c[1] < 2.45 else 'UpperTorso'
n4 = lambda v: FA.n(float(v), 4)
def row(t, o, c, R, skin):
    s = o['s']; k = o['k']
    if k == 'c': s = (s[1], s[0], s[2]); R = R@body.rot(0, 0, 90)
    col = '%02X%02X%02X' % tuple(int(v) for v in o['col'])
    if skin and o['raw'] == body.SK: col = 'S%s' % FA.n(o['f'], 3)      # สีผิวของผู้เล่นเอง คูณความเข้มตามแบบ
    return '{"%s","%s",%s,%s,%s,"%s"%s}' % (t, {'b': 'B', 'c': 'C', 'e': 'E', 'w': 'W'}[k], ','.join(map(n4, c)), ','.join(n4(max(v, .01)) for v in s), ','.join(FA.n(v, 3) for v in FA.euler(R)), col, ',1' if o['glow'] else '')
def person(fn, foe=False, rule=None, face=False):
    """คืน (ข้อความ Lua, ของในมือขวาของศัตรูสำหรับทำเป็นอาวุธ)   face = ใช้หน้าและสีผิวผู้เล่น"""
    out, H, kw = record(fn); B, seg = joints(H, kw); rows = []; arm = []; count = {}
    for o in out:
        if max(o['s']) < 1e-3 or o['c'][1]+o['s'][1]/2 < .02: continue      # แท่นวาง
        t = bone(o, H, kw['w'], B, seg, rule)
        if t == 'skip': continue
        count[t] = count.get(t, 0)+1; c = o['c']
        if t[:4] == 'Held':
            Rh = kw['held'][t[4]]@Q_.T; c = Rh.T@(c-V(*H[t[4]])); R = Rh.T@o['R']
            if foe and t == 'HeldR':
                s = o['s']; k = o['k']
                if k == 'c': s = (s[1], s[0], s[2]); R = R@body.rot(0, 0, 90)
                arm.append([k, [round(float(v), 4) for v in c], [round(float(v), 4) for v in s], [round(float(v), 6) for v in np.asarray(R).reshape(9)], '%02X%02X%02X' % tuple(int(v) for v in o['col']), bool(o['glow'])]); continue
        elif t[:5] == 'Carry': c = c-V(*H[t[5]]); R = o['R']
        else: p, F = B[t]; c = F.T@(c-p); R = F.T@o['R']
        rows.append(row(t, o, c, R, face))
    pose = []; tr = lambda v: '{ %s }' % ', '.join(n4(q) for q in v)
    for q in 'RL':
        e = ''
        if q in kw['held']: Rw = kw['held'][q]@Q_.T; e = ', aim = { %s }' % ', '.join(FA.n(math.degrees(v), 3) for v in (math.atan2(Rw[0, 2], Rw[2, 2]), math.asin(max(-1, min(1, -Rw[1, 2]))), math.atan2(Rw[1, 0], Rw[1, 1])))
        pose.append('%s = { at = %s%s, pole = %s }' % (q, tr(V(*H[q])-V(0, 3.2, 0)), e, tr(kw['h'+q.lower()])))
    print('  %d ก้อน' % len(rows), count, 'gap %.2f' % kw['gap'])
    return '{ exact = true, %sskin = "%06X", w = %s, h = 1, hd = %s, pose = { %s, l = %s, r = %s }, p = {\n%s } }' % ('gown = true, ' if kw['gown'] else '', kw['skin'], FA.n(kw['w']), FA.n(kw['hd']), ', '.join(pose), tr(kw['fl']), tr(kw['fr']), ',\n'.join(rows)), arm
