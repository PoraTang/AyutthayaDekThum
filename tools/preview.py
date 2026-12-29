"""ดูโมเดลโดยไม่เปิด Studio: python tools/preview.py out.png yaw pitch dist "คำสั่งสร้างด้วย b"   (เรนเดอร์ใน Blender)"""
import sys, os, re, json, subprocess, struct
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from rbx import *
BL = r'C:\Program Files\Blender Foundation\Blender 5.3\blender.exe'; ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
def flat(i, out):
    if i.cls in ('Part', 'WedgePart', 'CornerWedgePart', 'SpawnLocation'):
        t = ''.join(i.props); n = [float(v) for v in re.findall(r'<(?:X|Y|Z|R\d\d)>([-\d.e+]+)<', t)]; col = int(re.search(r'Color3uint8">(\d+)', t)[1]) & 0xFFFFFF; sh = re.search(r'name="shape">(\d)', t); tr = re.search(r'Transparency">([\d.]+)', t); ms = any(k.cls == 'SpecialMesh' for k in i.kids)
        if not (tr and float(tr[1]) > .9): out.append([{'WedgePart': 'w', 'CornerWedgePart': 'k'}.get(i.cls) or ('e' if ms else {'0': 'e', '2': 'c'}.get(sh[1] if sh else '1', 'b')), n[:12], n[12:15], col, int(re.search(r'Material">(\d+)', t)[1])])
    for k in i.kids: flat(k, out)
    return out
def render(roots, out, yaw=35, pitch=20, dist=60, target=None, size=(1100, 800), lens=50, ground=True):
    P = []; [flat(r, P) for r in roots]; f = os.path.join(ROOT, 'build', '_pv_%s.json' % os.path.basename(out)[:-4]); json.dump(dict(parts=P, out=os.path.abspath(out), yaw=yaw, pitch=pitch, dist=dist, target=target, size=size, lens=lens, ground=ground), open(f, 'w'))
    r = subprocess.run([BL, '-b', '--python-exit-code', '1', '-P', os.path.join(ROOT, 'tools', 'preview_bl.py'), '--', f], capture_output=True, text=True, encoding='utf8', errors='replace'); print(out, len(P), 'parts', '' if r.returncode == 0 else (r.stdout + r.stderr)[-1500:])
if __name__ == '__main__':
    import kit as K, decor as D, grand as GR; GR.install(); r = Inst('Folder', 'x'); b = B(r); exec(sys.argv[5]); render([r], sys.argv[1], float(sys.argv[2]), float(sys.argv[3]), float(sys.argv[4]))
