"""แผ่นเลือกตัวละครฉากเปิดเรื่อง   python cast_sheet.py <โฟลเดอร์รูปจาก cast.py> <โฟลเดอร์พัก>   แล้วถ่ายด้วย sheets_shoot.js"""
import os, re, sys
from PIL import Image
A, OUT = map(os.path.abspath, sys.argv[1:3]); D = os.path.dirname(os.path.abspath(__file__))
CSS = re.search(r"<!doctype.*?</style>", open(os.path.join(D, '..', 'scenery', 'misc_sheets.py'), encoding='utf8').read(), re.S).group(0)
S = [('1 เรา ทหารเอกออกรบ', 'หน้าและผมเป็นของผู้เล่นแต่ละคน เลือกแค่ชุดกับอาวุธ', ('เกราะเงิน ผ้าแดง', 'ดาบเดี่ยว พู่แดงบนหมวก'), ('เสื้อแดงดาบคู่', 'ไม่ใส่เกราะ ผ้าคาดหัว สายลุย'), ('เกราะดำทอง', 'ง้าวยาว หมวกเขาทอง')),
     ('2 ขุนศึกที่ฟันเราตกม้า', 'ตัวร้ายของฉากพลาดท่า', ('หน้ากากเหล็กดำ', 'ตาส้มเรืองแสง ผ้าคลุมแดง'), ('ขุนดาบคู่', 'โพกผ้าขาว ขนนกยูง เคราดก'), ('คลุมหนังเสือดาว', 'หอกยาว เกราะเขียว')),
     ('3 ทหารข้าศึก', 'สู้ในสนามรบ เฝ้ากรง และไล่ตามเราในป่า', ('ชุดแดง', 'เหมือนโจรพม่าที่มีในเกมแล้ว'), ('ชุดน้ำเงิน', 'หอกกับโล่กลม หมวกแดง'), ('ชุดดำถือคบไฟ', 'ปิดหน้า เห็นไฟชัดตอนกลางคืน')),
     ('4 แม่ทัพของเรา', 'ขี่ช้างนำทัพตอนต้นเรื่อง', ('เกราะทอง', 'ชฎาทอง ผ้าคลุมแดง'), ('ชุดขาวทอง', 'ลอมพอกขาว ผ้าคลุมน้ำเงิน'), ('ขุนพลเฒ่า', 'เคราขาว เกราะแดงเข้ม')),
     ('5 เรา ตอนถูกจับและหนี', 'ใช้ตั้งแต่ในกรงจนตื่นที่บ้านสีทา', ('เสื้อขาวขาด', 'พันแขนพันหัว'), ('พันแผลที่อก', 'โซ่ขาดติดแขนข้างเดียว'), ('เสื้อเชลย', 'ผ้ากระสอบ โซ่ขาดสองข้าง'))]
H = CSS+'<style>.g3{display:grid;grid-template-columns:1fr 1fr 1fr;gap:18px;margin-top:14px}.t{padding:10px 16px 14px}.t b{font-size:32px}.t p{font-size:26px}</style><h1>ตัวละครฉากเปิดเรื่อง เลือกข้อละ 1 แบบ</h1><div class=sub>ภาพออกแบบ ยังไม่ลงเกม</div>'
for i, (t, s, *O) in enumerate(S, 1):
    H += '<h2 style="margin-bottom:0">%s</h2><div class=sub style="margin-top:0">%s</div><div class=g3>' % (t, s)
    for l, th, (a, b) in zip('abc', 'กขค', O): Image.open(os.path.join(A, '%d%s.png' % (i, l))).convert('RGB').save(os.path.join(OUT, '%d%s.jpg' % (i, l)), quality=93); H += '<div class=card><img src=%d%s.jpg><div class=t><b><span class=n>%d%s</span>%s</b><p>%s</p></div></div>' % (i, l, i, th, a, b)
    H += '</div>'
open(os.path.join(OUT, '96-intro-cast.html'), 'w', encoding='utf8').write(H)
