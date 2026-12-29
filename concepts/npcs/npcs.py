"""python npcs.py [ชื่อแผ่น] = ภาพเต็ม   python npcs.py t [มุม] [ชื่อแผ่น] = ภาพทดสอบ"""
from body import *
import importlib
G = []; B = (2.9, 7.7, 0)
for mod, var, name, pre in (('quest', 'Q', 'quest', 'NPC'), ('town', 'T', 'town', 'ชาวเมือง'), ('foes', 'E', 'foe', 'ศัตรู'), ('ghosts', 'X', 'ghost', 'ผี')):
    try: L = getattr(importlib.import_module(mod), var)
    except ModuleNotFoundError: continue
    for i in range(0, len(L), 8): G.append((name+'_%d' % (i//8+1), pre, i+1, L[i:i+8], (3.1, 9.6, 0) if name == 'ghost' else B))
if __name__ == '__main__': a = sys.argv[1:]; sheets(G, a[2:] or None, int(a[1]) if len(a) > 1 else -26) if a[:1] == ['t'] else sheets(G, a or None)
