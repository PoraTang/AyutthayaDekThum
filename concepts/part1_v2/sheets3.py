"""แผ่นผมรุ่น 3 (lock.py) ครบ 75 ทรง   python sheets3.py <soft.json> <ภาพ> <โฟลเดอร์ html>"""
import sys, os, json
from sheets import CSS
D = json.load(open(sys.argv[1])); H, O = map(os.path.abspath, sys.argv[2:4]); os.makedirs(O, exist_ok=True)
im = lambda k, v: '<img src="file://%s/%03d%s.png">' % (H, k, v)
card = lambda k, n: '<div class=c><div class=i><div>%s</div><div>%s</div></div><div class=t><span class=n>%s</span>%s</div></div>' % (im(k, 'f'), im(k, 'b'), n, D[str(k)]['name'])
def page(f, h, cards): open(os.path.join(O, f+'.html'), 'w').write(CSS+'<h1>%s</h1><p>ซ้าย ด้านหน้า · ขวา ด้านหลัง · เปลี่ยนสีผมได้ในหน้าสร้างตัว</p><div class=g style="grid-template-columns:repeat(2,1fr)">%s</div>' % (h, ''.join(cards)))
page('114-hair-modern-a', 'ผมทันสมัย (1-15)', [card(i, i) for i in range(1, 16)])
page('115-hair-modern-b', 'ผมทันสมัย (16-30)', [card(i, i) for i in range(16, 31)])
page('116-hair-new', 'ทรงผมใหม่ 12 ทรง', [card(100+i, i) for i in range(1, 13)])
page('117-hair-old', 'ผมเก่าในเกม ปั้นใหม่ 21 ทรง', [card(k, i+1) for i, k in enumerate(k for k in map(int, D) if 200 < k < 230)])
page('118-hair-ancient', 'ทรงโบราณ ปั้นใหม่ 12 ทรง', [card(230+i, i) for i in range(1, 13)])
