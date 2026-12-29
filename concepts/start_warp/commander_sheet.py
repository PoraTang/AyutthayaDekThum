"""แผ่นเลือกแม่ทัพ   python commander_sheet.py <โฟลเดอร์รูปจาก commander.py> <โฟลเดอร์พัก>   แล้วถ่ายด้วย sheets_shoot.js"""
import os, re, sys
from PIL import Image
A, OUT = map(os.path.abspath, sys.argv[1:3]); D = os.path.dirname(os.path.abspath(__file__))
CSS = re.search(r"<!doctype.*?</style>", open(os.path.join(D, '..', 'scenery', 'misc_sheets.py'), encoding='utf8').read(), re.S).group(0)
H = CSS+'<h1>แม่ทัพของเรา แบบใหม่ เลือก 1 แบบ</h1><div class=sub>ภาพออกแบบ ยังไม่ลงเกม ทุกแบบถือของ้าวใบใหญ่ ผ้าคลุมปลิว</div>'
for i, (t, p) in enumerate((('ครุฑทอง', 'ปีกครุฑแดงทองกางหลัง หมวกหน้าครุฑ เกราะแดง'), ('พญานาค', 'นาคห้าเศียรชูหลัง ตาเรืองแสง เกราะเขียวน้ำทะเล'), ('ช้างเผือก', 'หมวกหัวช้าง งาคู่บนบ่า เกราะขาวทอง ผ้าคลุมแดง'), ('สิงห์ธงศึก', 'หัวสิงห์สองบ่า ธงชัยสี่ผืน เกราะน้ำเงินเข้ม')), 1):
    for s in 'fbe': Image.open(os.path.join(A, '%s%d.png' % (s, i))).convert('RGB').save(os.path.join(OUT, '%s%d.jpg' % (s, i)), quality=93)
    H += '<div class=card style="margin-top:24px"><div style="display:flex"><img src=f%d.jpg style="width:47.2%%"><div style="width:52.8%%;position:relative"><img src=e%d.jpg style="height:100%%;object-fit:cover"></div></div><div class=t style="position:relative"><b><span class=n>%d</span>%s</b><p>%s</p></div></div>' % (i, i, i, t, p)
H += '<h2>ด้านหลัง</h2><div style="display:grid;grid-template-columns:repeat(4,1fr);gap:14px">'+''.join('<div class=card><img src=b%d.jpg><div class=t><b style="text-align:center"><span class=n style="margin:0">%d</span></b></div></div>' % (i, i) for i in (1, 2, 3, 4))+'</div>'
open(os.path.join(OUT, '97-commander.html'), 'w', encoding='utf8').write(H)
