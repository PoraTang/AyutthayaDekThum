"""ต่อตัวละคร Part 1 ด้วยโค้ดเกมจริง (Bodies.lua FoeParts.lua Poses.lua บน Roblox จำลองใน tools/sim) แล้ววัดทุกก้อนเทียบกับภาพออกแบบ
LUAU=<ไฟล์ luau> python tools/exact_check.py [ไฟล์ json สำหรับทำภาพ]"""
import os, sys, json, subprocess, tempfile
import numpy as np
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__))); os.chdir(ROOT); sys.path.insert(0, 'tools')
import introart as IA, sitaart as SA, monkeyart as MA, monkey, body
from introart import cast
MEN = [('hero', cast.h1, 1, 1, 0), ('lord', IA.lord, 1, 0, 0), ('black', cast.k1, 1, 0, 0), ('s1', cast.s1, 1, 0, 0), ('s2', cast.s2, 1, 0, 0), ('s3', cast.s3, 1, 0, 0), ('cap', cast.p3_, 1, 1, 0),
       ('bua', SA.bua, 1, 0, 0), ('seng', SA.seng, 1, 0, 0), ('sb1', SA.g1, 1, 0, 'foe_machete'), ('sb2', SA.g2, 1.06, 0, 'foe_hatchet'), ('buffalo', SA.boss1, 1.45, 0, 'foe_pestle'), ('cham', MA.cham, 1, 0, 0),
       ('kong', monkey.k1, 1.5, 0, 'foe_mace'), ('mk1', lambda: monkey.minion(0), 1, 0, 'foe_sling'), ('mk2', lambda: monkey.minion(1), 1, 0, 'foe_knife'), ('mk3', lambda: monkey.minion(2), 1, 0, 'foe_club')]
WP = {k: v['Main'] for f in ('sita', 'monkey') for k, v in json.load(open('tools/%s_weapons.json' % f)).items()}
rd = lambda p: open(p, encoding='utf8').read(); TURN = body.rot(0, 0, 90)
def sim(jobs):
    """jobs = [(รหัส, เท่า, ท่า Lua หรือ nil, ผิวผู้เล่น, ชื่อท่า)] -> {(รหัส, ชื่อท่า): (เฟรมมือ, ก้อน)}"""
    s = ['TOUCH=false; VW,VH=1280,592; FPS,FROM,TO,STEP=30,0,1,1', rd('tools/sim/mock.luau')]
    def mod(n, w, src): s.append('addmod("%s","%s",function(script)\n%s\nend)' % (n, w, src))
    for n in 'Look Wardrobe Hair Faces HorseRig IntroArt FolkArt MasterArt SitaArt MonkeyArt Moves'.split(): mod(n, 'shared', rd('src/shared/%s.lua' % n))
    mod('FaceIds', 'shared', 'return {}'); mod('MapData', 'shared', 'return {}'); mod('GameData', 'shared', 'return {mounts={},enemies={}}')
    if os.path.exists('src/shared/HairMesh.lua'): mod('HairMesh', 'shared', rd('src/shared/HairMesh.lua'))
    for n in 'Poses Bodies FoeParts Folk'.split(): mod(n, 'client', rd('src/client/%s.lua' % n))
    s.append('LOOKME=table.clone(require(shared.Wardrobe).default); LOOKME.eye="sharp"; LOOKME.brow="thick"; LOOKME.mouth="small"; for k,v in {shirt="none",pant="none",sash="none",hair="bald",beard="none"} do LOOKME[k]=v end; LOOKME.acc={}')
    s.append('local FL=require(client.Folk); JOBS={%s}' % ','.join('{"%s",%s,%s,%s,"%s"}' % (i, g, k or 'nil', '"%s"' % f if f else 'nil', n) for i, g, k, f, n in jobs)); s.append(rd('tools/sim/exact.luau'))
    f = tempfile.NamedTemporaryFile('w', suffix='.luau', delete=False, encoding='utf8'); f.write('\n'.join(s)); f.close()
    r = subprocess.run([os.environ['LUAU'], f.name], capture_output=True, text=True); os.unlink(f.name); D = {}
    for l in r.stdout.split('\n'):
        if l[:1] == '@': i, g, n = l[1:].split('|'); cur = D[i, n] = [None, []]
        elif l[:2] == 'H|': cur[0] = np.array(l[2:].split(','), float)
        elif l.count('\t') >= 5: k, z, c, col, nm, gl = l.split('\t'); cur[1].append((k, np.array(c.split(',')[:3], float), np.array(z.split(','), float), np.array(c.split(',')[3:], float).reshape(3, 3), int(col, 16), nm))
        elif l.strip(): print('!!', l[:400])
    if r.returncode or not D: print(r.stderr[-800:])
    return D
def arm(H, g, w):
    p, R = H[:3], H[3:].reshape(3, 3); return [(k, p+R@np.array(c)*g, np.array(z)*g, R@np.array(r).reshape(3, 3), int(col, 16), 'W') for k, c, z, r, col, _ in WP[w]]
def art(fn):
    o = []
    for k, c, s, R, col in fn():
        if c[1]+s[1]/2 < .02 or max(s) < 1e-3: continue
        s = np.array(s, float); R = np.array(R, float); q = [int(v) for v in col]
        if k == 'c': s = s[[1, 0, 2]]; R = R@TURN
        o.append((k, np.array(c, float), s, R, q[0] << 16 | q[1] << 8 | q[2]))
    return o
pack = lambda L: [[k, *map(float, c), *map(float, s[[1, 0, 2]] if k == 'c' else s), *map(float, (R@TURN.T if k == 'c' else R).reshape(9)), col, 0] for k, c, s, R, col, *_ in L]
def compare(A, B, g, face=False):
    """จับคู่ก้อนที่ใกล้กันที่สุด คืน (ก้อนที่ไม่มีคู่, ระยะผิดมากสุด, สีผิดมากสุด)"""
    C = np.array([b[1] for b in B])/g; used = np.zeros(len(B), bool); miss = []; worst = 0; cw = 0
    for k, c, s, R, col in A:
        best = None; h = R*(s/2); d = np.linalg.norm(C-c, axis=1)
        for i in np.argsort(d)[:14]:
            if used[i] or B[i][0] != k: continue
            hb = B[i][3]*(B[i][2]/g/2); e = d[i]+np.abs(h-hb).max(); cc = max(abs((col >> q & 255)-(B[i][4] >> q & 255)) for q in (16, 8, 0)); f = e+cc*1e-3
            if best is None or f < best[0]: best = (f, i, e, cc)
        if best is None or best[2] > .02: miss.append((k, np.round(c, 2).tolist(), np.round(s, 2).tolist(), None if best is None else round(best[2], 3))); continue
        used[best[1]] = True; worst = max(worst, best[2]); cw = max(cw, best[3])
    return miss, worst, cw, [B[i][5] for i in np.where(~used)[0]]
if __name__ == '__main__':
    D = sim([(k, g, None, 'C68E63' if f else None, 'stand') for k, _, g, f, _ in MEN]); bad = 0; J = {}
    for k, fn, g, f, w in MEN:
        H, B = D[k, 'stand']; B = B+(arm(H, g, w) if w else [])
        A = art({'hero': IA.bare(cast.h1), 'cap': IA.bare(cast.p3_)}.get(k, fn)); miss, e, cc, more = compare(A, B, g); more = [n for n in more if not f or n not in ('Face', 'Look')]
        print('%-8s ก้อนในแบบ %3d ไม่ตรง %d เกิน %d ผิดมากสุด %.4f สีต่าง %d' % (k, len(A), len(miss), len(more), e, cc), miss[:3], more[:4]); bad += len(miss)+len(more)
        J[k+'_a'] = pack(art(fn)); J[k+'_b'] = pack([(q[0] if q[0] != 'h' else 'c', q[1]/g, q[2]/g, *q[3:]) for q in B])
    if len(sys.argv) > 1: json.dump(J, open(sys.argv[1], 'w'))
    print('ตรงกับแบบทุกก้อน' if not bad else '!! ไม่ตรง %d' % bad); sys.exit(bool(bad))
