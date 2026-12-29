"""รวมภาพของจิปาถะเป็นแผ่น design/84-86   python misc_sheets.py <รูปชิ้น> <รูปถนน> <โฟลเดอร์พัก>   แล้วถ่ายด้วย ../start_warp/sheets_shoot.js"""
import os, sys
from PIL import Image
from misc import IT
A, B, OUT = map(os.path.abspath, sys.argv[1:4]); CSS = '''<!doctype html><meta charset=utf8><style>*{box-sizing:border-box;margin:0}body{width:1400px;background:#f4ead4;color:#3a2415;font:26px/1.5 Loma,sans-serif;padding:40px}h1{font-size:54px;line-height:1.25}h2{font-size:40px;margin:34px 0 14px}.sub{color:#6e523c;font-size:28px;margin-top:6px}.g{display:grid;grid-template-columns:1fr 1fr;gap:22px}.card{background:#fffaf0;border:4px solid #3a2415;border-radius:18px;overflow:hidden}.card img{display:block;width:100%}.t{padding:12px 20px 16px}.t b{font-size:34px;display:block;line-height:1.35}.t p{color:#6e523c;font-size:28px}.n{display:inline-block;min-width:50px;padding:0 8px;height:50px;line-height:48px;border-radius:25px;background:#b01e1e;color:#fff;text-align:center;font-size:29px;margin-right:12px}</style>'''
def jpg(d, i, n): Image.open(os.path.join(d, 'shot_%d.png' % i)).convert('RGB').save(os.path.join(OUT, n), quality=92)
[jpg(A, i, 'm%d.jpg' % i) for i in range(1, 25)]; [jpg(B, i, 'r%d.jpg' % i) for i in (1, 2, 3)]
card = lambda i: '<div class=card><img src=m%d.jpg><div class=t><b><span class=n>%d</span>%s</b><p>%s</p></div></div>' % (i, i, *IT[i-1][:2])
def page(n, title, body): open(os.path.join(OUT, n+'.html'), 'w', encoding='utf8').write(CSS+'<h1>%s</h1><div class=sub>ภาพออกแบบ ยังไม่ลงเกม</div>' % title+body)
sec = lambda t, a, b: '<h2>%s</h2><div class=g>%s</div>' % (t, ''.join(card(i) for i in range(a, b+1)))
page('84-misc-1', 'ของตกแต่งเมือง ข้อ 1 ถึง 12', sec('ตลาด', 1, 6)+sec('บ้านคน', 7, 12))
page('85-misc-2', 'ของตกแต่งเมือง ข้อ 13 ถึง 24', sec('ริมน้ำ', 13, 16)+sec('วัดและวัง', 17, 20)+sec('กลางคืนและงานวัด', 21, 24))
page('86-street-before-after', 'ถนนริมคลอง ก่อนและหลังใส่ของ', '<div style="display:grid;gap:24px;margin-top:26px">'+''.join('<div class=card><img src=r%d.jpg><div class=t><b>%s</b><p>%s</p></div></div>' % x for x in ((1, 'ก่อน', 'ถนนโล่ง ไม่มีของตกแต่ง'), (2, 'หลัง ตอนกลางวัน', 'แผงร่ม พวงมาลัย ธงราว เรือเก็บบัว ยอยักษ์ และถนนอิฐ'), (3, 'หลัง คืนวันงาน', 'โคมลอยเต็มฟ้า โคมราวและโคมดอกบัวติดไฟ')))+'</div>')
