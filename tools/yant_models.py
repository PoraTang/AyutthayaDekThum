"""โมเดลในเอฟเฟกต์ยันต์: ปั้นด้วย Blender (concepts/class_yant/models) แล้วเก็บเป็น src/client/YantMesh1..n.lua ให้เกมสร้างเมชเอง   python tools/yant_models.py [ข้ามการปั้น=skip]"""
import sys, os, base64, subprocess, glob
import numpy as np
R = os.path.dirname(os.path.dirname(os.path.abspath(__file__))); D = os.path.join(R, 'concepts', 'class_yant', 'models'); O = os.path.join(D, 'out'); BL = r'C:\Program Files\Blender Foundation\Blender 5.3\blender.exe'
if 'skip' not in sys.argv:   # ปั้น+คลี่ผิวพร้อมกัน 4 ชุด แล้วลงผิว
    G = ['tiger_body naga_head tiger_leg tiger_hind cent_head', 'buff_body croc_up buff_leg buff_hind cent_seg cent_leg cent_tail', 'croc_body croc_low croc_leg croc_tail naga_seg naga_collar naga_tail', 'crow_body crow_wing sali_body sali_wing wing_garuda wing_hong club prai petal post']
    P = [subprocess.Popen([BL, '-b', '-P', os.path.join(D, 'make.py'), '--', O]+g.split(), stdout=subprocess.PIPE, stderr=subprocess.STDOUT, text=True, encoding='utf8', errors='replace') for g in G]; [print(l) for p in P for l in p.communicate()[0].splitlines() if 'rror' in l]
    subprocess.run([sys.executable, os.path.join(D, 'paint.py'), O], check=True, stdout=subprocess.DEVNULL); subprocess.run([BL, '-b', '-P', os.path.join(D, 'make.py'), '--', O, 'save'], stdout=subprocess.DEVNULL)
JS = "const z=require('zlib');let b=[];process.stdin.on('data',d=>b.push(d)).on('end',()=>process.stdout.write(z.zstdCompressSync(Buffer.concat(b),{params:{[z.constants.ZSTD_c_compressionLevel]:19}})))"
def pack(V, F, C):
    lo, hi = V.min(0), V.max(0); q = np.round((V-lo)/np.maximum(hi-lo, 1e-6)*65535).astype(int); c = np.round(C*51).astype(int)*5   # สีห่างระดับละ 5 ให้ใช้สีซ้ำกันได้
    key = np.c_[q, c]; u, inv = np.unique(key, axis=0, return_inverse=True); F = inv.reshape(-1)[F]; F = F[(F[:, 0] != F[:, 1]) & (F[:, 1] != F[:, 2]) & (F[:, 0] != F[:, 2])]
    k = np.sort(F, 1); _, i = np.unique(k, axis=0, return_index=True); F = F[np.sort(i)]; assert len(u) < 65536 and len(F) < 20000
    b = u[:, :3].astype('<u2').T.tobytes()+u[:, 3:].astype('u1').T.tobytes()+F.astype('<u2').T.tobytes(); z = subprocess.run(['node', '-e', JS], input=b, stdout=subprocess.PIPE, check=True).stdout; f = lambda a: ','.join('%.4g' % x for x in a)
    return '{%d,%d,{%s},{%s},"%s"}' % (len(u), len(F), f(lo), f(hi), base64.b64encode(z).decode())
def packuv(V, F, UV):   # ตัวเนื้อ: จุด + พิกัดแผ่นผิว
    lo, hi = V.min(0), V.max(0); q = np.round((V-lo)/np.maximum(hi-lo, 1e-6)*65535).astype(int); u, inv = np.unique(q, axis=0, return_inverse=True); F = inv.reshape(-1)[F]; t = np.round(np.clip(np.stack([UV[..., 0], 1-UV[..., 1]], -1), 0, 1)*65535).astype(int); ok = (F[:, 0] != F[:, 1]) & (F[:, 1] != F[:, 2]) & (F[:, 0] != F[:, 2]); F, t = F[ok], t[ok]; _, i = np.unique(np.sort(F, 1), axis=0, return_index=True); i.sort(); F, t = F[i], t[i]
    tu, ti = np.unique(t.reshape(-1, 2), axis=0, return_inverse=True); ti = ti.reshape(-1, 3); assert len(u) < 65536 and len(tu) < 65536 and len(F) < 20000
    b = u.astype('<u2').T.tobytes()+tu.astype('<u2').T.tobytes()+F.astype('<u2').T.tobytes()+ti.astype('<u2').T.tobytes(); z = subprocess.run(['node', '-e', JS], input=b, stdout=subprocess.PIPE, check=True).stdout; f = lambda a: ','.join('%.4g' % x for x in a)
    return '{%d,%d,{%s},{%s},"%s",%d}' % (len(u), len(F), f(lo), f(hi), base64.b64encode(z).decode(), len(tu))
SK = []; pos = 0; IDX = []
def skin(n):   # ภาพผิว 64 สี
    global pos
    from PIL import Image
    im = Image.open(f'{O}/{n}.skin.png').convert('RGB').quantize(64, Image.Quantize.MEDIANCUT, 2, dither=Image.Dither.NONE); a = np.array(im); pal = np.array(im.getpalette()[:192]).reshape(-1, 3); pal = np.r_[pal, np.zeros((64-len(pal), 3), int)]; z = subprocess.run(['node', '-e', JS], input=a.astype('u1').tobytes(), stdout=subprocess.PIPE, check=True).stdout; t = base64.b64encode(z).decode(); SK.append(t); IDX.append('%s={%d,%d,%d,"%s"}' % (n, im.size[0], pos, len(t), ''.join('%02x%02x%02x' % tuple(c) for c in pal))); pos += len(t)
sys.path.insert(0, D); L = []
names = [l for l in open(os.path.join(D, 'shapes.py'), encoding='utf8') if l.startswith('ALL = ')][0].split("'")[1].split()
def face(V, F, n):   # หันหน้าทุกชิ้นออกนอก (Roblox ไม่วาดด้านหลัง)
    from scipy.sparse import coo_matrix; from scipy.sparse.csgraph import connected_components
    e = np.r_[F[:, :2], F[:, 1:]]; _, lab = connected_components(coo_matrix((np.ones(len(e)), (e[:, 0], e[:, 1])), (len(V), len(V))), False); F = F.copy(); bad = 0
    for k in np.unique(lab[F[:, 0]]):
        i = lab[F[:, 0]] == k; P = V[F[i]]; c = P.reshape(-1, 3).mean(0); N = np.cross(P[:, 1]-P[:, 0], P[:, 2]-P[:, 0])
        v = N[:, 1].sum()*(1 if k == lab[0] else -1) if n == 'petal' else np.einsum('ij,ij->', P[:, 0]-c, N)
        if v < 0: F[i] = F[i][:, ::-1]; bad += 1
    if bad: print('flipped', n, bad)
    return F
for n in names: z = dict(np.load(f'{O}/{n}.npz')); z.update({p+'F': face(z[p+'V'], z[p+'F'], n) for p in ('g',) if p+'V' in z}); L.append((n, '%s={%s}' % (n, ','.join(packuv(z['V'], z['F'], z['UV']) if not p else pack(z[p+'V'], z[p+'F'], z[p+'C']) for p in ('', 'g') if p+'V' in z)))); skin(n)
[os.remove(f) for f in glob.glob(os.path.join(R, 'src', 'client', 'YantMesh*.lua'))]; i = 0; cur = []; where = {}
def flush():
    global cur, i
    if cur: i += 1; t = '-- สร้างโดย tools/yant_models.py: เมช {จำนวนจุด, จำนวนหน้า, มุมต่ำ, มุมสูง, ข้อมูล} ตัวแรก = เนื้อ ตัวที่สอง = ส่วนเรืองแสง\nreturn {\n'+',\n'.join(cur)+'\n}\n'; open(os.path.join(R, 'src', 'client', f'YantMesh{i}.lua'), 'w', encoding='utf8', newline='\n').write(t); print(i, len(t)); cur = []
for n, t in L:
    if sum(map(len, cur))+len(t) > 185000: flush()
    cur.append(t); where[n] = i+1
flush(); t = ''.join(SK); K = 190000; [os.remove(f) for f in glob.glob(os.path.join(R, 'src', 'client', 'YantSkin*.lua'))]
w = lambda n, s: open(os.path.join(R, 'src', 'client', n+'.lua'), 'w', encoding='utf8', newline='\n').write(s)
w('YantSkin0', '-- สร้างโดย tools/yant_models.py: ภาพผิวโมเดล {กว้าง, ตำแหน่งเริ่ม, ความยาว, จานสี 64 สี}  ข้อมูลเรียงต่อกันใน YantSkin1..n\nreturn {\nsize='+str(K)+',\n'+',\n'.join(IDX)+'\n}\n'); [w('YantSkin%d' % (i//K+1), 'return "'+t[i:i+K]+'"\n') for i in range(0, len(t), K)]; print('skin', len(t)); print('{ '+', '.join(f'{k} = {v}' for k, v in where.items())+' }')
