"""Building kit: everything is made of plain Roblox parts so it can be edited in Studio."""
import math, random
from rbx import *
import decor as D
rx = D.rx            # shapes only: more or fewer calls never move anything
rnd = random.Random(1767)
rd = random.Random(2310)      # decoration only, so adding details never moves the houses
TEAK = [0x7A4A26, 0x6B3F20, 0x855632, 0x5E371D]; THATCH = [0xA8834A, 0x957240, 0xB08E55]; TILE = [0xA8492A, 0x96402A, 0xB4562F]
GOLD = 0xE0A92E; WHITE = 0xEFE6D2; BRICK = 0xA0512F; OLD = 0x8A5A3E; STONE = 0x9A8F7D

def thai_house(b, big=False, thatch=None):
    """Raised teak house: posts, veranda, steep roof with curved lower skirt."""
    b = b.model('ThaiHouse'); thatch = rnd.random() < .45 if thatch is None else thatch
    w, L = (rnd.choice([16, 18]), rnd.choice([26, 30])) if big else (rnd.choice([13, 14, 15]), rnd.choice([18, 20, 22]))
    c = rnd.choice(TEAK); rc = rnd.choice(THATCH if thatch else TILE); rm = 'Sand' if thatch else 'ClayRoofTiles'
    fy = 6; h = 9; rh = w * .72
    b.box(3, fy - 1, 0, w + 7, 1, L + 1, shade(c, .8), 'WoodPlanks')
    for z in (-L/2 + 1, 0, L/2 - 1):
        for x in (-w/2 + .8, w/2 + 5.5): b.box(x, -2, z, 1.2, fy + 1, 1.2, shade(c, .65), 'Wood')
    b.box(0, fy, 0, w, h, L, c, 'WoodPlanks')
    b.box(w/2 + .1, fy, -L*.18, .5, 6.4, 3.6, shade(c, .5), 'Wood', shadow=False)
    for x, z in ((w/2, L*.2), (-w/2, 0)):
        sg = 1 if x > 0 else -1; q = b.box(x, fy + 2.6, z, .5, 3.4, 3, 0x2F2015, 'Wood', shadow=False, name='Window')
        if rd.random() < .7: q.tag('NightWindow')
        for k in (-1, 1): b.box(x + sg*.35, fy + 2.4, z + k*2.3, .25, 3.8, 1.5, shade(c, 1.3), 'WoodPlanks', solid=False, shadow=False)
    if rd.random() < .3:
        q = b.box(w/2 + 5.5, fy + 5.2, -L/2 + 1, 1.1, 1.6, 1.1, 0xFFA544, 'Neon', solid=False, shadow=False); b.light(q, rng=22, br=1.4); b.box(w/2 + 5.5, fy + 5, -L/2 + 1, .3, 3.6, .3, shade(c, .6), 'Wood', solid=False, shadow=False)
    if rd.random() < .55: flower_pot(b.at(w/2 + 4.6, fy, L/2 - 1.6))
    y = fy + h; b.gable(0, y, -L/2 + .3, w, rh, .6, shade(c, 1.15), 'Wood'); b.gable(0, y, L/2 - .3, w, rh, .6, shade(c, 1.15), 'Wood')
    b.slopes(0, y + rh*.16, 0, -.2, w*.42, rh, L + 5, .8, rc, rm)
    b.slopes(0, y - 1.4, 0, w*.36, w*.72, rh*.36, L + 6, .7, shade(rc, .92), rm)
    for z in (-L/2 - 2.4, L/2 + 2.4): b.part(0, y + rh*1.24, z, .5, 2.6, .8, shade(c, .7), 'Wood', r=(18 if z > 0 else -18, 0, 0), solid=False)
    for i in range(6): b.box(w/2 + 7 + i*1.0, fy - 1 - i, -L*.3, 1.2, .5, 4, shade(c, .7), 'Wood')
    b.box(w/2 + 6.3, fy, L*.12, .4, 2.6, L*.72, shade(c, .85), 'WoodPlanks')
    if rnd.random() < .5: D.jar(b.at(w/2 + 9, 0, L*.3), 1.1)
    D.under_house(b, w, L)

BLOOM = [0xE8517A, 0xF2B632, 0xF4F0E6, 0xD9482B, 0xC77DD6]
def flower_pot(b):
    c = rd.choice(BLOOM); b.cyl(0, 0, 0, 1.3, 1.2, 0x9A5636, 'Slate', solid=False, shadow=False); b.ball(0, 1.8, 0, 1.6, 0x4E8A3A, 'Grass', solid=False, shadow=False); b.ball(.35, 2.4, .2, .8, c, solid=False, shadow=False)
def bush(b, s=1.0, flower=None):
    g = rd.choice((0x4D7F35, 0x5B9140, 0x3F7332)); k = dict(solid=False, shadow=False)
    b.ball(0, .7*s, 0, 3.2*s, g, 'Grass', **k); b.ball(1.5*s, .4*s, .6*s, 2.2*s, shade(g, 1.12), 'Grass', **k)
    if flower is not None:
        for i in range(2): a = i*3 + rd.random(); b.ball(math.cos(a)*1.1*s, 1.7*s, math.sin(a)*1.1*s, .7*s, flower, **k)
def lotus(b):
    """Lily pads with a pink lotus; origin at the water surface."""
    k = dict(solid=False, shadow=False)
    for i in range(3): a = i*2.1 + rd.random(); r = rd.uniform(1.4, 2.6); b.cyl(math.cos(a)*r, -.05, math.sin(a)*r, rd.uniform(1.8, 2.8), .12, rd.choice((0x4F8F45, 0x3F7D3C)), 'LeafyGrass', **k)
    c = rd.choice((0xF08FB4, 0xF7C6D9, 0xFAF1F0)); b.pyramid(0, .1, 0, 1.5, 1.5, 1.3, c, 'SmoothPlastic', **k); b.at(0, 0, 0, 45).pyramid(0, .1, 0, 1.7, 1.7, .9, shade(c, .93), 'SmoothPlastic', **k)
def reeds(b):
    for i in range(3): b.part(rd.uniform(-1.6, 1.6), 1.6, rd.uniform(-1.2, 1.2), .25, rd.uniform(4, 6.5), .5, rd.choice((0x7E9A48, 0x94A552)), 'LeafyGrass', r=(rd.uniform(-10, 10), rd.uniform(0, 90), rd.uniform(-10, 10)), solid=False, shadow=False)
def tung(b, c, h=19):
    """Tall hanging festival banner."""
    b = b.model('Tung'); k = dict(solid=False, shadow=False); b.cyl(0, -1, 0, .5, h + 1, 0x5A3A22, 'Wood'); b.box(1.6, h - .6, 0, 3.8, .35, .35, GOLD, **k)
    b.box(2.2, h - 11, 0, 2.2, 10.4, .15, c, 'Fabric', **k)
    for i in range(4): b.box(2.2, h - 10.2 + i*2.5, 0, 2.3, .5, .2, GOLD, 'Fabric', **k)
    b.ball(0, h + .3, 0, .9, GOLD, **k)
def bunting(b, x0, z0, x1, z1, h=13, n=9):
    """String of little flags and paper lanterns between two poles."""
    b = b.model('Bunting'); L = math.hypot(x1-x0, z1-z0); yw = math.degrees(math.atan2(-(z1-z0), x1-x0)); k = dict(solid=False, shadow=False)
    for x, z in ((x0, z0), (x1, z1)): b.cyl(x, -1, z, .5, h + 1.4, 0x5A3A22, 'Wood')
    pts = [(L*i/n, h - 9*(i/n)*(1 - i/n)) for i in range(n + 1)]; q = b.at(x0, 0, z0, yw)
    for i, ((a, ya), (c, yc)) in enumerate(zip(pts, pts[1:])):
        q.part((a + c)/2, (ya + yc)/2, 0, math.hypot(c - a, yc - ya), .12, .12, 0x3A2A20, 'Fabric', r=(0, 0, math.degrees(math.atan2(yc - ya, c - a))), **k)
        if i % 3 == 1: p = q.ball((a + c)/2, (ya + yc)/2 - 1.1, 0, 1.7, 0xFF8A3C, 'Neon', **k); q.light(p, 0xFFA04A, 24, 1.4)
        else: q.part((a + c)/2, (ya + yc)/2 - .8, 0, 1.3, 1.4, .1, (0xC8362C, 0xE0A92E, 0x2F7D6B, 0xF1E6CF)[i % 4], 'Fabric', **k)
def shop(b, good=0, kind=None):
    """Market stall with an awning and goods on the counter (see decor.py)."""
    D.stall(b, good if kind is None else kind, [0xB5432E, 0xD9A441, 0x2F6B5E, 0x7B3F61, 0xC9793A][good % 5], rnd.choice(TEAK))

def roof_thai(b, y, w, L, rh, color, trim, mat='ClayRoofTiles', tiers=3, edge=GOLD, chofa=True):
    """Stacked royal roof: nested gable sections with lower skirts and gilt bargeboards."""
    for t in range(tiers):
        l = L * (1 - .2 * t); yy = y + t * rh * .13; ww = w * (1 - .02 * t); rr = rh
        b.slopes(0, yy + rr*.2, 0, -.2, ww*.36, rr, l, .9, color, mat); b.slopes(0, yy - 1, 0, ww*.31, ww*.6, rr*.42, l + .6, .8, trim if t == 0 else color, mat)
        for sg in (-1, 1):
            z = sg * (l/2 - .7)
            b.gable(0, yy + rr*.2, z, ww*.68, rr*.92, .8, edge, 'SmoothPlastic', shadow=False)
            b.gable(0, yy + rr*.25, z + sg*.3, ww*.42, rr*.6, .6, 0x7E1F1A, 'SmoothPlastic', shadow=False)
            a = math.degrees(math.atan2(rr, ww*.36)); ln = math.hypot(rr, ww*.36)
            for k in (-1, 1): b.part(k*ww*.18, yy + rr*.7 + .5, sg*(l/2 + .1), ln, .9, .7, edge, 'SmoothPlastic', r=(0, 0, -k*a), solid=False, shadow=False)
            if chofa:
                b.part(0, yy + rr*1.2 + 1.8, sg*(l/2 + .5), .5, 4.6, .9, edge, 'SmoothPlastic', r=(sg*16, 0, 0), solid=False)
                for k in (-1, 1): b.part(k*(ww*.6), yy - .6, sg*(l/2 + .3), 1.8, .6, .6, edge, 'SmoothPlastic', r=(0, 0, k*40), solid=False, shadow=False)
        b.box(0, yy + rr*1.2 - .2, 0, .9, .9, l, edge, 'SmoothPlastic', shadow=False)

def hall(b, name, w, L, color, trim, wall=WHITE, base=3, h=16, spire=False, tiers=3, columns=True, wmat='Plaster'):
    """Royal hall / ubosot, front gable towards -Z, walkable open interior."""
    b = b.model(name); y = 0
    for i in range(base):
        g = (base - i) * 3; b.box(0, y - (1 if i == 0 else 0), 0, w + g*2, 1.6 + (1 if i == 0 else 0), L + g*2, shade(WHITE, .9 + .05*i), 'Concrete'); y += 1.6
    st = int(y / .8)
    for sg in (-1, 1):
        for i in range(st): b.box(0, 0, sg*(L/2 + base*3 + (st - i) * 1.1 - .55), 10, .8*(i + 1), 1.2, STONE, 'Slate')
    t = 1.6
    for sg in (-1, 1):
        b.box(sg*(w/2 - t/2), y, 0, t, h, L*.8, wall, wmat)
        for k in (-1, 1): b.box(k*(w/4 + 2), y, sg*L*.4, w/2 - 4, h, t, wall, wmat)
        b.box(0, y + 11, sg*L*.4, 9, h - 11, t, wall, wmat)
        n = max(3, int(L*.8 / 12))
        for i in range(n):
            z = -L*.4 + L*.8*(i + .5)/n
            b.box(sg*(w/2 - t/2 + .1), y + 4, z, t + .5, 7, 3, 0x7E1F1A, 'Wood', shadow=False); b.gable(sg*(w/2 + .1), y + 11, z, .1, .1, .1, GOLD, 'SmoothPlastic') if False else None
            b.box(sg*(w/2 + .15), y + 3.4, z, .5, .6, 4.4, GOLD, 'SmoothPlastic', shadow=False)
        if columns:
            for x in (-w/2 + 1.6, -w/6, w/6, w/2 - 1.6):
                b.box(x, y, sg*(L/2 - 1.6), 1.7, h, 1.7, wall if wall != 0xE8C35A else GOLD, wmat); b.box(x, y + h - 1.6, sg*(L/2 - 1.6), 2.3, 1.6, 2.3, GOLD, 'SmoothPlastic', shadow=False)
    b.box(0, y + h, 0, w + 1, 1, L, 0x7E1F1A, 'Wood'); roof_thai(b, y + h + 1, w + 4, L + 6, w*.62, color, trim, tiers=tiers)
    if spire:
        yy = y + h + w*.62*1.2; s = w*.55
        # cross wing under the spire
        c = b.at(0, 0, 0, 90); roof_thai(c, y + h + 1, w*.8, w + 18, w*.58, color, trim, tiers=2)
        for i in range(6): b.box(0, yy + i*3, 0, s*(1 - i*.14), 3.2, s*(1 - i*.14), GOLD if i % 2 else 0xC98A24, 'SmoothPlastic'); 
        yy += 18
        for i in range(7): b.cyl(0, yy + i*3, 0, max(.5, 5 - i*.7), 3.1, GOLD, 'SmoothPlastic')
        b.ball(0, yy + 21, 0, 1.4, 0xFFE08A, 'Neon')
    return y

def chedi(b, s=1.0, color=0xD8CFBB, niches=True, gold=False, mat='Concrete'):
    """Bell-shaped Ayutthaya chedi."""
    b = b.model('Chedi'); y = -1; c = rgb(GOLD) if gold else rgb(color)
    for i, (w, h) in enumerate(((40, 5), (34, 4), (29, 4))): b.box(0, y, 0, w*s, h*s + (1 if i == 0 else 0), w*s, shade(c, .84 + .05*i), mat); y += h*s + (1 if i == 0 else 0)
    if niches:
        for a in range(4):
            q = b.at(0, y - 4*s, 0, a*90); q.box(0, 0, -14*s, 9*s, 12*s, 9*s, c, mat); q.box(0, 0, -18.6*s, 4.5*s, 8*s, .5, 0x3A2C22, 'Slate', shadow=False)
            q.gable(0, 12*s, -14*s, 11*s, 6*s, 9.5*s, shade(c, .93), mat)
            for i in range(6): q.box(0, -9*s + 1, -(19 + i*1.5)*s, 7*s, (9 - 1.5*i)*s, 1.6*s, shade(c, .85), mat)
    for d in (26, 24.5, 23): b.cyl(0, y, 0, d*s, 2*s, shade(c, .95), mat); y += 2*s
    for d, h in ((22, 1.5), (20.6, 3), (19.4, 3), (18, 3), (16.2, 2.5), (13.6, 1.8), (10, 1.2)): b.cyl(0, y, 0, d*s, h*s, c, mat); y += h*s
    b.box(0, y, 0, 8*s, 3.4*s, 8*s, shade(c, .92), mat); y += 3.4*s
    b.cyl(0, y, 0, 5*s, 2.4*s, c, mat); y += 2.4*s
    for i in range(11): d = 7.4 - i*.6; b.cyl(0, y, 0, d*s, 1.7*s, shade(c, 1.02 if i % 2 else .9), mat); y += 1.7*s
    b.cyl(0, y, 0, 1.0*s, 9*s, c, mat); b.ball(0, y + 9*s, 0, 1.6*s, GOLD, 'SmoothPlastic')

def prang(b, s=1.0, color=0x9C5B3C, ruined=False):
    """Khmer-style corncob tower."""
    b = b.model('Prang'); y = -1; mat = 'Brick'
    for i, (w, h) in enumerate(((56, 6), (47, 6), (38, 6))): b.box(0, y, 0, w*s, h*s, w*s, shade(color, .8 + .07*i), mat); y += h*s
    for a in range(4):
        q = b.at(0, 0, 0, a*90)
        for i in range(12): q.box(0, 0, -(19*s + (12 - i)*1.5*s), 9*s, (i + 1)*1.4*s, 1.6*s, shade(color, .7), mat)
        q.box(0, y, -13*s, 10*s, 15*s, 8*s, color, mat); q.box(0, y, -17.1*s, 5*s, 10*s, .5, 0x2A1D16, 'Slate', shadow=False); q.gable(0, y + 15*s, -13*s, 12*s, 7*s, 8.5*s, shade(color, .9), mat)
    prof = [22, 22.5, 22, 21, 19.6, 17.6, 15, 11.6, 7.4]; n = 5 if ruined else len(prof)
    for i in range(n):
        w = prof[i]; h = 7 if i == 0 else 5.4
        for a, c in ((1, .74), (.86, .9), (.74, 1)): b.box(0, y, 0, w*s*a, h*s*.86, w*s*c, shade(color, .92 + .06*(i % 2)), mat)
        b.box(0, y + h*s*.86, 0, w*s*.97, h*s*.14, w*s*.97, shade(color, .72), mat); y += h*s
    if ruined:
        for i in range(5): b.box((i % 3 - 1)*5*s, y, (i % 2*2 - 1)*4*s, 6*s, (2 + i % 3*2)*s, 6*s, shade(color, .85), mat, r=(0, i*20, 0))
    else:
        b.cyl(0, y, 0, 4*s, 4*s, color, mat); b.cyl(0, y + 4*s, 0, .8*s, 7*s, GOLD, 'Metal')

def buddha(b, s=1.0):
    b = b.model('Buddha'); g = GOLD; m = 'SmoothPlastic'
    b.box(0, -1, 0, 22*s, 5*s, 16*s, 0x8E3B25, 'Brick'); b.box(0, 5*s - 1, 0, 19*s, 2*s, 13*s, g, m)
    y = 7*s - 1
    b.part(0, y + 1.7*s, -1*s, 16*s, 3.4*s, 8*s, g, m); b.part(-7.6*s, y + 1.7*s, -1*s, 3.4*s, 3.4*s, 3.4*s, g, m, shape=0); b.part(7.6*s, y + 1.7*s, -1*s, 3.4*s, 3.4*s, 3.4*s, g, m, shape=0)
    b.cyl(0, y + 3*s, 1*s, 7.6*s, 4*s, g, m); b.box(0, y + 6*s, 1*s, 8.8*s, 4.4*s, 4.6*s, g, m)
    for k in (-1, 1):
        b.ball(k*4.6*s, y + 9.4*s, 1*s, 3*s, g, m); b.part(k*5.6*s, y + 6.4*s, .6*s, 1.9*s, 6.4*s, 1.9*s, g, m, r=(0, 0, k*12)); b.part(k*4*s, y + 3.8*s, -2.4*s, 5.6*s, 1.6*s, 1.8*s, g, m, r=(0, k*28, 0))
    b.cyl(0, y + 10*s, 1*s, 2.8*s, 1.8*s, g, m); b.ball(0, y + 13.4*s, .8*s, 5*s, g, m)
    for k in (-1, 1): b.box(k*2.5*s, y + 11.2*s, .9*s, .5*s, 3.6*s, 1*s, g, m)
    b.ball(0, y + 15.8*s, 1*s, 2.4*s, shade(g, .8), m); b.pyramid(0, y + 16.5*s, 1*s, 1.2*s, 1.2*s, 2.6*s, 0xFFE08A, m)

def sema_wall(b, L, h, t, color, mat, gap=7, cap=True, tooth=True):
    """Wall section along local X with leaf-shaped merlons on the outer (-Z) edge."""
    b.box(0, -3, 0, L + .6, h + 3, t, color, mat)
    if cap: b.box(0, h, 0, L + .6, .8, t + 1.4, shade(color, .85), mat)
    if tooth:
        n = max(1, int(L / gap))
        for i in range(n): b.box(-L/2 + L*(i + .5)/n, h + .8, -t/2 + .8, gap*.56, 3.6, 1.5, shade(color, 1.08), mat, shadow=False)

def fort(b, r=17, h=28, color=BRICK, roof=True):
    b = b.model('Fort')
    b.box(0, -4, 0, r*2, h + 4, r*2, color, 'Brick'); b.box(0, -4, 0, r*2.84, h + 4, r*1.2, color, 'Brick', r=(0, 45, 0)); b.box(0, -4, 0, r*1.2, h + 4, r*2.84, color, 'Brick', r=(0, 45, 0))
    b.box(0, h, 0, r*2 + 1.6, 1, r*2 + 1.6, shade(color, .8), 'Brick')
    for a in range(4):
        q = b.at(0, h + 1, 0, a*90)
        for i in range(-2, 3): q.box(i*r*.42, 0, -r, r*.25, 3.8, 1.6, shade(color, 1.08), 'Brick', shadow=False)
        q.box(0, -h*.45, -r - .1, 1.4, 5, .6, 0x2A1D16, 'Slate', shadow=False)
    if roof:
        for x in (-6, 6):
            for z in (-6, 6): b.box(x, h + 1, z, 1, 9, 1, TEAK[1], 'Wood')
        b.pyramid(0, h + 10, 0, 19, 19, 8, 0x8C3F28, 'ClayRoofTiles')

def gate(b, w=26, h=26, depth=16, name='', color=BRICK, water=False):
    """Arched gate; passage runs along local Z."""
    b = b.model('WaterGate' if water else 'CityGate')
    for k in (-1, 1): b.box(k*(w/2 + 5), -4 if not water else -14, 0, 10, h + (4 if not water else 14), depth, color, 'Brick')
    b.box(0, h - 7, 0, w, 7, depth, color, 'Brick'); b.box(0, h, 0, w + 22, 1.2, depth + 2, shade(color, .8), 'Brick')
    for k in (-1, 1):
        b.part(k*(w/2 - 2), h - 9, 0, 5.6, 1.6, depth, color, 'Brick', r=(0, 0, k*-45)); 
        for i in range(-2, 3): b.box(i*(w + 16)/5, h + 1.2, k*(depth/2), 5, 3.4, 1.4, shade(color, 1.08), 'Brick', shadow=False)
    if not water:
        b.pyramid(0, h + 1.2, 0, w*.7, depth, 12, 0x8C3F28, 'ClayRoofTiles'); b.cyl(0, h + 12, 0, 1, 7, GOLD, 'SmoothPlastic')
    if name:
        for k in (-1, 1): b.sign(0, h - 3.4, k*(depth/2 + .5), 18, 4, name, both=True)

def bridge(b, L, w, deck, rise, color=0x7A4A26, brick=False, posts=True):
    """Bridge along local Z. L = flat span, `deck` = height, `rise` = ramp length each side."""
    b = b.model('Bridge'); m = 'Brick' if brick else 'WoodPlanks'; c = BRICK if brick else color
    b.box(0, deck - 1.2, 0, w, 1.2, L, c, m)
    a = math.degrees(math.atan2(deck, rise)); ln = math.hypot(deck, rise)
    for k in (-1, 1):
        b.part(0, deck/2 - .6, k*(L/2 + rise/2), w, 1.2, ln + .6, c, m, r=(k*a, 0, 0))
        for s in (-1, 1):
            b.part(s*(w/2 - .4), deck/2 + 1.6, k*(L/2 + rise/2), .7, 3, ln, shade(c, .8), m, r=(k*a, 0, 0))
    for s in (-1, 1): b.box(s*(w/2 - .4), deck, 0, .7, 3, L, shade(c, .8), m)
    if posts:
        n = max(2, int(L / 34) + 1)
        for i in range(n):
            z = -L/2 + L*i/(n - 1)
            for s in (-1, 1): b.box(s*(w/2 - 2), -22 if L > 60 else -12, z, 3 if L > 60 else 1.6, deck + (20.8 if L > 60 else 10.8), 3 if L > 60 else 1.6, shade(c, .7), m)

def pier(b, L=34, w=10):
    b = b.model('Pier'); c = 0x7A5230
    b.box(0, -.6, -L/2, w, .9, L, c, 'WoodPlanks')
    for i in range(int(L/11) + 1):
        for k in (-1, 1): b.box(k*(w/2 - .6), -12, -i*11 - .8, 1.1, 14.6, 1.1, shade(c, .7), 'Wood')
    b.box(2.5, .3, -L + 4, 3, 3, 3, 0x8A6236, 'WoodPlanks'); b.cyl(-2.6, .3, -L + 5, 2.4, 3, 0x6E4A2A, 'Wood')

def lamp(b, h=9, lit=True):
    b = b.model('Lantern'); b.box(0, -1, 0, .7, h + 1, .7, 0x4A2E1A, 'Wood'); b.box(.9, h - .6, 0, 2.4, .5, .5, 0x4A2E1A, 'Wood', shadow=False)
    p = b.box(1.7, h - 3, 0, 1.4, 2.1, 1.4, 0xFFA544, 'Neon', solid=False, shadow=False)
    for y_ in (h - 3.2, h - .9): b.box(1.7, y_, 0, 1.8, .3, 1.8, 0x7E1F1A, 'Wood', solid=False, shadow=False)
    if lit: b.light(p)

def flag(b, kind, h=26):
    b = b.model('Flag_' + kind); b.cyl(0, -1, 0, .7, h + 1, 0x6B4A2C, 'Wood')
    def q(x, y, w, hh, c, z=0, t=.2): b.part(.35 + x, h - 8 + y, z, w, hh, t, c, 'Fabric', solid=False, shadow=False)
    if kind == 'japan': q(6, 4, 12, 8, 0xF7F3EA); b.part(6.35, h - 4, 0, .3, 4.6, 4.6, 0xC02030, 'Fabric', r=(0, 90, 0), shape=2, solid=False)
    elif kind == 'dutch':
        for i, c in enumerate((0x21468B, 0xF7F3EA, 0xD5642A)): q(6, 1.35 + i*2.7, 12, 2.7, c)
    elif kind == 'portugal': q(6, 4, 12, 8, 0xF7F3EA); q(6, 4, 3.6, 4.6, 0x1D3F8F, t=.4); q(6, 4, 1.8, 2.4, 0xF7F3EA, t=.5); q(6, 7, 3, 1, GOLD, t=.4)
    else: q(6, 4, 12, 8, 0xB3261E)

# ---------- foreign quarters ----------
def jp_house(b, big=False):
    b = b.model('JapaneseHouse'); w, L = (24, 34) if big else (18, 22); d = 0x3A2A20; h = 10
    b.box(0, -1, 0, w + 5, 2.6, L + 5, 0x7D756A, 'Slate'); b.box(0, 1.6, 0, w, h, L, 0xF1ECDF, 'Plaster')
    for x in (-w/2, w/2):
        for i in range(5): b.box(x, 1.6, -L/2 + L*i/4, .8, h, .8, d, 'Wood', shadow=False)
        b.box(x, 1.6 + h*.55, 0, .7, .6, L, d, 'Wood', shadow=False)
    for z in (-L/2, L/2):
        for x in (-w/2, -w/6, w/6, w/2): b.box(x, 1.6, z, .8, h, .8, d, 'Wood', shadow=False)
        b.box(0, 1.6, z, w*.3, 7, .5, 0xE9DDBB, 'Fabric', shadow=False)
    y = 1.6 + h; r = 0x3F454C
    b.slopes(0, y - 1.5, 0, w*.3, w*.72, 4, L + 8, .9, r, 'CeramicTiles'); b.slopes(0, y + 2, 0, -.2, w*.36, 6.4, L + 4, .9, r, 'CeramicTiles')
    for z in (-L/2 + .5, L/2 - .5): b.gable(0, y, z, w*.8, 8, .6, 0xF1ECDF, 'Plaster')
    b.box(0, y + 8.2, 0, 1.4, 1.2, L + 5, shade(r, .8), 'CeramicTiles')
def torii(b, s=1.0):
    b = b.model('Torii'); c = 0xC23B22
    for k in (-1, 1): b.cyl(k*8*s, -1, 0, 1.8*s, 18*s + 1, c, 'Wood'); b.cyl(k*8*s, -.5, 0, 2.8*s, 2*s, 0x2B2B2B, 'Slate')
    b.box(0, 13*s, 0, 19*s, 1.4*s, 1.2*s, c, 'Wood'); b.box(0, 17.4*s, 0, 23*s, 1.6*s, 1.9*s, c, 'Wood'); b.box(0, 19*s, 0, 25*s, .9*s, 2.4*s, 0x2B2B2B, 'Wood')
def stone_lantern(b):
    b = b.model('StoneLantern'); c = 0x8D8D86; b.box(0, -1, 0, 3, 2, 3, c, 'Slate'); b.cyl(0, 1, 0, 1.3, 4, c, 'Slate'); p = b.box(0, 5, 0, 2, 1.8, 2, 0xFFD28A, 'Neon', solid=False); b.pyramid(0, 6.8, 0, 4, 4, 2, c, 'Slate'); b.light(p, rng=18)
def jp_pagoda(b):
    b = b.model('Pavilion'); b.box(0, -1, 0, 24, 3, 24, 0x7D756A, 'Slate'); y = 2
    for i, w in enumerate((16, 12.5, 9)):
        b.box(0, y, 0, w, 8, w, 0xB23A26 if i % 2 else 0xF1ECDF, 'Plaster'); b.pyramid(0, y + 7.6, 0, w + 10, w + 10, 5, 0x3F454C, 'CeramicTiles'); y += 10
    b.cyl(0, y + 2, 0, .8, 8, GOLD, 'Metal')
def dutch_house(b, L=54, w=26, storeys=2):
    """Brick trading house with stepped gables."""
    b = b.model('DutchHouse'); c = 0x9E3F2C; h = 11*storeys; rh = w*.72
    b.box(0, -1, 0, w + 2, 2.5, L + 2, 0x6F665C, 'Slate'); b.box(0, 1.5, 0, w, h, L, c, 'Brick')
    b.slopes(0, 1.5 + h, 0, -.2, w*.54, rh, L - 2, 1, 0x4A3A34, 'RoofShingles')
    for z in (-L/2 + .8, L/2 - .8):
        for i in range(6): b.box(0, 1.5 + h + i*(rh + 3)/6, z, w*(1 - i*.165), (rh + 3)/6, 1.8, c, 'Brick'); b.box(0, 1.5 + h + (i + 1)*(rh + 3)/6 - .3, z, w*(1 - i*.165) + .5, .5, 2.2, 0xEDE6D8, 'Concrete', shadow=False)
        s = -1 if z < 0 else 1
        b.box(0, 1.5, z + s*.7, 6, 9, .8, 0x2E5A44, 'Wood'); b.box(0, 10.5, z + s*.7, 7.4, 1, 1, 0xEDE6D8, 'Concrete')
        for st in range(storeys):
            for x in (-w*.32, w*.32): b.box(x, 5 + st*11, z + s*.7, 3.4, 5, .6, 0xEDE6D8, 'Wood', shadow=False); b.box(x, 5.4 + st*11, z + s*.8, 2.6, 4.2, .6, 0x33424E, 'Glass', shadow=False)
    n = int(L / 11)
    for k in (-1, 1):
        for st in range(storeys):
            for i in range(n):
                z = -L/2 + L*(i + .5)/n; b.box(k*w/2, 5 + st*11, z, .7, 5, 3.6, 0xEDE6D8, 'Wood', shadow=False); b.box(k*(w/2 + .1), 5.4 + st*11, z, .7, 4.2, 2.8, 0x33424E, 'Glass', shadow=False)
    b.box(w*.25, 1.5 + h + rh*.4, L*.2, 3, rh*.8, 3, c, 'Brick')
def crates(b, n=5):
    b = b.model('Crates')
    for i in range(n):
        x, z = rnd.uniform(-6, 6), rnd.uniform(-6, 6); s = rnd.choice([2.6, 3.2, 4])
        if i % 3 == 2: b.cyl(x, -.2, z, 3, 4, 0x6E4526, 'Wood'); b.cyl(x, 1, z, 3.2, .5, 0x3B3B3B, 'Metal', shadow=False)
        else: b.box(x, -.2, z, s, s, s, 0x9A6E3E, 'WoodPlanks', r=(0, rnd.uniform(0, 60), 0))
def pt_house(b, L=24, w=18):
    """Whitewashed house with blue trim and terracotta roof."""
    b = b.model('PortugueseHouse'); bl = 0x2E62A8; h = 11
    b.box(0, -1, 0, w + 1, 3, L + 1, 0xC9B48A, 'Sandstone'); b.box(0, 2, 0, w, h, L, 0xF6F1E4, 'Plaster'); b.box(0, 2, 0, w + .3, 1.6, L + .3, bl, 'CeramicTiles', shadow=False)
    b.slopes(0, 1.6 + h, 0, -.2, w*.62, w*.36, L + 3, 1, 0xC8622F, 'ClayRoofTiles')
    for z in (-L/2 + .4, L/2 - .4): b.gable(0, 2 + h, z, w, w*.3, .8, 0xF6F1E4, 'Plaster')
    for k in (-1, 1):
        b.box(0, 2, k*L/2, 4, 7, .7, bl, 'Wood', shadow=False); b.cyl(0, 9, k*L/2, .1, .1, bl) if False else None
        for z in (-L*.28, L*.28): b.box(k*w/2, 5.5, z, .6, 4.4, 3.2, bl, 'Wood', shadow=False)
        b.box(k*(w/2 + 2), -.5, L*.1, 2.6, 2, 2.6, 0xB5613A, 'Slate'); b.ball(k*(w/2 + 2), 2.8, L*.1, 3, 0xC4456A, 'Grass', shadow=False)
def church(b):
    b = b.model('Church'); c = 0xF3EAD6; b.box(0, -1, 0, 42, 3.4, 76, 0xBFA97E, 'Sandstone'); b.box(0, 2.4, 6, 32, 24, 60, c, 'Plaster')
    b.slopes(0, 26, 6, -.2, 18, 17, 62, 1.2, 0xC8602C, 'ClayRoofTiles')
    for z in (-23.4, 35.4): b.gable(0, 26.4, z, 32, 15, 1.2, c, 'Plaster')
    for k in (-1, 1):
        for i in range(4): z = -14 + i*13; b.box(k*16, 9, z, 1, 11, 4, 0x3D5F88, 'Glass', shadow=False); b.box(k*17, 2.4, z + 6.5, 3, 17, 2, shade(c, .92), 'Plaster')
    b.box(0, 2.4, -29, 15, 46, 15, c, 'Plaster'); b.box(0, 34, -29, 16.4, 1.4, 16.4, shade(c, .85), 'Sandstone')
    for a in range(4): q = b.at(0, 0, -29, a*90); q.box(0, 37, -7.4, 5, 8, .8, 0x2B211B, 'Slate', shadow=False)
    b.pyramid(0, 48.4, -29, 18, 18, 20, 0xC8602C, 'ClayRoofTiles'); b.box(0, 68, -29, .9, 9, .9, GOLD, 'Metal'); b.box(0, 73, -29, 5, .9, .9, GOLD, 'Metal')
    b.box(0, 2.4, -36.8, 7, 12, .8, 0x5A3420, 'Wood'); b.cyl(0, 0, 0, .1, .1, c) if False else None
    b.part(0, 25, -36.8, .8, 7, 7, 0x3D5F88, 'Glass', r=(0, 90, 0), shape=2, shadow=False)
    for i in range(3): b.box(0, -.4, -39 - i*1.6, 12, 2.6 - i*.9, 1.8, 0xBFA97E, 'Sandstone')

# ---------- nature ----------
TREES = {}           # id of the model -> (kind, frame, size). This simple body only holds the place: tools/trees.py swaps it at the end of the build
def tree(b, kind='mango', s=1.0):
    b = b.model('Tree_' + kind); k = dict(solid=False); TREES[b.o.id] = (kind, b, s)
    if kind == 'palm':
        h = 24*s; pts = [(0, -1), (.5, .3), (1.6, .64), (3.4, 1)]
        for (x0, t0), (x1, t1) in zip(pts, pts[1:]):
            y0, y1 = max(t0*h, -1), t1*h; ln = math.hypot((x1 - x0)*s, y1 - y0); w = (1.9 - .5*t1)*s; b.part((x0 + x1)/2*s, (y0 + y1)/2, 0, w, ln + .5, w, shade(0x8F7352, 1 - .07*(t1 < .5)), 'Wood', r=(0, 0, -math.degrees(math.atan2((x1 - x0)*s, y1 - y0))))
        top = 3.4*s; o = rx.uniform(0, 50)
        for i in range(6):
            a = o + i*60 + rx.uniform(-10, 10); c = math.radians(a); g = (0x4E7F33, 0x5F9340, 0x6FA24A)[i % 3]; up = rx.uniform(8, 20)
            for d_, y_, ln, w, tilt in ((2.7, .9, 5.6, 1.9, up), (7.0, -.3, 5, 1.5, -38 + up)): b.part(top + math.sin(c)*d_*s, h + y_*s, math.cos(c)*d_*s, w*1.15*s, .22, ln*s, shade(g, 1 if d_ < 4 else .92), 'LeafyGrass', r=(-tilt, a, 0), shadow=i % 2 == 0, **k)
        for i in range(2): a = i*2.6; b.ball(top + math.cos(a)*.9*s, h - .7*s, math.sin(a)*.9*s, 1.2*s, 0x8A6A3A if i else 0x7E9A48, shadow=False, **k)
    elif kind == 'banana':
        b.cyl(0, -1, 0, 1.6*s, 8.6*s, 0x8BA05A, 'Wood', **k)
        for i in range(5):
            a = i*72 + 12; c = math.radians(a); g = (0x5FA038, 0x74B144, 0x4E8F32)[i % 3]
            b.part(math.sin(c)*2.1*s, 8.8*s, math.cos(c)*2.1*s, 2.1*s, .22, 4.4*s, g, 'LeafyGrass', r=(-34 if i % 2 else -18, a, 0), shadow=False, **k); b.part(math.sin(c)*5.4*s, (9.5 if i % 2 else 8.9)*s, math.cos(c)*5.4*s, 1.8*s, .2, 3.6*s, shade(g, .93), 'LeafyGrass', r=(24, a, 0), shadow=False, **k)
        if rx.random() < .5: b.part(1.3*s, 6.6*s, 0, .9*s, 2*s, .9*s, 0xB9C24A, r=(0, 0, 14), shadow=False, **k); b.part(1.7*s, 5.1*s, 0, .7*s, 1*s, .7*s, 0x7A2F4A, r=(0, 0, 14), shadow=False, **k)
    elif kind == 'bamboo':
        for i in range(6): x, z = rnd.uniform(-2, 2), rnd.uniform(-2, 2); b.part(x, 10*s, z, .7, 22*s, .7, 0x7FA045, 'SmoothPlastic', r=(rnd.uniform(-9, 9), 0, rnd.uniform(-9, 9)), shadow=False, **k)
        for i in range(3): b.part(rnd.uniform(-3, 3), 18*s + i*2, rnd.uniform(-3, 3), 9*s, 5*s, 9*s, 0x6E9A3C, 'LeafyGrass', shape=0 if False else None, r=(i*20, i*40, 10), **k)
    elif kind == 'sakura':
        b.cyl(0, -1, 0, 1.6*s, 9*s, 0x54382B, 'Wood')
        for x, y, z, d in ((0, 12, 0, 11), (4.4, 10, 2, 8), (-4, 10.6, -2, 8), (1, 10, -5, 7)): b.ball(x*s, y*s, z*s, d*s, 0xF2A9C4 if d > 7 else 0xF7C3D6, 'Grass', **k)
    elif kind in ('golden', 'flame', 'frangipani'):     # ratchaphruek, hang nok yung, lan thom
        c, g = dict(golden=(0xF6C531, 0x6F9A3C), flame=(0xE2502B, 0x4F8038), frangipani=(0xF7EFE2, 0x5C8A48))[kind]
        b.part(0, 4.4*s, 0, 1.6*s, 11*s, 1.6*s, 0x5F452F, 'Wood', r=(3, 0, -4)); b.part(1.7*s, 8.4*s, .5*s, .9*s, 6*s, .9*s, 0x5F452F, 'Wood', r=(0, 0, -38), shadow=False, **k); b.part(-1.7*s, 8.6*s, -.5*s, .9*s, 6*s, .9*s, 0x5F452F, 'Wood', r=(0, 0, 36), shadow=False, **k)
        crown(b, 0, 11.6*s, 0, 8*s, 6, g, s, leaf=c)
        for i in range(3): a = i*2.1 + rd.random(); b.cyl(math.cos(a)*rd.uniform(2, 5)*s, .02, math.sin(a)*rd.uniform(2, 5)*s, rd.uniform(2, 4)*s, .08, c, 'Grass', shadow=False, **k)
    elif kind == 'pine':
        b.cyl(0, -1, 0, 1.4*s, 9*s, 0x54382B, 'Wood')
        for i, d in enumerate((12, 9, 6)): b.cyl(0, (6 + i*3.4)*s, 0, d*s, 2*s, 0x2F5B34, 'LeafyGrass', **k)
    elif kind == 'dead':
        b.part(0, 8*s, 0, 1.7*s, 18*s, 1.7*s, 0x4C4038, 'Wood', r=(4, 0, 5))
        for i in range(5): b.part(math.cos(i*1.3)*3*s, (10 + i*1.6)*s, math.sin(i*1.3)*3*s, .6*s, 8*s, .6*s, 0x4C4038, 'Wood', r=(math.sin(i*1.3)*50, 0, -math.cos(i*1.3)*50), **k)
    else:
        big = kind == 'bodhi'; h = 14*s if big else 9*s; w = (4.2 if big else 2)*s; bk = 0x6A5140 if big else 0x5F452F
        b.cyl(0, -1, 0, w, h*.62 + 1, bk, 'Wood'); b.part(0, h*.8, 0, w*.8, h*.5, w*.8, bk, 'Wood', r=(4, 20, -5))
        for i in range(3 if big else 1):
            a = i*120 + 30; c = math.radians(a); b.part(math.sin(c)*w*.75, .5*s, math.cos(c)*w*.75, w*.36, 2.4*s, w*.9, shade(bk, .92), 'Wood', r=(38, a, 0), shadow=False)
            b.part(math.sin(c)*w*.95, h*.92, math.cos(c)*w*.95, w*.34, h*.55, w*.34, bk, 'Wood', r=(42, a, 0), shadow=False, **k)
        g = rx.choice((0x4D7A35, 0x58863C, 0x467233)); crown(b, 0, h + (5.4 if big else 3)*s, 0, (16 if big else 10.6)*s, 8 if big else 6, g, s)
        if big:
            for i in range(3): a = i*2.1 + .4; r = rx.uniform(4, 8)*s; ln = rx.uniform(4, 9)*s; b.box(math.cos(a)*r, h + 1*s - ln, math.sin(a)*r, .22, ln, .22, 0x7A6248, 'Wood', shadow=False, **k)
def crown(b, x, y, z, R, n, c, s, leaf=None):
    """Leafy crown: a dark heart and a ring of lighter clumps at different heights."""
    k = dict(solid=False); b.ball(x, y, z, R*1.02, shade(c, .8), 'Grass', **k); o = rx.uniform(0, 6)
    for i in range(n):
        a = o + i*2*math.pi/(n - 1) if i else 0; q = R*rx.uniform(.52, .66) if i else 0; v = R*rx.uniform(-.2, .16) if i else R*.42; d = R*rx.uniform(.58, .76)
        px, py, pz = x + math.cos(a)*q, y + v, z + math.sin(a)*q; b.ball(px, py, pz, d, shade(c, .93 + .22*(v/R + .2) + rx.uniform(-.03, .03)), 'Grass', shadow=i % 2 == 0, **k)
        if leaf:                                    # blossoms sit on the outside of every clump
            for j in range(2): t, u_ = a + rx.uniform(-.8, .8), rx.uniform(.1, .9); b.ball(px + math.cos(t)*math.cos(u_)*d*.44, py + math.sin(u_)*d*.44, pz + math.sin(t)*math.cos(u_)*d*.44, rx.uniform(1.0, 1.7)*s, leaf, 'SmoothPlastic', shadow=False, **k)
def rock(b, s=1.0, c=0x7C756B):
    for i in range(2): b.part(rnd.uniform(-2, 2)*s, 1*s, rnd.uniform(-2, 2)*s, rnd.uniform(3, 6)*s, rnd.uniform(3, 5)*s, rnd.uniform(3, 6)*s, shade(c, rnd.uniform(.85, 1.1)), 'Slate', r=(rnd.uniform(-20, 20), rnd.uniform(0, 90), rnd.uniform(-20, 20)), name='Rock')
def broken_wall(b, L=20, c=OLD):
    b = b.model('Ruin')
    for i in range(int(L/5)): b.box(-L/2 + i*5 + 2.5, -1, 0, 5.1, 1 + rnd.uniform(2, 10), 2.6, shade(c, rnd.uniform(.8, 1.1)), 'Brick')
def broken_columns(b, n=5, gap=9):
    b = b.model('Ruin')
    for i in range(n):
        for k in (-1, 1): h = rnd.uniform(4, 17); b.cyl(k*9, -1, i*gap - n*gap/2, 3, h, shade(OLD, rnd.uniform(.85, 1.1)), 'Brick')
def tent(b, c=0x8A6A44, accent=0xB3261E):
    b = b.model('Tent'); b.slopes(0, 0, 0, -.2, 8, 11, 16, .5, c, 'Fabric'); b.gable(0, 0, 7.6, 15, 10.6, .4, shade(c, .8), 'Fabric'); b.box(0, 10.7, 0, .7, .7, 18, 0x4A2E1A, 'Wood', shadow=False); b.box(0, 0, 0, .1, .1, .1, c) if False else None
    b.cyl(9.5, -1, -8, .5, 15, 0x4A2E1A, 'Wood'); b.part(9.5, 10.4, -6.6, .2, 5, 2.6, accent, 'Fabric', solid=False)
def campfire(b):
    b = b.model('Campfire')
    for i in range(4): b.part(0, .5, 0, .9, .9, 6, 0x4A2E1A, 'Wood', r=(0, i*45, 0))
    p = b.ball(0, 1.6, 0, 2.2, 0xFF8A2A, 'Neon', solid=False, shadow=False); Inst('Fire', 'Fire', p, size=6.0, heat=9.0); b.light(p, 0xFF9A3C, 40, 1.6)
def palisade(b, L):
    b = b.model('Palisade')
    for i in range(int(L/3.4)): b.part(-L/2 + i*3.4 + 1.7, 4.4, 0, 2.6, 11 + (i % 3), 2.6, shade(0x6B4A2C, .9 + (i % 3)*.08), 'Wood', r=(0, i*17, 0))

# ---------- people, animals, vehicles ----------
def person(b, name, cloth=0x8C2F2A, top=None, skin=0xC68E63, hat=None, hatc=0xC9A24A, hair=0x1E1512, robe=False, sash=None, prop=None, folk=None):
    """Static NPC, about 5 studs tall, facing -Z."""
    m = b.model(name); b = m; k = dict(solid=False)
    if folk: m.o.tag('Folk').attr(Folk=folk)      # the client swaps this block figure for a dressed, animated one (src/client/Folk.lua)
    top = skin if top is None else top
    for x in (-.5, .5): b.box(x, 0, 0, .95, 1.1 if not robe else 2, 1, skin if not robe else cloth, **k)
    b.box(0, 1 if not robe else .3, 0, 2.15, 1.3 if not robe else 2, 1.2, cloth, 'Fabric', **k)
    t = b.box(0, 2, 0, 2, 2, 1, top, 'Fabric' if top != skin else 'SmoothPlastic', name='Torso'); m.o.set('PrimaryPart', Raw('<Ref name="@">%s</Ref>' % t.id))
    for x in (-1.5, 1.5): b.box(x, 2, 0, .95, 2, .95, top if robe else skin, **k)
    if sash is not None: b.part(0, 3, -.06, .7, 2.5, 1.12, sash, 'Fabric', r=(0, 0, 32), **k)
    b.ball(0, 4.65, 0, 1.45, skin, **k)
    for x in (-.28, .28): b.box(x, 4.65, -.68, .16, .26, .1, 0x1A1210, **k)
    if hair is not None: b.part(0, 5.0, .12, 1.55, .95, 1.5, hair, shape=0 if False else None, **k)
    if hat == 'cone':
        for i in range(4): b.cyl(0, 5.2 + i*.33, 0, 3.4 - i*.9, .35, hatc, 'Sand', **k)
    elif hat == 'lomphok':
        for i in range(5): b.cyl(0, 5.3 + i*.42, 0, 1.6 - i*.3, .44, 0xF5EFE0 if i else GOLD, **k)
    elif hat == 'wide': b.cyl(0, 5.35, 0, 3.4, .2, hatc, 'Fabric', **k); b.cyl(0, 5.4, 0, 1.7, 1.1, hatc, 'Fabric', **k)
    elif hat == 'topknot': b.ball(0, 5.75, .3, .7, 0x1E1512, **k)
    if prop == 'staff': b.box(1.6, 0, -.8, .3, 7, .3, 0x4A2E1A, 'Wood', **k); b.ball(1.6, 7, -.8, .9, 0x8D3BC9, 'Neon', **k)
    elif prop == 'spear': b.box(1.6, 0, -.8, .28, 9, .28, 0x5A3A22, 'Wood', **k); b.box(1.6, 9, -.8, .5, 1.6, .2, 0xC9CED3, 'Metal', **k)
    elif prop == 'hammer': b.part(1.6, 2.4, -1.4, .3, .3, 2.4, 0x5A3A22, 'Wood', **k); b.box(1.6, 2, -2.5, .9, .9, 1.4, 0x55585C, 'Metal', **k)
    return m

def _limb(m, a, b, w, d, c, over=0., **k):
    """Box running from a to b (local frame); its own +Y points back at a."""
    v = [a[i] - b[i] for i in range(3)]; L = math.sqrt(sum(q*q for q in v)); y = [q / L for q in v]
    x = [y[1], -y[0], 0] if abs(y[0]) > 1e-6 else [1, 0, 0]; n = math.sqrt(sum(q*q for q in x)); x = [q / n for q in x]
    e = [x[1]*y[2] - x[2]*y[1], x[2]*y[0] - x[0]*y[2], x[0]*y[1] - x[1]*y[0]]
    R = tuple(q for i in range(3) for q in (x[i], y[i], e[i]))
    return B(m.o, *m.world(*[(a[i] + b[i]) / 2 for i in range(3)]), R=mm(m.R, R)).part(0, 0, 0, w, L * (1 + over), d, c, **k)
# Horse joints: the same numbers are in src/shared/HorseRig.lua
H_UP, H_LO, H_HIP, H_RISE = 2.2, 2.0, 4.05, .45
def horse(b, c=0x6E3D25, saddle=True, anchored=True, name='Horse', war=False):
    """Block horse, origin at ground, facing -Z, standing. HUp/HLo/HHoof 1..4, HNeck, HTail1..4 are joints; a part named W:X rides on joint X, the rest on Body."""
    m = b.model(name); k = dict(solid=False, anchored=anchored); u = m.at(0, H_RISE, 0)
    if war: c, sock, hoof, hair = 0x3B2A24, 0xD9CDB8, 0x14100E, 0x17110F
    else: sock, hoof, hair = c, shade(c, .38), shade(c, .42)
    RED, NK = 0x9C1F1B, dict(name='W:HNeck', **k); t = dict(shadow=False, **k); NT = dict(shadow=False, **NK)
    r = u.part(0, 4.75, .1, 2.3, 2.3, 5.2, c, name='Body', **k); m.o.set('PrimaryPart', Raw('<Ref name="@">%s</Ref>' % r.id))
    u.part(0, 4.75, -2.05, 2.5, 2.75, 2.1, shade(c, 1.03), r=(8, 0, 0), **k); u.part(0, 4.95, 2.1, 2.5, 2.55, 2.3, shade(c, .98), r=(-8, 0, 0), **k)
    u.part(0, 5.85, -1.3, 1.5, .5, 2.6, c, r=(4, 0, 0), **k); u.part(0, 3.6, .2, 2, .4, 4.2, shade(c, .88), **k)
    # neck and head
    u.part(0, 6, -2.9, 1.6, 2.7, 2.1, c, r=(-34, 0, 0), name='HNeck', **k); u.part(0, 7.3, -3.85, 1.4, 2.2, 1.8, shade(c, 1.03), r=(-30, 0, 0), **NK)
    u.part(0, 8.15, -4.8, 1.35, 1.5, 1.7, c, r=(-28, 0, 0), **NK); u.part(0, 7.65, -5.85, 1.1, 1.12, 1.5, shade(c, 1.03), r=(-28, 0, 0), **NK); u.part(0, 7.2, -6.7, 1.16, 1.1, .75, shade(c, .75), r=(-28, 0, 0), **NK)
    for x in (-1, 1):
        u.part(x*.6, 8.45, -5.15, .2, .36, .36, 0x120D0A, r=(-28, 0, 0), **NT); u.part(x*.66, 8.55, -5.25, .12, .12, .12, 0xFFFFFF, r=(-28, 0, 0), **NT); u.part(x*.3, 7.3, -7.05, .2, .2, .1, 0x1A120D, r=(-28, 0, 0), **NT)
        u.part(x*.42, 9.15, -4.3, .36, .85, .3, c, r=(-10, 0, -x*8), **NK); u.part(x*.42, 9.12, -4.45, .2, .55, .08, shade(c, .6), r=(-10, 0, -x*8), **NT)
        u.part(x*.8, 4.25, -2.2, 1.05, 2.3, 1.5, shade(c, .97), r=(-6, 0, 0), **k); u.part(x*.78, 4.3, 2.35, 1.1, 2.6, 1.9, shade(c, .95), r=(10, 0, 0), **k)
    for i in range(7):      # mane: the lowest locks stay on the body
        q = i/6; kk = NK if i < 6 else k; f = .9 + .14*(i % 2)
        u.part(0, 8.95 - q*2.9, -3.95 + q*2, .5, .95, .85, shade(hair, f), r=(-32, 0, 0), **kk); u.part(.7 + .14*q, 8.35 - q*2.7, -3.7 + q*1.9, .26, 1.2 + .3*q, .62, shade(hair, f), r=(-22, 0, 8), **kk)
    u.part(0, 8.95, -5, .6, .3, .95, hair, r=(-28, 0, 0), **NK); u.part(0, 8.55, -5.68, .45, .75, .2, hair, r=(-20, 0, 0), **NK)
    # legs, slightly bent to stand
    for i, (x, z) in enumerate(((-.78, -2.25), (.78, -2.25), (-.78, 2.4), (.78, 2.4))):
        n = i + 1; fore = i < 2; h = H_HIP + H_RISE - .55; a = math.acos((H_UP**2 + h*h - H_LO**2) / (2*H_UP*h)) * (1 if fore else -1); J = (x, H_HIP + H_RISE - math.cos(a)*H_UP, z - math.sin(a)*H_UP)
        _limb(m, (x, H_HIP + H_RISE, z), J, .84, .95 if fore else 1.1, c, .18, name='HUp%d' % n, **k); _limb(m, J, (x, .55, z), .68, .74, sock, .14, name='HLo%d' % n, **k)
        m.part(x, .27, z, .84, .54, .95, hoof, name='HHoof%d' % n, **k); m.part(x, .53, z, .78, .26, .84, shade(sock, .92), name='W:HHoof%d' % n, **t)
    q, a = (5.75, 3.05), 30
    for i in range(4):
        a -= 5; e = (q[0] - math.cos(math.radians(a))*1.2, q[1] + math.sin(math.radians(a))*1.2); _limb(u, (0, *q), (0, *e), (.62, .8, .7, .45)[i], (.62, .78, .62, .4)[i], shade(hair, 1 - .05*i), .12, name='HTail%d' % (i + 1), **k); q = e
    disc = lambda q, x, y, z, d, h, col, **kk: q.part(x, y, z, h, d, d, col, shape=2, **kk)
    if saddle:
        cl, ed, top, dr = (RED, GOLD, 0x6B1512, 1.66) if war else (0x8A3A2A, 0xC79A4A, 0x5A2F1C, 1.25)
        u.part(0, 6.1, .2, 2.5, .16, 2.9, cl, **k); u.part(0, 6.22, .15, 1.5, .22, 1.9, top, **k)
        u.part(0, 6.5, 1.15, 1.5, .7, .24, ed if war else top, r=(-14, 0, 0), **k); u.part(0, 6.45, -.85, 1.1, .5, .22, ed if war else top, r=(14, 0, 0), **k)
        for x in (-1, 1):
            y = 6.15 - dr/2; u.part(x*1.28, y, .2, .14, dr, 2.9, cl, **k); u.part(x*1.34, y - dr/2 + .1, .2, .1, .2, 2.92, ed, **t)
            for z in (-1.13, 1.53): u.part(x*1.34, y, z, .1, dr, .2, ed, **t)
            if war:
                for j in range(9): u.part(x*1.33, y - dr/2 - .13, -1.12 + j*.33, .08, .28, .2, ed, **t)
                disc(u, x*1.38, y, .2, .95, .12, GOLD, **t); disc(u, x*1.43, y, .2, .52, .12, 0x1F6B57, **t)
            else: _limb(u, (x*1.4, 6.0, .1), (x*1.7, 5.0, .1), .1, .16, 0x3A2114, **t); u.part(x*1.74, 4.88, -.05, .5, .1, .55, 0xB9BDC2, 'Metal', **t)
    if war:
        for x in (-1, 1):
            _limb(u, (x*1.3, 5.7, -1.2), (x*1.32, 4.45, -3.05), .14, .3, RED, .04, **t); _limb(u, (x*.74, 8.75, -4.75), (x*.62, 7.35, -5.95), .1, .2, RED, .03, **NT); u.ball(x*.74, 8.05, -5.05, .34, GOLD, **NT)
            for y, z in ((4.72, -2.6), (5.2, -2.0)): u.ball(x*1.38, y, z, .28, GOLD, **t); u.part(x*1.38, y - .42, z, .2, .7, .2, GOLD, **t)
        u.part(0, 4.4, -3.18, 2.7, .32, .14, RED, r=(8, 0, 0), **t); u.part(0, 4.35, -3.27, .5, .5, .14, GOLD, r=(8, 0, 45), **t); u.part(0, 7.62, -6.2, 1.2, 1.2, .2, RED, r=(-28, 0, 0), **NT)
        u.part(0, 9.3, -4.75, .32, .45, .32, GOLD, **NT); pl = u.part(0, 10, -4.7, .42, 1.2, .48, RED, r=(8, 0, 0), **NT); Inst('SpecialMesh', 'Mesh', pl, MeshType=Tok(3))
    return m
def ox(b, c=0xB79A78, anchored=True):
    k = dict(solid=False, anchored=anchored); b.part(0, 3.6, 0, 2.3, 2.6, 5, c, **k); b.part(0, 5.1, -1.5, 1.5, 1, 1.5, c, **k); b.part(0, 4.3, -3.3, 1.3, 1.5, 1.8, shade(c, .85), **k)
    for x in (-1, 1):
        b.part(x*.9, 5.4, -3.3, .3, 1.6, .3, 0xE9DFC8, r=(0, 0, x*-22), **k)
        for z in (-1.8, 1.8): b.part(x*.75, 1.2, z, .75, 2.5, .8, shade(c, .8), name='Leg%d' % ((1 if x < 0 else 2) + (0 if z < 0 else 2)), **k)
def wheel(b, x, z, d, c=0x5A3A22):
    n = 1 + sum(q.name.startswith('Hub') for q in b.o.kids)      # HubN turns, WheelN rides on it (src/server/Vehicles.lua)
    b.part(x, d/2, z, .5, d, d, c, 'Wood', shape=2, solid=False, anchored=True, name='Hub%d' % n).attr(R=d/2); b.part(x*1.03, d/2, z, .5, d*.78, d*.78, shade(c, 1.5), 'Wood', shape=2, solid=False, anchored=True, name='Wheel%d' % n)
    for a in (0, 60, 120): b.part(x*1.06, d/2, z, .5, d*.9, .45, shade(c, .8), 'Wood', r=(a, 0, 0), solid=False, anchored=True, name='Wheel%d' % n)
def vehicle(b, kind):
    """Drivable: invisible root at ground+2, driver VehicleSeat, passenger Seats. Server scripts weld everything to Root."""
    m = b.model(kind); k = dict(solid=False, anchored=True); o = m.o; o.tag('Vehicle').attr(Kind=kind)
    size = dict(Boat=(6, 2, 22), BigBoat=(12, 3, 40), Carriage=(8, 2, 12), Cart=(8, 2, 12))[kind]
    r = m.part(0, 2, 0, *size, 0x888888, name='Root', tr=1.0, solid=False); o.set('PrimaryPart', Raw('<Ref name="@">%s</Ref>' % r.id))
    def seat(x, y, z, drv=False):
        s = m.part(x, y, z, 2.2, .5, 2, 0x8C2A22, 'Fabric', cls='VehicleSeat' if drv else 'Seat', name='Driver' if drv else 'Passenger', anchored=True)
        if drv: s.set('HeadsUpDisplay', False)
    if kind in ('Boat', 'BigBoat'):
        s = 1 if kind == 'Boat' else 1.8; c = 0x6B4226; y = 0
        m.part(0, y + .2, 0, 3.6*s, .8, 14*s, c, 'WoodPlanks', **k)
        for x in (-1, 1): m.part(x*2.1*s, y + 1.3, 0, .5, 2, 14*s, shade(c, 1.15), 'WoodPlanks', r=(0, 0, x*-14), **k); m.part(x*1.1*s, y + 2*s**.5, -8.6*s, .5, 2, 5*s, shade(c, 1.15), 'WoodPlanks', r=(18, x*-24, 0), **k); m.part(x*1.1*s, y + 2*s**.5, 8.6*s, .5, 2, 5*s, shade(c, 1.15), 'WoodPlanks', r=(-18, x*24, 0), **k)
        for q in (-1, 1): m.part(0, y + 1.2*s**.5, q*8.6*s, 2.2*s, .6, 5*s, c, 'WoodPlanks', r=(-q*18, 0, 0), **k); m.part(0, y + 3.6*s**.5, q*11*s, .7, 3, .8, GOLD if kind == 'BigBoat' else c, 'Wood', r=(-q*30, 0, 0), **k)
        seat(0, y + 1.3, 4.6*s, True)
        for z in ((0, -4) if kind == 'Boat' else (0, -4, -8, 4)): seat(0 if kind == 'Boat' else -2, y + 1.3, z*s**.6)
        if kind == 'BigBoat':
            m.part(0, 11, -2, .8, 20, .8, c, 'Wood', **k); m.part(0, 14, -2.4, 15, 11, .3, 0xE2CFA0, 'Fabric', **k)
            for i in range(4): m.part(0, 9.4 + i*3.2, -2.7, 15.4, .4, .4, shade(c, .8), 'Wood', **k)
        else: m.part(2.6, 2.2, 5, .3, .3, 8, 0x8A6236, 'Wood', r=(24, 0, 0), **k)
    elif kind == 'Carriage':
        c = 0x7E1F1A; m.part(0, 3.4, 3, 6, .7, 9, c, 'Wood', **k)
        for x in (-1, 1): m.part(x*2.9, 5, 3, .4, 2.6, 9, c, 'Wood', **k); m.part(x*2.95, 6.4, 3, .5, .4, 9.2, GOLD, **k); wheel(m, x*3.6, 5.5, 5); wheel(m, x*3.6, .4, 4.2); m.part(x*1.4, 3.4, -4.6, .35, .35, 9, 0x5A3A22, 'Wood', **k)
        for x in (-2.6, 2.6):
            for z in (-.8, 7): m.part(x, 8.4, z, .4, 6, .4, GOLD, **k)
        n = Inst('Folder', 'Roof', o); rb = B(n, *m.p, R=m.R)
        for a in (0,): rb.slopes(0, 11.2, 3, -.2, 4, 3, 10, .4, 0x2F6B5E, 'Fabric', **k)
        seat(0, 4.4, -.2, True); seat(-1.4, 4.4, 5, False); seat(1.4, 4.4, 5, False)
        h = horse(m.at(0, 0, -7), 0xEDE4D3, saddle=False, anchored=True)
    else:
        c = 0x7A5230; m.part(0, 3.6, 3, 6.4, .6, 10, c, 'WoodPlanks', **k)
        for x in (-1, 1): m.part(x*3, 5, 3, .4, 2.4, 10, c, 'WoodPlanks', r=(0, 0, x*-12), **k); wheel(m, x*3.9, 3.4, 7)
        m.part(0, 3.5, -4.4, .5, .5, 9, 0x5A3A22, 'Wood', **k); m.part(0, 5.2, -5.4, 6, .5, .5, 0x5A3A22, 'Wood', **k)
        for x in (-2, 0, 2): m.part(x, 5, 6.4, 1.9, 2.2, 2.4, 0xC9AE7A, 'Fabric', **k)
        seat(0, 4.4, -1, True); seat(-1.5, 4.4, 3); seat(1.5, 4.4, 3)
        ox(B(o, *m.world(-1.8, 0, -6.6), R=m.R)); ox(B(o, *m.world(1.8, 0, -6.6), R=m.R), 0xA88560)
    return m
def cannon(b):
    """Origin at ground, muzzle towards -Z."""
    m = b.model('Cannon'); m.o.tag('Cannon'); c = 0x5E4B2F
    m.box(0, 0, .8, 3.4, 1.6, 6, 0x5A3A22, 'WoodPlanks')
    for x in (-1, 1):
        m.box(x*1.7, 1.4, .8, .7, 1.8, 5, 0x5A3A22, 'WoodPlanks')
        for z in (-1.2, 2.8): m.part(x*2.3, 1.1, z, .6, 2.2, 2.2, 0x3E2A1B, 'Wood', shape=2)
    r = m.part(0, 3.5, -.6, 9, 1.9, 1.9, c, 'Metal', r=(0, 90, 0), shape=2, name='Barrel'); m.part(0, 3.5, -4.9, .9, 2.4, 2.4, shade(c, 1.2), 'Metal', r=(0, 90, 0), shape=2); m.part(0, 3.5, 3.4, 1.2, 2.5, 2.5, shade(c, 1.1), 'Metal', r=(0, 90, 0), shape=2); m.ball(0, 3.5, 4.3, 1.1, c, 'Metal')
    m.o.set('PrimaryPart', Raw('<Ref name="@">%s</Ref>' % r.id)); return m
def forge(b):
    m = b.model('Forge'); m.box(0, -1, 0, 9, 5, 7, 0x6F665C, 'Slate'); m.box(0, 4, 1.8, 7, 11, 3.4, 0x6F665C, 'Slate'); m.box(0, 15, 1.8, 4, 6, 2.6, 0x5C544B, 'Slate')
    p = m.box(0, 4, -1.2, 5, .8, 3.4, 0xFF6A1F, 'Neon', solid=False); m.light(p, 0xFF7A2A, 24, 1.5, tag='AlwaysLight')
    m.box(8, -.5, -3, 2.4, 2, 2.4, 0x5A3A22, 'Wood'); m.box(8, 1.5, -3, 1.1, .5, 2, 0x4A4E54, 'Metal', shadow=False); a = m.box(8, 2, -3, 1.5, .7, 3.6, 0x4A4E54, 'Metal', name='Anvil'); a.tag('Forge')
    for x in (-7, 12):
        for z in (-7, 5): m.box(x, -1, z, .9, 14, .9, 0x5A3A22, 'Wood')
    m.slopes(2.5, 12.6, -1, -.2, 12.5, 5, 16, .7, 0x957240, 'Sand')
