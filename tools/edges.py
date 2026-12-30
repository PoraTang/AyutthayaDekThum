"""เช็คด้านคมของอาวุธ: ยืนถือแล้วคมต้องไม่หันเข้าหาตัว และตอนฟันคมต้องนำหน้า   python tools/edges.py moves.json
คม = -Y ของอาวุธ, ปลาย = -Z (เหมือน tools/weapons.py)"""
import sys, re, os, json, math, numpy as np
V = lambda *a: np.array(a, float)
def E(x, y, z):
    x, y, z = np.radians((x, y, z)); c, s = np.cos, np.sin
    return V([1, 0, 0], [0, c(x), -s(x)], [0, s(x), c(x)]) @ V([c(y), 0, s(y)], [0, 1, 0], [-s(y), 0, c(y)]) @ V([c(z), -s(z), 0], [s(z), c(z), 0], [0, 0, 1])
aim = lambda b: E(0, b[0], 0) @ E(b[1], 0, 0) @ E(0, 0, b[2] if len(b) > 2 else 0)
def self_(r, b, body=(0, 0, 0)):
    """บวก = คมหันออกจากตัว ลบ = หันเข้าหาตัว (วัดที่กลางใบ เทียบกับแกนตัวในแนวราบ)"""
    p = E(0, body[0], 0) @ E(-body[1], 0, 0) @ V(*r[:3]); R = aim(b); m = p+R @ V(0, 0, -2.4); y = np.clip(m[1], -3, 1.6); d = m-V(0, y, 0); return float((R @ V(0, -1, 0)) @ d/np.linalg.norm(d))
if __name__ == '__main__':
    D = json.load(open(sys.argv[1])); bad = 0; EDGED = ('blade', 'twin', 'great', 'pole', 'axe')
    def say(n, v, lim=-.15):
        global bad; f = v < lim; bad += f; print('%s %+.2f %s' % ('XX' if f else 'ok', v, n))
    for s in EDGED:
        S = D['styles'][s]
        for k in ('free', 'guard', 'run'):
            q = S[k]; bd = q.get('body', (0, 0, 0)); say(f'{s} {k}', self_(q['r'], q['b'], bd))
            if 'off' in q and q['off']: say(f'{s} {k} ซ้าย', self_(q['off'][0], q['off'][1], bd))
        for w in ('walk', 'run'):
            a = D['carry'][s][w]; t, o = math.radians(a['arm'][0]), math.radians(a['arm'][1]); el = t+math.radians(a['arm'][2]); r = (1.5+1.5*math.sin(o), .4-.75*math.cos(t)-.85*math.cos(el), -.75*math.sin(t)-.85*math.sin(el)); say(f'{s} carry {w}', self_(r, a['aim']))
        for i, st in enumerate(S['steps'], 1):
            K = st['keys']; tr = st.get('trail'); 
            if not tr: continue
            for side in ('r', 'off'):
                if not all(isinstance(k.get('off'), list) and len(k['off']) == 2 for k in K) and side == 'off': continue
                def at(t):
                    u = t/st['dur']; j = max(i for i, k in enumerate(K) if k['t'] <= u+1e-9); j = min(j, len(K)-2); a, b = K[j], K[j+1]; q = (u-a['t'])/(b['t']-a['t']); g = lambda f: V(*f(a))*(1-q)+V(*f(b))*q
                    r, w = (g(lambda k: k['r']), g(lambda k: k['b'])) if side == 'r' else (g(lambda k: k['off'][0]), g(lambda k: k['off'][1])); bd = g(lambda k: k.get('body', (0, 0, 0)))
                    sp = 0
                    if st.get('spin'): t0, t1 = st['turn']; x = np.clip((u-t0)/(t1-t0), 0, 1); sp = st['spin']*x*x*(3-2*x)
                    fl = 0
                    if st.get('flip'): t0, t1 = st['turn']; x = np.clip((u-t0)/(t1-t0), 0, 1); fl = -st['flip']*x*x*(3-2*x)
                    Z = E(0, sp, 0) @ E(fl, 0, 0); R = Z @ aim(w); return Z @ E(0, bd[0], 0) @ E(-bd[1], 0, 0) @ r+R @ V(0, 0, -3), R @ V(0, -1, 0)
                n = 0; c = 0
                for t in np.linspace(tr[0], tr[1], 16):
                    (p, e), (q, _) = at(t), at(t+.004); v = (q-p)/.004; l = np.linalg.norm(v); n += l; c += v @ e
                if st.get('left') and side == 'r' or not st.get('left') and not st.get('both') and side == 'off': continue
                say(f'{s} ฟันท่า {i} {side}', c/n, .3 if st.get('arc', 0) > 60 else -2)
    # คนที่ถือของตามแบบ
    for f in ('IntroArt', 'SitaArt', 'MonkeyArt', 'FolkArt'):
        t = open(os.path.join(os.path.dirname(__file__), '..', 'src', 'shared', f+'.lua'), encoding='utf8').read()
        for blk in t.split('\nA.')[1:]:
            for h in 'RL':
                m = re.search(h+r' = \{ at = \{ ([^}]+) \}, aim = \{ ([^}]+) \}', blk)
                if m and 'lopburi' not in blk[:9]: say(f'{f} {blk.split(" ")[0]} {h}', self_([float(q) for q in m[1].split(',')], [float(q) for q in m[2].split(',')]))
    print('ผิด', bad)
