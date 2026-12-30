"""รังโจรลิงก่อนถึงลพบุรี -> src/shared/MonkeyArt.lua กับ tools/monkey_weapons.json   python tools/monkeyart.py
จ่าฝูงและลูกน้องมาจาก concepts/mini_boss/monkey.py (ภาพ design/101-monkey-bandits.png แบบ 1)  พ่อค้าแช่มอยู่ในไฟล์นี้"""
import os, sys, json
import sitaart as SA, monkey
from sitaart import FA, ROOT, body
from body import *
ME = sys.modules[__name__]; FA.MODS = FA.MODS+(monkey, ME); FA.GLOW |= {0xFFC23A}
def cham():     # แช่ม พ่อค้าหาบของที่โดนลิงปล้น
    m = M(); base(m); H = fig(m, SK2, ('chong', 0x3E5F7A, 0x2A4054), 0xD9C49A, 1, (1.45, 2.5, -1.0), (-1.5, 2.0, -.5), w=1.02, shoe=0x6B4226); sash(m, 0xB3261E, GOLD, 1.02); drape(m, 0xB3261E, 0xF1E6CE)
    head(m, SK2, 'crew', 0x3A2A22, 'curl', face='old', hat=ngop)
    with hold(m, H['R']): staff(m, 2.2, 2.3, 0x8A6A3A)
    return m
monkey.wrapc = (lambda f: lambda c: FA.tagged(f(c), 'Head'))(monkey.wrapc)
if __name__ == '__main__':
    out = ['-- สร้างจาก tools/monkeyart.py (อย่าแก้ตรงนี้): จ่าฝูงลิง ลูกน้องลิง และพ่อค้าแช่ม', 'local A = {}']; W = {}
    for k, fn, arm in (('kong', monkey.k1, 'foe_mace'), ('mk1', lambda: monkey.minion(0), 'foe_sling'), ('mk2', lambda: monkey.minion(1), 'foe_knife'), ('mk3', lambda: monkey.minion(2), 'foe_club'), ('cham', cham, 0)):
        print(k); t, w = SA.EX.person(fn, foe=bool(arm)); out.append('A.%s = %s' % (k, t)); W.update({arm: dict(Main=w)} if arm else {})
    open(os.path.join(ROOT, 'src', 'shared', 'MonkeyArt.lua'), 'w', encoding='utf8', newline='\n').write('\n'.join(out+['return A', '']))
    json.dump(W, open(os.path.join(ROOT, 'tools', 'monkey_weapons.json'), 'w'))
