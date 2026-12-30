"""แผ่นผมพริ้วและหัวหน้าโจร   python sheets2.py <soft.json> <ภาพผม> <ภาพคน> <โฟลเดอร์ html>"""
import sys, os, json
from sheets import CSS
D = json.load(open(sys.argv[1])); H, P, O = map(os.path.abspath, sys.argv[2:5]); os.makedirs(O, exist_ok=True)
im = lambda d, f: '<img src="file://%s/%s.png">' % (d, f)
def page(f, h, s, cols, cards, st=''): open(os.path.join(O, f+'.html'), 'w').write(CSS+'<style>%s</style><h1>%s</h1><p>%s</p><div class=g style="grid-template-columns:repeat(%d,1fr)">%s</div>' % (st, h, s, cols, ''.join(cards)))
card = lambda k, n: '<div class=c><div class=i><div>%s</div><div>%s</div></div><div class=t><span class=n>%s</span>%s</div></div>' % (im(H, '%03df' % k), im(H, '%03db' % k), n, D[str(k)]['name'])
page('110-hair-soft', 'ทรงผมใหม่ 12 ทรง ปั้นใหม่ให้พริ้ว', 'ซ้าย ด้านหน้า · ขวา ด้านหลัง', 2, [card(100+i, i) for i in range(1, 13)])
page('111-hair-modern-soft', 'ผมทันสมัย 30 ทรง ปั้นใหม่ให้พริ้ว', 'ทรงเดิมในเกม ปั้นใหม่ทุกทรง · ซ้าย ด้านหน้า · ขวา ด้านหลัง', 3, [card(i, i) for i in range(1, 31)], '.t{font-size:23px!important;padding:8px 12px!important}.n{min-width:42px!important;height:42px!important;font-size:24px!important}')
page('112-boss-mix', 'หัวหน้าโจรเขาควาย ผสมแบบเดิม', 'หัวควาย เขาใหญ่ แอกพาดบ่า มาจากแบบเดิม · หน้า เครา ผ้าคลุม ขนสัตว์ มาจากแบบ ก', 1, ['<div class=c><div class=i>%s</div></div>' % ''.join('<div>%s<span class="b%s">%s</span></div>' % (im(P, k), c, t) for k, t, c in r) for r in ((('6oa', 'เดิม', ' o'), ('6ka', 'แบบ ก', ' o')), (('6xa', 'ใหม่ ด้านหน้า', ''), ('6xb', 'ใหม่ ด้านหลัง', '')))])
