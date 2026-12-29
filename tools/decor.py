"""Small set pieces that make the map feel lived in: market goods, quest-giver corners, canal traders, yard clutter.
Uses its own random stream so nothing in world.py ever moves."""
import math, random
from rbx import *
rx = random.Random(1688)
WOOD, WOOD2, BAMB, CLAY, GOLD, RED, CREAM, IRON, DARK = 0x6E4526, 0x8A5C34, 0xB99A5A, 0x9A5636, 0xE0A92E, 0xB23428, 0xF1E6CE, 0x5C6068, 0x2B211B
CLOTH = [0xB23428, 0xE0A43A, 0x2C7A6B, 0x6B3A63, 0xD4603A, 0x2B5F94, 0xA84A78, 0x6E7F3A]
Q = dict(solid=False, shadow=False)

def smoke(p, c=0xE9E6E0, rate=5.0, size=1.6, rise=3.0):
    e = Inst('ParticleEmitter', 'Smoke', p, Texture='rbxasset://textures/particles/smoke_main.dds', Rate=float(rate), LightEmission=.1, RotSpeed=Raw('<NumberRange name="@">-20 20 </NumberRange>'), Lifetime=Raw('<NumberRange name="@">1.6 3 </NumberRange>'), Speed=Raw('<NumberRange name="@">%g %g </NumberRange>' % (rise*.7, rise)),
        Size=Raw('<NumberSequence name="@">0 %g 0 1 %g 0 </NumberSequence>' % (size*.4, size*1.8)), Transparency=Raw('<NumberSequence name="@">0 1 0 0.2 0.72 0 1 1 0 </NumberSequence>'),
        Color=Raw('<ColorSequence name="@">0 %.3f %.3f %.3f 0 1 %.3f %.3f %.3f 0 </ColorSequence>' % (tuple(v/255 for v in rgb(c))*2)))
    return e
def jar(b, s=1.0, c=None, lotus=False):
    c = c or rx.choice((0x9A5636, 0x7E4630, 0xA8694A)); b.ball(0, 1.1*s, 0, 2.8*s, c, 'Slate'); b.cyl(0, 2.05*s, 0, 1.9*s, .5*s, shade(c, .85), 'Slate', shadow=False); b.cyl(0, 2.5*s, 0, 2.2*s, .22*s, shade(c, 1.1), 'Slate', shadow=False)
    if lotus:
        b.cyl(0, 2.66*s, 0, 1.7*s, .1, 0x4F8F45, 'LeafyGrass', **Q); b.pyramid(.3*s, 2.7*s, 0, .9*s, .9*s, .9*s, 0xF08FB4, 'SmoothPlastic', **Q)
def basket(b, d=2.0, h=1.2, fill=None, n=6, r=.7):
    b.cyl(0, 0, 0, d*.86, h*.6, 0x9A7238, 'WoodPlanks', shadow=False); b.cyl(0, h*.5, 0, d, h*.5, BAMB, 'WoodPlanks')
    if fill is not None:
        for i in range(n): a = i*2.4; q = d*.3*math.sqrt(i/max(1, n - 1)); b.ball(math.cos(a)*q, h + .12 + (.3 if i == 0 else 0), math.sin(a)*q, r, shade(fill, rx.uniform(.9, 1.1)), **Q)
def heap(b, c, r=.62):   # four fruits and one on top
    for x, z in ((-.5, -.5), (.5, -.5), (-.5, .5), (.5, .5)): b.ball(x*r, r*.45, z*r, r, shade(c, rx.uniform(.92, 1.08)), **Q)
    b.ball(0, r*1.12, 0, r, c, **Q)

# ---------- market ----------
def awning(b, c, w=14.4, d=10.8, y=10.2):
    n = 6; s = w/n; a = math.radians(12)
    for i in range(n):
        x = -w/2 + s*(i + .5); col = c if i % 2 == 0 else CREAM
        b.part(x, y, 0, s, .32, d, col, 'Fabric', r=(-12, 0, 0)); b.box(x, y - d/2*math.sin(a) - 1.0, -d/2*math.cos(a) - .06, s*.94, 1.0, .14, col, 'Fabric', **Q)
def goods(b, kind):
    """Goods on a counter whose top is at y=3 (front) and y=4 (back step)."""
    if kind == 0:                                       # fruit
        for i, c in enumerate((0xE98A3A, 0x8FBF4A, 0xD4452D, 0xF0C93A, 0x7B3F61)):
            q = b.at(-4.8 + i*2.4, 3, -3); q.box(0, 0, 0, 2.0, .3, 1.7, BAMB, 'WoodPlanks', shadow=False); heap(q.at(0, .3, 0), c)
        for i in range(3): heap(b.at(-3.6 + i*3.6, 4, -1.3), (0x5E9A3A, 0xE0A43A, 0xC4456A)[i], .85)
        for i in range(2): q = b.at(-2.4 + i*4.8, 8.4, -3.4); q.part(0, 0, 0, .3, 1.5, .5, 0xF0C93A, r=(0, 0, 8), **Q); q.part(.3, -.1, 0, .3, 1.4, .5, 0xE8B92E, r=(0, 0, -10), **Q)
    elif kind == 1:                                     # cloth
        for i in range(6): b.part(-4.5 + i*1.8, 3.42 + .1*(i % 2), -2.8, 2.6, .85, .85, CLOTH[i], 'Fabric', r=(0, 90, 0), shape=2, shadow=False)
        for i in range(4): b.box(-4.6 + i*3.0, 4, -1.2, 2.3, .4, 1.5, CLOTH[(i + 3) % 8], 'Fabric', shadow=False); b.box(-4.6 + i*3.0, 4.4, -1.2, 2.2, .35, 1.4, CLOTH[(i + 5) % 8], 'Fabric', shadow=False)
        b.box(0, 9, 3.4, 12.4, .22, .22, WOOD, 'Wood', **Q)
        for i in range(5): h = rx.uniform(3.6, 5); c = CLOTH[(i*3 + 1) % 8]; b.box(-4.9 + i*2.45, 9 - h, 3.4, 2.1, h, .14, c, 'Fabric', **Q); b.box(-4.9 + i*2.45, 9 - h + .3, 3.38, 2.12, .4, .18, GOLD, 'Fabric', **Q)
    elif kind == 2:                                     # pottery
        for i in range(6): jar(b.at(-4.9 + i*1.95, 3, -3), .42 + .1*(i % 3))
        for i in range(4): jar(b.at(-4.2 + i*2.8, 4, -1.2), .5 + .12*(i % 2), (0x3E6B8A, 0xE9E0C8, 0x7E4630, 0x4F7F6A)[i])
    elif kind == 3:                                     # fish
        b.part(0, 3.3, -2.8, 11.4, .24, 2.8, 0x4F8038, 'LeafyGrass', r=(-7, 0, 0), shadow=False)
        for i in range(9): x = -4.8 + i*1.2; c = (0xAEB8BE, 0x8FA0A8, 0xC98A6A)[i % 3]; b.part(x, 3.6, -2.8, .5, .34, 1.7, c, r=(-7, 12, 0), **Q); b.part(x + .2, 3.62, -1.8, .1, .5, .5, shade(c, .8), r=(0, 12, 0), **Q)
        b.box(0, 8.6, -2.6, 12, .12, .12, DARK, **Q)
        for i in range(8): b.box(-5 + i*1.45, 7.1, -2.6, .36, 1.5, .16, (0xB88A5A, 0xA8764A)[i % 2], **Q)
        basket(b.at(4.2, 4, -.9), 1.9, .9, 0xE98A6A, 6, .5)
    elif kind == 4:                                     # spices and rice
        for i, c in enumerate((0xC4452D, 0xE0A92E, 0x8A5530, 0x6E7F3A, 0xF1E6CE, 0x3E2A1B)): q = b.at(-5 + i*2, 3, -2.9); q.cyl(0, 0, 0, 1.7, .6, BAMB, 'WoodPlanks', shadow=False); q.pyramid(0, .5, 0, 1.3, 1.3, .9, c, 'Sand', **Q)
        for i in range(3): basket(b.at(-3.8 + i*3.8, 4, -1.1), 2.2, 1, (0xF1E6CE, 0xD9C08A, 0x8A5530)[i], 5, .8)
        for i in range(5): b.box(-4.6 + i*2.3, 7.4, -3.6, .5, 1.5, .5, (0xB23428, 0xE9D9A8)[i % 2], **Q)
    elif kind == 5:                                     # flowers and garlands
        for i, c in enumerate((0xF2B632, 0xE8517A, 0xF4F0E6, 0xC77DD6, 0xD9482B)):
            q = b.at(-4.8 + i*2.4, 3, -2.9); q.cyl(0, 0, 0, 1.3, 1, CLAY, 'Slate', shadow=False); q.ball(0, 1.5, 0, 1.7, 0x4E8A3A, 'Grass', **Q)
            for k in range(4): a = k*1.57 + i; q.ball(math.cos(a)*.6, 1.9 + .2*(k % 2), math.sin(a)*.6, .72, c, **Q)
        for i in range(6):
            x = -5 + i*2; c = (0xF4F0E6, 0xF2B632)[i % 2]
            for k in range(3): b.ball(x, 7.9 - k*.5, -3.7, .5, c if k < 2 else 0xD9482B, **Q)
    elif kind == 6:                                     # hot sweets
        for i in range(3):
            q = b.at(-4 + i*2.6, 3, -2.8); q.cyl(0, 0, 0, 1.9, .9, CLAY, 'Slate', shadow=False); p = q.cyl(0, .9, 0, 2.1, .5, IRON, 'Metal', shadow=False); q.cyl(0, 1.3, 0, 1.7, .12, (0xF4E3B0, 0xE98A3A, 0x7FAF4A)[i], **Q)
            if i != 1: smoke(p, rate=4, size=1.2)
        for i in range(3): q = b.at(3 + i*1.2, 3, -3); q.box(0, 0, 0, 1.1, .2, 2, 0x4F8038, 'LeafyGrass', **Q); [q.ball(0, .4, -.6 + k*.6, .5, (0xF7C3D6, 0xF4F0E6, 0xE0A43A)[(i + k) % 3], **Q) for k in range(3)]
        for i in range(4): b.cyl(-4 + i*2.6, 4, -1.2, 1.5, 1.1, BAMB, 'WoodPlanks', shadow=False)
    else:                                               # lanterns, fans and umbrellas
        for i in range(5):
            c = (0xFF8A3C, 0xFF5A46, 0xFFC04A, 0xFF8A3C, 0xF25C8A)[i]; x = -4.8 + i*2.4; p = b.ball(x, 7.7 - .5*(i % 2), -3, 1.35, c, 'Neon', **Q); b.box(x, 8.3 - .5*(i % 2), -3, .5, .24, .5, WOOD, **Q)
            if i in (1, 3): b.light(p, 0xFFA04A, 18, 1.2)
        for i in range(4): q = b.at(-4 + i*2.7, 3, -2.8); q.part(0, .9, 0, 2, 1.7, .14, CLOTH[i*2 % 8], 'Fabric', r=(-16, 0, 0), **Q); q.part(0, .3, -.1, .18, 1.5, .18, WOOD, r=(-16, 0, 0), **Q)
        for i in range(3): basket(b.at(-3.6 + i*3.6, 4, -1.1), 1.9, 1.1)
def stall(b, kind, c, wood):
    """Market stall, counter towards -Z."""
    b = b.model('Stall')
    for x in (-6.4, 6.4):
        for z in (-4.4, 4.4): b.box(x, -1, z, .62, 10 if z < 0 else 12, .62, wood, 'Wood')
    awning(b, c); b.box(0, 0, -2.9, 12.6, 3, 2.6, shade(wood, 1.12), 'WoodPlanks'); b.box(0, 0, -1.2, 12.4, 4, 1.5, shade(wood, .95), 'WoodPlanks')
    b.box(0, .5, -4.3, 12.4, 2.1, .16, c, 'Fabric', shadow=False); b.box(0, .5, -4.34, 12.4, .3, .18, GOLD, 'Fabric', **Q)
    goods(b, kind % 8)
    if rx.random() < .6: basket(b.at(-7.8, 0, -3.4), 2.4, 1.5, rx.choice((0xE98A3A, 0x8FBF4A, 0xE9D9A8, 0xC4452D)), 6, .85)
    if rx.random() < .5: jar(b.at(7.6, 0, 1.6), .8)
    b.box(0, -.4, 1.6, 12.2, 1.6, 4, shade(wood, .8), 'WoodPlanks'); b.box(4.6, 0, 3.4, 2.6, 3, 2, WOOD2, 'WoodPlanks', shadow=False)      # raised floor for the seller
def granny_stall(b):
    """Yai Chan's food stall: counter to -Z, she stands behind it."""
    b = b.model('GrannyStall'); w = WOOD
    for x in (-7.4, 7.4):
        for z in (-4.4, 5): b.box(x, -1, z, .8, 11 if z < 0 else 13, .8, w, 'Wood')
    awning(b, 0x2C7A6B, 17, 12.4, 11.4); b.box(0, 0, -3.2, 14.6, 2.1, 2.4, shade(w, 1.15), 'WoodPlanks'); b.box(0, .2, -4.48, 14.4, 1.7, .16, 0xD4603A, 'Fabric', shadow=False); b.box(0, 2.1, -3.2, 15, .24, 2.8, shade(w, 1.35), 'WoodPlanks', shadow=False)
    for i, c in enumerate((0xE98A3A, 0x8FBF4A)): q = b.at(-6 + i*2.1, 2.34, -3.2); q.box(0, 0, 0, 1.8, .26, 1.7, BAMB, 'WoodPlanks', **Q); heap(q.at(0, .26, 0), c)
    for i in range(5): q = b.at(-2.6 + (i % 3)*1.0, 2.34 + (i//3)*.62, -3.2 + (i//3)*.1); q.cyl(0, 0, 0, .95, .34, 0x568F4A, 'LeafyGrass', **Q); q.ball(0, .42, 0, .8, 0xF4E9C8, **Q)
    for i, c in enumerate((0xF0E3C0, 0xC4452D)): q = b.at(3.2 + i*2.5, 2.34, -3.2); q.cyl(0, 0, 0, 1.6, .5, CLAY, 'Slate', shadow=False); p = q.cyl(0, .5, 0, 1.8, .55, IRON, 'Metal', shadow=False); q.cyl(0, .98, 0, 1.5, .12, c, **Q); smoke(p, rate=5, size=1.4)
    b.box(0, 9.3, -3.8, 14, .14, .14, DARK, **Q)
    for i in range(7): x = -6 + i*2; c = (0xF0C93A, 0xB23428, 0x7FAF4A)[i % 3]; b.box(x, 8.1, -3.8, .5, 1.2, .5, c, **Q); b.ball(x, 7.9, -3.8, .5, shade(c, .9), **Q)
    b.sign(0, 11.0, -6.5, 9, 2, 'ร้านยายจัน', color=0x7E1F1A)
    basket(b.at(-9.4, 0, -3.4), 3, 1.7, 0xE9D9A8, 7, 1); basket(b.at(-9.2, 0, .4), 2.6, 1.5, 0x8FBF4A, 6, .95); jar(b.at(9.2, 0, -2.6), 1.0); jar(b.at(9.6, 0, .8), .8); b.box(4.6, 0, 3.4, 3.6, 2.4, 2.4, WOOD2, 'WoodPlanks')
    p = b.ball(-6.4, 9, -4.6, 1.4, 0xFF9A46, 'Neon', **Q); b.light(p, 0xFFA04A, 26, 1.6)

# ---------- street and yard pieces ----------
def bench(b, L=7): b = b.model('Bench'); b.box(0, 1.6, 0, L, .4, 2.6, BAMB, 'WoodPlanks'); [b.box(x, 0, z, .4, 1.7, .4, WOOD, 'Wood', shadow=False) for x in (-L/2 + .6, L/2 - .6) for z in (-.9, .9)]
def well(b):
    b = b.model('Well')
    for i in range(8): a = i*math.pi/4; b.part(math.cos(a)*2.7, 1.3, math.sin(a)*2.7, 2.4, 3.4, 1, shade(0x9A5F42, .9 + .06*(i % 3)), 'Brick', r=(0, 90 - math.degrees(a), 0))
    b.cyl(0, .2, 0, 4.6, 1.4, 0x3F7F95, 'Glass', solid=False, shadow=False)
    for x in (-3.4, 3.4): b.box(x, -1, 0, .5, 9.5, .5, WOOD, 'Wood')
    b.part(0, 7.6, 0, 6.8, .5, .5, WOOD2, 'Wood', shape=2); b.box(0, 3.6, 0, .1, 4, .1, BAMB, **Q); b.cyl(0, 2.6, 0, 1.3, 1.2, WOOD2, 'WoodPlanks', shadow=False); b.slopes(0, 8.2, 0, -.2, 4.6, 2.6, 6.4, .4, 0x957240, 'Sand')
def haystack(b): b = b.model('Hay'); [b.cyl(0, i*1.5, 0, 8.4 - i*1.5, 1.6, shade(0xCDA653, 1 - .04*(i % 2)), 'Grass') for i in range(5)]; b.cyl(0, 7, 0, .4, 3, WOOD, 'Wood', **Q)
def firewood(b):
    b = b.model('Firewood')
    for r in range(2):
        for i in range(3 - r): b.part(0, .7 + r*1.15, -1.3 + i*1.35 + r*.67, 4.4, 1.3, 1.3, shade(0x7A5434, rx.uniform(.85, 1.15)), 'Wood', shape=2, shadow=r == 0)
def laundry(b):
    b = b.model('Laundry')
    for x in (-5, 5): b.box(x, -1, 0, .4, 8, .4, BAMB, 'Wood')
    b.box(0, 6.6, 0, 10, .12, .12, 0xD9C9A0, **Q)
    for i in range(4): h = rx.uniform(2.6, 4); b.box(-3.5 + i*2.35, 6.6 - h, 0, 2, h, .12, rx.choice(CLOTH + [CREAM]), 'Fabric', **Q)
def coop(b):
    b = b.model('Coop'); b.cyl(0, 0, 0, 3.4, 1.4, BAMB, 'WoodPlanks'); b.cyl(0, 1.4, 0, 2.6, .7, shade(BAMB, .9), 'WoodPlanks', shadow=False)
    hen(b.at(3, 0, 1, rx.uniform(0, 360)))
def hen(b):
    c = rx.choice((0xB5622E, 0xF1E9DA, 0x4A2E20)); b.ball(0, .85, 0, 1.15, c, **Q); b.ball(0, 1.5, -.5, .62, c, **Q); b.box(0, 1.75, -.55, .12, .3, .4, 0xD0342A, **Q); b.box(0, 1.4, -.9, .14, .14, .24, 0xE8A93A, **Q); b.part(0, 1.25, .62, .18, .9, .6, shade(c, .7), r=(-35, 0, 0), **Q)
def mortar(b): b = b.model('Mortar'); b.cyl(0, 0, 0, 2.6, 2.4, WOOD2, 'Wood'); b.cyl(0, 2.3, 0, 1.9, .16, CREAM, **Q); b.part(.6, 3.6, 0, .5, 4, .5, WOOD, 'Wood', r=(0, 0, -14), **Q)
def mat_goods(b, kind=0):
    b = b.model('MatGoods'); b.box(0, 0, 0, 7, .12, 4.6, 0xC9A65A, 'Fabric', shadow=False); b.box(0, .02, 0, 6.2, .14, 3.8, 0xB23428 if kind % 2 else 0x2C7A6B, 'Fabric', shadow=False)
    for i in range(3): basket(b.at(-2.2 + i*2.2, .14, .7), 1.7, .8, (0xE98A3A, 0x8FBF4A, 0x7B3F61, 0xF0C93A)[(i + kind) % 4], 5, .6)
    for i in range(4): jar(b.at(-2.4 + i*1.6, .14, -1.2), .3 + .06*(i % 2)) if kind % 2 == 0 else b.box(-2.4 + i*1.6, .14, -1.2, 1.2, .5, 1, CLOTH[(i + kind) % 8], 'Fabric', **Q)
def planter(b): b.box(0, 0, 0, 3.4, 1.5, 1.6, WOOD2, 'WoodPlanks'); [b.ball(-1 + i, 1.9, 0, 1.3, (0x4E8A3A, 0x5F9A46, 0x457A34)[i], 'Grass', **Q) for i in range(3)]; [b.ball(-1.2 + i*.8, 2.6, -.2 + .4*(i % 2), .55, rx.choice((0xE8517A, 0xF2B632, 0xF4F0E6)), **Q) for i in range(4)]
def shrine(b):
    """Spirit house on a post."""
    b = b.model('SpiritHouse'); b.box(0, -1, 0, 3.4, 2, 3.4, 0xB7A98C, 'Sandstone'); b.box(0, 1, 0, 1.2, 4, 1.2, CREAM, 'Plaster'); b.box(0, 5, 0, 4, .4, 4, GOLD); b.box(0, 5.4, .4, 2.4, 2, 2, CREAM, 'Plaster')
    b.slopes(0, 7.3, .2, -.1, 1.9, 1.9, 3.4, .3, 0xB8452A, 'ClayRoofTiles'); b.gable(0, 7.4, -1.3, 2.8, 1.6, .2, GOLD, 'SmoothPlastic'); b.pyramid(0, 9, .2, .8, .8, 1.8, GOLD, 'SmoothPlastic')
    for x in (-1.4, 1.4): b.cyl(x, 5.4, -1.3, .3, .8, GOLD, **Q); b.ball(x, 6.4, -1.3, .5, 0xF2B632, **Q)
    for i in range(3): b.box(-.3 + i*.3, 2, -2.1, .08, 1, .08, 0xB23428, **Q)
    p = b.box(0, 1.6, -2.1, 1, .5, .6, CLAY, **Q); smoke(p, rate=2.5, size=.8, rise=2)
def drum(b): b = b.model('Drum'); b.part(0, 3.6, 0, 4.4, 3.8, 3.8, 0x8C2F2A, 'Wood', r=(0, 0, 0), shape=2); [b.part(x, 3.6, 0, .3, 3.9, 3.9, 0xE9DCC0, shape=2, shadow=False) for x in (-2.2, 2.2)]; [b.part(x, 1.2, z, .4, 3.4, .4, WOOD, 'Wood', r=(0, 0, x*6), shadow=False) for x in (-1.6, 1.6) for z in (-1.6, 1.6)]
def sampan(b, kind=0):
    """Moored canal trader; origin at the water surface, bow to -Z."""
    b = b.model('Sampan'); c = rx.choice((0x6B3F20, 0x7A4A26, 0x5E371D)); b.box(0, -.7, 0, 3.4, .5, 11, shade(c, .8), 'WoodPlanks')
    for s in (-1, 1): b.part(s*1.75, .1, 0, .3, 1.5, 11, c, 'WoodPlanks', r=(0, 0, s*-14)); b.part(0, .35, s*6.4, 2.6, .5, 2.6, c, 'WoodPlanks', r=(s*-20, 0, 0))
    b.box(0, -.2, 3.6, 3.2, .2, 2.4, shade(c, 1.2), 'WoodPlanks', shadow=False)
    if kind % 3 == 0: [basket(b.at((i % 2)*1.5 - .75, -.2, -3.6 + (i//2)*1.8), 1.5, .8, (0xE98A3A, 0x8FBF4A, 0xF0C93A, 0xC4452D, 0xE8517A)[(i + kind) % 5], 5, .6) for i in range(6)]
    elif kind % 3 == 1: [jar(b.at((i % 2)*1.5 - .75, -.2, -3.4 + (i//2)*1.7), .48) for i in range(6)]
    else: [b.ball((i % 2)*1.3 - .65, .5, -3.6 + (i//2)*1.1, 1.3, 0x4E8A3A if i % 3 else 0xF08FB4, 'Grass', **Q) for i in range(8)]
    if kind % 2 == 0:
        for z in (1.4, 4.8): [b.box(x, 0, z, .16, 4, .16, WOOD, **Q) for x in (-1.4, 1.4)]
        b.part(0, 4.2, 3.1, 4, .2, 4.4, 0xB08E55, 'Sand', r=(0, 0, 0)); b.part(0, 4.5, 3.1, 2.6, .2, 4.5, 0x9E7C46, 'Sand', shadow=False)
    b.part(2.6, .8, 3.6, .2, .2, 7, WOOD2, 'Wood', r=(-10, 14, 0), **Q)
YARD = (firewood, laundry, coop, mortar)
def under_house(b, w, L):
    """Clutter under and beside a stilt house (floor at y=5)."""
    k = rx.random()
    if k < .3: [jar(b.at(-w/2 + 1.8 + i*2.6, 0, L/2 - 2), .8) for i in range(3)]
    elif k < .5: firewood(b.at(0, 0, L*.2, 90))
    elif k < .65: coop(b.at(-1, 0, 1))
    elif k < .75: q = b.at(0, 0, 0); q.box(0, .3, 0, 2.8, .4, 10, 0x6B3F20, 'WoodPlanks'); [q.part(s*1.4, .9, 0, .25, 1.1, 10, 0x7A4A26, 'WoodPlanks', r=(0, 0, s*-14), shadow=False) for s in (-1, 1)]
    elif k < .85: mortar(b.at(0, 0, 2)); basket(b.at(3, 0, 1), 2.4, 1.1, CREAM, 4, .7)

# ---------- quest-giver corners (origin = the person, facing -Z; everything sits behind or beside) ----------
def rack(b, items=5):
    b = b.model('Rack')
    for x in (-3.4, 3.4): b.box(x, -1, 0, .5, 7, .5, WOOD, 'Wood')
    for y in (1.6, 4.6): b.box(0, y, 0, 7, .4, .5, WOOD2, 'Wood', shadow=False)
    for i in range(items): x = -2.6 + i*5.2/max(1, items - 1); b.part(x, 3.2, -.4, .22, 6.4, .22, 0x5A3A22, 'Wood', r=(-7, 0, 0), shadow=False); b.part(x, 6.9, -.85, .5, 1.5, .14, 0xC9CED3, 'Metal', r=(-7, 0, 0), shadow=False)
def table(b, w=6, d=3, c=WOOD2, cloth=None):
    b.box(0, 2.6, 0, w, .36, d, c, 'WoodPlanks'); [b.box(x, 0, z, .4, 2.6, .4, shade(c, .7), 'Wood', shadow=False) for x in (-w/2 + .4, w/2 - .4) for z in (-d/2 + .4, d/2 - .4)]
    if cloth is not None: b.box(0, 2.94, 0, w*.6, .06, d + .1, cloth, 'Fabric', **Q); b.box(0, 1.5, -d/2 - .06, w*.6, 1.5, .08, cloth, 'Fabric', **Q)
def candles(b, n=5):
    for i in range(n): x, z = rx.uniform(-1.6, 1.6), rx.uniform(-.7, .7); h = rx.uniform(.4, 1); b.cyl(x, 0, z, .3, h, 0xF1E6CE, **Q); b.ball(x, h + .16, z, .26, 0xFFC25A, 'Neon', **Q)
def corner(id_, b):
    m = b.model('Corner_' + id_)
    if id_ == 'smith':
        rack(m.at(11, 0, 1.5, -90)); q = m.at(6.6, 0, -1.8); q.cyl(0, -.2, 0, 3, 3, WOOD2, 'WoodPlanks'); q.cyl(0, 2.6, 0, 2.6, .2, 0x3F7F95, 'Glass', **Q); q.part(.4, 3.2, 0, .3, 3.4, .5, 0xC9CED3, 'Metal', r=(12, 0, 20), **Q)
        for i in range(7): m.ball(9 + rx.uniform(-1.4, 1.4), .5 + .3*(i % 2), 7 + rx.uniform(-1.2, 1.2), rx.uniform(1, 1.8), 0x2A2A2E, 'Slate', shadow=False)
    elif id_ == 'palace':
        m.box(0, .02, -4, 7, .12, 18, 0x9A2620, 'Fabric', shadow=False); [m.box(x, .03, -4, .5, .14, 18, GOLD, 'Fabric', **Q) for x in (-3.2, 3.2)]
        for x in (-6, 6):
            q = m.at(x, 0, 2); q.cyl(0, -.5, 0, 2.4, 1.3, CREAM, 'Plaster'); q.cyl(0, 0, 0, .3, 14, GOLD, 'Metal', shadow=False)
            for i in range(5): q.cyl(0, 6.4 + i*1.6, 0, 5 - i*.86, .34, CREAM, 'Fabric', shadow=i == 0); q.cyl(0, 6.1 + i*1.6, 0, 5.05 - i*.86, .34, GOLD, 'Fabric', **Q)
        table(m.at(4.6, 0, 1.4, 0), 5, 2.6, 0x7E1F1A, GOLD); q = m.at(4.6, 2.96, 1.4); [q.part(-1.4 + i*.7, .2, .2, .34, .34, 1.3, CREAM, r=(0, 90 + i*8, 0), shape=2, **Q) for i in range(4)]; q.cyl(1.6, 0, 0, .8, .8, GOLD, 'Metal', **Q)
    elif id_ == 'monk':
        m.box(0, -1.2, 1, 11, 1.1, 9, WOOD2, 'WoodPlanks'); m.box(0, -.1, .4, 6, .1, 5, 0xD07C1E, 'Fabric', **Q); m.cyl(0, 0, 3.6, .3, 9.5, BAMB, 'Wood', shadow=False)
        for i in range(4): m.cyl(0, 8.4 + i*.5, 3.0, 9 - i*2.2, .5, shade(0xC97A24, 1 - .05*(i % 2)), 'Fabric', shadow=i == 0)
        q = m.at(3.4, 0, -.6); q.ball(0, .7, 0, 1.5, 0x2F2A28, 'Metal', **Q); q.cyl(0, 1.2, 0, 1.2, .2, GOLD, 'Metal', **Q); q = m.at(-3.6, -.1, -1.6); p = q.cyl(0, 0, 0, 1.2, .8, GOLD, 'Metal', **Q); [q.box(-.24 + i*.24, .7, 0, .07, 1.3, .07, RED, **Q) for i in range(3)]; smoke(p, rate=3, size=.8, rise=2)
        candles(m.at(-3.6, -.1, 1), 4); [m.ball(4 + .5*(i % 2), .3, 1.4 + i*.5, .7, (0xF2B632, 0xF4F0E6, 0xE8517A)[i % 3], **Q) for i in range(4)]
    elif id_ == 'fort':
        rack(m.at(8, 0, 2, 0)); q = m.at(-7, 0, 2)
        for r, n in ((0, 3), (1, 2), (2, 1)): [q.ball((i - (n - 1)/2)*1.15, .6 + r*.95, (k - (n - 1)/2)*1.15, 1.15, 0x33343A, 'Metal', shadow=False) for i in range(n) for k in range(n)]
        table(m.at(0, 0, 4.6), 7, 3.2); m.box(0, 2.98, 4.6, 5, .06, 2.4, 0xE9D9A8, **Q); [m.box(-1.6 + i*1.5, 3.02, 4.4 + .3*(i % 2), .9, .05, .3, (0x4F8038, 0x3F7F95, RED)[i], **Q) for i in range(3)]
    elif id_ == 'japan':
        rack(m.at(9.5, 0, 2, -90), 4); q = m.at(-8.4, 0, 3, 90); q.box(0, 0, 0, 7, 1.2, 2.4, DARK, 'Wood')
        for i in range(3): q.part(0, 2 + i*.8, .3, 5.4, .3, .4, (0x24405F, 0x7A1F1C, 0x25211F)[i], r=(0, 0, 3), shadow=False); q.part(-2.0, 2.1 + i*.8, .3, 1.3, .32, .42, GOLD, **Q)
        for x in (-3, 3): q.box(x, 1.2, .5, .3, 3.4, .3, DARK, 'Wood', shadow=False)
    elif id_ == 'dutch':
        table(m.at(-5.2, 0, 1, 0), 6.4, 3.4, WOOD2, 0x2B5F94); q = m.at(-5.2, 2.98, 1); q.cyl(-1.8, 0, 0, .9, .3, WOOD, **Q); q.ball(-1.8, 1.2, 0, 1.6, 0x3E7FA0, **Q); q.part(-1.8, 1.2, 0, 1.64, .5, 1.1, 0x6E9A4A, r=(0, 0, 30), shape=0, **Q)
        q.box(1, 0, .2, .2, 2.2, .2, GOLD, 'Metal', **Q); q.box(1, 2.1, .2, 2.4, .14, .14, GOLD, 'Metal', **Q); [q.cyl(1 + s*1.1, .7 + .2*s, .2, .9, .12, GOLD, 'Metal', **Q) for s in (-1, 1)]
        for i in range(5): m.box(5.4 + (i % 2)*2.8, (i//2 % 2)*2.6 if i < 4 else 0, .6 + (i//2)*.2 + (2.8 if i == 4 else 0), 2.6, 2.6, 2.6, shade(0x9A6E3E, rx.uniform(.9, 1.1)), 'WoodPlanks', r=(0, rx.uniform(-8, 8), 0))
        for i in range(3): m.part(1.4*i - 7, .6, 4.6, 3.2, 1.2, 1.2, CLOTH[i*2], 'Fabric', r=(0, 90, 0), shape=2)
    elif id_ == 'portugal':
        q = m.at(-7, 0, 3); q.box(0, 0, 0, 5, 1.6, 9, 0xC2A878, 'Sand'); q.part(0, 2.2, 0, 8, 1.8, 1.8, 0x9A7434, 'Metal', r=(0, 90, 0), shape=2); q.part(0, 2.2, -3.8, .8, 2.2, 2.2, 0xB58A40, 'Metal', r=(0, 90, 0), shape=2)
        q = m.at(6.6, 0, 3); [q.box(x, 0, 0, .5, 6, .5, WOOD, 'Wood') for x in (-2.6, 2.6)]; q.box(0, 5.8, 0, 6, .5, .6, WOOD, 'Wood'); q.box(0, 4.2, 0, .14, 1.6, .14, IRON, **Q); p = q.cyl(0, 2.6, 0, 2.4, 1.8, IRON, 'Metal', shadow=False); q.cyl(0, 4.3, 0, 2, .14, 0xFF7A2A, 'Neon', **Q); q.light(p, 0xFF8A3A, 16, 1.2, tag='AlwaysLight')
    elif id_ == 'priest':
        q = m.at(3.8, 0, .6); q.box(0, 0, 0, 1.2, 3.4, 1.2, WOOD, 'Wood'); q.part(0, 3.8, 0, 2.6, .24, 2, WOOD2, 'Wood', r=(18, 0, 0)); q.part(0, 4.02, 0, 2, .16, 1.5, CREAM, r=(18, 0, 0), **Q)
        for x in (-4.4, 7): planter(m.at(x, 0, 2))
    elif id_ == 'lopburi':
        q = m.at(-7, 0, 2.4, 20); [q.box(x, .1, 0, .24, .24, 12, IRON, 'Metal', shadow=False) for x in (-1.3, 1.3)]; [q.box(0, -.05, -5 + i*2, 4, .24, .7, WOOD, 'Wood', shadow=False) for i in range(6)]
        q.box(0, 1.1, 0, 3.6, 2.2, 5, WOOD2, 'WoodPlanks'); [q.part(s*1.5, .8, z, .4, 1.5, 1.5, IRON, 'Metal', shape=2, shadow=False) for s in (-1, 1) for z in (-1.5, 1.5)]
        for i in range(8): q.part(rx.uniform(-1.1, 1.1), 3.5 + rx.uniform(-.1, .5), rx.uniform(-1.8, 1.8), 1.2, 1, 1.1, (0xC87434, 0x6E6A62, 0xA07660)[i % 3], 'Slate', r=(rx.uniform(0, 60), rx.uniform(0, 90), 0), shadow=False)
        rack(m.at(7, 0, 3, -20), 3)
    elif id_ == 'bang':
        q = m.at(-6.6, 0, 1.5, 15); q.part(0, 2.4, 0, 2.6, .24, 10, WOOD2, 'WoodPlanks', r=(10, 0, 0)); [q.part(s*1.3, 2.8, 0, .24, 1, 10, WOOD, 'WoodPlanks', r=(10, 0, 0), shadow=False) for s in (-1, 1)]; q.part(0, 2.62, 0, 2.2, .14, 9.6, 0x6FB0C0, 'Glass', r=(10, 0, 0), **Q)
        [q.box(s*1.1, -.4, z, .4, 2.4 + z*-.17, .4, WOOD, 'Wood', shadow=False) for s in (-1, 1) for z in (-4, 4)]
        q = m.at(5.4, 0, 1.6); basket(q, 3, 1.4, 0xFFD24A, 9, .6); jar(q.at(3.4, 0, .6), .9); m.box(5, 0, 5, 4, 2, 2.4, WOOD2, 'WoodPlanks')
    elif id_ == 'mahout':
        q = m.at(-8, 0, 5); q.box(0, 0, 0, 6, 6, 6, WOOD2, 'WoodPlanks'); [q.box(0, 0, -3.6 - i*1.1, 5, 5 - i*1.2, 1.1, shade(WOOD2, .9), 'WoodPlanks') for i in range(4)]
        q = m.at(6.6, 0, 2.6); [q.part(rx.uniform(-.8, .8), .4 + .35*(i//4), -1.4 + (i % 4)*.8, 7, .4, .4, (0x8FAF4A, 0x7E9A48, 0xA8B85A)[i % 3], r=(0, rx.uniform(-6, 6), 0), shape=2, shadow=False) for i in range(12)]
        q = m.at(7, 0, -2.4); [q.ball((i % 3)*.9, .5 + (i//3)*.6, (i % 2)*.6, 1, 0xF0C93A, **Q) for i in range(6)]
    elif id_ == 'north':
        bench(m.at(-5.4, 0, 1.4, 20)); mortar(m.at(5.6, 0, 1)); jar(m.at(7.8, 0, 3), 1.1); haystack(m.at(13, 0, 7)); hen(m.at(3.2, 0, -2.6, 40)); hen(m.at(4.6, 0, -4, 200)); basket(m.at(-8, 0, -1.6), 2.6, 1.3, CREAM, 6, .8)
    elif id_ == 'shaman':
        q = m.at(0, 0, 5); q.box(0, 0, 0, 8, 2.4, 3.4, 0x3A3230, 'Slate'); q.box(0, 2.4, 0, 8.4, .2, 3.6, 0x4A2350, 'Fabric', shadow=False)
        candles(q.at(-2.4, 2.6, 0), 5); candles(q.at(2.4, 2.6, 0), 5); s = q.at(0, 2.6, 0); s.ball(0, .8, 0, 1.7, 0xE9E0C8, shadow=False); s.box(0, 0, -.3, 1, .6, .8, 0xE9E0C8, **Q); [s.ball(x, .8, -.72, .42, 0xB36BFF, 'Neon', **Q) for x in (-.36, .36)]
        p = m.at(6.4, 0, 1).cyl(0, 0, 0, 3, 2, IRON, 'Metal'); g = m.at(6.4, 0, 1).cyl(0, 1.96, 0, 2.6, .14, 0x9A4CFF, 'Neon', **Q); smoke(p, 0xB98AFF, 6, 1.8); m.light(p, 0xA05CFF, 18, 1.2, tag='AlwaysLight')
        for i in range(5): a = -2.2 + i*1.1; x, z = math.sin(a)*10, 3 + math.cos(a)*6; m.box(x, -1, z, .4, rx.uniform(5, 8), .4, 0x3A2A22, 'Wood'); m.box(x, 4, z, 1, 1.4, .1, (0xB23428, 0x6B3A63, CREAM)[i % 3], 'Fabric', **Q)
