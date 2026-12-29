"""แผ่น design/101-monkey-bandits   python monkey_sheet.py <โฟลเดอร์รูปจาก monkey.py> <โฟลเดอร์พัก>   แล้วถ่ายด้วย ../start_warp/sheets_shoot.js"""
import os, re, sys
from PIL import Image
D = os.path.dirname(os.path.abspath(__file__)); A, OUT = map(os.path.abspath, sys.argv[1:3])
CSS = re.search(r"<!doctype.*?</style>", open(os.path.join(D, '..', 'scenery', 'misc_sheets.py'), encoding='utf8').read(), re.S).group(0)
for n in ['g1']+[t+str(i) for t in 'fbh' for i in (1, 2, 3)]: Image.open(os.path.join(A, n+'.png')).convert('RGB').save(os.path.join(OUT, n+'.jpg'), quality=92)
T = lambda t, p, n='': '<div class=t><b>%s%s</b><p>%s</p></div>' % (n and '<span class=n>%s</span>' % n, t, p)
trio = lambda i, t, p: '<div class=card style="margin-top:26px"><div style="display:grid;grid-template-columns:900fr 560fr 560fr">%s</div>%s</div>' % (''.join('<img src=%s%d.jpg>' % (k, i) for k in 'fbh'), T(t, p, i))
open(os.path.join(OUT, '101-monkey-bandits.html'), 'w', encoding='utf8').write(CSS+'<h1>รังโจรลิง ก่อนถึงลพบุรี</h1><div class=sub>มินิบอสเลือก 1 แบบ ภาพออกแบบ ยังไม่ลงเกม</div>'+trio(1, 'จ่าฝูงลิง', 'ลิงยักษ์ตัวจริง หงอนทอง แบกถุงของที่ขโมยมา กระบองเหล็ก ทุบพื้นหนัก')+trio(2, 'โจรคลุมหนังลิง', 'คนใส่หัวลิง กรงเล็บเหล็กสองมือ กระโดดตะปบ วิ่งไว')+trio(3, 'โจรหน้ากากโขน', 'คนใส่หน้ากากลิงแบบโขน ถือตรีสามง่าม ปาเปลือกกล้วยให้ลื่น')
    +'<div class=card style="margin-top:26px"><img src=g1.jpg>%s</div>' % T('ลูกน้องลิง', 'ใช้ได้กับมินิบอสทุกแบบ: ลิงหนังสติ๊กยิงไกล ลิงมีดพร้า และลิงไม้พลอง'))
