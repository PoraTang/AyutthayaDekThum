"""ภาพหน้าตาผู้เล่น 54 ภาพ:  python tools/face_upload.py make  -> upload/faces/faces_all.obj (แผ่นละภาพ ให้เจ้าของเกม Import 3D)
                            python tools/face_upload.py read  -> อ่านเลขจาก upload/faces/imported.rbxlx ลง tools/face_ids.json"""
import os, sys, re, glob, json, shutil
R = os.path.dirname(os.path.dirname(os.path.abspath(__file__))); U = os.path.join(R, 'upload', 'faces'); names = sorted(os.path.basename(p)[:-4] for p in glob.glob(os.path.join(R, 'concepts', 'player_faces', 'parts', '*.png')))
if sys.argv[1] == 'make':
    os.makedirs(U, exist_ok=True); o, m, n = ['mtllib faces_all.mtl'], [], 0
    for i, k in enumerate(names):
        shutil.copy(os.path.join(R, 'concepts', 'player_faces', 'parts', k+'.png'), U); m.append('newmtl %s\nKd 1 1 1\nmap_Kd %s.png\n' % (k, k)); x, y = i % 9*2.4, -(i//9)*2.4
        o += ['o '+k, 'g '+k, 'usemtl '+k]+['v %g %g %g' % (x+a, y+b, c) for c in (.05, -.05) for a, b in ((-1, -1), (1, -1), (1, 1), (-1, 1))]+['vt 0 0', 'vt 1 0', 'vt 1 1', 'vt 0 1', 'vn 0 0 1', 'vn 0 0 -1', 'vn 1 0 0', 'vn -1 0 0', 'vn 0 1 0', 'vn 0 -1 0']
        for f, q in enumerate(((1, 2, 3, 4), (6, 5, 8, 7), (2, 6, 7, 3), (5, 1, 4, 8), (4, 3, 7, 8), (5, 6, 2, 1))): o.append('f '+' '.join('%d/%d/%d' % (i*8+v, i*4+t+1, i*6+f+1) for t, v in enumerate(q)))
    open(os.path.join(U, 'faces_all.obj'), 'w').write('\n'.join(o)+'\n'); open(os.path.join(U, 'faces_all.mtl'), 'w').write('\n'.join(m)); print(len(names), 'faces')
else:
    last = ''; s = open(os.path.join(U, 'imported.rbxlx'), encoding='utf8', errors='ignore').read(); ids = {}
    for b in re.split(r'<Item class="', s)[1:]:
        n = re.search(r'<string name="Name">([^<]*)</string>', b); t = re.search(r'name="(?:TextureContent|TextureID|ColorMapContent|ColorMap)">\s*<(?:uri|url)>([^<]+)<', b)
        k = n.group(1) if n else ''
        if b.startswith('SurfaceAppearance'): k = last
        else: last = k
        if not t: continue
        k = next((x for x in names if k == x), None) or next((x for x in sorted(names, key=len, reverse=True) if k.startswith(x+'_') or k.startswith(x+'.') or k.endswith('_'+x)), None)
        if k: ids[k] = t.group(1)
    miss = [k for k in names if k not in ids]; same = len(ids)-len(set(ids.values())); print(len(ids), 'found', 'missing:', miss, 'repeated ids:', same)
    if not miss and not same: json.dump(ids, open(os.path.join(R, 'tools', 'face_ids.json'), 'w'), indent=0); print('saved tools/face_ids.json')
