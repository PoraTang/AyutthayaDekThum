"""ส่งออกทรง 13-42 เป็น .obj (หน่วย stud กลางหัว = 0,0,0 หน้า = -z) + ลายไล่สี + ตรวจไฟล์   python export.py"""
from modern import *
import json
EN = 'fluffy_part wolf_cut messy_bounce short_fluffy korean_curtain mushroom long_layers long_straight twin_tails long_wavy high_pony flip_bob wolf_redband part_goldpin twinbuns_garland twintails_crown wavy_champa short_goldtiara messy_fringe taper_fade short_mullet ivy_texture blowout warrior_cut crew_cut warrior_band fluffy_flick fluffy_bangs fluffy_side fluffy_curl'.split()
def capmesh(c, nu=16, nv=7):
    P, N, A = [], [], []
    for j in range(nv):
        for i in range(nu+1): e, a = mix(-.35, pi/2, j/(nv-1)), i*2*pi/nu; p, n = surf(c, (cos(e)*sin(a)+1e-9, sin(e), -cos(e)*cos(a))); P.append(p); N.append(n); A.append((.02, 0, .5))
    F_ = []
    for j in range(nv-1):
        for i in range(nu): q = j*(nu+1)+i; F_ += [(q, q+1, q+nu+1), (q+1, q+nu+2, q+nu+1)]
    return np.array(P), np.array(N), np.array(A), np.array(F_)
if __name__ == '__main__':
    O = D+'/models'; os.makedirs(O, exist_ok=True); info = {}
    for i, (nm, fn, cl, hc) in enumerate(LM):
        n = 13+i; o = Hr(3); k = K(); o.fade = None; fn(o, k); caps = [q for q in k if q[4] == 'cap']; X, Nn, _, A, F_ = o.done()
        cs = [(q[2][0]/2, q[2][1]/2, q[2][2]/2, *q[1], q[5]) for q in caps]+[(.604, .32, .57, 0, .295, .045, 3.5) if o.fade else (.622, .55, .585, 0, .11, .155, 3.2)]
        for c in cs: a, b, d_, e = capmesh(c); F_ = np.concatenate([F_, e+len(X)]); X = np.concatenate([X, a]); Nn = np.concatenate([Nn, b]); A = np.concatenate([A, d_])
        T = X[F_]; cr = np.cross(T[:, 1]-T[:, 0], T[:, 2]-T[:, 0]); ok = np.linalg.norm(cr, axis=1) > 1e-7; F_, cr = F_[ok], cr[ok]; fl = (cr*Nn[F_].mean(1)).sum(1) < 0; F_[fl] = F_[fl][:, ::-1]
        uv = np.stack([np.clip(.02+.96*A[:, 2], 0, 1), 1-np.clip(A[:, 0], .01, .99)], 1); assert np.isfinite(X).all() and np.isfinite(Nn).all(), nm; assert len(F_) < 4000, (nm, len(F_)); f = f'{n}_{EN[i]}.obj'
        with open(O+'/'+f, 'w', newline='\n') as h: h.write(f'o hair_{n}\n'+''.join('v %.4f %.4f %.4f\n' % tuple(v) for v in X)+''.join('vt %.4f %.4f\n' % tuple(v) for v in uv)+''.join('vn %.3f %.3f %.3f\n' % tuple(v) for v in Nn)+'s 1\n'+''.join('f '+' '.join(f'{q}/{q}/{q}' for q in t)+'\n' for t in F_+1))
        lo, hi_ = X[np.unique(F_)].min(0), X[np.unique(F_)].max(0); info[n] = dict(file=f, name=nm, tris=len(F_), center=[round(float(v), 4) for v in (lo+hi_)/2], size=[round(float(v), 4) for v in hi_-lo], fade=o.fade, root='%06X' % hc[0], tip='%06X' % hc[1], ornaments=[[q[0], *[round(float(v), 4) for v in q[1]], *[round(float(v), 4) for v in q[2]], [round(float(v), 4) for v in np.asarray(q[3]).ravel()], q[4] if isinstance(q[4], str) else '%06X' % q[4]] for q in k if q[4] != 'cap'])
    json.dump(info, open(O+'/hair.json', 'w', encoding='utf8'), ensure_ascii=False, indent=1)
    v = np.linspace(0, 1, 256)[:, None]; u = np.linspace(0, 1, 128)[None]; st = .5+.5*np.sin(u*90)*np.sin(u*37+1); a = np.clip(.10+.62*v**1.2+.10*(st-.5), 0, 1)*255; Image.fromarray(np.dstack([np.full(a.shape, 255.)]*3+[a]).astype(np.uint8), 'RGBA').save(O+'/hair_gradient.png')
    # อ่านไฟล์กลับมาตรวจ
    for n, q in info.items():
        L_ = open(O+'/'+q['file']).read().split('\n'); V_ = sum(s.startswith('v ') for s in L_); fs = [s for s in L_ if s.startswith('f ')]; m_ = max(int(t.split('/')[0]) for s in fs for t in s.split()[1:]); assert len(fs) == q['tris'] and m_ <= V_, n
    ts = [q['tris'] for q in info.values()]; print(len(info), 'ไฟล์ผ่านการตรวจ สามเหลี่ยม', min(ts), '-', max(ts)); print({n: len(q['ornaments']) for n, q in info.items() if q['ornaments']}); print(max(q['size'][1] for q in info.values()))
