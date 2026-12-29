"""แยกหน้าเป็นชิ้น ๆ สำหรับเกม (512x512 โปร่งใส)  ->  parts/*.png, game/FaceArt*.lua   python export.py"""
from faces import *
import faces, base64, glob
from multiprocessing import Pool
S_ = (201, 202, 203); SHADE = {mul(S_, k): k for k in (.45, .55, .58, .62, .66, .7)}
class G(Face):
    """เส้นเงาบนผิวใช้สีน้ำตาลเข้มโปร่งแสง จึงเข้ากับผิวทุกสี"""
    def __init__(s, *_): s.I = Image.new('RGBA', (N_, N_), (120, 74, 48, 0)); s.sk = S_
    def put(s, m, c):
        if c in SHADE: q = min(1, 1.2*(1-SHADE[c])); m = m.point(lambda v: int(v*q)); c = (62, 27, 15)
        Face.put(s, m, c)
    def cut(s, m): s.I.putalpha(Image.composite(Image.new('L', s.I.size), s.I.getchannel('A'), m))
MAIN = .6
def halves(name):
    """ตา = 2 ชั้น: ม่านตาสีเทา (ย้อมสีในเกม) อยู่ล่าง ตาขาว ประกาย และขนตาอยู่บน"""
    k = E1[name]; A = G(); B = G()
    if k.get('kind'):
        [eye(B, s, k) for s in (-1, 1)]; return None, B.I
    for s in (-1, 1):
        # วาดม่านตาสีเทาทั้งดวงก่อน แล้วแยกเอาเฉพาะที่ไม่ใช่ม่านตา
        x, y = .215, .085; T = rad(k.get('tilt', 0)); w, u, l, sh = k['w'], k['u'], k['l'], k.get('sh', 0); ir = k['ir']; cx, cy = s*x+k.get('look', 0), y+k.get('iy', 0)
        X = lambda p: [(s*(x+a*math.cos(T)-b*math.sin(T)), y+a*math.sin(T)+b*math.cos(T)) for a, b in p]
        up = bz(*X([(-w, -l*.15), (-w*(.62-sh), u*1.32), (w*(.42+sh), u*1.36), (w, l*.1)])); lo = bz(*X([(w, l*.1), (w*.55, -l*1.3), (-w*.5, -l*1.25), (-w, -l*.15)])); M_ = A.lay(lambda d: d.polygon(A.P(up+lo), fill=255))
        q = G(); g = lambda v: (int(255*v),)*3
        q.dot(cx, cy, ir, ir*1.12, g(MAIN*.42)); q.dot(cx, cy, ir*.86, ir*.98, g(MAIN)); q.dot(cx, cy-ir*.42, ir*.62, ir*.52, g(1), 6, .8); q.dot(cx, cy, ir*.44, ir*.5, g(.05))
        L = q.I; L.putalpha(Image.composite(L.getchannel('A'), Image.new('L', L.size), M_)); A.I = Image.alpha_composite(A.I, L)
        C = G(); eye_no_iris(C, s, k, up, lo, M_, cx, cy, ir); B.I = Image.alpha_composite(B.I, C.I)
    return A.I, B.I
def eye_no_iris(f, s, k, up, lo, M_, cx, cy, ir):
    f.poly(up+lo, (252, 248, 242)); f.cut(f.lay(lambda d: d.polygon(f.P([(cx+ir*.965*math.cos(t/40*math.pi), cy+ir*1.085*math.sin(t/40*math.pi)) for t in range(80)]), fill=255)))
    q = G(); u = k['u']; q.poly(up+[(a, b-u*.42) for a, b in up[::-1]], (40, 22, 26), 4, .42); q.dot(cx-ir*.36, cy+ir*.42, ir*.27, ir*.3, (255, 255, 255)); q.dot(cx+ir*.4, cy-ir*.42, ir*.14, ir*.15, (255, 255, 255), a=.85)
    L = q.I; L.putalpha(Image.composite(L.getchannel('A'), Image.new('L', L.size), M_)); f.I = Image.alpha_composite(f.I, L)
    # ขอบตา ขนตา ใช้โค้ดเดิม: วาดทั้งดวงแล้วหยิบเฉพาะส่วนนอกตาและเส้นขอบ
    o = G(); global_ = o; lash(o, s, k, up, lo); f.I = Image.alpha_composite(f.I, o.I)
def lash(f, s, k, up, lo):
    h = k.get('lash', .035); f.line(up, h*.55, h*.8, INK, mid=h*1.15); f.line(lo[4:46], .006, .004, mul(f.sk, .45), a=.75, mid=.012)
    for i in range(k.get('fl', 0)): a = up[66-i*8]; dx = s*(.055-.012*i); f.line(bz(a, (a[0]+dx*.6, a[1]+.004), (a[0]+dx, a[1]+.034+.008*i)), h*.6, .004, INK)
    if k.get('wing'): f.line(bz(up[-6], (up[-1][0]+s*.03, up[-1][1]+.008), (up[-1][0]+s*k['wing'], up[-1][1]+k['wing']*.62)), h, .005, INK)
    if k.get('lid', 1): f.line([(a, b+.036+.012*math.sin(i/70*math.pi)) for i, (a, b) in enumerate(up)][10:64], .004, .006, mul(f.sk, .55), a=.8, mid=.011)
    if k.get('bag'): f.line([(a, b-.03) for a, b in lo[14:56]], .006, .006, mul(f.sk, .62), 2, .7, .014)
def job(a):
    kind, n = a; f = G()
    if kind == 'eye':
        i, e = halves(n); return ([('iris_'+n, i)] if i else [])+[('eye_'+n, e)]
    if kind == 'brow':
        k = dict(B1_[n]); cut = k.pop('cut', 0); [brow(f, s, k, c=(255, 255, 255)) for s in (-1, 1)]
        if cut: y, d, w, x = k['y'], k['d'], k.get('w', .135), .215; f.cut(f.lay(lambda D_: D_.line(f.P([(x+w*.38, y-.05+d), (x+w*.56, y+.11+d)]), fill=255, width=int(.022/2/R_*N_))))
    elif kind == 'mouth': mouth(f, n)
    elif kind == 'nose': nose(f, int(n))
    elif kind == 'mark': mark(f, n)
    return [(kind+'_'+n, f.I)]
LIST = [('eye', n) for n in E1]+[('brow', n) for n in B1_]+[('mouth', n) for n in ('smile', 'smirk', 'small', 'cat', 'laugh', 'fang', 'flat', 'frown', 'grit', 'lips', 'red')]+[('nose', n) for n in '012']+[('mark', n) for n in ('blush', 'shy', 'freck', 'mole', 'scar', 'war', 'powder', 'bless', 'yant')]
if __name__ == '__main__':
    import subprocess
    JS = "const z=require('zlib');let b=[];process.stdin.on('data',d=>b.push(d)).on('end',()=>process.stdout.write(z.zstdCompressSync(Buffer.concat(b),{params:{[z.constants.ZSTD_c_compressionLevel]:19}})))"
    zs = lambda b: subprocess.run(['node', '-e', JS], input=b, capture_output=True, check=True).stdout
    os.makedirs('parts', exist_ok=True); os.makedirs('game', exist_ok=True); [os.remove(p) for p in glob.glob('game/FaceArt*.lua')]
    with Pool(8) as p: R = [q for r in p.map(job, LIST, 1) for q in r]
    out = {}
    for n, im in R:
        im = im.resize((512, 512), Image.LANCZOS); im.save('parts/%s.png' % n); out[n] = base64.b64encode(zs(im.tobytes())).decode()
    files, cur, size = [], {}, 0
    for n, v in out.items():
        if size+len(v) > 180000: files.append(cur); cur, size = {}, 0
        cur[n] = v; size += len(v)
    files.append(cur)
    for i, c in enumerate(files): open('game/FaceArt%d.lua' % (i+1), 'w', encoding='utf8').write('-- Generated by concepts/player_faces/export.py\nreturn { %s }\n' % ', '.join('%s = "%s"' % q for q in c.items()))
    print(len(out), 'images', sum(map(len, out.values()))//1024, 'KB', len(files), 'files')
    # ตรวจ: ประกอบ 16 หน้ากลับจากชิ้น
    P_ = lambda n: Image.open('parts/%s.png' % n); S = Image.new('RGB', (4*400, 4*400)); tint = lambda im, c: Image.merge('RGBA', [ch.point(lambda v, q=q: int(v*q/255)) for ch, q in zip(im.split()[:3], c)]+[im.split()[3]])
    for i, (n, e, b, m, no, mk, ic, sk, h, cl) in enumerate(L_):
        I = Image.new('RGBA', (512, 512), (*hx(sk), 255)); up = [tint(P_('iris_'+e), [min(255, v/MAIN) for v in hx(ic)])] if os.path.exists('parts/iris_%s.png' % e) else []
        for q in [P_('mark_'+k) for k in mk if k != 'scar']+[P_('nose_%d' % no), P_('mouth_'+m)]+up+[P_('eye_'+e), tint(P_('brow_'+b), (36, 27, 23))]+[P_('mark_'+k) for k in mk if k == 'scar']: I = Image.alpha_composite(I, q)
        S.paste(I.crop((40, 20, 472, 452)).resize((396, 396)).convert('RGB'), (i % 4*400, i//4*400))
    S.save('check.png')
