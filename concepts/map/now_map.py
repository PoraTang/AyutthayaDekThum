"""แผนที่จากไฟล์เกมล่าสุด   python concepts/map/now_map.py <โฟลเดอร์พัก>   แล้วถ่าย map.html ด้วย ../start_warp/sheets_shoot.js"""
import re, sys, os, json, numpy as np
from PIL import Image, ImageDraw
sys.path.insert(0, 'tools'); import world as w
O = sys.argv[1]; s = open('AyutthayaRPG.rbxlx', encoding='utf8').read(); K = .7; X0, Z0 = w.X0, w.Z0; W, H = int(w.NX*w.C*K), int(w.NZ*w.C*K)
CO = {2: 0x6C9A48, 6: 0xD9BF90, 14: 0xAE8A5A, 19: 0x739F4E, 12: 0x7A6044, 5: 0xA2705A, 3: 0x8F8E88, 8: 0x8A857A}
S_, h = np.asarray(w.S), np.asarray(w.H, float); a = np.zeros((*S_.shape, 3)); a[:] = (0x6C, 0x9A, 0x48)
for k, c in CO.items(): a[S_ == k] = [(c >> t) & 255 for t in (16, 8, 0)]
gy, gx = np.gradient(h, w.C); sh = np.clip(1+.55*(-gx-gy)/np.sqrt(1+gx**2+gy**2), .55, 1.35)[..., None]; a = a*sh; wat = h < -2
d = np.clip(-h/20, 0, 1)[..., None]; a = np.where(wat[..., None], np.array([96, 168, 184])*(1-d*.35), a)
I = Image.fromarray(np.clip(a, 0, 255).astype('uint8')).resize((W, H), Image.BICUBIC); D = ImageDraw.Draw(I); R = []
num = re.compile(r'<(?:X|Y|Z|R\d\d)>([-\d.e+]+)<')
i0 = s.index('<string name="Name">Map</string>')
for m in re.finditer(r'<Item class="(?:Part|WedgePart|CornerWedgePart)"[^>]*>\s*<Properties>(.*?)</Properties>', s[i0:], re.S):
    t = m[1]; v = [float(q) for q in num.findall(t)][:15]; tr = re.search(r'Transparency">([\d.]+)', t)
    if len(v) < 15 or tr and float(tr[1]) > .5 or v[1] < -3 or v[1] > 130: continue
    r = np.array(v[3:12]).reshape(3, 3); z = np.array(v[12:15])/2; e = [r[:, j]*z[j] for j in range(3)]; ext = [abs(q[0])+abs(q[2]) for q in e]; j = np.argsort(ext)[-2:]; p, q = e[j[0]], e[j[1]]
    if max(ext) < .8: continue
    c = int(re.search(r'Color3uint8">(\d+)', t)[1]) & 0xFFFFFF; R.append((v[1]+abs(r[1]) @ z, [((v[0]+a_*p[0]+b_*q[0]-X0)*K, (v[2]+a_*p[2]+b_*q[2]-Z0)*K) for a_, b_ in ((1, 1), (1, -1), (-1, -1), (-1, 1))], c))
R.sort(key=lambda x: x[0]); print('parts', len(R))
for _, P, c in R: D.polygon(P, fill=((c >> 16) & 255, (c >> 8) & 255, c & 255))
I.save(os.path.join(O, 'map.jpg'), quality=90)
L = [(m[1], float(m[2]), float(m[3])) for m in re.finditer(r'\{"([^"]+)",(-?[\d.]+),(-?[\d.]+)\}', s[s.index('labels={{'):s.index(',rects={{')])]
BOSS = {'ผาเสือดำ': 'บอสเสือดำ', 'ทัพหลวงพม่า': 'บอสแม่ทัพ', 'ป่าช้า': 'บอสผี', 'ถ้ำนาคา': 'บอสยักษ์', 'รังโจรลิง': 'จ่าฝูงลิง'}; CAMP = {'ค่ายพม่า', 'ค่ายขเมร', 'ค่ายลาว'}
B = {'บ้านสีทา'}; RIV = [n for n, *_ in L if n.startswith('แม่น้ำ')]; q = lambda x, z: ((x-X0)*K, (z-Z0)*K); T = ''
for n, x, z in L:
    X, Y = q(x, z); k = 'river' if n in RIV else 'boss' if n in BOSS else 'camp' if n in CAMP else 'start' if n in B else 'town'
    T += f'<div class="p {k}" style="left:{X:.0f}px;top:{Y:.0f}px"><i></i><b>{n}</b>{"<s>"+BOSS[n]+"</s>" if n in BOSS else ""}</div>'
open(os.path.join(O, 'map.html'), 'w', encoding='utf8').write(f'''<!doctype html><meta charset=utf8><style>body{{margin:0;width:{W}px;font-family:Loma,sans-serif;background:#f4e9d3;color:#3a2415}}h1{{font-size:84px;margin:36px 50px 6px}}.k{{font-size:40px;margin:0 50px 30px;display:flex;gap:46px;flex-wrap:wrap}}.k i{{display:inline-block;width:32px;height:32px;border-radius:50%;margin-right:12px;vertical-align:-3px;border:4px solid #fff}}
.m{{position:relative;width:{W}px;height:{H}px;background:url(map.jpg)}}.p{{position:absolute;transform:translate(-50%,-17px);text-align:center;white-space:nowrap}}.p i{{display:block;width:26px;height:26px;border-radius:50%;margin:0 auto 4px;border:4px solid #fff;box-shadow:0 2px 6px #0008}}b{{font-size:34px;color:#fff;background:#2b1a10d9;border-radius:10px;padding:3px 14px;display:inline-block}}s{{display:block;text-decoration:none;font-weight:bold;font-size:28px;color:#fff;background:#b3201cee;border-radius:8px;padding:1px 10px;width:max-content;margin:3px auto}}
.town i{{background:#e0a92e}}.boss i{{background:#c9211c}}.camp i{{background:#ef7a1a}}.start i{{background:#2f9e44;width:40px;height:40px}}.start b{{background:#1f7a33;font-size:42px}}.river i{{display:none}}.river b{{background:none;font-style:italic;text-shadow:0 0 8px #0a4a5c,0 0 4px #0a4a5c}}</style>
<h1>แผนที่เกมตอนนี้</h1><div class=k><span><i style="background:#2f9e44"></i>จุดเริ่มเกม</span><span><i style="background:#e0a92e"></i>เมืองและสถานที่</span><span><i style="background:#ef7a1a"></i>ค่ายโจร</span><span><i style="background:#c9211c"></i>บอส</span><span>ด้านบน = ทิศเหนือ</span></div><div class=m>{T}</div>'''); print(W, H, len(L))
