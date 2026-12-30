"""แผ่นเทียบผมรุ่น 3 (lock.py) กับรอบก่อน   python sheets3.py <soft.json> <ภาพ> <โฟลเดอร์ html>"""
import sys, os, json
from sheets import CSS
D = json.load(open(sys.argv[1])); H, O = map(os.path.abspath, sys.argv[2:4]); C = []
for k in (int(x) for x in D):
    C.append('<div class=c><div class=i>%s</div><div class=t>%s</div></div>' % (''.join('<div><img src="file://%s/%s%03d%s.png"><span class="b%s">%s</span></div>' % (H, p, k, v, c, t) for p, v, c, t in (('o', 'f', ' o', 'รอบที่แล้ว'), ('n', 'f', '', 'ใหม่ ด้านหน้า'), ('n', 'b', '', 'ใหม่ ด้านหลัง'))), D[str(k)]['name']))
open(os.path.join(O, '113-hair-v3.html'), 'w').write(CSS+'<h1>ผมปั้นใหม่ ลองก่อน 8 ทรง</h1><p>ช่อผมโปร่ง ปลายเรียวพริ้ว มีประกายเงา</p><div class=g style="grid-template-columns:1fr">%s</div>' % ''.join(C))
