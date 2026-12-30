"""รังโจรลิงก่อนถึงลพบุรี -> src/shared/MonkeyArt.lua กับ tools/monkey_weapons.json   python tools/monkeyart.py
จ่าฝูงและลูกน้องมาจาก concepts/mini_boss/monkey.py (ภาพ design/101-monkey-bandits.png แบบ 1)  พ่อค้าแช่มอยู่ในไฟล์นี้"""
import os, sys, json
import sitaart as SA, monkey
from sitaart import FA, ROOT, body
from body import *
ME = sys.modules[__name__]; FA.MODS = FA.MODS+(monkey, ME); FA.GLOW |= {0xFFC23A}
# หัวลิงขยับกับหัว หางเกาะสะโพก ถุงเกาะหลัง   เท้าใช้รองเท้าสีเนื้อของหุ่นแทน
monkey.ape = FA.tagged(monkey.ape, 'Head'); monkey.tail = FA.tagged(monkey.tail, 'LowerTorso'); monkey.paws = FA.tagged(monkey.paws, 'skip'); wrapc_ = monkey.wrapc; monkey.wrapc = lambda c: FA.tagged(wrapc_(c), 'Head')
def cham():     # แช่ม พ่อค้าหาบของที่โดนลิงปล้น
    m = M(); base(m); H = fig(m, SK2, ('chong', 0x3E5F7A, 0x2A4054), 0xD9C49A, 1, (1.45, 2.5, -1.0), (-1.5, 2.0, -.5), w=1.02, shoe=0x6B4226); sash(m, 0xB3261E, GOLD, 1.02); drape(m, 0xB3261E, 0xF1E6CE)
    head(m, SK2, 'crew', 0x3A2A22, 'curl', face='old', hat=ngop)
    with hold(m, H['R']): staff(m, 2.2, 2.3, 0x8A6A3A)
    return m
def run(fn, **k):
    lim = [(q, q.limb) for q in (monkey, ME)]
    def limb_(m, *a, **kw): n = len(m.out); FA.real['limb'](m, *a, **kw); [o.update(limb=1) for o in m.out[n:]]
    for q, _ in lim: q.limb = limb_
    try: t = SA.run(fn, **k)
    finally:
        for q, v in lim: q.limb = v
    return t
def toes(t, w=1.):      # นิ้วเท้าลิง
    r = ',\n'.join('{"%sLowerLeg","B",%s,-.8,-.86,.27,.2,.34,0,0,0,"E5A98A"}' % (s, FA.n(x)) for s in ('Left', 'Right') for x in (-.33, 0, .33)); a, b = t.split(' p = {\n', 1); return a+' p = {\n'+r+',\n'+b
def foe(i):
    def f():
        keep = monkey.fig; monkey.fig = lambda *a, **k: keep(*a, **{**k, 'shoe': monkey.FC})
        try: (monkey.k1 if i == 0 else lambda: monkey.minion(i-1))()
        finally: monkey.fig = keep
    return f
def bunch(t):      # ลิงไม้พลองใช้สองมือตี กล้วยจึงเหน็บเอวแทนถือ
    M = FA.Rec()
    with M.at(-.62, 2.2, -.74, 0, .95): [monkey.banana(M, .1*i, .1*i, -.1*i, 1.2, (0, 30*i, 20*i)) for i in range(3)]
    r = ',\n'.join(FA.row('LowerTorso', o, o['c']-FA.V(*FA.REST['LowerTorso']), o['s'], o['R']) for o in M.out); a, b = t.split(' p = {\n', 1); return a+' p = {\n'+r+',\n'+b
def club(m): m.cy(0, -2.4, 0, .3, 4.8, 0x8A6A3A); [m.cy(0, -2+.9*i, 0, .37, .1, 0x5A4022) for i in range(5)]
if __name__ == '__main__':
    out = ['-- สร้างจาก tools/monkeyart.py (อย่าแก้ตรงนี้): จ่าฝูงลิง ลูกน้องลิง และพ่อค้าแช่ม', 'local A = {}']
    for k, fn, kw in (('kong', foe(0), dict(foe=True)), ('mk1', foe(1), dict(foe=True)), ('mk2', foe(2), dict(foe=True)), ('mk3', foe(3), dict(foe=True)), ('cham', cham, {})): t = run(fn, **kw); t = toes(t) if kw else t; t = bunch(t) if k == 'mk3' else t; print(k, t.count('\n'), t[:120].replace('\n', ' ')); out.append('A.%s = %s' % (k, t))
    open(os.path.join(ROOT, 'src', 'shared', 'MonkeyArt.lua'), 'w', encoding='utf8', newline='\n').write('\n'.join(out+['return A', '']))
    json.dump({k: dict(Main=FA.weapon(f)) for k, f in (('foe_mace', monkey.krabong), ('foe_sling', monkey.sling), ('foe_club', club))}, open(os.path.join(ROOT, 'tools', 'monkey_weapons.json'), 'w'))
