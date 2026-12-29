"""Layout of old Ayutthaya: terrain masks, heights, caves, buildings. Map pixels (reference picture) -> studs: ((px-384)*2, (py-640)*2)."""
import json, math, os, random, numpy as np
from PIL import Image, ImageDraw
from scipy.ndimage import distance_transform_edt as edt, gaussian_filter
from rbx import *
import kit as K, animals, caves, decor as D, grand as GR, sites
import masters, sita, monkeyden
from nav import graph
from kit import rnd
X0, Z0, NX, NZ, C = -2048, -2560, 896, 1216, 4
def W(p): return ((p[0] - 384) * 2.0, (p[1] - 640) * 2.0)
def PX(x, z): return (x/2 + 384, z/2 + 640)
PLAN = json.load(open(os.path.join(os.path.dirname(os.path.abspath(__file__)), 'plan.json')))     # ผังเมือง 2 ที่ตกลงกันแล้ว (พิกัดเป็นสตัด)
def cell(x, z): return ((x - X0) / C, (z - Z0) / C)
def smooth(pts, n=3):
    for _ in range(n):
        o = []
        for a, b in zip(pts, pts[1:] + pts[:1]): o += [(a[0]*.75 + b[0]*.25, a[1]*.75 + b[1]*.25), (a[0]*.25 + b[0]*.75, a[1]*.25 + b[1]*.75)]
        pts = o
    return pts
WALL = smooth([(225, 150), (320, 122), (420, 116), (520, 118), (620, 140), (668, 190), (672, 280), (660, 400), (652, 520), (640, 640), (622, 760), (578, 890), (515, 1000), (456, 1072), (384, 1072), (300, 985), (222, 880), (165, 760), (125, 640), (106, 520), (108, 400), (150, 270)], 3)
cxy = (384, 560)
def offset(poly, d):
    o = []; n = len(poly)
    for i in range(n):
        a, b = poly[i-1], poly[(i+1) % n]; tx, ty = b[0]-a[0], b[1]-a[1]; l = math.hypot(tx, ty); o.append((poly[i][0] + ty/l*d, poly[i][1] - tx/l*d))
    return o
ISLAND = offset(WALL, 15)
def mask(): return Image.new('L', (NX, NZ), 0)
def arr(im): return np.asarray(im) > 0
def poly(im, pts): ImageDraw.Draw(im).polygon([cell(*W(p)) for p in pts], fill=1)
def line(im, pts, w):
    d = ImageDraw.Draw(im); q = [cell(*W(p)) for p in pts]; r = w * 2 / C / 2; d.line(q, fill=1, width=max(1, int(round(w*2/C))))
    for x, y in q: d.ellipse([x-r, y-r, x+r, y+r], fill=1)
def ell(im, c, rx, ry): x, y = cell(*W(c)); rx, ry = rx*2/C, ry*2/C; ImageDraw.Draw(im).ellipse([x-rx, y-ry, x+rx, y+ry], fill=1)
def rect(im, a, b): x0, y0 = cell(*W(a)); x1, y1 = cell(*W(b)); ImageDraw.Draw(im).rectangle([x0, y0, x1, y1], fill=1)

# ---- city network (picture pixels) ----
CAN_H = [(455, 85, 675), (590, 85, 670), (735, 120, 650), (885, 195, 600)]              # y, x0, x1
CAN_V = [(476, 90, 735), (250, 455, 885), (580, 455, 885), (385, 735, 1000)]            # x, y0, y1
ROAD_H = [(520, 100, 660, 13), (662, 122, 502, 9), (662, 575, 640, 9), (808, 178, 610, 8), (948, 268, 552, 8), (352, 462, 512, 8)]   # y, x0, x1, width
ROAD_V = [(495, 112, 962, 10), (345, 437, 962, 10), (430, 742, 1062, 11), (185, 300, 780, 8), (615, 462, 770, 8)]                   # x, y0, y1, width
CANAL_W = 12
PALACE = (262, 185, 462, 437); WAT = (512, 250, 642, 440); MAHATHAT = (505, 602, 572, 724); PLAZA = (263, 603, 465, 724)
GATE_N, GATE_W, GATE_E = (495, 118), (106, 520), (652, 520)
island = mask(); poly(island, ISLAND); I = arr(island)
inside = mask(); poly(inside, offset(WALL, -7)); INS = arr(inside)
d_out = edt(~I)
river = mask()
line(river, [(660, 1376), (705, 1500), (665, 1650), (705, 1830)], 92); line(river, [(470, 1130), (575, 1215), (660, 1376)], 92)
line(river, [(215, 95), (165, 0), (180, -150), (110, -350), (150, -660)], 66); line(river, [(665, 110), (740, 0), (830, -150), (905, -400), (880, -660)], 66)
line(river, [(230, 1070), (210, 1160), (150, 1235), (118, 1376), (60, 1500), (-90, 1660), (-140, 1830)], 16)
line(river, [(385, 1170), (358, 1230), (328, 1330), (240, 1400), (112, 1400)], 13)
ell(river, (82, 1092), 24, 13); ell(river, (55, 118), 17, 10)      # Japanese garden ponds
ell(river, PX(-1042, -1308), 15, 10)      # สระอาบน้ำช้าง
wob = gaussian_filter(np.random.RandomState(5).randn(NZ, NX), 14); wob /= wob.std()
ring = (~I) & (d_out < 35 + wob * 2.0)
canal = mask(); dc = ImageDraw.Draw(canal)
for y, a, b in CAN_H: rect(canal, (a, y - CANAL_W/2), (b, y + CANAL_W/2 - 1))
for x, a, b in CAN_V: rect(canal, (x - CANAL_W/2, a), (x + CANAL_W/2 - 1, b))
CAN = arr(canal) & (I | (d_out < 6))
WATER = ring | arr(river) | CAN
_gz, _gx = np.mgrid[0:NZ, 0:NX]; WATER = sita.water(WATER, X0 + _gx*C + 2., Z0 + _gz*C + 2.)      # ตลิ่งหน้าบ้านสีทา
# ---- outside roads ----
PATHS = [[PX(*p) for p in q] for k, w, q in PLAN['roads'] if k == 'path'] + [[PX(*p) for p in q] for q in masters.PATHS + sita.PATHS]; LANES = [([PX(p[0]-9 if p[0] > 500 and -690 < p[1] < -590 else p[0], p[1]) for p in q], w/2) for k, w, q in PLAN['roads'] if k in ('ring', 'lane')]
roads = mask()
for p in PATHS: line(roads, p, 11)
PATHM = arr(roads) & ~I
road_in = mask()
for y, a, b, w in ROAD_H: rect(road_in, (a, y - w/2), (b, y + w/2))
for x, a, b, w in ROAD_V: rect(road_in, (x - w/2, a), (x + w/2, b))
lanes = mask()
for p, w_ in LANES: line(lanes, p, w_)
LANEM = arr(lanes) & INS & ~arr(road_in); ROADIN = (arr(road_in) & INS) | LANEM
bank = (edt(~CAN) < 4) & INS & ~CAN
BOSS_AT = dict(boss_tiger=((735, -290), 52), boss_general=((-420, 650), 56), boss_spirit=((-200, 300), 40))      # open-air boss grounds
VILL = mask()
for q in PLAN['quads']: poly(VILL, [PX(*p) for p in q]); ell(VILL, PX(sum(p[0] for p in q)/4, sum(p[1] for p in q)/4), 13, 13)
fld = mask()
for x0, z0, x1, z1 in PLAN['fields']: rect(fld, PX(x0, z0), PX(x1 - 4, z1 - 4))
for c, rx, ry in ((PX(-1080, -1330), 70, 60), (PX(-1470, -1800), 52, 48), (PX(925, 930), 48, 42), (PX(500, 1700), 40, 34)): ell(VILL, c, rx, ry)
for c, rx, ry in (((110, 1110), 120, 80), ((262, 1215), 115, 90), ((455, 1290), 95, 75), ((705, 1030), 75, 115), ((60, 100), 90, 70), ((860, 250), 85, 85), ((-125, 330), 70, 65), ((-262, 700), 60, 55), ((938, 60), 60, 55),
                  ((610, -240), 60, 55), ((455, -300), 120, 55), ((-255, 1290), 90, 60), ((600, -25), 80, 55), ((-30, 640), 70, 160), ((800, 640), 70, 170), ((420, 15), 170, 30), *((q, r_*.62, r_*.62) for q, r_ in BOSS_AT.values())): ell(VILL, c, rx, ry)
poly(VILL, [PX(*sita.world(x, z)) for x, z in ((-104, sita.BANK), (104, sita.BANK), (104, sita.BACK + 10), (-104, sita.BACK + 10))])
flat = arr(VILL) | arr(fld) | PATHM | I | WATER
rs = np.random.RandomState(9)
n1 = gaussian_filter(rs.randn(NZ, NX), 22); n1 /= n1.std(); n2 = gaussian_filter(rs.randn(NZ, NX), 7); n2 /= n2.std()
df = edt(~flat)
H = np.clip((df - 4) / 45, 0, 1) * (9 + 7 * n1) + np.clip((df - 8)/60, 0, 1) * n2 * 2.2; H = np.maximum(H, 0)
gz, gx = np.mgrid[0:NZ, 0:NX]; wx = X0 + gx * C + 2.0; wz = Z0 + gz * C + 2.0
edge = np.minimum.reduce([gx, NX - 1 - gx, gz, NZ - 1 - gz]).astype(float); dw = edt(~WATER)
H = np.maximum(H, np.clip((62 - edge) / 62, 0, 1)**1.3 * (120 + 26 * n1) * np.clip((dw - 2) / 26, 0, 1))
MTN = np.zeros_like(H, bool)
for (mx, mz), h in ((caves.LOP.c, 175), (caves.BANG.c, 185), (caves.NAGA.c, 168)):
    r = np.hypot(wx - mx, wz - mz) / (305 + 14 * n2); b = h * np.clip(1 - r**2, 0, 1)**.85 + np.where(r < 1, n2 * 5 * np.clip(1 - r, 0, .4) * 2.5, 0); MTN |= r < 1; H = np.maximum(H, np.where(r < 1, b, 0))
H = np.where(WATER, -4 - np.minimum(np.ceil(edt(WATER) * .55), 5) * 4, H); H = np.where(CAN & ~ring, -12, H); H = np.where(PATHM & ~MTN & ~WATER, 0, H)
H, mt_ = masters.shape(H, wx, wz, n2, WATER); MTN |= mt_      # เขาฟ้าผ่า เหว และลานของอาจารย์
def ground(x, z):
    i, j = cell(x, z); i, j = int(min(max(i, 0), NX-1)), int(min(max(j, 0), NZ-1)); return float(H[j, i])
CROC_AT = ((165, 60), (705, 1500), (740, -60))      # จุดโดยประมาณบนผังเมือง หาฝั่งว่างใกล้สุดให้เอง
def is_water(x, z): i, j = cell(x, z); return bool(WATER[int(j), int(i)])
# ---- surface materials ---- (Grass2 Slate3 Brick5 Sand6 Rock8 Sandstone11 Mud12 Ground14 Cobble17 LeafyGrass19 Limestone21 Pavement22)
S = np.full(H.shape, 2, np.uint8); rag = np.random.default_rng(7).random(H.shape)   # rag = per-cell noise for ragged edges
S[(n1 + n2*.3 < -1.5) & ~I] = 14
paddy = arr(fld) & ~I & ~WATER & ~PATHM & ~MTN
S[paddy] = 19; S[(dw + rag*2.4 < 4) & ~WATER & ~I] = 6; S[H > 34] = 8; S[(H > 20) & (n2 > .2)] = 3; S[(H > 60) & (n2 < -.4)] = 2
S[I] = 2; S[INS & (n2 > .5)] = 14; S[bank] = 14; S[~ROADIN & I & ~WATER & (edt(~ROADIN) < 2.3) & (rag < .42)] = 14; S[ROADIN] = 5; S[ROADIN & (edt(ROADIN) < 1.1) & (rag > .72)] = 14; S[~PATHM & ~WATER & ~I & (edt(~PATHM) < 2.3) & (rag < .4)] = 14; S[LANEM & ~WATER] = 14; S[LANEM & (edt(LANEM) < 1.1) & (rag > .7)] = 2; S[PATHM & ~WATER] = 14; S[PATHM & ~WATER & (edt(PATHM) < 1.1) & (rag > .75)] = 2
def fillrect(r, m): x0, y0 = cell(*W(r[:2])); x1, y1 = cell(*W(r[2:])); S[int(y0):int(y1)+1, int(x0):int(x1)+1] = m
fillrect(PALACE, 21); fillrect(WAT, 11); fillrect(MAHATHAT, 11); fillrect(PLAZA, 14)
LAWNS = [(268, 191, 328, 238), (402, 191, 456, 238), (268, 318, 332, 350), (358, 332, 398, 372), (402, 318, 454, 344), (520, 392, 540, 432), (612, 392, 634, 432)]
for r in LAWNS: fillrect(r, 2)
# market square: stone paving with worn edges, sandy lanes and tufts of grass around it
px_, py_ = wx/2 + 384, wz/2 + 640; sq = (px_ > PLAZA[0]) & (px_ < PLAZA[2]) & (py_ > PLAZA[1]) & (py_ < PLAZA[3]); ed_ = np.minimum.reduce([px_ - PLAZA[0], PLAZA[2] - px_, py_ - PLAZA[1], PLAZA[3] - py_]) + n2*2.2
S[sq] = 17; S[sq & (n2 > .75)] = 14; S[sq & (ed_ < 6.5)] = 14; S[sq & (ed_ < 4.2)] = 2; S[sq & (np.hypot((px_ - 300)/15, (py_ - 688)/11) + n2*.12 < 1)] = 2; S[sq & (np.hypot((px_ - 441)/17, (py_ - 698)/11) + n2*.1 < 1)] = 14
S[sq & ((np.hypot(px_ - 400, py_ - 645) < 14.5) | (np.hypot(px_ - 352, py_ - 700) < 12))] = 5
for r in (PALACE, WAT, MAHATHAT, PLAZA):
    x0, y0 = cell(*W(r[:2])); x1, y1 = cell(*W(r[2:])); s = np.s_[int(y0):int(y1)+1, int(x0):int(x1)+1]; S[s][ROADIN[s]] = 5
S = sita.paint(S, wx, wz, rag, WATER); S[WATER] = 12
vj = mask(); ell(vj, (110, 1110), 95, 62); S[arr(vj) & ~WATER & (n2 < .2)] = 19

# ---- caves (3-D carving) ----
carve_of = caves.cave_near              # shapes, noise and stone icicles live in caves.py
def chunks():
    out = {}; hi = int(math.ceil(H.max() / 128)) + 1
    for cz in range(NZ // 32):
        for cx in range(NX // 32):
            h = H[cz*32:cz*32+32, cx*32:cx*32+32]; s = S[cz*32:cz*32+32, cx*32:cx*32+32]; w = WATER[cz*32:cz*32+32, cx*32:cx*32+32]
            X, Z = wx[cz*32:cz*32+32, cx*32:cx*32+32], wz[cz*32:cz*32+32, cx*32:cx*32+32]; cv = caves.cave_near(X[16, 16], Z[16, 16]); near = cv is not None
            if near: pool = cv.pool(X, Z)[None]; mixn = caves.noise2(X/11, Z/11)[None]
            for cy in range(-1, hi):
                y0 = (cy*128 + np.arange(32) * 4.0)[:, None, None]
                if cy >= 0 and h.max() <= cy*128: continue
                occ = np.clip((h[None] - y0 - 2) / 4, 0, 1);   # surface sits 2 studs above a cell's centre line
                mat = np.where(h[None] - y0 > 8, 8 if near else 14, s[None]).astype(np.uint8); mat = np.where((s[None] == 12) & (h[None] - y0 > 4), 14, mat)
                mat = np.where(near & (h[None] > 20) & (y0 < 0), 14, mat)
                if near:
                    yy = y0 + 2; p = np.stack(np.broadcast_arrays(X[None], yy, Z[None]), -1)
                    d = cv.field(p); keep = np.clip(d / 4 + .5, 0, 1); occ = np.where(y0 >= 0, np.minimum(occ, keep), occ); skin = (d < 9) & (y0 >= 0) & (h[None] > 12)
                    mat = np.where(skin, np.where(mixn + .25*np.sin(yy/3.1) > .15, cv.mats[0], cv.mats[1]), mat); mat = np.where(skin & (y0 == 0) & (d < 4), np.where(mixn > .5, 12, 14), mat); mat = np.where((pool < 7) & (y0 <= 0) & (h[None] > 12), 12, mat)
                    occ = np.where((y0 < 0) & (y0 >= -12), np.minimum(occ, np.clip(pool / 4 + .5, 0, 1)), occ)
                o = np.round(occ * 255).astype(np.uint8); mat = np.where(o == 0, 0, mat)
                wa = w[None] & (y0 < 0) & (o == 0) & (y0 >= -60); mat = np.where(wa, 1, mat); o = np.where(wa, np.where(y0 == -4, 34, 255), o).astype(np.uint8)
                if near: wa = (pool < 0) & (y0 < 0) & (o == 0) & (y0 >= -12); mat = np.where(wa, 1, mat); o = np.where(wa, np.where(y0 == -4, 190, 255), o).astype(np.uint8)
                if y0.min() < -60: deep = np.broadcast_to(y0 < -48, mat.shape); mat = np.where(deep, 0, mat); o = np.where(deep, 0, o).astype(np.uint8)
                if mat.any(): out[(X0//128 + cx, cy, Z0//128 + cz)] = (mat.astype(np.uint8), o)
    return out

# ================= objects =================
DATA = dict(npcs=[], camps=[], ores=[], herbs=[], ghosts=[], targets=[], bosses=[], labels=[], rects=[], lines=[], elephants=[], cannons=[])
def street(b):
    """มุมหันหน้าร้านหาถนนที่ติดแปลง (ไม่มีถนนติดแปลง = None)"""
    px, py = b.p[0]/2 + 384, b.p[2]/2 + 640; best = (17.5, None)
    for y, a, c, w_ in ROAD_H:
        if a < px < c and abs(py - y) - w_/2 < best[0]: best = (abs(py - y) - w_/2, 0 if y < py else 180)
    for x, a, c, w_ in ROAD_V:
        if a < py < c and abs(px - x) - w_/2 < best[0]: best = (abs(px - x) - w_/2, 90 if x < px else -90)
    return best[1]
def crossings(pts, pad=0):
    """ช่วงที่ถนนข้ามน้ำ [(จุดเริ่ม, จุดจบ)] เป็นสตัด"""
    s = [(a[0]+(b[0]-a[0])*i/n, a[1]+(b[1]-a[1])*i/n) for a, b in zip(pts, pts[1:]) for n in [max(1, int(math.dist(a, b)/2))] for i in range(n)] + [pts[-1]]; out = []; on = None
    for i, p in enumerate(s):
        w_ = is_water(*p)
        if w_ and on is None: on = i
        if not w_ and on is not None: out.append((s[max(0, on-1-pad)], s[min(len(s)-1, i+pad)])); on = None
    return out
def build(root):
    new = not __import__('os').environ.get('OLDCITY')      # OLDCITY=1 = เมืองแบบเดิม ไว้เทียบหรือย้อนกลับ
    if new: GR.install(); GR.STREET = street
    F = {n: Inst('Folder', n, root) for n in ('Walls', 'Palace', 'Temples', 'City', 'Bridges', 'Villages', 'Outskirts', 'Nature', 'Props', 'NPCs', 'Mounts', 'Vehicles', 'Cannons', 'Ores', 'Herbs', 'Caves', 'Labels')}
    occ = np.zeros((2600, 2000), bool)   # 1 px of the picture; offset 640,700
    OX, OY = 660, 700
    def res(x0, y0, x1, y1): occ[int(y0+OY):int(y1+OY)+1, int(x0+OX):int(x1+OX)+1] = True
    def at(folder, px, py, yaw=0, y=None): x, z = W((px, py)); return B(F[folder] if isinstance(folder, str) else folder, x, ground(x, z) if y is None else y, z, yaw)
    HM = Image.new('L', (2000, 2600)); hd = ImageDraw.Draw(HM)       # บ้านตามผัง จองที่ไว้ก่อนทุกอย่าง
    for q in PLAN['quads']: hd.polygon([(PX(*p)[0] + OX, PX(*p)[1] + OY) for p in q], fill=1)
    for k_, x_, z_, w_, h_ in PLAN['backyards']: a_, b_ = PX(x_, z_); hd.rectangle([a_ - w_/4 + OX, b_ - h_/4 + OY, a_ + w_/4 + OX, b_ + h_/4 + OY], fill=1)
    HM = np.asarray(HM) > 0; occ |= edt(~HM) < 2.2
    def shift(px, py, r):       # จุดเดิมของสัตว์กับพาหนะ ถ้าชนบ้านในผังใหม่ ขยับไปที่ว่างใกล้สุด
        r = r/2; i, j = int(px + OX), int(py + OY); R = int(r) + 1
        if not HM[j-R:j+R+1, i-R:i+R+1].any(): return px, py
        c = sorted((math.hypot(a, b), a, b) for a in range(-110, 111, 2) for b in range(-110, 111, 2))
        for d_, a, b in c:
            if not occ[j+b-R:j+b+R+1, i+a-R:i+a+R+1].any() and ground(*W((px + a, py + b))) < 1.5: moved.append((round(W((px, py))[0]), round(W((px, py))[1]), round(d_*2))); res(px + a - R, py + b - R, px + a + R, py + b + R); return px + a, py + b
        print('  no room to shift', W((px, py))); return px, py
    moved = []
    # reserve water, roads and special places
    big = np.zeros_like(occ); ys, xs = np.mgrid[0:2600, 0:2000]; ci = np.clip(((xs - OX - 384)*2 - X0)/C, 0, NX-1).astype(int); cj = np.clip(((ys - OY - 640)*2 - Z0)/C, 0, NZ-1).astype(int)
    near_w = dw < 3; occ |= near_w[cj, ci] | (edt(~(ROADIN | PATHM)) < 1.5)[cj, ci]
    big_in = INS[cj, ci]
    for r in (PALACE, WAT, MAHATHAT, PLAZA): res(r[0]-4, r[1]-4, r[2]+4, r[3]+4)
    def free(x0, y0, x1, y1): return not occ[int(y0+OY):int(y1+OY)+1, int(x0+OX):int(x1+OX)+1].any()
    # ---- city wall ----
    pts = [W(p) for p in WALL]; per = 0; seg = []
    openings = [(W(GATE_N), 0), (W(GATE_W), 0), (W(GATE_E), 0)]
    def cross(horizontal, v):   # wall crossing points of an axis line, in picture px
        o = []
        for a, b in zip(WALL, WALL[1:] + WALL[:1]):
            k = 1 if horizontal else 0
            if (a[k] - v) * (b[k] - v) < 0: t = (v - a[k]) / (b[k] - a[k]); o.append((a[0] + t*(b[0]-a[0]), a[1] + t*(b[1]-a[1])))
        return o
    gates = []
    for g in ((495, 'N'),): c = min(cross(False, 495), key=lambda p: p[1]); gates.append((c, 0, 'ประตูเมืองด้านเหนือ'))
    cs = sorted(cross(True, 520)); gates += [(cs[0], 90, 'ประตูเมืองตะวันตก'), (cs[-1], 90, 'ประตูเมืองตะวันออก')]
    wg = []
    for y, a, b in CAN_H: cs = sorted(cross(True, y)); wg += [(cs[0], 90), (cs[-1], 90)]
    wg.append((min(cross(False, 476), key=lambda p: p[1]), 0))
    for (p, yaw, nm) in gates: K.gate(at('Walls', *p, yaw, 0), name=nm)
    for (p, yaw) in wg: K.gate(at('Walls', *p, yaw, 0), w=26, h=22, depth=13, water=True)
    holes = [(W(p), 22) for p, *_ in gates] + [(W(p), 21) for p, *_ in wg]
    # sample the wall every 4 studs, keep runs outside the openings
    S_ = []; n = len(pts)
    for i in range(n):
        a, b = pts[i], pts[(i+1) % n]; l = math.dist(a, b); k = max(1, int(l/4)); S_ += [(a[0] + (b[0]-a[0])*t/k, a[1] + (b[1]-a[1])*t/k) for t in range(k)]
    ok = [all(math.dist(p, h) > r for h, r in holes) for p in S_]; i0 = ok.index(False); order = [(i0 + i) % len(S_) for i in range(len(S_) + 1)]; run = []
    def flush(run):
        for i in range(0, len(run) - 1, 7):
            a, b = run[i], run[min(i + 7, len(run) - 1)]; L = math.dist(a, b)
            if L < 1: continue
            yaw = math.degrees(math.atan2(-(b[1]-a[1]), b[0]-a[0])); mxz = ((a[0]+b[0])/2, (a[1]+b[1])/2)
            K.sema_wall(B(F['Walls'], mxz[0], 0, mxz[1], yaw), L + 1, 20, 9, shade(K.BRICK, rnd.uniform(.94, 1.05)), 'Brick', gap=8); seg.append((a, b))
    for i in order:
        if ok[i]: run.append(S_[i])
        else: flush(run); run = []
    flush(run); DATA['wall'] = [(round(a[0]), round(a[1]), round(b[0]), round(b[1])) for a, b in seg[::1]]
    # forts at intervals
    acc = 0; last = 0
    for i in range(0, len(S_), 88):
        p = S_[i]
        if all(math.dist(p, h) > r + 22 for h, r in holes) and p[1] < 800: K.fort(B(F['Walls'], p[0], 0, p[1], 0))
    # ---- Phet fort ----
    x, z = W((420, 1072)); fp = B(F['Walls'], x, 0, z).model('PomPhet'); br = shade(K.BRICK, .96)
    fp.box(0, -14, 6, 96, 32, 60, br, 'Brick'); fp.box(0, -14, 0, 66, 32, 84, br, 'Brick'); fp.box(0, 18, 6, 97, 1, 61, shade(br, .8), 'Brick'); fp.box(0, 18.02, 0, 67, 1, 85, shade(br, .8), 'Brick')
    for i in range(-5, 6):
        if -4 < i < 4 or i == -4: fp.box((i + .5)*8.6, 19, 41.6, 4.6, 4, 1.8, br, 'Brick')
        for k in (-1, 1):
            if abs(i) < 4: fp.box(k*47.6, 19, 2 + i*8, 1.8, 4, 4.4, br, 'Brick')
    for i in range(24): fp.box(0, 0, -42 - (24 - i)*1.5, 16, .8*(i+1), 1.7, shade(br, .85), 'Brick')
    fp.box(-26, 19, -14, 14, 1, 14, 0x6B3F20, 'Wood'); fp.pyramid(-26, 31, -14, 20, 20, 9, 0x8C3F28, 'ClayRoofTiles')
    for a in (-31, -21):
        for c in (-19, -9): fp.box(a, 19, c, 1, 12, 1, 0x6B3F20, 'Wood')
    K.flag(fp.at(30, 19, -18), 'siam', 30); K.crates(fp.at(26, 19, 0), 4); fp.sign(0, 14, -42.6, 30, 6, 'ป้อมเพชร', yaw=0)
    for cx_, cz_, yw in ((-17.2, 37, 180), (0, 37, 180), (17.2, 37, 180), (43, 14, -90), (-43, 14, 90)): K.cannon(B(F['Cannons'], *fp.world(cx_, 19, cz_), yaw=yw)); DATA['cannons'].append(fp.world(cx_, 19, cz_))
    res(365, 1020, 475, 1110)
    for i, (dx, dz) in enumerate(((-60, 175), (0, 210), (70, 190), (140, 150), (-120, 150))): DATA['targets'].append((x + dx, z + dz))
    # ---- bridges over city canals ----
    for ry, a, b, w in ROAD_H:
        for cx_, y0, y1 in CAN_V:
            if a < cx_ < b and y0 - 6 < ry < y1 + 6: K.bridge(at('Bridges', cx_, ry, 90, 0), 26, w*2 - 2, 7, 13, brick=w > 10)
    for rx, a, b, w in ROAD_V:
        for cy_, x0, x1 in CAN_H:
            if a < cy_ < b and x0 < rx < x1: K.bridge(at('Bridges', rx, cy_, 0, 0), 26, w*2 - 2, 7, 13, brick=False)
    for p, w_ in LANES:                       # สะพานเล็กของถนนรอบเมืองกับตรอก ข้ามคลอง
        for a, b in crossings([W(q) for q in p], 8): L_ = math.dist(a, b); K.bridge(B(F['Bridges'], (a[0]+b[0])/2, 0, (a[1]+b[1])/2, math.degrees(math.atan2(b[0]-a[0], b[1]-a[1]))), L_ - 26, w_*2 - 2, 7, 13, brick=False); print('  lane bridge', [round(v) for v in a + b])
    # ---- palace ----
    px0, py0, px1, py1 = PALACE; cxp, czp = (px0+px1)/2, (py0+py1)/2; pw, ph = (px1-px0)*2, (py1-py0)*2; P = F['Palace']; WC = 0xE9E0CC
    def pwall(ax, ay, bx_, by_): L = math.hypot(bx_-ax, by_-ay)*2; yw = 0 if ay == by_ else 90; K.sema_wall(at('Palace', (ax+bx_)/2, (ay+by_)/2, yw, 0), L, 13, 3.4, WC, 'Plaster', gap=6.5)
    gx1 = 345
    pwall(px0, py0, px1, py0); pwall(px0, py0, px0, py1); pwall(px0, py1, gx1 - 9, py1); pwall(gx1 + 9, py1, px1, py1); pwall(px1, py0, px1, 352 - 8); pwall(px1, 352 + 8, px1, py1)
    for (qx, qy, yw, nm) in ((gx1, py1, 0, 'พระราชวังหลวง'), (px1, 352, 90, '')):
        g = at('Palace', qx, qy, yw, 0).model('PalaceGate')
        for k in (-1, 1): g.box(k*12, -1, 0, 6, 21, 7, WC, 'Plaster'); g.box(k*12, 20, 0, 7, 1.4, 8, K.GOLD, 'SmoothPlastic')
        g.box(0, 15, 0, 19, 5, 6, WC, 'Plaster'); K.roof_thai(g.at(0, 0, 0, 90), 21, 11, 32, 8, 0xB8542A, 0x2F6B4A, tiers=2); 
        for i in range(5): g.cyl(0, 31 + i*2, 0, 4 - i*.8, 2.1, K.GOLD, 'SmoothPlastic')
        if nm: g.sign(0, 17.6, 0, 18, 4, nm, color=0x7E1F1A, thick=6.6)
    K.hall(at('Palace', 365, 262, 180), 'SanphetPrasat', 40, 96, 0xD26A2A, 0x2F6B4A, spire=True, h=18)
    K.hall(at('Palace', 298, 275, 180), 'WihanSomdet', 28, 66, 0xB8452A, 0x2F6B4A); K.hall(at('Palace', 430, 275, 180), 'BanyongRattanat', 28, 66, 0xD9A233, 0xA8492A)
    K.hall(at('Palace', 305, 382, 90), 'SuriyatAmarin', 30, 74, 0xD9A233, 0xB8452A, wall=0xB56A45, wmat='Brick', base=4); K.hall(at('Palace', 425, 396, 90), 'ChakkrawatPhaichayon', 22, 48, 0xB8452A, 0x2F6B4A)
    for i in range(3): K.chedi(at('Palace', 340 + i*25, 212, 0), .34, gold=True, mat='SmoothPlastic', niches=False)
    for q in ((280, 210), (450, 210), (280, 330), (450, 330), (320, 330), (400, 330)): K.tree(at('Nature', *q), 'mango', .8)
    for q in ((330, 428), (360, 428), (330, 330), (400, 312), (270, 425), (455, 425), (330, 215), (400, 215)): K.lamp(at('Props', *q))
    for t, q in (('พระที่นั่งสรรเพชญปราสาท', (384, 322)), ('พระที่นั่งสุริยาสน์อมรินทร์', (318, 413))): b = at('Labels', *q); b.box(0, -1, 0, .8, 4.6, .6, 0x4A2E1A, 'Wood'); b.sign(0, 5, 0, 13, 3.2, t)
    # ---- Wat Phra Si Sanphet ----
    wx0, wy0, wx1, wy1 = WAT; T = 'Temples'
    def twall(r, c=0xB9694A, m='Brick', gapx=None, side='W'):
        a0, b0, a1, b1 = r; mid = 352 if r is WAT else (b0 + b1)/2
        for (ax, ay, bx_, by_) in ((a0, b0, a1, b0), (a1, b0, a1, b1), (a0, b1, a1, b1), (a0, b0, a0, mid - 7), (a0, mid + 7, a0, b1)):
            L = math.hypot(bx_-ax, by_-ay)*2; K.sema_wall(at(T, (ax+bx_)/2, (ay+by_)/2, 0 if ay == by_ else 90, 0), L, 7, 2.4, c, m, tooth=False)
        for k in (-1, 1): q = at(T, a0, mid + k*8, 0, 0); q.box(0, -1, 0, 4, 12, 4, c, m); q.pyramid(0, 11, 0, 5, 5, 4, shade(c, .8), m)
    twall(WAT); st = at(T, 574, 330, 0, 0); st.box(0, -2, 0, 62, 3.6, 172, 0xB7A98C, 'Sandstone')
    for i in range(3): K.chedi(B(F[T], *st.world(0, 1.6, (i-1)*56)), 1.08, color=0xDCD3BF)
    for i in range(2): q = st.at(0, 1.6, (i-.5)*56).model('Mondop'); q.box(0, 0, 0, 9, 13, 9, 0xCBBFA6, 'Concrete'); q.pyramid(0, 13, 0, 11, 11, 8, 0xB5A88E, 'Concrete')
    K.hall(at(T, 574, 410, 90), 'WihanLuang', 34, 84, 0xB8452A, 0x2F6B4A)
    for i in range(6):
        for k in (532, 622): K.chedi(at(T, k, 268 + i*24, 0, 0), .24, color=0xC7B898, niches=False)
    b = at('Labels', 519, 366); b.box(0, -1, 0, .8, 4.6, .6, 0x4A2E1A, 'Wood'); b.sign(0, 5.4, 0, 14, 4, 'วัดพระศรีสรรเพชญ์\n(วัดในเขตพระราชฐาน)', yaw=90)
    # ---- Wat Mahathat (monks live here) ----
    twall(MAHATHAT); K.prang(at(T, 541, 640, 0, 0), .92); K.hall(at(T, 543, 699, 90), 'Ubosot', 26, 60, 0xC2502B, 0x2F6B4A, h=13)
    K.buddha(at(T, 521, 625, 90, 0), .62); K.tree(at('Nature', 560, 612), 'bodhi', .9); K.tree(at('Nature', 516, 680), 'bodhi', .7)
    for q in ((512, 655), (512, 672), (566, 668), (530, 676)): K.lamp(at('Props', *q))
    b = at('Labels', 500, 679); b.box(0, -1, 0, .8, 4.6, .6, 0x4A2E1A, 'Wood'); b.sign(0, 5, 0, 11, 3, 'วัดมหาธาตุ', yaw=90)
    # ---- plaza and market ----
    M = F['City']
    for i in range(6):
        for k in (0, 1): K.shop(at('City', 280 + i*10.5 + (0 if i < 5 else 0), 616 + k*96, 0 if k else 180), i + k*2, i + k*3)
    for i in range(6): K.shop(at('City', 370 + i*13, 616, 180), i + 1, (5, 0, 7, 1, 3, 2)[i])
    for i in range(3): K.shop(at('City', 370 + i*13, 712, 0), i + 3, (4, 6, 5)[i])
    sala = at('City', 400, 645).model('Sala'); sala.box(0, -1, 0, 26, 3, 26, 0xB7A98C, 'Sandstone')
    for x_ in (-10, 10):
        for z_ in (-10, 10): sala.box(x_, 2, z_, 1.3, 12, 1.3, 0x7E1F1A, 'Wood')
    K.roof_thai(sala, 14, 24, 30, 11, 0xB8452A, 0x2F6B4A, tiers=2)
    K.forge(at('City', 440, 700, 180)); K.tree(at('Nature', 300, 690), 'bodhi', .9)
    for q in ((275, 650), (275, 676), (330, 676), (358, 640), (425, 676), (455, 650), (455, 676), (330, 640)): K.lamp(at('Props', *q))
    b = at('Labels', 352, 690); b.box(-5, -1, 0, .8, 9, .8, 0x4A2E1A, 'Wood'); b.box(5, -1, 0, .8, 9, .8, 0x4A2E1A, 'Wood'); b.sign(0, 7, 0, 15, 5, 'เกาะเมือง\nกรุงศรีอยุธยา')
    for t, q, yw in (('คลองประตูข้าวเปลือก', (468, 545), 90), ('คลองประตูข้าวเปลือก', (300, 447), 0), ('คลองฉะไกรใหญ่', (560, 447), 0), ('คลองฉะไกรใหญ่', (377, 770), 90), ('คูคลอง', (150, 600), 0), ('คูคลอง', (588, 700), 90)):
        b = at('Labels', *q, yw); b.box(0, -1, 0, .7, 4.4, .6, 0x4A2E1A, 'Wood'); b.sign(0, 4.4, 0, 9.5, 2.2, t)
    # ---- houses of the city plan ----
    count = 0
    for k_, x_, z_, ex, ez in PLAN['houses']: GR.home(F['Villages' if k_ in ('jp', 'pt') else 'City' if INS[int((z_-Z0)/C), int((x_-X0)/C)] else 'Outskirts'], k_, x_, z_, ex, ez); count += 1
    for k_, x_, z_, w_, h_ in PLAN['backyards']: sites.backyard(B(F['City'], x_, 0, z_, 0), k_)
    for ry, a, b, w in ROAD_H[:5]:
        for x_ in range(int(a) + 22, int(b) - 10, 62):
            if big_in[int(ry+OY), int(x_+OX)] and all(abs(x_ - c[0]) > 14 for c in CAN_V) and not ROADIN[tuple(int(v) for v in cell(*W((x_, ry + w/2 + 1.5))))[::-1]]: K.lamp(at('Props', x_, ry + w/2 + 1.5))
    # ---- river bridges ----
    def big_bridge(a, b, w=24, deck=15, rise=46, brick=True):
        (x0, z0), (x1, z1) = W(a), W(b); L = math.hypot(x1-x0, z1-z0); yw = math.degrees(math.atan2(x1-x0, z1-z0)); K.bridge(B(F['Bridges'], (x0+x1)/2, 0, (z0+z1)/2, yw), L - 2*rise, w, deck, rise, brick=brick)
    def shore(x, y, dx, dy):   # walk in picture px until dry land after water
        seen = False
        for _ in range(400):
            wt = is_water(*W((x, y))); seen |= wt
            if seen and not wt: return (x, y)
            x += dx; y += dy
        return (x, y)
    n = shore(495, gates[0][0][1], 0, -1); w_ = shore(gates[1][0][0], 520, -1, 0); e = shore(gates[2][0][0], 520, 1, 0)
    big_bridge((495, gates[0][0][1] - 5), (495, n[1] - 14)); big_bridge((gates[1][0][0] - 5, 520), (w_[0] - 14, 520)); big_bridge((gates[2][0][0] + 5, 520), (e[0] + 14, 520))
    for p in PATHS:                           # สะพานใหม่ของถนนนอกเมือง
        for a, b in crossings([W(q) for q in p]):
            L_ = math.dist(a, b); u = ((b[0]-a[0])/L_, (b[1]-a[1])/L_); g_ = 26 if L_ > 60 else 10; a, b = (a[0]-u[0]*g_, a[1]-u[1]*g_), (b[0]+u[0]*g_, b[1]+u[1]*g_); big_bridge(PX(*a), PX(*b), *((22, 15, 46, True) if L_ > 60 else (18, 8, 22, False))); print('  road bridge', [round(v) for v in a + b])
    big_bridge((140, 1180), (196, 1200), 16, 8, 26, False); big_bridge((330, 1252), (388, 1254), 16, 8, 26, False)
    DATA['bridge_ends'] = [n, w_, e]
    # ---- piers and boats ----
    def dock(x, y, dx, dy, folder='Villages'):
        s = shore2(x, y, dx, dy); yw = {(0, -1): 0, (0, 1): 180, (1, 0): -90, (-1, 0): 90}[(dx, dy)]; K.pier(at(folder, s[0] - dx*3, s[1] - dy*3, yw, .4)); q = (s[0] + dx*20, s[1] + dy*20); x_, z_ = W(q)
        def clear(a):   # studs of open water ahead when pointing at yaw a
            d_ = 0
            while d_ < 400 and is_water(x_ - math.sin(math.radians(a))*d_, z_ - math.cos(math.radians(a))*d_): d_ += 4
            return d_
        best = max(range(0, 360, 30), key=lambda a: min(clear(a), 400) + 3*min(clear(a + 180), 30)); return s, (x_, z_), best
    def shore2(x, y, dx, dy):
        for _ in range(300):
            if is_water(*W((x, y))): return (x, y)
            x += dx; y += dy
        return (x, y)
    boats = []
    for a, k in (((90, 655, -1, 0), 'Boat'), ((640, 655, 1, 0), 'Boat'), ((330, 1040, 0, 1), 'Boat'), ((150, 1060, 1, 0), 'Boat'), ((262, 1160, 0, -1), 'BigBoat'), ((455, 1240, 0, -1), 'BigBoat'), ((660, 1010, -1, 0), 'Boat'), ((420, 30, 0, 1), 'Boat'), ((735, 705, -1, 0), 'Boat'), ((10, 705, 1, 0), 'Boat')):
        s, q, yw = dock(*a); K.vehicle(B(F['Vehicles'], q[0], -2, q[1], yw), k); boats.append(q)
    moored, boats_px = [], [(476, 545), (300, 590), (580, 620), (385, 800), (250, 640), (420, 455), (540, 735)]
    for (x_, y_) in ((476, 545), (300, 590), (580, 620), (385, 800), (250, 640), (420, 455), (540, 735)):
        v = 0 if any(abs(x_ - c[0]) < 2 for c in CAN_V) else 90; K.vehicle(at('Vehicles', x_, y_, v, -2), 'Boat')
    # ---- Japanese quarter ----
    V = 'Villages'
    K.torii(at(V, 62, 1052, 0)); K.torii(at(V, 100, 1090, 90), .6); g = at(V, 82, 1092, 90, 0); K.bridge(g, 34, 7, 4.5, 14, 0xC23B22, posts=False)
    for q in ((55, 1075), (110, 1085), (60, 1112), (108, 1108), (75, 1070), (130, 1100)): K.stone_lantern(at(V, *q))
    for q, k in (((50, 1088), 'sakura'), ((112, 1098), 'sakura'), ((90, 1115), 'sakura'), ((60, 1125), 'pine'), ((150, 1108), 'sakura'), ((20, 1085), 'pine'), ((8, 1130), 'bamboo'), ((0, 1120), 'bamboo'), ((175, 1105), 'pine'), ((95, 1070), 'sakura'), ((2, 1138), 'bamboo'), ((25, 1160), 'pine')): K.tree(at('Nature', *q), k, 1.1)
    K.flag(at(V, 118, 1118), 'japan'); K.forge(at(V, 125, 1155, 180)); res(-15, 1035, 205, 1175)
    # small garden in the north-west
    K.jp_pagoda(at(V, 30, 92)); K.torii(at(V, 72, 88, 90), .7); K.bridge(at(V, 55, 118, 90, 0), 24, 6, 4, 12, 0xC23B22, posts=False)
    for q, k in (((20, 120), 'sakura'), ((75, 105), 'sakura'), ((45, 135), 'pine'), ((80, 130), 'pine'), ((12, 100), 'bamboo'), ((50, 90), 'sakura')): K.tree(at('Nature', *q), k)
    for q in ((45, 100), (70, 122)): K.stone_lantern(at(V, *q))
    K.flag(at(V, 84, 92), 'japan', 20); res(-5, 70, 100, 150)
    # ---- Dutch quarter ----
    K.dutch_house(at(V, 238, 1205, 0), 70, 30, 2); K.dutch_house(at(V, 285, 1215, 90), 62, 26, 2); K.dutch_house(at(V, 275, 1285, 90), 50, 22, 1); K.dutch_house(at(V, 210, 1290, 0), 40, 20, 1)
    for q in ((255, 1192), (262, 1180), (310, 1200), (250, 1270), (300, 1265)): K.crates(at(V, *q), 6)
    K.flag(at(V, 255, 1235), 'dutch', 32); c = at(V, 262, 1202); c.box(0, -1, 0, 3, 22, 3, 0x5A3A22, 'Wood'); c.part(0, 21, -8, 1.4, 1.4, 22, 0x5A3A22, 'Wood', r=(12, 0, 0)); c.box(0, 9, -17, .2, 13, .2, 0x2B2B2B); c.box(0, 5, -17, 4, 4, 4, 0x9A6E3E, 'WoodPlanks')
    for q in ((235, 1262), (270, 1240), (300, 1243), (200, 1212)): K.lamp(at('Props', *q))
    res(170, 1145, 345, 1310)
    # ---- Portuguese quarter ----
    f = at(V, 435, 1284); f.cyl(0, -1, 0, 12, 3, 0xC9B48A, 'Sandstone'); f.cyl(0, 1.6, 0, 10.4, .5, 0x4F9BC4, 'Glass'); f.cyl(0, 0, 0, 1.8, 7, 0xC9B48A, 'Sandstone'); f.cyl(0, 6.4, 0, 5, .8, 0xF6F1E4, 'Plaster')
    K.forge(at(V, 480, 1277, 90)); K.cannon(at('Cannons', 440, 1244, 0)); K.crates(at(V, 470, 1228), 5); K.flag(at(V, 435, 1269), 'portugal', 28)
    for q in ((420, 1266), (437, 1300), (490, 1262)): K.lamp(at('Props', *q))
    res(385, 1220, 540, 1360)
    ch = at(V, 712, 1040, 0); K.church(ch); K.flag(at(V, 686, 1000), 'portugal', 28)
    for i in range(6): q = at(V, 736 + (i % 3)*6, 1068 + (i//3)*7); q.box(0, -.5, 0, 2, 3.4, .6, 0x9A968C, 'Slate'); q.box(0, 2, 0, .5, 2.4, .5, 0x9A968C, 'Slate')
    for q in ((700, 985), (724, 985), (690, 1040)): K.lamp(at('Props', *q))
    res(655, 940, 765, 1145)
    # ---- Lopburi mining village, elephant kraal, Bang Saphan ----
    K.forge(at('Outskirts', 490, -292, 0)); K.crates(at('Outskirts', 440, -308), 6); res(355, -345, 580, -245); K.campfire(at('Outskirts', 440, -285))
    pr = at('Outskirts', 415, -330); K.prang(pr, .5, 0xA98B6B)
    K.campfire(at('Outskirts', -262, 1290)); K.crates(at('Outskirts', -275, 1300), 6); res(-330, 1230, -190, 1335)
    kr = at('Outskirts', 610, -30)
    for i in range(28):
        a = i*2*math.pi/28
        if not (.40 < i/28 < .58) and not 20 <= i <= 21: q = kr.at(math.sin(a + math.pi/2)*62, 0, math.cos(a + math.pi/2)*46); q.cyl(0, -1, 0, 3, 11, shade(0x6B4A2C, rnd.uniform(.9, 1.1)), 'Wood')
    kr.sign(-66, 9, 14, 12, 3.4, 'เพนียดช้าง', yaw=90); res(570, -65, 650, 5)
    for nm, q, yw in (('ถ้ำลพบุรี', (472, -318), 0), ('ถ้ำบางสะพาน', (-262, 1330), 0)): b = at('Labels', *q, yw); b.box(0, -1, 0, .9, 6, .8, 0x4A2E1A, 'Wood'); b.sign(0, 6, 0, 10, 3, nm)
    # ---- ruins ----
    R_ = 'Outskirts'; K.prang(at(R_, 868, 240), .8, K.OLD, ruined=True); K.broken_columns(at(R_, 868, 292, 0), 6); c = at(R_, 905, 262); c.R = mm(c.R, rot(0, 0, 5)); K.chedi(c, .6, 0x8E7B66, mat='Brick')
    for q, yw in (((835, 215), 0), ((835, 275), 90), ((900, 215), 0), ((910, 290), 60), ((880, 310), 0)): K.broken_wall(at(R_, *q, yw), 34)
    for q in ((845, 260), (890, 285)): K.tree(at('Nature', *q), 'bodhi', .9)
    b = at('Labels', 846, 300); b.box(0, -1, 0, .8, 4.6, .6, 0x4A2E1A, 'Wood'); b.sign(0, 5, 0, 11, 3, 'โบราณสถานร้าง'); res(815, 195, 925, 325)
    # ---- graveyard ----
    G = R_; hut = at(G, -150, 312, 90); K.thai_house(hut, thatch=True); res(-185, 280, -75, 385)
    for i in range(14): q = at(G, -140 + (i % 5)*13 + rnd.uniform(-3, 3), 335 + (i // 5)*14 + rnd.uniform(-3, 3), rnd.uniform(-20, 20)); q.box(0, -1, 0, 3, rnd.uniform(3, 5), 1, 0x6E6A62, 'Slate'); q.box(0, -.8, 3.4, 3.4, 1.4, 6, 0x5B4632, 'Ground')
    for q in ((-170, 340), (-95, 300), (-80, 370), (-120, 380), (-165, 372), (-105, 330)): K.tree(at('Nature', *q), 'dead', rnd.uniform(.8, 1.2))
    b = at('Labels', -98, 356); b.box(0, -1, 0, .8, 4.6, .6, 0x3A2A1E, 'Wood'); b.sign(0, 5, 0, 8, 2.8, 'ป่าช้า', color=0x2A211B)
    # ---- enemy camps ----
    for nm, key, q, cl, ac in (('ค่ายกองโจรพม่า', 'burma', (-262, 700), 0x8A6A44, 0xB3261E), ('ค่ายกองโจรขเมร', 'khmer', (938, 60), 0x5D6B4A, 0x2D5A8A), ('ค่ายกองโจรลาว', 'lao', (610, -240), 0x75506A, 0xD9A233)):
        for i in range(5): a = i*2*math.pi/5 + .6; t = at(R_, q[0] + math.cos(a)*22, q[1] + math.sin(a)*20, math.degrees(math.atan2(math.cos(a), math.sin(a)))); K.tent(t, cl, ac)
        K.campfire(at(R_, *q)); K.crates(at(R_, q[0] + 9, q[1] + 6), 4)
        for i in range(8):
            a = i*2*math.pi/8 + .2
            if key == 'burma' and i in (0, 7) or key == 'khmer' and i in (2, 3) or key == 'lao' and i in (3, 4): continue
            tx_, tz_ = -math.sin(a), math.cos(a)*40/42; pq = [W((q[0] + math.cos(a)*42 + tx_*s_, q[1] + math.sin(a)*40 + tz_*s_)) for s_ in range(-11, 12, 2)]      # รั้วค่ายไม่ขวางถนน
            if any((ROADIN | PATHM)[int((z_ - Z0)/C), int((x_ - X0)/C)] for x_, z_ in pq): print('  camp fence opened for road', key, i); continue
            K.palisade(at(R_, q[0] + math.cos(a)*42, q[1] + math.sin(a)*40, math.degrees(math.atan2(math.cos(a), math.sin(a)))), 50)
        DATA['camps'].append(dict(kind=key, name=nm, pos=W(q), n=6, r=44)); res(q[0]-48, q[1]-46, q[0]+48, q[1]+46)
    # ---- new places ----
    k = 0; sites.elephants(F, B); sites.ruin(F, B); sites.guard(F, B); sites.ferry(F, B); ex_ = next(x_ for x_ in range(440, 700, 2) if is_water(x_, 1700)); sites.port(F, B, ex_ + 4)
    for x_, z_, a_, b_ in ((-1080, -1330, 90, 74), (-1470, -1800, 94, 86), (925, 930, 80, 68), (500, 1700, 60, 56), (287, 1180, 34, 30), (467, 1140, 34, 30)): q = PX(x_, z_); res(q[0]-a_/2, q[1]-b_/2, q[0]+a_/2, q[1]+b_/2)
    for x_, z_, a_, b_ in masters.RES: q = PX(x_, z_); res(q[0]-a_/4, q[1]-b_/4, q[0]+a_/4, q[1]+b_/4)
    sita_, sfolk_ = sita.build(root, ground)          # บ้านสีทา หมู่บ้านเริ่มต้น
    for a_ in range(-108, 109, 3):
        for b_ in range(int(sita.BANK), int(sita.BACK) + 14, 3): q = PX(*sita.world(a_, b_)); res(q[0]-1, q[1]-1, q[0]+1, q[1]+1)
    # ---- caves ----
    caves.build(F, DATA); BR = caves.BANG.rooms[2][0]; NR = caves.NAGA.rooms
    DATA['camps'].append(dict(kind='cave', name='โจรเฝ้าถ้ำ', pos=(BR[0], BR[2]), n=5, r=45)); DATA['camps'].append(dict(kind='naga', name='ทหารผีเฝ้าถ้ำนาคา', pos=(NR[1][0][0], NR[1][0][2]), n=4, r=26)); DATA['camps'].append(dict(kind='naga', name='ทหารผีเฝ้าถ้ำนาคา', pos=(NR[0][0][0], NR[0][0][2]), n=3, r=30))
    for id_, (q, r_) in BOSS_AT.items(): b = at(R_, *q); caves.arena(b, id_[5:], r_); DATA['bosses'].append((id_, *W(q), r_)); res(q[0]-r_/2-3, q[1]-r_/2-3, q[0]+r_/2+3, q[1]+r_/2+3)
    DATA['bosses'].append(('boss_giant', NR[3][0][0], NR[3][0][2], 52))
    # ---- NPCs ----
    def npc(id_, name, title, px, py, yaw, y=None, **kw):
        b = at('NPCs', px, py, yaw, y); m = K.person(b, id_, folk=id_, **kw); D.corner(id_, b); m.o.tag('NPC').attr(NpcId=id_, DisplayName=name, Title=title); DATA['npcs'].append((id_, name, title, *[round(v, 1) for v in b.p]))
    D.granny_stall(at('City', 367, 678, 90)); npc('market', 'ยายจัน', 'แม่ค้าตลาดกลางเมือง', 367.2, 678, 90, cloth=0x2F6B5E, top=0xD9A441, hair=0x8A857E, sash=0xB5432E)
    npc('smith', 'ช่างเหล็กมั่น', 'ช่างตีอาวุธ', 436.2, 703, 0, cloth=0x3A2A20, prop='hammer')
    npc('palace', 'ออกญาเสนา', 'ขุนนางวังหลวง', 354, 427, 180, cloth=0x7E1F1A, top=0xF1ECDF, hat='lomphok', sash=K.GOLD)
    npc('monk', 'พระอาจารย์คง', 'ผู้สอนอาคมสายขาว', 521, 673, 90, y=1.2, cloth=0xD9801F, top=0xD9801F, robe=True, hair=None)
    npc('fort', 'ขุนศรปืนไฟ', 'นายป้อมเพชร', 412, 1078, 180, y=19, cloth=0x7E1F1A, top=0x2D3F6B, hat='wide', hatc=0x7E1F1A, prop='spear')
    npc('japan', 'มาซามูเนะ เคน', 'ช่างดาบญี่ปุ่น', 121.2, 1158, 0, cloth=0x2D3550, top=0x3C4A72, robe=True, hat='topknot', skin=0xE0B088, prop='hammer')
    npc('dutch', 'ฟาน เดอร์ แมร์', 'พ่อค้าฮอลันดา', 248, 1246, 180, cloth=0x2B2B33, top=0x2B2B33, hat='wide', hatc=0x1D1D22, skin=0xEBC3A0, hair=0xB8792E)
    npc('portugal', 'ดูอาร์เต', 'ช่างหล่อปืนโปรตุเกส', 468, 1268, 0, cloth=0x6B3A22, top=0xE9DFC8, hat='wide', hatc=0x7B2F2A, skin=0xE3B791)
    npc('priest', 'บาทหลวงมิเกล', 'โบสถ์โปรตุเกส', 688, 994, 0, cloth=0x1E1B1B, top=0x1E1B1B, robe=True, skin=0xE3B791, sash=0xF1ECDF)
    npc('lopburi', 'ผู้ใหญ่ทอง', 'หัวหน้าเหมืองลพบุรี', 446, -278, 180, cloth=0x4A5A32, hat='cone')
    npc('bang', 'นายพุ่ม', 'คนหาทองบางสะพาน', -254, 1284, 180, cloth=0x5A3A22, hat='cone')
    npc('mahout', 'ครูบาช้าง', 'หมอช้างแห่งเพนียด', 566, -14, 90, cloth=0x7E1F1A, sash=0xF1ECDF, prop='spear')
    npc('north', 'กำนันสิน', 'บ้านฝั่งเหนือ', 481, 20, 180, cloth=0x2F4F6B, top=0xE9DFC8, hat='cone')
    npc('shaman', 'หมอผีดำ', 'ผู้สอนอาคมสายดำ', -136, 326, 180, cloth=0x1B1420, top=0x2A1B33, robe=True, hair=0xD8D4CC, prop='staff')
    npc('herder', 'ควาญบุญมี', 'หัวหน้าหมู่บ้านเลี้ยงช้าง', *PX(-1048, -1352), -90, cloth=0x3D5F88)
    npc('port', 'เจ้าสัวเฮง', 'พ่อค้าท่าสำเภา', *PX(ex_-48, 1728), 90, y=.6, cloth=0x7B3F61)
    for id_, nm_, ti_, x_, z_, yw_, y_ in masters.build(F, B, ground, lambda x, z: 1.2): npc(id_, nm_, ti_, *PX(x_, z_), yw_, y=y_)      # อาจารย์ 8 คน
    for id_, nm_, ti_, x_, z_, yw_, y_ in sita_: npc(id_, nm_, ti_, *PX(x_, z_), yw_, y=y_)
    q = PX(*monkeyden.C); res(q[0]-24, q[1]-22, q[0]+24, q[1]+24); q = PX(*monkeyden.MAN); res(q[0]-5, q[1]-4, q[0]+10, q[1]+3)          # จองที่ให้รังโจรลิง ตัวรังสร้างท้ายสุด ของอื่นในแมพจะได้อยู่ที่เดิม
    DATA['camps'].append(dict(kind='monkey', name='รังโจรลิง', pos=(monkeyden.C[0], monkeyden.C[1]-6), n=5, r=22)); DATA['bosses'].append(('boss_monkey', monkeyden.C[0], monkeyden.C[1]+4, 34))
    DATA['herd'] = (-1080, -1330); cx_ = min(next(x_ for x_ in range(420, 700, 2) if is_water(x_, z_)) for z_ in range(1590, 1640, 6)) - 42; DATA['cartSpot'] = (cx_, 1612); print('  port cart', cx_, ex_)
    for _ in range(22): rnd.random()          # keeps later random placements where they were
    def folk(kind, px, py, yaw, cloth=0x8C2F2A, top=None, y=None, dz=0, dy=0, **kw): K.person(at('NPCs', px, py, yaw, y).at(0, dy, dz), 'Villager', folk=kind, cloth=cloth, top=top, **kw)
    for kind, x_, z_, yw in sfolk_: folk(kind, *PX(x_, z_), yw, 0x5A3A22, 0xD9A441)
    for kind, px, py, yw in (('vendor1', 280, 616, 180), ('vendor2', 301, 616, 180), ('vendor3', 322, 616, 180), ('vendor4', 370, 616, 180), ('vendor1', 396, 616, 180), ('vendor2', 422, 616, 180), ('vendor3', 290.5, 712, 0), ('vendor4', 311.5, 712, 0), ('vendor2', 383, 712, 0)): folk(kind, px, py, yw, 0x2F6B5E, 0xD9A441, dz=1, dy=1.2)
    for kind, px, py, yw in (('farmer', 306, 653, -90), ('china', 308.6, 653, 90), ('cloth', 353, 560, 180), ('dancer', 353, 562.6, 0), ('sweep', 372, 652, 40), ('sweep', 440, 527, 180), ('novice', 532, 688, 200), ('novice', 534, 420, 90), ('boxer', 600, 528, -90), ('doctor', 602.6, 528, 90)): folk(kind, px, py, yw, 0x3D5F88, None if kind != 'novice' else 0xD9801F)
    for i, (x_, y_, yw) in enumerate(((334, 443, 180), (356, 443, 180), (485, 126, 0), (506, 126, 0), (118, 512, 90), (118, 529, 90), (640, 512, -90), (640, 529, -90))): K.person(at('NPCs', x_, y_, yw), 'Guard', cloth=0x7E1F1A, top=0xB3261E, hat='wide', hatc=0x7E1F1A, prop='spear', folk='g%d' % (16, 13, 15, 14)[i//2])
    # ---- mounts, carriages ----
    def mount(kind, px, py, yaw):
        px, py = shift(px, py, 9 if kind[:3] == 'Ele' else 6); b = at('Mounts', px, py, yaw); m = K.horse(b, rnd.choice([0x6E3D25, 0x4A2C1E, 0xB98A5A, 0xE4DBCB])) if kind == 'Horse' else K.horse(b, war=True) if kind == 'WarHorse' else animals.build(b, kind); m.o.tag('Mount').attr(Kind=kind)
        if kind[:8] == 'Elephant': DATA['elephants'].append((b.p[0], b.p[2]))
        if 'Horse' in kind: q = b.at(0, 0, -8); q.box(-3, -1, 0, .7, 4.5, .7, 0x5A3A22, 'Wood'); q.box(3, -1, 0, .7, 4.5, .7, 0x5A3A22, 'Wood'); q.box(0, 2.6, 0, 7, .5, .5, 0x5A3A22, 'Wood')
    for i in range(3): mount('Horse', 278 + i*8, 653, 0)
    for q in ((302, 653, 0), (472, 24, 0)): mount('WarHorse', *q)
    for q in ((480, 24, 0), (20, 536, 90), (742, 536, -90), (140, 1108, 0), (320, 1262, 0), (690, 962, 0), (520, -262, 0), (-228, 1318, 0), (522, 140, 0)): mount('Horse', *q)
    # แบบใหม่จาก animals.py: (x, z เป็นสตัด, หันหน้า) จุดเหล่านี้ตรวจใน Studio แล้วว่าว่าง ไม่ทับถนน น้ำ หรือสิ่งก่อสร้าง
    for kind, x_, z_, yw in (('Horse3', 560, 770, 0), ('Horse4', -90, -450, 0), ('Horse5', 304, -139, 0), ('Horse6', 144, -1270, 0), ('Horse7', -288, 1189, 0), ('Horse8', 40, 790, 0), ('Horse9', -198, 122, 0), ('Horse10', -560, 1020, 0), ('Horse11', -1014, -594, 0), ('Horse12', 30, -420, 0), ('Horse13', -105, 214, 0), ('Horse14', -687, -1013, 0),
        ('Elephant1', 412, -1340, 60), ('Elephant2', 130, 0, 90), ('Elephant3', 140, -449, 180), ('Elephant4', 300, -1640, 120), ('Elephant5', 150, 760, 90), ('Elephant6', 330, -500, 180), ('Elephant7', 380, -1290, 30), ('Elephant8', -1042, -658, -90),
        ('Buffalo1', -900, 300, -60), ('Buffalo2', 860, 320, 60), ('Buffalo3', -996, 558, -90), ('Buffalo4', -1046, -560, -90), ('Buffalo5', 120, 800, 180), ('Buffalo6', 558, -1420, 140), ('Buffalo7', 51, 165, 90), ('Buffalo8', 930, -820, 30)): mount(kind, x_/2 + 384, z_/2 + 640, yw)
    for k_, q in (('Carriage', (320, 716 - 14, -90)), ('Cart', (300, 716 - 14, -90)), ('Carriage', (520, 520, 90)), ('Cart', (478, -258, 180)), ('Cart', (-240, 1322, -140)), ('Carriage', (320, 1240, 90)), ('Cart', (*PX(cx_, 1612), 90))): K.vehicle(at('Vehicles', *shift(q[0], q[1], 9), q[2]), k_)
    print('  moved off houses', moved)
    # ---- herbs ----
    n = 0
    for x_, z_ in PLAN['herbs']:
        if math.dist((x_, z_), (-186, -1816)) < 6: z_ -= 24          # เดิมอยู่กลางถนนเข้าบ้านสีทา
        DATA['herbs'].append((x_, z_)); o = Inst('Model', 'Herb_%d' % n, F['Herbs']).tag('Herb'); b = B(o, x_, ground(x_, z_), z_); r = b.ball(0, .9, 0, 1.2, 0x9BE35A, 'Neon', solid=False, name='Bud'); o.set('PrimaryPart', Raw('<Ref name="@">%s</Ref>' % r.id))
        for a in range(4): b.part(math.sin(a*1.57)*.8, .6, math.cos(a*1.57)*.8, .7, .2, 1.8, 0x3F8A3A, 'LeafyGrass', r=(-25, a*90, 0), solid=False)
        n += 1
    # ---- crocodiles ---- ฝั่งดินว่างริมแม่น้ำนอกเมือง (เงื่อนไขยันต์จระเข้)
    crocs = []
    for px, py in CROC_AT:
        best = None
        for dx in range(-60, 61, 3):
            for dy in range(-60, 61, 3):
                q = (px + dx, py + dy); x_, z_ = W(q)
                if is_water(x_, z_) or ground(x_, z_) > 2.5: continue
                ix, iy = int(q[0]+OX), int(q[1]+OY)
                if occ[iy-4:iy+5, ix-4:ix+5].any(): continue
                if not any(is_water(x_ + 24*math.cos(a), z_ + 24*math.sin(a)) for a in np.arange(0, 6.3, .4)): continue
                if best is None or math.hypot(dx, dy) < best[0]: best = (math.hypot(dx, dy), q)
        if best: crocs.append(W(best[1])); DATA['camps'].append(dict(kind='croc', name='จระเข้ริมแม่น้ำ', pos=W(best[1]), n=3, r=8)); q = best[1]; res(q[0]-9, q[1]-9, q[0]+9, q[1]+9)
    print('crocodile banks', crocs)
    # ---- trees of the plan ----
    n = 0; TR = random.Random(515); lim = int(os.environ.get('TREES', 1900)); T_ = PLAN['trees']; city = [t for t in T_ if INS[int((t[1]-Z0)/C), int((t[0]-X0)/C)]]; rest = [t for t in T_ if t not in city]; TR.shuffle(rest)
    for x_, z_, r_ in city + rest[:max(0, lim - len(city))]:
        px, py = PX(x_, z_); i, j = (int(v) for v in cell(x_, z_))
        if occ[int(py+OY), int(px+OX)] or WATER[j, i] or MTN[j, i] or paddy[j, i] or H[j, i] > 60: continue
        inner = INS[j, i]; kind = TR.choices(['mango', 'palm', 'bamboo', 'banana', 'bodhi', 'golden', 'flame', 'frangipani'], [.34, .16, .02, .2, .04, .08, .08, .08] if inner else [.44, .2, .12, .08, .1, .02, .03, .01])[0]
        K.tree(at('Nature', px, py, TR.uniform(0, 360)), kind, r_/11*TR.uniform(.85, 1.05) if inner else min(1.5, r_/11*TR.uniform(.9, 1.15))); q_ = 4 if inner else 6; occ[int(py+OY)-q_:int(py+OY)+q_+1, int(px+OX)-q_:int(px+OX)+q_+1] = True; n += 1
    LS = [(x_, z_) for x_ in range(-1700, -560, 20) for z_ in range(-2050, -860, 20) if 330 < math.dist((x_, z_), (-1080, -1330)) < 760 and not is_water(x_, z_) and ground(x_, z_) < 9 and not occ[int(PX(x_, z_)[1]+OY)-6:int(PX(x_, z_)[1]+OY)+7, int(PX(x_, z_)[0]+OX)-6:int(PX(x_, z_)[0]+OX)+7].any()]; TR.shuffle(LS); DATA['lost'] = []
    for q in LS:
        near_ = sum(math.dist(q, t[:2]) < 90 for t in T_)
        if near_ > 8 and all(math.dist(q, o) > 260 for o in DATA['lost']) and len(DATA['lost']) < 6: DATA['lost'].append(q)
    print('  lost elephants', DATA['lost'])
    # ---- ghost haunts ----
    OLD_ = [('krasue', *W((-60, 640))), ('krasue', *W((800, 900))), ('krasue', *W((-150, 860))), ('krahang', *W((-180, 420))), ('krahang', *W((930, 420))), ('tani', *W((-40, 960))), ('tani', *W((880, 700))), ('tani', *W((600, 40))), ('pret', *W((880, 330))), ('pret', *W((-90, 390))), ('takian', *W((560, -90))), ('takian', *W((-60, 1090)))]
    # จุดที่ผีสุ่มเกิดได้: ดินแห้งโล่งนอกเมือง ห่างหมู่บ้าน น้ำ คนให้เควส และลานบอส   far = ไกลเมือง (เปรตยักษ์)
    dc_, dv_, dw_ = edt(~I) * C, edt(~arr(VILL)) * C, edt(~WATER) * C; SP_ = [(x_, z_) for x_ in range(int(X0) + 260, int(X0 + NX*C) - 259, 24) for z_ in range(int(Z0) + 260, int(Z0 + NZ*C) - 259, 24)]; random.Random(77).shuffle(SP_); DATA['ghosts'] = []
    keep_ = [(n_[3], n_[5]) for n_ in DATA['npcs']] + [b_[1:3] for b_ in DATA['bosses']]
    for x_, z_ in SP_:
        i, j = (int(v) for v in cell(x_, z_)); px, py = PX(x_, z_); iy, ix = int(py+OY), int(px+OX)
        if dc_[j, i] < 150 or dv_[j, i] < 60 or dw_[j, i] < 44 or MTN[j, i] or paddy[j, i] or H[j-3:j+4, i-3:i+4].max() - H[j-3:j+4, i-3:i+4].min() > 5 or occ[max(0, iy-7):iy+8, max(0, ix-7):ix+8].any(): continue
        if any(math.dist((x_, z_), q) < 130 for q in keep_) or any(math.dist((x_, z_), g_[:2]) < 90 for g_ in DATA['ghosts']): continue
        DATA['ghosts'].append((x_, z_, 1 if dc_[j, i] > 800 and dv_[j, i] > 130 else 0))
    print('  ghost ground', len(DATA['ghosts']), 'far', sum(g_[2] for g_ in DATA['ghosts']))
    for k_, x_, z_ in OLD_:      # กอกล้วยและต้นตะเคียนผูกผ้า เป็นฉากอย่างเดียว
        if k_ == 'tani':
            for i in range(5): a = i*1.26; b = B(F['Nature'], x_ + math.cos(a)*12, ground(x_ + math.cos(a)*12, z_ + math.sin(a)*12), z_ + math.sin(a)*12); K.tree(b, 'banana', 1.3)
        if k_ == 'takian': b = B(F['Nature'], x_ + 10, ground(x_ + 10, z_), z_); K.tree(b, 'bodhi', 1.2); b.box(0, 5, -4.6*.6, 5.6, 1.4, 5.2, 0xD94A6A, 'Fabric', solid=False, name='TakianCloth')
    # ---- map data ----
    sp = W((350, 706)); DATA['spawn'] = sp
    DATA['labels'] = [(t, *W(q)) for t, q in (('พระราชวังหลวง', (362, 310)), ('วัดพระศรีสรรเพชญ์', (577, 340)), ('วัดมหาธาตุ', (541, 660)), ('ตลาดกลางเมือง', (365, 664)), ('ป้อมเพชร', (420, 1060)), ('หมู่บ้านญี่ปุ่น', (95, 1110)), ('หมู่บ้านฮอลันดา', (255, 1230)), ('หมู่บ้านโปรตุเกส', (455, 1285)), ('โบสถ์โปรตุเกส', (712, 1040)), ('สวนญี่ปุ่น', (50, 108)), ('เพนียดช้าง', (610, -30)), ('บ้านฝั่งเหนือ', (440, 10)), ('ถ้ำลพบุรี', (460, -400)), ('ถ้ำบางสะพาน', (-370, 1395)), ('ถ้ำนาคา', (930, 1345)), ('ผาเสือดำ', (735, -290)), ('ทัพหลวงพม่า', (-420, 650)), ('โบราณสถานร้าง', (870, 255)), ('ป่าช้า', (-125, 335)), ('ค่ายพม่า', (-262, 700)), ('ค่ายขเมร', (938, 60)), ('ค่ายลาว', (610, -240)), ('บ้านสีทา', PX(*sita.C)), ('หมู่บ้านเลี้ยงช้าง', PX(-1080, -1330)), ('วัดร้างกลางป่า', PX(-1470, -1800)), ('ด่านทหาร', PX(925, 930)), ('ท่าสำเภา', PX(500, 1700)), ('แพข้ามฟาก', PX(380, 1160)), ('แม่น้ำลพบุรี', (300, 75)), ('แม่น้ำเจ้าพระยา', (75, 800)), ('แม่น้ำป่าสัก', (690, 800)))]
    for r, c_ in ((PALACE, 'palace'), (WAT, 'temple'), (MAHATHAT, 'temple'), (PLAZA, 'plaza')): a, b_ = W(r[:2]), W(r[2:]); DATA['rects'].append((c_, a[0], a[1], b_[0]-a[0], b_[1]-a[1]))
    for y_, a, b_, w in ROAD_H: DATA['lines'].append((*W((a, y_)), *W((b_, y_)), w*2))
    for x_, a, b_, w in ROAD_V: DATA['lines'].append((*W((x_, a)), *W((x_, b_)), w*2))
    for p in PATHS:
        for a, b_ in zip(p, p[1:]): DATA['lines'].append((*W(a), *W(b_), 16))
    for a, b_ in (((495, 112), (495, 28)), ((106, 520), (12, 520)), ((652, 520), (748, 520))): DATA['lines'].append((*W(a), *W(b_), 22))
    # ---- decoration: flowers, lotus, reeds, banners (uses K.rd so nothing above moves) ----
    rd = K.rd
    def dry(px, py, m=2): x_, z_ = W((px, py)); i, j = cell(x_, z_); return dw[int(j), int(i)] > m
    k_ = 0
    for _ in range(9000):                       # bushes and flowers in free corners of the city
        if k_ >= 260: break
        px, py = rd.uniform(125, 650), rd.uniform(140, 1040)
        if not big_in[int(py+OY), int(px+OX)] or not free(px-1.5, py-1.5, px+1.5, py+1.5): continue
        K.bush(at('Nature', px, py, rd.uniform(0, 360)), rd.uniform(.7, 1.25), rd.choice(K.BLOOM) if rd.random() < .6 else None); k_ += 1
    for p, w_ in LANES:
        for a, b_ in zip(p, p[1:]): DATA['lines'].append((*W(a), *W(b_), w_*2))
    for y_, a, b_, w in ROAD_H[:5]:             # flowering trees along the wide roads
        for x_ in range(int(a) + 40, int(b_) - 20, 48):
            q = (x_, y_ - w/2 - 5)
            if big_in[int(q[1]+OY), int(q[0]+OX)] and dry(*q) and free(q[0]-3, q[1]-3, q[0]+3, q[1]+1): K.tree(at('Nature', *q), rd.choice(('golden', 'frangipani', 'flame')), .72); res(q[0]-4, q[1]-4, q[0]+4, q[1]+2)
    n_ = 0
    for _ in range(6000):                       # lotus along the canal edges, reeds on the river banks
        if n_ >= 120: break
        if rd.random() < .5: y_, a, b_ = rd.choice(CAN_H); q = (rd.uniform(a + 12, b_ - 12), y_ + rd.choice((-1, 1))*rd.uniform(3.2, 4.4))
        else: x_, a, b_ = rd.choice(CAN_V); q = (x_ + rd.choice((-1, 1))*rd.uniform(3.2, 4.4), rd.uniform(a + 12, b_ - 12))
        if not is_water(*W(q)) or any(abs(q[1] - r[0]) < r[3]/2 + 4 for r in ROAD_H) or any(abs(q[0] - r[0]) < r[3]/2 + 4 for r in ROAD_V): continue
        K.lotus(at('Nature', *q, rd.uniform(0, 360), -.45)); n_ += 1
    for c_, rx, ry in (((82, 1092), 20, 10), ((55, 118), 13, 7)):
        for i in range(7): a = rd.uniform(0, 6.28); f = rd.uniform(.4, .9); q = (c_[0] + math.cos(a)*rx*f, c_[1] + math.sin(a)*ry*f); K.lotus(at('Nature', *q, 0, -.45)) if is_water(*W(q)) else None
    n_ = 0
    for _ in range(30000):
        if n_ >= 130: break
        px, py = rd.uniform(-60, 860), rd.uniform(-60, 1300); x_, z_ = W((px, py)); i, j = cell(x_, z_)
        if not 1 <= dw[int(j), int(i)] < 2.2 or CAN[int(j), int(i)] or I[int(j), int(i)] or PATHM[int(j)-4:int(j)+5, int(i)-4:int(i)+5].any(): continue
        K.reeds(at('Nature', px, py)); n_ += 1
    for i, y_ in enumerate(range(622, 690, 16)):        # festival banners on the market road (carts park and turn at 702)
        for sg in (-1, 1): K.tung(at('Props', 345 + sg*10.5, y_, 0 if sg > 0 else 180), (0xB3261E, 0xD9912B, 0x7B3F61)[i % 3])
    pz = B(F['Props'], *W((365, 664))[:1], 0, W((365, 664))[1])
    for x0_, z0_, x1_, z1_ in ((-160, -70, -120, -34), (-120, -34, -160, 6), (24, -70, 66, -66), (66, -66, 108, -70), (24, 66, 66, 60), (66, 60, 108, 66)): K.bunting(pz, x0_, z0_, x1_, z1_)
    for x0_, y0_, x1_, y1_ in LAWNS:                    # palace and temple gardens
        for x_ in np.arange(x0_ + 3, x1_ - 2, 6.5):
            for y_ in (y0_ + 1.5, y1_ - 1.5): K.bush(at('Nature', x_, y_), .75, rd.choice((0xF4F0E6, 0xE8517A, 0xF2B632)) if rd.random() < .5 else None)
        for i in range(2): K.tree(at('Nature', x0_ + (x1_-x0_)*(.3 + .4*i), (y0_+y1_)/2 + rd.uniform(-4, 4)), rd.choice(('frangipani', 'golden', 'frangipani')), rd.uniform(.6, .8))
    for q in ((338, 420), (352, 420), (338, 405), (352, 405), (338, 390), (352, 390), (338, 350), (352, 350)): K.flower_pot(at('Palace', *q)); K.bush(at('Nature', q[0] + (4 if q[0] > 345 else -4), q[1]), .9, 0xF4F0E6)
    # ---- lived-in details (decor.py, own random stream) ----
    P_ = lambda px, py, yaw=0, y=None: at('Props', px, py, yaw, y); rx = D.rx
    for sx, sz in ((-1, -1), (1, -1), (-1, 1), (1, 1)): D.jar(P_(400 + sx*8.6, 645 + sz*8.6), 1.3, lotus=True); D.jar(P_(400 + sx*8.6, 645 + sz*6), .9, lotus=True)
    D.drum(P_(400, 645, 0, 2)); D.bench(P_(396.4, 641, 90, 2)); D.bench(P_(403.6, 641, 90, 2))
    D.shrine(P_(291, 683, 180)); D.bench(P_(306, 698, 0)); D.bench(P_(293, 694, 60)); D.well(P_(325, 684)); D.well(P_(452, 628)); [D.jar(P_(328.6 + (i % 2)*1.6, 681 + i*1.7), .9) for i in range(4)]
    for i, q in enumerate(((272, 640, 90), (272, 632, 90), (372, 667.8, 0), (381, 667.8, 0), (408, 668, 0), (330, 653, 90), (424, 640, 0), (424, 647, 0))): D.mat_goods(P_(*q), i)
    for q in ((338.5, 634), (338.5, 650), (351.5, 650), (351.5, 634), (338.5, 676), (380, 640), (420, 655)): D.planter(P_(*q, 90))
    D.haystack(P_(271, 672)); D.haystack(P_(275.4, 679)); K.crates(P_(448, 712), 0); D.firewood(P_(446, 686)); D.firewood(P_(446, 683))
    bits = (lambda b: D.jar(b, 1), lambda b: D.planter(b), lambda b: D.bench(b), lambda b: D.basket(b, 2.6, 1.4, 0xE98A3A), lambda b: D.coop(b), lambda b: D.mortar(b), lambda b: D.firewood(b), lambda b: D.jar(b, .9, lotus=True)); n_ = 0
    for y_, a, b_, w_ in ROAD_H[:5]:
        for x_ in range(int(a) + 12, int(b_) - 8, 17):
            for sg in (-1, 1):
                q = (x_ + rx.uniform(-4, 4), y_ + sg*(w_/2 + 1.7))
                if PLAZA[0] - 4 < q[0] < PLAZA[2] + 4 and PLAZA[1] - 4 < q[1] < PLAZA[3] + 4 or not big_in[int(q[1]+OY), int(q[0]+OX)] or not dry(*q, 3) or any(LANEM[int(v[1]), int(v[0])] for v in (cell(*W((q[0]+a_, q[1]+c_))) for a_ in (-2, 0, 2) for c_ in (-2, 0, 2))) or any(r[0]-4 < q[0] < r[2]+4 and r[1]-4 < q[1] < r[3]+4 for r in (PALACE, WAT, MAHATHAT)) or any(abs(q[0] - c[0]) < c[3]/2 + 5 and c[1]-4 < q[1] < c[2]+4 for c in ROAD_V) or abs((x_ - a - 22) % 62) < 5 or rx.random() < .3: continue
                rx.choice(bits)(P_(*q, 0 if sg > 0 else 180)); n_ += 1
    k_ = 0
    for _ in range(4000):                       # canal traders moored along the banks
        if k_ >= 18: break
        if rx.random() < .6: y_, a, b_ = rx.choice(CAN_H[:3]); q = (rx.uniform(a + 20, b_ - 20), y_ + rx.choice((-1, 1))*4); yw = 90
        else: x_, a, b_ = rx.choice(CAN_V[:3]); q = (x_ + rx.choice((-1, 1))*4, rx.uniform(a + 20, b_ - 20)); yw = 0
        if not all(is_water(*W((q[0] + dx, q[1] + dy))) for dx, dy in ((0, 0), (3, 0), (-3, 0), (0, 3), (0, -3))) or any(math.dist(q, b__) < 16 for b__ in moored + boats_px) or any(abs(q[1] - r[0]) < r[3]/2 + 12 and r[1] < q[0] < r[2] for r in ROAD_H) or any(abs(q[0] - r[0]) < r[3]/2 + 12 and r[1] < q[1] < r[2] for r in ROAD_V): continue
        D.sampan(P_(*q, yw + 180*(k_ % 2), -.5), k_); moored.append(q); k_ += 1
    print('  street details', n_, 'canal traders', k_)
    if new: import ground as GD; DATA['placed'] = GD.finish(__import__('sys').modules[__name__], F, DATA); print('  ', DATA['placed'])
    meadow(F); st_ = [(o_, o_.getstate()) for o_ in {id(o_): o_ for m_ in (K, D, caves, GR, sites, masters, sita) for o_ in vars(m_).values() if isinstance(o_, random.Random)}.values()]; g_ = random.getstate(); monkeyden.build(F, ground, npc, PX); [o_.setstate(v_) for o_, v_ in st_]; random.setstate(g_); DATA['labels'].append(('รังโจรลิง', *monkeyden.C))
    # ---- road graph and quest targets for the guide ----
    segs = [(W((a, y_)), W((b_, y_))) for y_, a, b_, w in ROAD_H] + [(W((x_, a)), W((x_, b_))) for x_, a, b_, w in ROAD_V]
    for p in PATHS + [q for q, _ in LANES] + [[PX(*q) for q in ((-1150, -1370), (-1165, -1335), (-1135, -1285), (-1085, -1272), (-1030, -1268), (-1010, -1290))]] + [[(140, 1180), (196, 1200)], [(330, 1252), (388, 1254)], [(495, 112), (495, 28)], [(106, 520), (12, 520)], [(652, 520), (772, 520)], [(430, 1024), (420, 1032), (420, 1084)]]: segs += [(W(a), W(b_)) for a, b_ in zip(p, p[1:])]
    segs += [((a[0], a[2]), (b_[0], b_[2])) for a, b_, r in [t for c_ in caves.CAVES for t in c_.tuns]]
    def wet(a, b_): n_ = max(2, int(math.dist(a, b_) / 6)); return any(is_water(a[0] + (b_[0]-a[0])*i/n_, a[1] + (b_[1]-a[1])*i/n_) for i in range(n_ + 1))
    DATA['nodes'], DATA['edges'], joins = graph(segs, wet)
    for d_, a, b_ in joins: print('  road join %.0f studs%s' % (d_ % 1e5, ' CROSSES WATER' if d_ >= 1e5 else ''), [round(v) for v in a + b_])
    print('houses', count, 'outside', k, 'trees', n, 'ores', len(DATA['ores']), 'parts', STATS['parts'])
def meadow(F):
    """รอบบ้านสีทา: หินทองแดง 4 ก้อนสำหรับดาบเล่มแรก และจุดในทุ่งที่ม้าตัวแรกวิ่งไปพัก (DATA['stray'] = x, z, จุดข้างเคียงที่วิ่งไปถึงโดยไม่ชนอะไร)"""
    from scipy.ndimage import binary_dilation, distance_transform_edt
    cx, cz = sita.C; R_, S_ = 400, 4; n = 2*R_//S_; full = np.zeros((n, n), bool); ix = lambda v, o: int(np.clip((v - o + R_)/S_, 0, n - 1))
    for p in GR.LOG:                    # ทุกชิ้นที่วางในแมพและสูงเกินเข่า
        if abs(p[0] - cx) < R_ and abs(p[2] - cz) < R_ and max(p[3], p[5]) < 60 and p[4] + p[1] > 1.2: full[ix(p[2]-p[5], cz):ix(p[2]+p[5], cz)+1, ix(p[0]-p[3], cx):ix(p[0]+p[3], cx)+1] = True
    X, Z = np.meshgrid(cx - R_ + (np.arange(n) + .5)*S_, cz - R_ + (np.arange(n) + .5)*S_); h = np.vectorize(lambda a, b: float(ground(a, b)))(X, Z); wet = np.vectorize(is_water)(X, Z)
    lx, lz = sita.local(X, Z); road = np.zeros_like(full); jj, ii = (np.clip(v.astype(int), 0, m - 1) for v, m in zip(cell(X, Z)[::-1], (NZ, NX))); road = PATHM[jj, ii]
    steep = np.hypot(*np.gradient(h, S_)) > .35; home = (np.abs(lx) < sita.SIDE + 8) & (lz < sita.BACK + 10) & (lz > sita.BANK - 10)
    stop = binary_dilation(wet, iterations=3) | steep | home | full; d = distance_transform_edt(~stop)*S_; gx, gz = sita.world(sita.GATE[0], sita.BACK + 16)
    def clear(a, b, w):
        k = max(2, int(math.dist(a, b)/3)); return all(d[ix(a[1] + (b[1]-a[1])*i/k, cz), ix(a[0] + (b[0]-a[0])*i/k, cx)] >= w for i in range(k + 1))
    # หินทองแดง: กลุ่มเดียวใกล้ประตู ไม่ทับถนน
    dr = distance_transform_edt(~(stop | road))*S_; g = np.hypot(X - gx, Z - gz); ok = (dr >= 17) & (g > 45) & (g < 260); assert ok.any(), 'ไม่มีที่วางหินทองแดง'
    j, i = min(zip(*np.nonzero(ok)), key=lambda q: g[q]); q = (float(X[j, i]), float(Z[j, i])); st = caves.R.getstate(); DATA['vein'] = [round(v, 1) for v in q]
    for a, r_ in ((20, 9.5), (110, 8), (200, 10), (290, 8.5)):
        x, z = q[0] + r_*math.cos(math.radians(a)), q[1] + r_*math.sin(math.radians(a)); y = float(ground(x, z)); caves.ore(F['Ores'], len(DATA['ores']), 'copper', x, y, z); DATA['ores'].append(('copper', round(x, 1), round(z, 1), round(y, 1)))
    caves.R.setstate(st); d[np.hypot(X - q[0], Z - q[1]) < 22] = 0
    # จุดของม้า: โล่งรัศมี 14 ห่างกันพอวิ่ง และต่อถึงกันหมด
    C_ = sorted(((float(d[j, i]), float(X[j, i]), float(Z[j, i])) for j, i in zip(*np.nonzero((d >= 14) & (np.hypot(X - cx, Z - cz) > 150) & (np.hypot(X - gx, Z - gz) > 70) & (np.hypot(X - gx, Z - gz) < 270)))), reverse=True); P_ = []
    for _, x, z in C_:
        if all(math.dist((x, z), p) > 58 for p in P_): P_.append((x, z))
    L_ = [[b for b in range(len(P_)) if b != a and 50 < math.dist(P_[a], P_[b]) < 150 and clear(P_[a], P_[b], 5)] for a in range(len(P_))]
    seen = {}; big = []
    for a in range(len(P_)):
        if a in seen: continue
        q_, g_ = [a], []; seen[a] = 1
        while q_: v = q_.pop(); g_.append(v); [(seen.setdefault(b, 1), q_.append(b)) for b in L_[v] if b not in seen]
        if len(g_) > len(big): big = g_
    big = [a for a in big if len(L_[a]) >= 2]; no = {a: k + 1 for k, a in enumerate(big)}; DATA['stray'] = [(round(P_[a][0], 1), round(P_[a][1], 1), [no[b] for b in L_[a] if b in no]) for a in big]
    print('  copper by the village', DATA['vein'], 'horse spots', len(DATA['stray'])); assert len(DATA['stray']) >= 5
    np.savez(os.path.join(os.environ['MEADOW']), X=X, Z=Z, h=h, stop=stop, full=full, wet=wet, road=road, home=home) if os.environ.get('MEADOW') else None
def water_rects(step=5):
    """Greedy rectangles of water for the minimap."""
    m = np.zeros((NZ//step, NX//step), bool)
    for j in range(m.shape[0]):
        for i in range(m.shape[1]): m[j, i] = WATER[j*step:j*step+step, i*step:i*step+step].mean() > .45
    out = []; u = m.copy()
    for j in range(m.shape[0]):
        i = 0
        while i < m.shape[1]:
            if not u[j, i]: i += 1; continue
            e = i
            while e < m.shape[1] and u[j, e]: e += 1
            f = j + 1
            while f < m.shape[0] and u[f, i:e].all(): f += 1
            u[j:f, i:e] = False; out.append((X0 + i*step*C, Z0 + j*step*C, (e-i)*step*C, (f-j)*step*C)); i = e
    return out
