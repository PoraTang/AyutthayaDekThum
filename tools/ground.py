"""จัดวางสิ่งก่อสร้างพิเศษ เรือใหญ่ และแต่งพื้นดินทั้งเมือง (รันท้ายสุดของ world.build ใช้ตัวสุ่มของตัวเอง)"""
import math, random
import numpy as np
from scipy.ndimage import binary_dilation, gaussian_filter
from rbx import *
import kit as K, decor as D, grand as GR
import boats, houses, temples, cannons
r = random.Random(4177); Q = dict(solid=False, shadow=False); pick = r.choice
GREEN = (0x5F8F38, 0x6A9A3F, 0x5A8836, 0x74A146, 0x7DA94C)
def rects(a, b, y0, y1, w, keep=None):
    """ช่องพื้น (4 stud) ที่มีชิ้นส่วนอยู่ในช่วงสูง y0..y1"""
    g = np.zeros((w.NZ, w.NX), bool)
    for i in range(a, b):
        if keep is not None and not keep[i]: continue
        x, y, z, ex, ey, ez = GR.LOG[i][:6]
        if y+ey < y0 or y-ey > y1: continue
        g[max(0, int((z-ez-w.Z0)/4)):int((z+ez-w.Z0)/4)+1, max(0, int((x-ex-w.X0)/4)):int((x+ex-w.X0)/4)+1] = True
    return g
class Sum:
    def __init__(s, g): s.c = np.pad(np.cumsum(np.cumsum(g.astype(np.int64), 0), 1), ((1, 0), (1, 0)))
    def __call__(s, w, x0, z0, x1, z1): i0, i1 = (int(np.clip((v-w.X0)/4, 0, w.NX)) for v in (x0, x1+4)); j0, j1 = (int(np.clip((v-w.Z0)/4, 0, w.NZ)) for v in (z0, z1+4)); return int(s.c[j1, i1]-s.c[j0, i1]-s.c[j1, i0]+s.c[j0, i0])
def finish(w, F, DATA):
    LOG, REG = GR.LOG, GR.REG; n0 = len(LOG); alive = np.ones(n0, bool)
    for e in REG:
        k = LOG[e['a']:e['b']]
        if k: e['box'] = (min(p[0]-p[3] for p in k), min(p[2]-p[5] for p in k), max(p[0]+p[3] for p in k), max(p[2]+p[5] for p in k))
    REG[:] = [e for e in REG if 'box' in e]; soft = np.ones(n0, bool)
    for e in REG: soft[e['a']:e['b']] = False
    fixed = rects(0, n0, .7, 30, w, soft); keep = np.zeros_like(fixed)
    for x, z in GR.KEEP: keep[int((z-w.Z0)/4)-3:int((z-w.Z0)/4)+4, int((x-w.X0)/4)-3:int((x-w.X0)/4)+4] = True
    road = w.ROADIN | w.PATHM; dry = ~binary_dilation(w.WATER, iterations=2) & (w.H < 1.5) & ~w.MTN; blk = ~dry | binary_dilation(road, iterations=1) | fixed | keep
    for a in (w.PALACE, w.WAT, w.MAHATHAT, w.PLAZA): (x0, z0), (x1, z1) = w.W(a[:2]), w.W(a[2:]); blk[int((z0-w.Z0)/4)-1:int((z1-w.Z0)/4)+2, int((x0-w.X0)/4)-1:int((x1-w.X0)/4)+2] = True
    SR = Sum(road); placed = []; gone = [0, 0]; bare = []
    def remove(box, m=1.5):
        x0, z0, x1, z1 = box
        for e in REG[:]:
            a = e['box']; rr = 1.6 if e['kind'] != 'thai_house' else 0; cx, cz = e['p']
            hit = (x0-m < a[2] and x1+m > a[0] and z0-m < a[3] and z1+m > a[1]) if e['kind'] == 'thai_house' else (x0-3 < cx < x1+3 and z0-3 < cz < z1+3)
            if hit: e['o'].kids[:] = [k for k in e['o'].kids if k not in e['kids']]; alive[e['a']:e['b']] = False; STATS['parts'] -= e['b']-e['a']; REG.remove(e); gone[e['kind'] != 'thai_house'] += 1
    def site(px, py, W_, L_, reach=230, inside=None):
        SB = Sum(blk); X, Z = w.W((px, py)); best = None; H_ = [e['box'] for e in REG if e['kind'] == 'thai_house']
        for dx in range(-reach, reach+1, 8):
            for dz in range(-reach, reach+1, 8):
                x, z = X+dx, Z+dz
                for yaw in (0, 90, 180, 270):
                    a, b = (W_/2+2, L_/2+2) if yaw % 180 == 0 else (L_/2+2, W_/2+2)
                    c = math.hypot(dx, dz)
                    if best and c >= best[0]: continue
                    if SB(w, x-a, z-b, x+a, z+b): continue
                    if inside is not None and w.INS[int((z-w.Z0)/4), int((x-w.X0)/4)] != inside: continue
                    fx, fz = {0: (0, -1), 90: (-1, 0), 180: (0, 1), 270: (1, 0)}[yaw]; u = L_/2; s = [x+fx*(u+4)-4*abs(fz), z+fz*(u+4)-4*abs(fx), x+fx*(u+34)+4*abs(fz), z+fz*(u+34)+4*abs(fx)]
                    if not SR(w, min(s[0], s[2]), min(s[1], s[3]), max(s[0], s[2]), max(s[1], s[3])): c += 90
                    c += 26*sum(x-a < h[2] and x+a > h[0] and z-b < h[3] and z+b > h[1] for h in H_)
                    if best is None or c < best[0]: best = (c, x, z, yaw, (x-a, z-b, x+a, z+b))
        return best
    def land(name, fn, px, py, W_, L_, pad=0xC9B48A, k=1., men=False, off=(0, 0), folder='Outskirts', mat='Ground', inside=None, trees=True):
        fx_ = w.PLAN['fixed'].get(name)          # ตำแหน่งที่วางไว้แล้วในผัง
        if fx_: x, z, yaw = fx_; a, b = (W_/2+2, L_/2+2) if yaw % 180 == 0 else (L_/2+2, W_/2+2); s = (0, x, z, yaw, (x-a, z-b, x+a, z+b))
        else: s = site(px, py, W_, L_, inside=inside)
        if not s: print('  no room for', name); return
        _, x, z, yaw, box = s; remove(box); blk[int((box[1]-w.Z0)/4):int((box[3]-w.Z0)/4)+1, int((box[0]-w.X0)/4):int((box[2]-w.X0)/4)+1] = True; b = B(F[folder], x, 0, z, yaw).model(name); b.o.set('LevelOfDetail', Tok(1))
        if pad is not None:
            for i in range(9): q = r.uniform(-.5, .5); b.box((i % 3-1)*W_/3, -.7, (i//3-1)*L_/3, W_/3+.1, .82+.02*(i % 2), L_/3+.1, shade(pad, r.uniform(.95, 1.05)), mat, shadow=False)
        q = b.at(off[0], .1, off[1]); GR.G.men = men; m = fn(); GR.G.men = False; GR.emit(q, m) if k == 1 else GR.scaled(q, m, k)
        for sx in (-1, 1):
            for sz in (-1, 1):
                c = b.at(sx*(W_/2-3), .1, sz*(L_/2-3), r.uniform(0, 360)); c0 = c.world(0, 0, 0)
                if trees and sz > 0: K.tree(c, pick(('frangipani', 'golden', 'flame')), .75)
                elif trees: K.bush(c, 1.2, pick(K.BLOOM))
        placed.append((name, round(x), round(z), yaw)); bare.append(box) if pad is not None and (mat != 'Grass' or name[:6] == 'Stable') else None; return b
    forts = {(round(p[0]), round(p[2])) for p in LOG if p[8] == 'FortTop' and p[4] > .4 and p[3] > 15}      # บ้านที่ชิดป้อมจนทะลุกันเอาออก
    for e in [e for e in REG if e['kind'] == 'thai_house']:
        x0, z0, x1, z1 = e['box']
        if any(math.hypot(fx-min(max(fx, x0+2), x1-2), fz-min(max(fz, z0+2), z1-2)) < 23 for fx, fz in forts): remove((x0+3, z0+3, x1-3, z1-3), 0); print('  house touching a fort removed', round(x0), round(z0))
    T, C_, O = 'Temples', 'City', 'Outskirts'
    land('HoRakhang', temples.w5, 588, 655, 34, 38, folder=T, inside=True); land('WatRatchaburana', temples.w3, 800, 470, 90, 90, folder=T, inside=False, trees=False); land('MondopPhraPhutthabat', temples.w8, 555, 480, 62, 70, folder=T, inside=True)
    land('HoTrai', temples.w4, 560, 770, 56, 56, folder=T, pad=0x6F8F46, mat='Grass', inside=True); land('WatMai', temples.w2, 400, 860, 50, 104, folder=T, inside=True); land('UbosotSouth', temples.w1, 300, 860, 56, 84, folder=T, inside=True)
    pass
    land('SwordSmithy', houses.h7, 230, 640, 44, 38, folder=C_, inside=True); pass
    land('BigBuddha', temples.w6, -45, 600, 68, 78, inside=False)
    land('WatNorth', temples.w1, 420, 10, 56, 84, inside=False); land('RuinWithHead', temples.w7, 810, 580, 64, 60, 0x8A9A5A, mat='Grass', inside=False)
    for i, (fn, px, py, a, b_) in enumerate(((cannons.c3, 380, 465, 28, 50), (cannons.c2, 395, 1040, 34, 34), (cannons.c1, 470, 1000, 26, 32), (cannons.c6, 540, 1290, 28, 38), (cannons.c5, 500, 960, 28, 30), (cannons.c4, 330, 1010, 22, 26), (cannons.c7, 515, 150, 28, 42))): land('GreatCannon%d' % (i+1), fn, px, py, a, b_, 0xB9A376, folder='Cannons', trees=False)
    # ---- โรงม้านายม้าสองจุด: เรือนไทยในเมือง มุงแฝกนอกเมืองฝั่งเหนือ ----
    import stables; s0 = r.getstate()
    for id_, px, py, ins, f in (('stable', 300, 660, True, C_), ('stable2', 500, 30, False, O)):
        t = stables.SITES[id_]; b = land('Stable_' + id_, t[1], px, py, t[2], t[3], 0x8DB55A, folder=f, mat='Grass', inside=ins)
        if b: stables.fill(b, id_, DATA)
    r.setstate(s0)
    # ---- เรือใหญ่จอดริมฝั่ง ----
    wet = rects(0, n0, -3, 24, w, alive); open_ = w.WATER & ~w.CAN & (w.H <= -4) & ~binary_dilation(wet, iterations=2)
    for x, z in GR.BOATS: open_[max(0, int((z-w.Z0)/4)-9):int((z-w.Z0)/4)+10, max(0, int((x-w.X0)/4)-9):int((x-w.X0)/4)+10] = False
    def berth(px, py, W_, L_, reach=420, deep=None):
        X, Z = w.W((px, py)); best = None; u = np.array([(a*W_/2, b*L_/2) for a in np.linspace(-1, 1, 5) for b in np.linspace(-1, 1, 13)])
        for yaw in range(0, 360, 15):
            c, s = math.cos(math.radians(yaw)), math.sin(math.radians(yaw)); ux, uz = u[:, 0]*c+u[:, 1]*s, -u[:, 0]*s+u[:, 1]*c
            for dx in range(-reach, reach+1, 12):
                for dz in range(-reach, reach+1, 12):
                    d = math.hypot(dx, dz); x, z = X+dx, Z+dz; i, j = int((x-w.X0)/4), int((z-w.Z0)/4)
                    if best and d >= best[0] or not 0 < i < w.NX or not 0 < j < w.NZ or not open_[j, i]: continue
                    d += 3*abs(float(w_dist[j, i])*4-(W_/2+10))
                    if best and d >= best[0]: continue
                    a, b = ((x+ux-w.X0)/4).astype(int), ((z+uz-w.Z0)/4).astype(int)
                    if a.min() < 0 or b.min() < 0 or a.max() >= w.NX or b.max() >= w.NZ or not open_[b, a].all(): continue
                    best = (d, x, z, yaw)
        if best:
            _, x, z, yaw = best; c, s = math.cos(math.radians(yaw)), math.sin(math.radians(yaw))
            for a in np.linspace(-.6, .6, 7):
                for b in np.linspace(-.6, .6, 40): i, j = int((x+a*W_*c+b*L_*s-w.X0)/4), int((z-a*W_*s+b*L_*c-w.Z0)/4); open_[max(0, j-1):j+2, max(0, i-1):i+2] = False
        return best
    w_dist = w.edt(w.WATER)
    def moor(name, fn, px, py, W_, L_, k=1., men=False, y=-2.0, at=None):
        s = at or berth(px, py, W_*k, L_*k)
        if not s: print('  no berth for', name); return
        _, x, z, yaw = s; b = B(F['Props'], x, y, z, yaw).model(name); b.o.set('LevelOfDetail', Tok(1)); GR.G.men = men; m = fn(); GR.G.men = False; GR.emit(b, m) if k == 1 else GR.scaled(b, m, k); placed.append((name, round(x), round(z), yaw))
    for i, (x, z, a) in enumerate(w.PLAN['rafts']):          # เรือนแพริมน้ำตามผัง
        moor('RaftHouse', houses.h4, 0, 0, 44, 36, .86, men=i % 3 == 0, at=(0, x, z, a)); open_[int((z-w.Z0)/4)-6:int((z-w.Z0)/4)+7, int((x-w.X0)/4)-6:int((x-w.X0)/4)+7] = False
    for t in np.linspace(0, 1, 60): x, z = 262+298*t, 1186-66*t; open_[int((z-w.Z0)/4)-6:int((z-w.Z0)/4)+7, int((x-w.X0)/4)-6:int((x-w.X0)/4)+7] = False      # ทางแพข้ามฟาก
    moor('Suphannahong', boats.b5, 330, 95, 24, 86, men=True); moor('AnantaNagaraj', boats.b6, 420, 92, 24, 84, men=True)
    for q in ((85, 420), (300, 1080)): moor('WarBoat', boats.b4, *q, 22, 64, men=True)
    for q in ((590, 1190), (690, 1450)): moor('SiamJunk', boats.b7, *q, 24, 72, 1.3)
    for q in ((640, 1300), (560, 1160)): moor('DutchShip', boats.b8, *q, 26, 84, 1.2)
    for q in ((90, 640), (690, 600), (400, 1110), (700, 300), (180, 130)): moor('RiceBoat', boats.b3, *q, 18, 54, men=True)
    for q in ((80, 480), (690, 480), (560, 100), (110, 850), (640, 850), (520, 1100), (190, 40), (700, 60)): moor('CoveredBoat', boats.b2, *q, 12, 42, men=True)
    for q in ((615, 1478), (660, 1510)): moor('SiamJunk', boats.b7, *q, 24, 72, 1.3)          # ท่าสำเภา
    print('  landmarks', len(placed), 'houses replaced', gone[0], 'trees', gone[1])
    # ================= พื้นดิน =================
    n1 = len(LOG); al = np.concatenate([alive, np.ones(n1-n0, bool)]); busy = rects(0, n1, .3, 5, w, al); H, S = w.H, w.S; NZ, NX = H.shape; nz = w.n2
    droad = w.edt(~road); dwat = w.edt(~w.WATER); dbus = w.edt(~busy); sp = w.W((350, 706))
    near = binary_dilation(w.INS, iterations=30) | w.arr(w.VILL); live = ~w.WATER & ~w.MTN & (H < 14) & near & ~keep
    def cells(mask, n):
        j, i = np.nonzero(mask); k = list(range(len(i))); r.shuffle(k)
        for q in k[:n]: x, z = w.X0+(i[q]+r.random())*4, w.Z0+(j[q]+r.random())*4; yield x, max(0., w.ground(x, z)), z
    N = F['Nature']; gm = Inst('Folder', 'Ground', N)
    def tile(x, z):       # แบ่งเป็นโฟลเดอร์ตามช่วงพื้นที่ โหลดเป็นส่วน ๆ ได้
        return tiles.setdefault((int(x//160), int(z//160)), None) or tiles.__setitem__((int(x//160), int(z//160)), Inst('Model', 'G', gm)) or tiles[(int(x//160), int(z//160))]
    tiles = {}; cnt = {}
    def count(k): cnt[k] = cnt.get(k, 0)+1
    grassy = live & np.isin(S, (2, 19, 14)) & ~road & ~busy
    def tuft(b, h, n, c):       # ใบเรียวเล็ก สีเดียวกับหญ้าของพื้น
        for i in range(n+2): a = r.uniform(0, 360); k = h*r.uniform(.7, 1.1); b.at(r.uniform(-.5, .5)*h*.45, 0, r.uniform(-.5, .5)*h*.45, a).part(0, k*.44, 0, .1, k, .1+.07*h, shade(c, r.uniform(.86, 1.16)), 'SmoothPlastic', r=(r.uniform(4, 30), 0, 0), cls='WedgePart', **Q)
    # หญ้าไล่ระดับ: ใกล้ทางเตี้ย ห่างออกไปสูงขึ้น เป็นหย่อมตามลายเดียวกับพื้น
    dens = np.clip(.25+.35*nz, .04, 1)*np.clip(droad/3, .25, 1); rr = np.random.default_rng(12).random(H.shape)
    for x, y, z in cells(grassy & (S == 14) & (rr < dens*.4), 900): tuft(B(tile(x, z), x, y, z), r.uniform(.5, 1.1), 2, pick((0xB5A565, 0xA39A58, 0x93994F))); count('dry grass')
    for x, y, z in cells(grassy & (S != 14) & (rr < dens*.55), 3000):
        j, i = int((z-w.Z0)/4), int((x-w.X0)/4); h = (.7+.55*min(droad[j, i], 7)/2.2+max(0, nz[j, i])*.7)*r.uniform(.75, 1.2); h = min(h, 1.3+dbus[j, i]*.5, 3.6); tuft(B(tile(x, z), x, y, z), h, 3 if h < 1.6 else 4, pick(GREEN) if h < 2.2 else pick((0x6F9848, 0x7FA653, 0x8BA552))); count('grass')
    for x, y, z in cells(grassy & (dbus > 1) & (nz > -.6), 620):        # ดอกไม้ป่าเป็นกอ
        c = pick(K.BLOOM+(0xF4F0E6, 0xF2C230) if isinstance(K.BLOOM, tuple) else list(K.BLOOM)+[0xF4F0E6, 0xF2C230]); b = B(tile(x, z), x, y, z, r.uniform(0, 360)); b.ball(0, .15, 0, 1.6, pick(GREEN), 'Grass', **Q)
        for i in range(5): a = i*1.257+r.random(); d = r.uniform(.4, 1.5); h = r.uniform(.7, 1.4); b.box(math.cos(a)*d, 0, math.sin(a)*d, .1, h, .1, 0x4E7F33, **Q); b.ball(math.cos(a)*d, h, math.sin(a)*d, r.uniform(.4, .62), c, **Q)
        count('flowers')
    for x, y, z in cells(grassy & (S != 14) & (dbus > 1) & (dbus < 5), 380):          # เฟิน
        b = B(tile(x, z), x, y, z, r.uniform(0, 360)); s = r.uniform(.8, 1.4); c = pick((0x3F7332, 0x4E8A3A, 0x5F9A46))
        for i in range(6): b.at(0, 0, 0, i*60+r.uniform(-9, 9)).part(0, .62*s, -.95*s, .55*s, .12, 2.1*s, shade(c, .9+.05*(i % 3)), 'LeafyGrass', r=(24, 0, 0), **Q)
        count('ferns')
    for x, y, z in cells(live & ~busy & ~road & (dbus > 1), 520):         # หิน
        b = B(tile(x, z), x, y, z, r.uniform(0, 360)); c = pick((0x8F897C, 0x7D776B, 0xA39B8B)); s = r.uniform(.5, 1.5)
        for i in range(r.randint(1, 3)): b.part(i*1.1*s, .16*s, r.uniform(-.7, .7)*s, r.uniform(.8, 1.5)*s, .8*s, r.uniform(.7, 1.3)*s, shade(c, r.uniform(.9, 1.1)), 'Slate', r=(r.uniform(-14, 14), r.uniform(0, 90), r.uniform(-14, 14)), **Q)
        count('rocks')
    for e in [e for e in REG if e['kind'] == 'tree' and abs(e['p'][0]) < 760 and abs(e['p'][1]) < 1500]:       # ใบไม้ร่วงใต้ต้น
        x, z = e['p']; y = w.ground(x, z)
        if y > 12 or w.is_water(x, z): continue
        c = pick(((0xE0A92E, 0xC9782E), (0x9DB04A, 0x7F9A3E), (0xD0602E, 0xE0A92E), (0xF0C4D0, 0xF4F0E6)))
        for i in range(5): a, d = r.uniform(0, 6.28), r.uniform(2, 7); B(tile(x, z), x+math.cos(a)*d, y+.07, z+math.sin(a)*d, r.uniform(0, 360)).part(0, 0, 0, .7, .05, .45, pick(c), 'LeafyGrass', r=(r.uniform(-8, 8), 0, r.uniform(-8, 8)), **Q)
        count('leaves')
    # ขอบทางอิฐ และแผ่นอิฐบนถนน
    def okc(x, z, water=True): j, i = int((z-w.Z0)/4), int((x-w.X0)/4); return w.INS[j, i] and not w.WATER[j, i] and not busy[j, i] and dwat[j, i] > 2
    for hz, L_ in ((True, w.ROAD_H), (False, w.ROAD_V)):
        for v, a, b_, wd in L_:
            for sg in (-1, 1):
                t = a
                while t < b_:
                    p = (t, v+sg*(wd/2+.9)) if hz else (v+sg*(wd/2+.9), t); x, z = w.W(p); t += 2.9
                    if not okc(x, z) or w.ROADIN[int((z-w.Z0)/4), int((x-w.X0)/4)] or w.PLAZA[0] < p[0] < w.PLAZA[2] and w.PLAZA[1] < p[1] < w.PLAZA[3]: continue
                    if r.random() < .12: continue
                    B(tile(x, z), x, 0, z, (0 if hz else 90)+r.uniform(-3, 3)).box(0, -.35, 0, 5.4, .35+r.uniform(.28, .46), 1, shade(pick((0xA8674A, 0xB98A6A, 0x9C5B3C)), r.uniform(.92, 1.1)), 'Brick', **Q); count('curb')
    for x, y, z in cells(w.ROADIN & live & ~busy & (dwat > 2), 210):      # ผืนอิฐเรียงที่ยังดีอยู่ ขอบแหว่ง
        b = B(tile(x, z), x, .02, z, pick((0, 90))+r.uniform(-3, 3)); c = pick((0xA8674A, 0xB07A58, 0x9A5C42)); nx, nz_ = r.randint(3, 5), r.randint(3, 5)
        for i in range(nx):
            for j in range(nz_):
                if (i in (0, nx-1) or j in (0, nz_-1)) and r.random() < .5: continue
                b.part((i-nx/2+.5*(j % 2))*2.1, 0, (j-nz_/2)*1.15, 2, .1, 1.05, shade(c, r.uniform(.86, 1.14)), 'Brick', **Q)
        count('pavers')
    # ทางเดินแผ่นหินจากบันไดบ้าน
    for p, q in GR.PATHS:
        for i in range(3):
            t = i/2; x, z = p[0]+(q[0]-p[0])*t, p[2]+(q[2]-p[2])*t; j, i_ = int((z-w.Z0)/4), int((x-w.X0)/4)
            if w.WATER[j, i_] or w.ROADIN[j, i_] or H[j, i_] > 1.5: continue
            B(tile(x, z), x, w.ground(x, z)+.03, z, r.uniform(-20, 20)).part(0, 0, 0, r.uniform(2, 2.8), .22, r.uniform(1.7, 2.3), shade(0xA59C8A, r.uniform(.9, 1.1)), 'Slate', **Q); count('steps')
    # ตลิ่งไม้ริมคลอง
    hw = w.CANAL_W/2
    for hz, L_, X_ in ((True, w.CAN_H, w.CAN_V), (False, w.CAN_V, w.CAN_H)):
        for v, a, b_ in L_:
            for sg in (-1, 1):
                t = a+4
                while t < b_-4:
                    e = v+sg*(hw+(.4 if sg < 0 else -.4)); p = (t, e) if hz else (e, t); x, z = w.W(p); o = w.W((t, e+sg*3) if hz else (e+sg*3, t)); t += 5
                    j, i = int((o[1]-w.Z0)/4), int((o[0]-w.X0)/4)
                    if not w.INS[j, i] or w.WATER[j, i] or w.ROADIN[j, i] or wet[int((z-w.Z0)/4), int((x-w.X0)/4)]: continue
                    b = B(tile(x, z), x, 0, z, 0 if hz else 90); c = pick((0x6B4A30, 0x7A5638, 0x5E4029)); b.box(0, -3.4, 0, 10.2, 3.2, .5, c, 'WoodPlanks', **Q); b.box(0, -.4, 0, 10.4, .5, 1.1, shade(c, 1.2), 'Wood', **Q)
                    b.cyl(-5, -5, 0, 1, 5.9+r.uniform(-.3, .5), shade(c, .85), 'Wood', **Q); count('banks')
                    if r.random() < .3: tuft(b.at(r.uniform(-4, 4), -2.2, (sg if hz else sg)*-1.0), r.uniform(1.8, 3), 4, 0x7FA653)
    # ================= ลานกลางเมือง =================
    px_, py_ = w.wx/2+384, w.wz/2+640; sq = (px_ > w.PLAZA[0]+4) & (px_ < w.PLAZA[2]-4) & (py_ > w.PLAZA[1]+4) & (py_ < w.PLAZA[3]-4) & ~road & ~w.WATER & ~keep; P = Inst('Model', 'PlazaGarden', F['Props']); pb = lambda px, py, yaw=0: B(P, *(lambda q: (q[0], 0, q[1]))(w.W((px, py))), yaw)
    pfree = lambda x, z, d=1.2: droad[int((z-w.Z0)/4), int((x-w.X0)/4)] > 1.5 and dbus[int((z-w.Z0)/4), int((x-w.X0)/4)] > d and not keep[int((z-w.Z0)/4), int((x-w.X0)/4)]
    def walk(a, b, wd=16):
        (x0, z0), (x1, z1) = w.W(a), w.W(b); L_ = math.hypot(x1-x0, z1-z0); yw = math.degrees(math.atan2(-(z1-z0), x1-x0)); n = int(L_/4); m = int(wd/4)
        for i in range(n):
            for j in range(m):
                q = B(P, x0+(x1-x0)*(i+.5)/n, 0, z0+(z1-z0)*(i+.5)/n, yw).at(0, 0, (j-(m-1)/2)*4); e = j in (0, m-1); q.part(r.uniform(-.1, .1), .05, 0, 3.8, .2, 3.8, shade(0xB98A62 if e else pick((0xCDB58C, 0xC4A87C, 0xD6C29A)), r.uniform(.93, 1.05)), 'Brick' if e else 'Sandstone', r=(0, r.uniform(-1.5, 1.5), 0), **Q); count('plaza')
    walk((352, 690), (352, 612)); walk((360, 664), (384, 650)); walk((416, 645), (458, 645), 12); walk((340, 664), (272, 664), 12); walk((352, 700), (430, 690), 12)
    x, z = w.W((400, 645))
    for i in range(32): a = i*math.pi/16; B(P, x+math.cos(a)*24, 0, z+math.sin(a)*24, -math.degrees(a)).box(0, -.3, 0, 1.2, .8, 4.4, shade(0xB98A62, .95+.05*(i % 3)), 'Brick', **Q)
    for px, py in ((300, 632), (318, 638), (300, 655), (322, 700), (276, 700), (380, 630), (420, 630), (384, 660), (438, 660), (438, 640), (380, 690), (404, 700), (418, 706), (330, 664), (360, 652), (445, 676), (288, 668), (296, 645), (312, 660), (322, 648), (278, 655), (312, 676), (322, 692), (300, 706), (366, 640), (376, 652), (386, 672), (396, 684), (412, 684), (426, 664), (446, 650), (446, 632), (432, 626), (408, 626), (366, 700), (376, 706), (392, 706), (330, 630), (330, 650), (276, 624), (458, 660)):
        x, z = w.W((px, py))
        if not pfree(x, z, 1.5): continue
        b = B(P, x, 0, z, r.uniform(0, 360)); R = r.uniform(3.2, 4.4)      # แปลงดอกไม้ก่ออิฐกลม
        for i in range(10): a = i*.628; b.at(math.cos(a)*R, 0, math.sin(a)*R, -math.degrees(a)).box(0, -.3, 0, 1, 1.3, R*.66, shade(0xA8674A, .92+.06*(i % 3)), 'Brick', shadow=False)
        b.cyl(0, -.2, 0, R*1.9, .9, 0x5A4028, 'Ground', **Q); c, c2 = pick(K.BLOOM), pick(K.BLOOM); k = r.random()
        if k < .45: K.tree(b, pick(('frangipani', 'golden')), .62)
        else: D.jar(b.at(0, .6, 0), 1.3, lotus=True)
        for i in range(16): a, d = r.uniform(0, 6.28), r.uniform(1.6, R-.6); b.ball(math.cos(a)*d, 1, math.sin(a)*d, 1.1, pick((0x4E8A3A, 0x5F9A46)), 'Grass', **Q); b.ball(math.cos(a)*d, 1.6, math.sin(a)*d, .6, c if i % 3 else c2, **Q)
        count('beds')
    for x, y, z in cells(sq & ~busy & (dbus > 1.5) & np.isin(S, (17, 14, 2)), 150):      # หญ้าแทรก ดอกไม้ และหินในลาน
        b = B(P, x, 0, z, r.uniform(0, 360)); k = r.random()
        if k < .55: [tuft(b.at(r.uniform(-1.6, 1.6), 0, r.uniform(-1.6, 1.6)), r.uniform(.6, 1.3), 3, pick(GREEN)) for _ in range(2)]
        elif k < .8: K_ = pick(K.BLOOM); b.ball(0, .1, 0, 1.8, pick(GREEN), 'Grass', **Q); [b.ball(r.uniform(-.9, .9), r.uniform(.8, 1.2), r.uniform(-.9, .9), .5, K_, **Q) for _ in range(5)]
        else: [b.part(i*.9, .15, r.uniform(-.6, .6), r.uniform(.7, 1.3), .6, r.uniform(.6, 1.1), 0x9A9182, 'Slate', r=(0, r.uniform(0, 90), 8), **Q) for i in range(3)]
    for px, py in ((316, 645), (430, 650)):          # ต้นโพธิ์ให้ร่ม มีม้านั่งล้อมโคน
        x, z = w.W((px, py)); b = B(P, x, 0, z); 
        if not pfree(x, z, 2): continue
        K.tree(b, 'bodhi', .95); [b.at(0, 0, 0, i*45).box(0, -.3, 7, 5.9, 2.1, 1.8, shade(0xA8674A, .94+.06*(i % 2)), 'Brick') for i in range(8)]; [b.at(0, 0, 0, i*45).box(0, 1.8, 7, 6.1, .3, 2.4, 0xC9B48A, 'Sandstone', shadow=False) for i in range(8)]
    for x0, z0, x1, z1 in bare:       # หญ้าของพื้นโลกไม่ให้แทงทะลุลาน (build.py สร้างพื้นหลังจากนี้)
        q = np.s_[int((z0-w.Z0)/4):int((z1-w.Z0)/4)+1, int((x0-w.X0)/4):int((x1-w.X0)/4)+1]; g = S[q]; g[np.isin(g, (2, 19))] = 14
    print('  ground', cnt, 'tiles', len(tiles)); return placed
def check(w):
    """ของใหม่ที่แข็งทับจุดยืนคน/สัตว์ หรือขวางถนน"""
    bad = {}
    for x, z in GR.KEEP:
        for i, (a, y, c, ex, ey, ez, solid, new, nm) in enumerate(GR.LOG):
            if solid and new and abs(a-x) < ex+1.6 and abs(c-z) < ez+1.6 and y-ey < 6 and y+ey > 1.2: bad.setdefault((round(x), round(z)), set()).add((nm, round(a-x, 1), round(y, 1), round(c-z, 1), round(ex, 1), round(ey, 1), round(ez, 1)))
    [print('  hit', k, list(v)[:4]) for k, v in bad.items() if not {'Carriage', 'Cart', 'Walls'} & {q[0] for q in v}]
