"""รวมภาพของจิปาถะชุดที่สองเป็นแผ่น design/89-91   python misc_sheets2.py <รูปชิ้น> <รูปถนน> <โฟลเดอร์พัก>   แล้วถ่ายด้วย ../start_warp/sheets_shoot.js"""
import os, re, sys
from PIL import Image
from misc2 import IT2
A, B, OUT = map(os.path.abspath, sys.argv[1:4])
CSS = re.search(r"<!doctype.*?</style>", open(os.path.join(os.path.dirname(os.path.abspath(__file__)), 'misc_sheets.py'), encoding='utf8').read(), re.S).group(0)
def jpg(d, i, n): Image.open(os.path.join(d, 'shot_%d.png' % i)).convert('RGB').save(os.path.join(OUT, n), quality=92)
[jpg(A, i, 'm%d.jpg' % i) for i in range(1, 25)]; [jpg(B, i, 'r%d.jpg' % i) for i in (1, 2)]
card = lambda i: '<div class=card><img src=m%d.jpg><div class=t><b><span class=n>%d</span>%s</b><p>%s</p></div></div>' % (i, i+24, *IT2[i-1][:2])
def page(n, title, body): open(os.path.join(OUT, n+'.html'), 'w', encoding='utf8').write(CSS+'<h1>%s</h1><div class=sub>ภาพออกแบบ ยังไม่ลงเกม</div>' % title+body)
sec = lambda t, a, b: '<h2>%s</h2><div class=g>%s</div>' % (t, ''.join(card(i) for i in range(a-24, b-23)))
page('89-misc-3', 'ของตกแต่งเมือง ข้อ 25 ถึง 36', sec('ร้านและของกิน', 25, 30)+sec('งานช่างและของป่า', 31, 36))
page('90-misc-4', 'ของตกแต่งเมือง ข้อ 37 ถึง 48', sec('เด็ก สัตว์ การละเล่น', 37, 42)+sec('วัด งานบุญ แสงไฟ', 43, 48))
page('91-street-2', 'ถนนริมคลอง ใส่ของชุดใหม่', '<div style="display:grid;gap:24px;margin-top:26px">'+''.join('<div class=card><img src=r%d.jpg><div class=t><b>%s</b><p>%s</p></div></div>' % x for x in ((1, 'กลางวัน', 'ร้านร่ม เตาย่าง ร่มแขวนเหนือถนน และเรือไฟพญานาค'), (2, 'คืนวันงาน', 'โคมราว โคมดอกบัว เรือไฟ และโคมลอย')))+'</div>')
