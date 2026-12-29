"""แปลงอาจารย์ 8 คนจาก concepts/skill_masters/people.py เป็น src/shared/MasterArt.lua   python tools/masterart.py"""
import os, sys
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
for d in ('npcs', 'war_gate', 'class_yant', 'skill_masters'): sys.path.insert(0, os.path.join(ROOT, 'concepts', d))
import foeart as FA, fx, war, people
FA.GLOW |= {0xFF5A1E, 0xFF8A1E, people.CY, people.BL, people.VI, people.OR, people.EM, people.LG, 0x3FB4FF, 0xFFD24A}
FA.MODS = FA.MODS+(fx, war, people)
IDS = ('tiger', 'shade', 'fire', 'naga', 'fist', 'stone', 'hawk', 'bolt')
def run(i):
    keep = people.limb, fx.limb
    def limb(m, *a, **k): n = len(m.out); FA.real['limb'](m, *a, **k); [o.update(limb=1) for o in m.out[n:]]
    people.limb = fx.limb = limb
    try: return FA.person(people.T[i], side=True)
    finally: people.limb, fx.limb = keep
out = ['-- สร้างจาก tools/masterart.py (อย่าแก้ตรงนี้): หน้าตาอาจารย์ 8 คนตามภาพใน concepts/skill_masters', 'local A = {}']
for i, k in enumerate(IDS): t = run(i); print(k, t.count('\n'), len(t)); out.append('A.m_%s = %s' % (k, t))
open(os.path.join(ROOT, 'src', 'shared', 'MasterArt.lua'), 'w', encoding='utf8', newline='\n').write('\n'.join(out+['return A', '']))
