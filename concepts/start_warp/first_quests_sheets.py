"""รวมภาพเควสช่วงแรกเป็นแผ่น design/92-93   python first_quests_sheets.py <รูปคน> <รูปฉาก> <โฟลเดอร์พัก>   แล้วถ่ายด้วย sheets_shoot.js"""
import os, re, sys
from PIL import Image
A, B, OUT = map(os.path.abspath, sys.argv[1:4]); H = os.path.dirname(os.path.abspath(__file__))
CSS = re.search(r"<!doctype.*?</style>", open(os.path.join(H, '..', 'scenery', 'misc_sheets.py'), encoding='utf8').read(), re.S).group(0)
def jpg(d, i, n): Image.open(os.path.join(d, 'shot_%d.png' % i)).convert('RGB').save(os.path.join(OUT, n), quality=92)
[jpg(A, i, 'a%d.jpg' % i) for i in range(1, 5)]; [jpg(B, i, 'b%d.jpg' % i) for i in range(1, 4)]
def card(i, t, p, n=''): return '<div class=card><img src=%s.jpg><div class=t><b>%s%s</b><p>%s</p></div></div>' % (i, n and '<span class=n>%s</span>' % n, t, p)
def page(n, title, body): open(os.path.join(OUT, n+'.html'), 'w', encoding='utf8').write(CSS+'<h1>%s</h1><div class=sub>ภาพออกแบบ ยังไม่ลงเกม</div><div style="display:grid;gap:24px;margin-top:26px">%s</div>' % (title, body))
page('92-first-quests', 'เควสช่วงแรก บ้านสีทาถึงลพบุรี', '<div style="width:900px;margin:0 auto">'+card('a1', 'ลุงเส็ง ช่างตีเหล็กบ้านสีทา', 'ตีดาบทองแดง ดาบเล่มแรกของเรา')+'</div>'+card('b1', 'ตามจับม้าที่โจรทิ้งไว้', 'ตามรอยกีบไปในทุ่ง ถือหญ้าค่อย ๆ เดินเข้าหา')+card('b2', 'ขี่กลับหมู่บ้าน', 'ม้าเป็นของเราแล้ว')+card('b3', 'บุกรังโจรก่อนถึงลพบุรี', 'ลูกน้องห้าคน และมินิบอสหนึ่งตัว ในภาพใช้แบบ 1'))
page('93-miniboss', 'มินิบอสตัวแรก เลือก 1 แบบ', '<div style="display:grid;gap:24px;width:1100px;margin:0 auto">'+card('a2', 'ไอ้หมี', 'ตัวใหญ่ คลุมหนังหมี กระบองหนาม ตีช้าแต่แรง', '1')+card('a3', 'อีกาดำ', 'ดาบโค้งคู่ เสื้อขนกา วิ่งไว ฟันรัว', '2')+card('a4', 'ไอ้เพลิง', 'คบไฟกับโล่ไม้ ขว้างหม้อน้ำมัน พื้นติดไฟ', '3')+'</div>')
