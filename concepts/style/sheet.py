"""แผ่น design/103-style   python concepts/style/sheet.py <โฟลเดอร์รูปจาก shoot.js> <โฟลเดอร์พัก>   แล้วถ่ายด้วย ../start_warp/sheets_shoot.js"""
import os, re, sys
from PIL import Image
D = os.path.dirname(os.path.abspath(__file__)); A, OUT = map(os.path.abspath, sys.argv[1:3]); os.makedirs(OUT, exist_ok=True)
CSS = re.search(r"<!doctype.*?</style>", open(os.path.join(D, '..', 'scenery', 'misc_sheets.py'), encoding='utf8').read(), re.S).group(0)
for i in range(4): [Image.open(os.path.join(A, f'{i}_{c}.png')).convert('RGB').save(os.path.join(OUT, f'{i}_{c}.jpg'), quality=93) for c in ('wide', 'duo')]
card = lambda i, n, t, p: '<div class=card style="margin-top:26px"><div style="display:grid;grid-template-columns:1fr 1fr">%s</div><div class=t><b>%s%s</b><p>%s</p></div></div>' % (''.join(f'<img src={i}_{c}.jpg>' for c in ('wide', 'duo')), n and f'<span class=n>{n}</span>', t, p)
open(os.path.join(OUT, '103-style.html'), 'w', encoding='utf8').write(CSS+'<h1>แนวหน้าตาเกมใหม่</h1><div class=sub>คน ศัตรู บ้าน และแมพ เลือก 1 แนว ภาพออกแบบ ยังไม่ลงเกม</div>'
    + card(0, '', 'ตอนนี้', 'โมเดลที่อยู่ในเกม: ตัวเป็นกล่อง แขนหนา หน้าแบน') + card(1, '1', 'เหลี่ยมคม', 'เหลี่ยมเหมือนเดิมแต่มีทรง ไหล่กว้างเอวคอด ดูเท่ เข้ากับผีและบอสที่เลือกไว้')
    + card(2, '2', 'มนการ์ตูน', 'หัวโต ตัวเล็ก ผิวเนียน ดูน่ารัก โจรจะดูไม่น่ากลัวเท่าแนวอื่น') + card(3, '3', 'สมส่วน', 'รูปร่างใกล้คนจริง ใบไม้และหญ้าละเอียด หนักเครื่องมือถือที่สุด'))
