"""Layout of old Ayutthaya: terrain masks, heights, caves, buildings. Map pixels (reference picture) -> studs: ((px-384)*2, (py-640)*2)."""
import math, numpy as np
from PIL import Image, ImageDraw
from scipy.ndimage import distance_transform_edt as edt, gaussian_filter
from rbx import *
import kit as K
from kit import rnd
X0, Z0, NX, NZ, C = -2048, -2560, 896, 1216, 4
def W(p): return ((p[0] - 384) * 2.0, (p[1] - 640) * 2.0)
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
ROAD_H = [(520, 100, 660, 13), (662, 122, 640, 9), (808, 178, 610, 8), (948, 268, 552, 8), (352, 462, 512, 8)]   # y, x0, x1, width
ROAD_V = [(495, 112, 962, 10), (345, 437, 962, 10), (430, 735, 1062, 11), (185, 300, 780, 8), (615, 455, 770, 8)]                   # x, y0, y1, width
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
wob = gaussian_filter(np.random.RandomState(5).randn(NZ, NX), 14); wob /= wob.std()
ring = (~I) & (d_out < 35 + wob * 2.0)
canal = mask(); dc = ImageDraw.Draw(canal)
for y, a, b in CAN_H: rect(canal, (a, y - CANAL_W/2), (b, y + CANAL_W/2 - 1))
for x, a, b in CAN_V: rect(canal, (x - CANAL_W/2, a), (x + CANAL_W/2 - 1, b))
CAN = arr(canal) & (I | (d_out < 6))
WATER = ring | arr(river) | CAN
# ---- outside roads ----
PATHS = [
    [(12, 520), (-15, 600), (-25, 720), (-18, 900), (22, 1010), (62, 1048)], [(100, 1160), (140, 1180)], [(196, 1200), (250, 1258), (330, 1252)], [(388, 1254), (455, 1262)],
    [(748, 520), (772, 640), (778, 760), (745, 900), (706, 960)], [(495, 28), (488, -60), (470, -200), (460, -330)],
    [(12, 520), (-60, 440), (-120, 350)], [(-25, 720), (-140, 712), (-235, 700)], [(772, 520), (815, 400), (858, 285)], [(858, 285), (905, 170), (935, 80)],
    [(470, -200), (540, -215), (600, -235)], [(22, 1010), (-90, 1110), (-200, 1235), (-250, 1330)], [(488, -20), (560, -25)]]
roads = mask()
for p in PATHS: line(roads, p, 11)
PATHM = arr(roads) & ~I
road_in = mask()
for y, a, b, w in ROAD_H: rect(road_in, (a, y - w/2), (b, y + w/2))
for x, a, b, w in ROAD_V: rect(road_in, (x - w/2, a), (x + w/2, b))
ROADIN = arr(road_in) & INS
bank = (edt(~CAN) < 4) & INS & ~CAN
LOP = W((460, -470)); BANG = W((-430, 1440)); BD = (0.76, -0.65)
VILL = mask()
for c, rx, ry in (((110, 1110), 120, 80), ((262, 1215), 115, 90), ((455, 1290), 95, 75), ((705, 1030), 75, 115), ((60, 100), 90, 70), ((860, 250), 85, 85), ((-125, 330), 70, 65), ((-262, 700), 60, 55), ((938, 60), 60, 55),
                  ((610, -240), 60, 55), ((455, -300), 120, 55), ((-255, 1290), 90, 60), ((600, -25), 80, 55), ((-30, 640), 70, 160), ((800, 640), 70, 170), ((420, 15), 170, 30)): ell(VILL, c, rx, ry)
flat = arr(VILL) | PATHM | I | WATER
rs = np.random.RandomState(9)
n1 = gaussian_filter(rs.randn(NZ, NX), 22); n1 /= n1.std(); n2 = gaussian_filter(rs.randn(NZ, NX), 7); n2 /= n2.std()
df = edt(~flat)
H = np.clip((df - 4) / 45, 0, 1) * (9 + 7 * n1) + np.clip((df - 8)/60, 0, 1) * n2 * 2.2; H = np.maximum(H, 0)
gz, gx = np.mgrid[0:NZ, 0:NX]; wx = X0 + gx * C + 2.0; wz = Z0 + gz * C + 2.0
edge = np.minimum.reduce([gx, NX - 1 - gx, gz, NZ - 1 - gz]).astype(float); dw = edt(~WATER)
H = np.maximum(H, np.clip((62 - edge) / 62, 0, 1)**1.3 * (120 + 26 * n1) * np.clip((dw - 2) / 26, 0, 1))
MTN = np.zeros_like(H, bool)
for (mx, mz), h in ((LOP, 175), (BANG, 185)):
    r = np.hypot(wx - mx, wz - mz) / (305 + 14 * n2); b = h * np.clip(1 - r**2, 0, 1)**.85 + np.where(r < 1, n2 * 5 * np.clip(1 - r, 0, .4) * 2.5, 0); MTN |= r < 1; H = np.maximum(H, np.where(r < 1, b, 0))
H = np.where(WATER, -4 - np.minimum(np.ceil(edt(WATER) * .55), 5) * 4, H); H = np.where(CAN & ~ring, -12, H); H = np.where(PATHM & ~MTN & ~WATER, 0, H)
def ground(x, z):
    i, j = cell(x, z); i, j = int(min(max(i, 0), NX-1)), int(min(max(j, 0), NZ-1)); return float(H[j, i])
def is_water(x, z): i, j = cell(x, z); return bool(WATER[int(j), int(i)])
# ---- surface materials ---- (Grass2 Slate3 Brick5 Sand6 Rock8 Sandstone11 Mud12 Ground14 Cobble17 LeafyGrass19 Limestone21 Pavement22)
S = np.full(H.shape, 2, np.uint8); S[(n2 > .9) & ~I] = 19; S[(n1 + n2*.3 < -1.5) & ~I] = 14
paddy = ((np.abs(gx % 26 - 13) < 12) & (np.abs(gz % 20 - 10) < 9)) & (df > 6) & (H < 7) & (n1 < .2) & ((wx < -760) | (wx > 860)) & (wz > -500) & (wz < 1500)
S[paddy] = 19; S[(dw < 3) & ~WATER & ~I] = 6; S[H > 34] = 8; S[(H > 20) & (n2 > .2)] = 3; S[(H > 60) & (n2 < -.4)] = 2
S[I] = 2; S[INS & (n2 > .5)] = 14; S[bank] = 14; S[ROADIN] = 5; S[PATHM & ~WATER] = 14
def fillrect(r, m): x0, y0 = cell(*W(r[:2])); x1, y1 = cell(*W(r[2:])); S[int(y0):int(y1)+1, int(x0):int(x1)+1] = m
fillrect(PALACE, 21); fillrect(WAT, 11); fillrect(MAHATHAT, 11); fillrect(PLAZA, 14)
for r in (PALACE, WAT, MAHATHAT, PLAZA):
    x0, y0 = cell(*W(r[:2])); x1, y1 = cell(*W(r[2:])); s = np.s_[int(y0):int(y1)+1, int(x0):int(x1)+1]; S[s][ROADIN[s]] = 5
S[WATER] = 12
vj = mask(); ell(vj, (110, 1110), 95, 62); S[arr(vj) & ~WATER & (n2 < .2)] = 19

# ---- caves (3-D carving) ----
def caps(p, a, b, r):
    a, b = np.array(a, float), np.array(b, float); ab = b - a; t = np.clip(((p - a) @ ab) / (ab @ ab), 0, 1); return np.linalg.norm(p - a - t[..., None] * ab, axis=-1) - r
def ells(p, c, r): q = (p - np.array(c, float)) / np.array(r, float); return (np.linalg.norm(q, axis=-1) - 1) * min(r)
lx, lz = LOP
LOP_ROOMS = [((lx, 8, lz + 70), (82, 46, 62)), ((lx - 125, 6, lz - 20), (52, 34, 48)), ((lx + 120, 6, lz - 15), (52, 34, 48)), ((lx, 6, lz - 95), (60, 40, 50))]
LOP_TUN = [((lx, 6, lz + 350), (lx, 6, lz + 90), 17), ((lx, 5, lz + 60), (lx - 125, 5, lz - 20), 14), ((lx, 5, lz + 60), (lx + 120, 5, lz - 15), 14), ((lx, 5, lz + 40), (lx, 5, lz - 95), 14)]
bx, bz = BANG; ux, uz = BD; px_, pz_ = -uz, ux
def BP(f, s): return (bx + ux*f + px_*s, bz + uz*f + pz_*s)
def r3(p, y): return (p[0], y, p[1])
BANG_ROOMS = [(r3(BP(75, 0), 8), (72, 44, 72)), (r3(BP(-10, 115), 6), (52, 34, 52)), (r3(BP(-95, 0), 8), (76, 52, 76)), (r3(BP(-10, -115), 6), (50, 34, 50))]
BANG_TUN = [(r3(BP(360, 0), 6), r3(BP(80, 0), 6), 17), (r3(BP(75, 0), 5), r3(BP(-10, 115), 5), 14), (r3(BP(75, 0), 5), r3(BP(-95, 0), 5), 15), (r3(BP(-95, 0), 5), r3(BP(-10, -115), 5), 14)]
def carve(p):
    d = np.full(p.shape[:-1], 1e9)
    for rooms, tuns in ((LOP_ROOMS, LOP_TUN), (BANG_ROOMS, BANG_TUN)):
        for c, r in rooms: d = np.minimum(d, ells(p, c, r))
        for a, b, r in tuns: d = np.minimum(d, caps(p, a, b, r))
    return d
def chunks():
    out = {}; hi = int(math.ceil(H.max() / 128)) + 1
    for cz in range(NZ // 32):
        for cx in range(NX // 32):
            h = H[cz*32:cz*32+32, cx*32:cx*32+32]; s = S[cz*32:cz*32+32, cx*32:cx*32+32]; w = WATER[cz*32:cz*32+32, cx*32:cx*32+32]
            near = (np.hypot(wx[cz*32+16, cx*32+16] - lx, wz[cz*32+16, cx*32+16] - lz) < 480) or (np.hypot(wx[cz*32+16, cx*32+16] - bx, wz[cz*32+16, cx*32+16] - bz) < 480)
            for cy in range(-1, hi):
                y0 = (cy*128 + np.arange(32) * 4.0)[:, None, None]
                if cy >= 0 and h.max() <= cy*128: continue
                occ = np.clip((h[None] - y0 - 2) / 4, 0, 1);   # surface sits 2 studs above a cell's centre line
                mat = np.where(h[None] - y0 > 8, 8 if near else 14, s[None]).astype(np.uint8); mat = np.where((s[None] == 12) & (h[None] - y0 > 4), 14, mat)
                mat = np.where(near & (h[None] > 20) & (y0 < 0), 14, mat)
                if near:
                    yy = y0 + 2; p = np.stack(np.broadcast_arrays(wx[cz*32:cz*32+32, cx*32:cx*32+32][None], yy, wz[cz*32:cz*32+32, cx*32:cx*32+32][None]), -1)
                    d = carve(p); keep = np.clip(d / 4 + .5, 0, 1); occ = np.where(y0 >= 0, np.minimum(occ, keep), occ); mat = np.where((d < 9) & (y0 >= 0) & (h[None] > 12), 3, mat)
                o = np.round(occ * 255).astype(np.uint8); mat = np.where(o == 0, 0, mat)
                wa = w[None] & (y0 < 0) & (o == 0) & (y0 >= -60); mat = np.where(wa, 1, mat); o = np.where(wa, np.where(y0 == -4, 34, 255), o).astype(np.uint8)
                if y0.min() < -60: deep = np.broadcast_to(y0 < -48, mat.shape); mat = np.where(deep, 0, mat); o = np.where(deep, 0, o).astype(np.uint8)
                if mat.any(): out[(X0//128 + cx, cy, Z0//128 + cz)] = (mat.astype(np.uint8), o)
    return out

# ================= objects =================
DATA = dict(npcs=[], camps=[], ores=[], herbs=[], ghosts=[], targets=[], labels=[], rects=[], lines=[])
def build(root):
    F = {n: Inst('Folder', n, root) for n in ('Walls', 'Palace', 'Temples', 'City', 'Bridges', 'Villages', 'Outskirts', 'Nature', 'Props', 'NPCs', 'Mounts', 'Vehicles', 'Cannons', 'Ores', 'Herbs', 'Caves', 'Labels')}
    occ = np.zeros((2600, 2000), bool)   # 1 px of the picture; offset 640,700
    OX, OY = 660, 700
    def res(x0, y0, x1, y1): occ[int(y0+OY):int(y1+OY)+1, int(x0+OX):int(x1+OX)+1] = True
    def at(folder, px, py, yaw=0, y=None): x, z = W((px, py)); return B(F[folder] if isinstance(folder, str) else folder, x, ground(x, z) if y is None else y, z, yaw)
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
    for cx_, cz_, yw in ((-17.2, 37, 180), (0, 37, 180), (17.2, 37, 180), (43, 14, -90), (-43, 14, 90)): K.cannon(B(F['Cannons'], *fp.world(cx_, 19, cz_), yaw=yw))
    res(365, 1020, 475, 1110)
    for i, (dx, dz) in enumerate(((-60, 175), (0, 210), (70, 190), (140, 150), (-120, 150))): DATA['targets'].append((x + dx, z + dz))
    # ---- bridges over city canals ----
    for ry, a, b, w in ROAD_H:
        for cx_, y0, y1 in CAN_V:
            if a < cx_ < b and y0 - 6 < ry < y1 + 6: K.bridge(at('Bridges', cx_, ry, 90, 0), 26, w*2 - 2, 7, 13, brick=w > 10)
    for rx, a, b, w in ROAD_V:
        for cy_, x0, x1 in CAN_H:
            if a < cy_ < b and x0 < rx < x1: K.bridge(at('Bridges', rx, cy_, 0, 0), 26, w*2 - 2, 7, 13, brick=False)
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
        for k in (0, 1): K.shop(at('City', 280 + i*10.5 + (0 if i < 5 else 0), 616 + k*96, 0 if k else 180), i + k*2)
    for i in range(6): K.shop(at('City', 370 + i*13, 616, 180), i + 1); 
    for i in range(3): K.shop(at('City', 370 + i*13, 712, 0), i + 3)
    sala = at('City', 400, 645).model('Sala'); sala.box(0, -1, 0, 26, 3, 26, 0xB7A98C, 'Sandstone')
    for x_ in (-10, 10):
        for z_ in (-10, 10): sala.box(x_, 2, z_, 1.3, 12, 1.3, 0x7E1F1A, 'Wood')
    K.roof_thai(sala, 14, 24, 30, 11, 0xB8452A, 0x2F6B4A, tiers=2)
    K.forge(at('City', 440, 700, 180)); K.tree(at('Nature', 300, 690), 'bodhi', .9)
    for q in ((275, 650), (275, 676), (330, 676), (358, 640), (425, 676), (455, 650), (455, 676), (330, 640)): K.lamp(at('Props', *q))
    b = at('Labels', 352, 690); b.box(-5, -1, 0, .8, 9, .8, 0x4A2E1A, 'Wood'); b.box(5, -1, 0, .8, 9, .8, 0x4A2E1A, 'Wood'); b.sign(0, 7, 0, 15, 5, 'เกาะเมือง\nกรุงศรีอยุธยา')
    for t, q, yw in (('คลองประตูข้าวเปลือก', (468, 545), 90), ('คลองประตูข้าวเปลือก', (300, 447), 0), ('คลองฉะไกรใหญ่', (560, 447), 0), ('คลองฉะไกรใหญ่', (377, 770), 90), ('คูคลอง', (150, 600), 0), ('คูคลอง', (588, 700), 90)):
        b = at('Labels', *q, yw); b.box(0, -1, 0, .7, 4.4, .6, 0x4A2E1A, 'Wood'); b.sign(0, 4.4, 0, 9.5, 2.2, t)
    # ---- houses inside the walls ----
    count = 0
    for py in range(130, 1050, 5):
        for px in range(112, 664, 5):
            jx, jy = px + rnd.uniform(-1, 1), py; hw, hh = rnd.choice([(7.6, 7.6), (7.6, 7.6), (9.6, 9.6)]); r = (jx - hw, jy - hh, jx + hw, jy + hh)
            if not big_in[int(jy+OY), int(jx+OX)] or not free(*r): continue
            if not all(big_in[int(b_+OY), int(a_+OX)] for a_ in (r[0]-2, r[2]+2) for b_ in (r[1]-2, r[3]+2)): continue
            res(*r)
            if rnd.random() < .1: K.tree(at('Nature', jx, jy), rnd.choice(['mango', 'bodhi', 'palm']), .9); K.tree(at('Nature', jx + 6, jy + 5), 'banana', .8); continue
            K.thai_house(at('City', jx, jy, rnd.choice([0, 90, 180, 270])), big=hw > 9); count += 1
            if rnd.random() < .4: K.tree(at('Nature', jx + rnd.choice([-hw, hw]), jy + hh), rnd.choice(['banana', 'palm', 'mango', 'banana']), rnd.uniform(.7, .95))
    for ry, a, b, w in ROAD_H[:4]:
        for x_ in range(int(a) + 22, int(b) - 10, 62):
            if big_in[int(ry+OY), int(x_+OX)] and all(abs(x_ - c[0]) > 14 for c in CAN_V): K.lamp(at('Props', x_, ry + w/2 + 1.5))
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
    for (x_, y_) in ((476, 545), (300, 590), (580, 620), (385, 800), (250, 640), (420, 455), (540, 735)):
        v = 0 if any(abs(x_ - c[0]) < 2 for c in CAN_V) else 90; K.vehicle(at('Vehicles', x_, y_, v, -2), 'Boat')
    # ---- Japanese quarter ----
    V = 'Villages'
    for x_, y_, yw, bg in ((40, 1140, 90, 0), (80, 1150, 90, 1), (140, 1130, 0, 1), (160, 1085, 0, 0), (120, 1062, 90, 0), (30, 1060, 0, 0), (12, 1100, 0, 0)): K.jp_house(at(V, x_, y_, yw), bg)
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
    K.dutch_house(at(V, 225, 1222, 0), 70, 30, 2); K.dutch_house(at(V, 285, 1215, 90), 62, 26, 2); K.dutch_house(at(V, 275, 1285, 90), 50, 22, 1); K.dutch_house(at(V, 210, 1290, 0), 40, 20, 1)
    for q in ((255, 1192), (262, 1180), (310, 1200), (250, 1270), (300, 1265)): K.crates(at(V, *q), 6)
    K.flag(at(V, 255, 1235), 'dutch', 32); c = at(V, 262, 1202); c.box(0, -1, 0, 3, 22, 3, 0x5A3A22, 'Wood'); c.part(0, 21, -8, 1.4, 1.4, 22, 0x5A3A22, 'Wood', r=(12, 0, 0)); c.box(0, 9, -17, .2, 13, .2, 0x2B2B2B); c.box(0, 5, -17, 4, 4, 4, 0x9A6E3E, 'WoodPlanks')
    for q in ((235, 1262), (270, 1240), (300, 1243), (200, 1212)): K.lamp(at('Props', *q))
    res(170, 1145, 345, 1310)
    # ---- Portuguese quarter ----
    for x_, y_, yw in ((400, 1235, 0), (425, 1300, 90), (465, 1310, 90), (505, 1300, 0), (500, 1250, 90), (405, 1280, 0), (440, 1335, 90), (485, 1340, 90)): K.pt_house(at(V, x_, y_, yw), rnd.choice([24, 28]), 18)
    f = at(V, 455, 1282); f.cyl(0, -1, 0, 12, 3, 0xC9B48A, 'Sandstone'); f.cyl(0, 1.6, 0, 10.4, .5, 0x4F9BC4, 'Glass'); f.cyl(0, 0, 0, 1.8, 7, 0xC9B48A, 'Sandstone'); f.cyl(0, 6.4, 0, 5, .8, 0xF6F1E4, 'Plaster')
    K.forge(at(V, 480, 1277, 90)); K.cannon(at('Cannons', 440, 1244, 0)); K.crates(at(V, 470, 1240), 5); K.flag(at(V, 435, 1262), 'portugal', 28)
    for q in ((420, 1262), (445, 1295), (490, 1262)): K.lamp(at('Props', *q))
    res(385, 1220, 540, 1360)
    ch = at(V, 712, 1040, 0); K.church(ch); K.flag(at(V, 686, 1000), 'portugal', 28)
    for x_, y_, yw in ((672, 1075, 0), (680, 1115, 90), (745, 1095, 0), (720, 1130, 90), (748, 1000, 0), (750, 1045, 0)): K.pt_house(at(V, x_, y_, yw))
    for i in range(6): q = at(V, 736 + (i % 3)*6, 1068 + (i//3)*7); q.box(0, -.5, 0, 2, 3.4, .6, 0x9A968C, 'Slate'); q.box(0, 2, 0, .5, 2.4, .5, 0x9A968C, 'Slate')
    for q in ((700, 985), (724, 985), (690, 1040)): K.lamp(at('Props', *q))
    res(655, 940, 765, 1145)
    # ---- Lopburi mining village, elephant kraal, Bang Saphan ----
    for x_, y_, yw in ((400, -300, 0), (375, -275, 90), (420, -262, 0), (505, -275, 90), (530, -305, 0), (505, -322, 0), (560, -285, 90)): K.thai_house(at('Outskirts', x_, y_, yw), thatch=True)
    K.forge(at('Outskirts', 490, -292, 0)); K.crates(at('Outskirts', 440, -308), 6); res(355, -345, 580, -245); K.campfire(at('Outskirts', 440, -285))
    pr = at('Outskirts', 415, -330); K.prang(pr, .5, 0xA98B6B)
    for x_, y_, yw in ((-300, 1270, 0), (-275, 1250, 90), (-240, 1260, 0), (-215, 1290, 90), (-300, 1310, 90)): K.thai_house(at('Outskirts', x_, y_, yw), thatch=True)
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
            K.palisade(at(R_, q[0] + math.cos(a)*42, q[1] + math.sin(a)*40, math.degrees(math.atan2(math.cos(a), math.sin(a)))), 50)
        DATA['camps'].append(dict(kind=key, name=nm, pos=W(q), n=6, r=44)); res(q[0]-48, q[1]-46, q[0]+48, q[1]+46)
    # ---- outside villages ----
    def scatter(x0, y0, x1, y1, step, p, folder='Outskirts'):
        k = 0
        for py in np.arange(y0, y1, step*.86):
            for px in np.arange(x0, x1, step):
                jx, jy = px + rnd.uniform(-4, 4), py + rnd.uniform(-4, 4); r = (jx-12, jy-10, jx+12, jy+10); xw, zw = W((jx, jy))
                if rnd.random() > p or not free(*r) or ground(xw, zw) > 1.5: continue
                K.thai_house(at(folder, jx, jy, rnd.choice([0, 90, 180, 270])), thatch=rnd.random() < .75); res(*r); k += 1
        return k
    k = scatter(-85, 545, 25, 900, 34, .6) + scatter(735, 540, 860, 890, 34, .6) + scatter(230, -25, 480, 40, 34, .75) + scatter(530, 10, 640, 50, 34, .7)
    # ---- caves ----
    CV = 'Caves'
    def cave(rooms, tuns, kinds, seed):
        for ri, (c_, r) in enumerate(rooms):
            for i in range(12 if ri else 14):
                a = i*2*math.pi/12 + rnd.uniform(-.2, .2); f = rnd.uniform(.74, .92); x_, z_ = c_[0] + math.cos(a)*r[0]*f, c_[2] + math.sin(a)*r[2]*f
                while carve(np.array([x_, 7., z_])) > -5 and f > .3: f -= .05; x_, z_ = c_[0] + math.cos(a)*r[0]*f, c_[2] + math.sin(a)*r[2]*f
                if any(caps(np.array([x_, 5., z_]), a_, b_, rr) < 3 for a_, b_, rr in tuns): continue
                b = B(F[CV], x_, 0, z_, rnd.uniform(0, 360))
                if i % 3 == 0:
                    for j in range(4): b.cyl(0, j*3 - 1, 0, (5 - j*1.15), 3.2, shade(0x6F675D, .9 + j*.05), 'Slate')
                elif i % 3 == 1: DATA['ores'].append((rnd.choices(kinds[0], kinds[1] if ri else kinds[2])[0], x_, z_))
                else: K.rock(b, 1.2)
            for i in range(8):
                a = rnd.uniform(0, 6.28); f = rnd.uniform(.1, .6); x_, z_ = c_[0] + math.cos(a)*r[0]*f, c_[2] + math.sin(a)*r[2]*f; top = c_[1] + r[1]*math.sqrt(1 - f*f)
                b = B(F[CV], x_, top, z_)
                for j in range(3): b.cyl(0, -3*(j+1) + 1, 0, 4 - j*1.3, 3.2, shade(0x6F675D, .9), 'Slate', solid=False)
            for i in range(4):
                a = i*math.pi/2 + .5; b = B(F[CV], c_[0] + math.cos(a)*r[0]*.6, 0, c_[2] + math.sin(a)*r[2]*.6); b.box(0, -.5, 0, .6, 7, .6, 0x4A2E1A, 'Wood'); t = b.ball(0, 7.2, 0, 1.5, 0xFF9A3C, 'Neon', solid=False, shadow=False); Inst('Fire', 'Fire', t, size=3.0, heat=5.0); b.light(t, 0xFFC890, 48, .9, tag='AlwaysLight')
        a_, b_, rr = tuns[0]; dx, dz = b_[0]-a_[0], b_[2]-a_[2]; L = math.hypot(dx, dz); yw = math.degrees(math.atan2(dx, dz))
        for s in range(50, int(L) - 20, 36):
            b = B(F[CV], a_[0] + dx*s/L, 0, a_[2] + dz*s/L, yw)
            for k_ in (-1, 1): b.box(k_*14, -1, 0, 1.6, 17, 1.6, 0x5A3A22, 'Wood')
            b.box(0, 15.4, 0, 31, 1.8, 1.8, 0x5A3A22, 'Wood'); t = b.box(12, 8, 0, 1.2, 1.8, 1.2, 0xFFC36B, 'Neon', solid=False); b.light(t, 0xFFC890, 34, .8, tag='AlwaysLight')
            b.box(0, .02, 18, 5, .25, 36, 0x5A3A22, 'WoodPlanks', solid=False, shadow=False)
    cave(LOP_ROOMS, LOP_TUN, (['copper', 'iron'], [.45, .55], [.8, .2]), 1); cave(BANG_ROOMS, BANG_TUN, (['tin', 'gold'], [.5, .5], [.85, .15]), 2)
    OC = dict(copper=(0xC8743A, 'Metal'), iron=(0x8E8F98, 'Metal'), tin=(0xD5DBE0, 'Foil'), gold=(0xFFC93C, 'Foil'))
    for i, (k_, x_, z_) in enumerate(DATA['ores']):
        o = Inst('Model', 'Ore_%d' % i, F['Ores']).tag('Ore').attr(Ore=k_); b = B(o, x_, 0, z_, rnd.uniform(0, 360)); r = b.part(0, 1.6, 0, 6, 4.6, 5.4, 0x5F584F, 'Slate', r=(8, 0, 6), name='Rock'); o.set('PrimaryPart', Raw('<Ref name="@">%s</Ref>' % r.id))
        c, m = OC[k_]
        for j in range(6): a = j*1.05; b.part(math.cos(a)*2.5, 1.8 + (j % 3)*1.1, math.sin(a)*2.3, 1.5, 1.9, 1.4, c, m, r=(j*31, j*47, j*17), name='Vein', solid=False)
    DATA['camps'].append(dict(kind='cave', name='โจรเฝ้าถ้ำ', pos=(BANG_ROOMS[2][0][0], BANG_ROOMS[2][0][2]), n=5, r=45))
    # ---- NPCs ----
    def npc(id_, name, title, px, py, yaw, y=None, **kw):
        b = at('NPCs', px, py, yaw, y); m = K.person(b, id_, **kw); m.o.tag('NPC').attr(NpcId=id_, DisplayName=name, Title=title); DATA['npcs'].append((id_, name, title, *[round(v, 1) for v in b.p]))
    npc('market', 'ยายจัน', 'แม่ค้าตลาดกลางเมือง', 352, 676, 180, cloth=0x2F6B5E, top=0xD9A441, hair=0x8A857E, sash=0xB5432E)
    npc('smith', 'ช่างเหล็กมั่น', 'ช่างตีอาวุธ', 432, 690, 180, cloth=0x3A2A20, prop='hammer')
    npc('palace', 'ออกญาเสนา', 'ขุนนางวังหลวง', 354, 427, 180, cloth=0x7E1F1A, top=0xF1ECDF, hat='lomphok', sash=K.GOLD)
    npc('monk', 'พระอาจารย์คง', 'ผู้สอนอาคมสายขาว', 520, 668, 90, cloth=0xD9801F, top=0xD9801F, robe=True, hair=None)
    npc('fort', 'ขุนศรปืนไฟ', 'นายป้อมเพชร', 412, 1078, 180, y=19, cloth=0x7E1F1A, top=0x2D3F6B, hat='wide', hatc=0x7E1F1A, prop='spear')
    npc('japan', 'มาซามูเนะ เคน', 'ช่างดาบญี่ปุ่น', 116, 1140, 0, cloth=0x2D3550, top=0x3C4A72, robe=True, hat='topknot', skin=0xE0B088, prop='hammer')
    npc('dutch', 'ฟาน เดอร์ แมร์', 'พ่อค้าฮอลันดา', 248, 1246, 180, cloth=0x2B2B33, top=0x2B2B33, hat='wide', hatc=0x1D1D22, skin=0xEBC3A0, hair=0xB8792E)
    npc('portugal', 'ดูอาร์เต', 'ช่างหล่อปืนโปรตุเกส', 468, 1268, 0, cloth=0x6B3A22, top=0xE9DFC8, hat='wide', hatc=0x7B2F2A, skin=0xE3B791)
    npc('priest', 'บาทหลวงมิเกล', 'โบสถ์โปรตุเกส', 700, 994, 0, cloth=0x1E1B1B, top=0x1E1B1B, robe=True, skin=0xE3B791, sash=0xF1ECDF)
    npc('lopburi', 'ผู้ใหญ่ทอง', 'หัวหน้าเหมืองลพบุรี', 446, -278, 180, cloth=0x4A5A32, hat='cone')
    npc('bang', 'นายพุ่ม', 'คนหาทองบางสะพาน', -254, 1284, 180, cloth=0x5A3A22, hat='cone')
    npc('mahout', 'ครูบาช้าง', 'หมอช้างแห่งเพนียด', 566, -14, 90, cloth=0x7E1F1A, sash=0xF1ECDF, prop='spear')
    npc('north', 'กำนันสิน', 'บ้านฝั่งเหนือ', 482, 12, 180, cloth=0x2F4F6B, top=0xE9DFC8, hat='cone')
    npc('shaman', 'หมอผีดำ', 'ผู้สอนอาคมสายดำ', -136, 326, 180, cloth=0x1B1420, top=0x2A1B33, robe=True, hair=0xD8D4CC, prop='staff')
    for x_, y_, c_, t_ in ((300, 640, 0x8C2F2A, None), (318, 655, 0x2F6B5E, 0xD9A441), (410, 625, 0x3D5F88, None), (385, 690, 0x7B3F61, 0xE9C7B0), (500, 540, 0x8C2F2A, None), (350, 560, 0x5A6B2F, None), (440, 520, 0x2D3F6B, 0xC9793A), (190, 520, 0x7E1F1A, None), (600, 520, 0x2F6B5E, 0xF1ECDF), (430, 860, 0x5A3A22, None), (530, 690, 0xD9801F, 0xD9801F)):
        K.person(at('NPCs', x_, y_ + 6, rnd.uniform(0, 360)), 'Villager', cloth=c_, top=t_, hat='cone' if rnd.random() < .4 and c_ != 0xD9801F else None, robe=c_ == 0xD9801F, hair=None if c_ == 0xD9801F else 0x1E1512)
    for x_, y_, yw in ((334, 443, 180), (356, 443, 180), (485, 126, 0), (506, 126, 0), (118, 512, 90), (118, 529, 90), (640, 512, -90), (640, 529, -90)): K.person(at('NPCs', x_, y_, yw), 'Guard', cloth=0x7E1F1A, top=0xB3261E, hat='wide', hatc=0x7E1F1A, prop='spear')
    # ---- mounts, carriages ----
    def mount(kind, px, py, yaw):
        b = at('Mounts', px, py, yaw); m = K.horse(b, rnd.choice([0x7A4B2B, 0x4A3022, 0xB98A5A, 0xE4DBCB])) if kind == 'Horse' else K.elephant(b); m.o.tag('Mount').attr(Kind=kind)
        if kind == 'Horse': q = b.at(0, 0, -7.5); q.box(-3, -1, 0, .7, 4.5, .7, 0x5A3A22, 'Wood'); q.box(3, -1, 0, .7, 4.5, .7, 0x5A3A22, 'Wood'); q.box(0, 2.6, 0, 7, .5, .5, 0x5A3A22, 'Wood')
    for i in range(3): mount('Horse', 284 + i*8, 664 - 0, 0)
    for q in ((480, 24, 0), (20, 536, 90), (742, 536, -90), (140, 1108, 0), (320, 1262, 0), (690, 962, 0), (520, -262, 0), (-228, 1318, 0), (512, 140, 0)): mount('Horse', *q)
    for q in ((450, 640, 90), (590, -30, 90), (612, -14, 180), (385, 426, 90)): mount('Elephant', *q)
    for k_, q in (('Carriage', (320, 716 - 14, -90)), ('Cart', (300, 716 - 14, -90)), ('Carriage', (520, 520, 90)), ('Cart', (478, -258, 180)), ('Cart', (-240, 1322, -140)), ('Carriage', (320, 1240, 90))): K.vehicle(at('Vehicles', *q), k_)
    # ---- herbs ----
    n = 0
    while n < 34:
        px, py = rnd.uniform(130, 640), rnd.uniform(150, 1000)
        if n > 20: px, py = rnd.choice([(rnd.uniform(-80, 40), rnd.uniform(300, 900)), (rnd.uniform(740, 900), rnd.uniform(200, 900))])
        x_, z_ = W((px, py))
        if occ[int(py+OY), int(px+OX)] or is_water(x_, z_): continue
        o = Inst('Model', 'Herb', F['Herbs']).tag('Herb'); b = B(o, x_, ground(x_, z_), z_); r = b.ball(0, .9, 0, 1.2, 0x9BE35A, 'Neon', solid=False, name='Bud'); o.set('PrimaryPart', Raw('<Ref name="@">%s</Ref>' % r.id))
        for a in range(4): b.part(math.sin(a*1.57)*.8, .6, math.cos(a*1.57)*.8, .7, .2, 1.8, 0x3F8A3A, 'LeafyGrass', r=(-25, a*90, 0), solid=False)
        n += 1
    # ---- wild trees ----
    n = 0
    for _ in range(9000):
        if n >= 620: break
        px, py = rnd.uniform(-600, 1110), rnd.uniform(-600, 1760); x_, z_ = W((px, py)); i, j = cell(x_, z_); i, j = int(i), int(j)
        if occ[int(py+OY), int(px+OX)] or WATER[j, i] or I[j, i] or MTN[j, i] or paddy[j, i] or H[j, i] > 60: continue
        kind = rnd.choices(['mango', 'palm', 'bamboo', 'banana', 'bodhi'], [.42, .24, .12, .12, .1])[0]; K.tree(at('Nature', px, py, rnd.uniform(0, 360)), kind, rnd.uniform(.85, 1.5)); occ[int(py+OY)-7:int(py+OY)+8, int(px+OX)-7:int(px+OX)+8] = True; n += 1
    # ---- ghost haunts ----
    DATA['ghosts'] = [('krasue', *W((-60, 640))), ('krasue', *W((800, 900))), ('krasue', *W((-150, 860))), ('krahang', *W((-180, 420))), ('krahang', *W((930, 420))), ('tani', *W((-40, 960))), ('tani', *W((880, 700))), ('tani', *W((600, 40))), ('pret', *W((880, 330))), ('pret', *W((-90, 390))), ('takian', *W((560, -90))), ('takian', *W((-60, 1090)))]
    for k_, x_, z_ in DATA['ghosts']:
        if k_ == 'tani':
            for i in range(5): a = i*1.26; b = B(F['Nature'], x_ + math.cos(a)*12, ground(x_ + math.cos(a)*12, z_ + math.sin(a)*12), z_ + math.sin(a)*12); K.tree(b, 'banana', 1.3)
        if k_ == 'takian': b = B(F['Nature'], x_ + 10, ground(x_ + 10, z_), z_); K.tree(b, 'bodhi', 1.2); b.box(0, 5, -4.6*.6, 5.6, 1.4, 5.2, 0xD94A6A, 'Fabric', solid=False)
    # ---- map data ----
    sp = W((350, 706)); DATA['spawn'] = sp
    DATA['labels'] = [(t, *W(q)) for t, q in (('พระราชวังหลวง', (362, 310)), ('วัดพระศรีสรรเพชญ์', (577, 340)), ('วัดมหาธาตุ', (541, 660)), ('ตลาดกลางเมือง', (365, 664)), ('ป้อมเพชร', (420, 1060)), ('หมู่บ้านญี่ปุ่น', (95, 1110)), ('หมู่บ้านฮอลันดา', (255, 1230)), ('หมู่บ้านโปรตุเกส', (455, 1285)), ('โบสถ์โปรตุเกส', (712, 1040)), ('สวนญี่ปุ่น', (50, 108)), ('เพนียดช้าง', (610, -30)), ('ถ้ำลพบุรี', (460, -400)), ('ถ้ำบางสะพาน', (-370, 1395)), ('โบราณสถานร้าง', (870, 255)), ('ป่าช้า', (-125, 335)), ('ค่ายพม่า', (-262, 700)), ('ค่ายขเมร', (938, 60)), ('ค่ายลาว', (610, -240)), ('แม่น้ำลพบุรี', (300, 75)), ('แม่น้ำเจ้าพระยา', (75, 800)), ('แม่น้ำป่าสัก', (690, 800)))]
    for r, c_ in ((PALACE, 'palace'), (WAT, 'temple'), (MAHATHAT, 'temple'), (PLAZA, 'plaza')): a, b_ = W(r[:2]), W(r[2:]); DATA['rects'].append((c_, a[0], a[1], b_[0]-a[0], b_[1]-a[1]))
    for y_, a, b_, w in ROAD_H: DATA['lines'].append((*W((a, y_)), *W((b_, y_)), w*2))
    for x_, a, b_, w in ROAD_V: DATA['lines'].append((*W((x_, a)), *W((x_, b_)), w*2))
    for p in PATHS:
        for a, b_ in zip(p, p[1:]): DATA['lines'].append((*W(a), *W(b_), 16))
    for a, b_ in (((495, 112), (495, 28)), ((106, 520), (12, 520)), ((652, 520), (748, 520))): DATA['lines'].append((*W(a), *W(b_), 22))
    print('houses', count, 'outside', k, 'trees', n, 'ores', len(DATA['ores']), 'parts', STATS['parts'])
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
