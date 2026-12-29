"""แผ่นเลือกแม่ทัพทรงอยุธยา   python commander2_sheet.py <โฟลเดอร์รูปจาก commander2.py> <โฟลเดอร์พัก>   แล้วถ่ายด้วย sheets_shoot.js"""
import os, re, sys
from PIL import Image
A, OUT = map(os.path.abspath, sys.argv[1:3]); D = os.path.dirname(os.path.abspath(__file__))
CSS = re.search(r"<!doctype.*?</style>", open(os.path.join(D, '..', 'scenery', 'misc_sheets.py'), encoding='utf8').read(), re.S).group(0)
H = CSS+'<h1>แม่ทัพของเรา เลือก 1 แบบ</h1><div class=sub>แนวภาพจำพระนเรศวร · ภาพออกแบบ ยังไม่ลงเกม</div>'
for i, (t, p) in enumerate((('เกราะดำทอง หมวกดำ', 'หมวกพระมาลาดำขลิบทอง เสื้อแดง ผ้าคลุมแดง'), ('เสื้อแดงลายทอง หมวกแดง', 'ขนนกขาว ผ้าคลุมน้ำเงิน ถือของ้าว'), ('เกราะทอง หมวกน้ำเงิน', 'พู่แดง ผ้าคลุมน้ำเงินเข้ม สีทองเด่นที่สุด'), ('เกล้ามวย เกี้ยวทอง', 'ไม่ใส่หมวก เห็นหน้าชัด เกราะแดง ผ้าคลุมดำ')), 1):
    for s in 'fhe': Image.open(os.path.join(A, '%s%d.png' % (s, i))).convert('RGB').save(os.path.join(OUT, '%s%d.jpg' % (s, i)), quality=93)
    H += '<div class=card style="margin-top:22px"><div style="display:grid;grid-template-columns:repeat(3,1fr)">%s</div><div class=t style="position:relative"><b><span class=n>%d</span>%s</b><p>%s</p></div></div>' % (''.join('<div style="height:492px;overflow:hidden"><img src=%s%d.jpg style="height:100%%;object-fit:cover"></div>' % (s, i) for s in 'hfe'), i, t, p)
for i in (1, 2, 3, 4): Image.open(os.path.join(A, 'b%d.png' % i)).convert('RGB').save(os.path.join(OUT, 'b%d.jpg' % i), quality=93)
H += '<h2>ด้านหลัง</h2><div style="display:grid;grid-template-columns:repeat(4,1fr);gap:14px">'+''.join('<div class=card><img src=b%d.jpg><div class=t><b style="text-align:center"><span class=n style="margin:0">%d</span></b></div></div>' % (i, i) for i in (1, 2, 3, 4))+'</div>'
open(os.path.join(OUT, '98-commander-thai.html'), 'w', encoding='utf8').write(H)
