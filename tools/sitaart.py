"""คนของบ้านสีทาและโจรเขาควาย -> src/shared/SitaArt.lua กับ tools/sita_weapons.json   python tools/sitaart.py
ลุงเส็งและโจรเขาควายมาจาก concepts/mini_boss/mini.py  ยายบัวและลูกน้องอยู่ในไฟล์นี้"""
import os, sys, json
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
for d in ('npcs', 'war_gate', 'class_yant', 'skill_masters', 'boss_tiger', 'mini_boss'): sys.path.insert(0, os.path.join(ROOT, 'concepts', d))
import foeart as FA, body, foes, fx, war, people, boss, mini
from body import *
FA.GLOW |= {0xFF9A3A}; ME = sys.modules[__name__]; FA.MODS = FA.MODS+(fx, war, people, boss, mini, ME)
DK, DK2, RD, HORN, PLUM = 0x47414A, 0x2F2A32, 0xB3261E, 0x8E8078, 0x5A3A6A
def bua():      # ยายบัว ผู้เฒ่าหมอยา: เสื้อขาวแขนยาว ผ้าซิ่นม่วง สไบม่วงอ่อน ถือตะกร้าสมุนไพร
    m = M(); base(m); H = fig(m, PALE, ('sarong', PLUM, 0xC9A050), 0xF1EBDC, 2, (1.3, 2.75, -1.15), (-1.5, 1.95, -.5), w=1.04); sabai(m, 0x8A6AA0, 0xC9A050, 1.06); sash(m, 0x3E2A4A, 0xC9A050, 1.05, 0)
    head(m, PALE, 'bun', 0xC8C4BC, face='granny', hat=flower(0xF0A8C0), hd=1.05); beads(m, 0x7A4A2A, pend=GOLD); arms(m, H, GOLD, (.84, .94))
    x, y, z = H['R']; m.cy(x, y-.55, z-.35, 1.15, .5, 0xB08E55); m.cy(x, y-.1, z-.35, 1.28, .12, 0xD0B070); [m.ball(x+a, y+.12, z-.35+b, .42, c) for a, b, c in ((-.25, .1, 0x5E8A3C), (.2, .18, 0x7FA84A), (0, -.22, 0x4C7A34), (.24, -.16, 0xE8517A))]
    return m
def horns(m, k=1., c=HORN):      # คาดหัวเขาควายเล็ก
    m.cy(0, .8, 0, 1.44, .22, RD); m.b(0, .8, .42, 1.28, .22, .58, RD); m.bc(0, .91, -.73, .3, .28, .08, GOLD, (0, 0, 45))
    for q in (-1, 1): Q = [(q*.58, .98, 0), (q*1.0*k, 1.1, .05), (q*1.28*k, 1.5, 0), (q*1.24*k, 1.95, -.12)]; [limb(m, a, b, .3-.07*i, .3-.07*i, c, 1+.1*i, .08) for i, (a, b) in enumerate(zip(Q, Q[1:]))]; m.b(q*.66, .92, 0, .14, .32, .34, GOLD)
def g1():      # ลูกน้องมีด: เสื้อกั๊กเทา โจงแดงคล้ำ
    m, H = foes.foe(SK2, None, ('chong', 0x6A1F1C, 0xC98A3A), 1.04, 0, hat=horns, beard='curl'); foes.vest(m, DK, 0xC98A3A); sash(m, RD, GOLD, 1.04); arms(m, H, LTH); m.bar((-.8, 3.95, -.6), (.8, 2.5, -.62), .3, .1, LTH); foes.wp(m, H['R'], machete, -20, -6); return m
def g2():      # ลูกน้องตัวใหญ่ถือขวาน: คลุมหนังควายบ่าเดียว
    m, H = foes.foe(SK3, None, ('chong', 0x33303A, 0x8E8078), 1.16, 0, hair='bald', beard='full', hat=lambda m: horns(m, 1.15, 0xCFC4A8)); sash(m, 0x6A1F1C, GOLD, 1.16); m.b(1.35, 3.98, 0, 1.3, .42, 1.34, DK); m.b(1.5, 3.7, 0, 1.24, .3, 1.36, DK2); m.bar((.95, 3.9, -.62), (-.9, 2.5, -.66), .42, .12, DK); arms(m, H, 0x6A1F1C); foes.wp(m, H['R'], axe, -20, -8); return m
def hatchet(m):      # ขวานมือเดียวตามแบบ
    with m.at(k=1.15): axe(m)
def seng(): return mini.seng(False)
def boss1(): return mini.u1()
def run(fn, **k):
    mods = [q for q in (people, fx, boss, mini, ME) if hasattr(q, 'limb')]; keep = [q.limb for q in mods]
    def limb_(m, *a, **kw): n = len(m.out); FA.real['limb'](m, *a, **kw); [o.update(limb=1) for o in m.out[n:]]
    for q in mods: q.limb = limb_
    try: return FA.person(fn, **k)
    finally:
        for q, v in zip(mods, keep): q.limb = v
if __name__ == '__main__':
    out = ['-- สร้างจาก tools/sitaart.py (อย่าแก้ตรงนี้): คนบ้านสีทา ลูกน้องโจร และโจรเขาควาย', 'local A = {}']
    for k, fn, kw in (('bua', bua, {}), ('seng', seng, {}), ('sb1', g1, dict(foe=True)), ('sb2', g2, dict(foe=True)), ('buffalo', boss1, dict(foe=True))): t = run(fn, **kw); print(k, t.count('\n'), t[:170].replace('\n', ' ')); out.append('A.%s = %s' % (k, t))
    open(os.path.join(ROOT, 'src', 'shared', 'SitaArt.lua'), 'w', encoding='utf8', newline='\n').write('\n'.join(out+['return A', '']))
    json.dump(dict(foe_pestle=dict(Main=FA.weapon(mini.pestle)), foe_hatchet=dict(Main=FA.weapon(hatchet))), open(os.path.join(ROOT, 'tools', 'sita_weapons.json'), 'w'))
