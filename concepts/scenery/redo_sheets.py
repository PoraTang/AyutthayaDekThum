"""รวมภาพชุดใหม่เป็นแผ่น design/84-86 89-94   python redo_sheets.py <รูปบอส> <รูปของตกแต่ง> <รูปฉาก> <โฟลเดอร์พัก>   แล้วถ่ายด้วย ../start_warp/sheets_shoot.js"""
import os, re, sys
from PIL import Image
import misc, misc2
A, B, C, OUT = map(os.path.abspath, sys.argv[1:5]); IT = misc.IT+misc2.IT2
CSS = re.search(r"<!doctype.*?</style>", open(os.path.join(os.path.dirname(os.path.abspath(__file__)), 'misc_sheets.py'), encoding='utf8').read(), re.S).group(0)
def jpg(p, n): Image.open(p).convert('RGB').save(os.path.join(OUT, n+'.jpg'), quality=92)
[jpg(os.path.join(A, '%s%d.png' % (s, i)), '%s%d' % (s, i)) for s in 'fbh' for i in range(1, 5)]; [jpg(os.path.join(A, 's%d.png' % i), 's%d' % i) for i in (1, 2, 3)]
[jpg(os.path.join(B, 'm%d.png' % i), 'm%d' % i) for i in range(1, 49)]; [jpg(os.path.join(C, d, 'shot_%d.png' % i), d+str(i)) for d, n in (('quest', 3), ('s1', 2), ('s2', 2)) for i in range(1, n+1)]
def page(n, title, body): open(os.path.join(OUT, n+'.html'), 'w', encoding='utf8').write(CSS+'<h1>%s</h1><div class=sub>ภาพออกแบบ ยังไม่ลงเกม</div>' % title+body)
T = lambda t, p, n='': '<div class=t><b>%s%s</b><p>%s</p></div>' % (n and '<span class=n>%s</span>' % n, t, p)
card = lambda im, t, p, n='': '<div class=card><img src=%s.jpg>%s</div>' % (im, T(t, p, n))
trio = lambda a, b, c, t, p, n='': '<div class=card style="margin-top:26px"><div style="display:grid;grid-template-columns:900fr 560fr 560fr">%s</div>%s</div>' % (''.join('<img src=%s.jpg>' % x for x in (a, b, c)), T(t, p, n))
col = lambda L: '<div style="display:grid;gap:24px;margin-top:26px">%s</div>' % ''.join(card(*x) for x in L)
sec = lambda t, a, b: '<h2>%s</h2><div class=g>%s</div>' % (t, ''.join(card('m%d' % i, *IT[i-1][:2], i) for i in range(a, b+1)))
page('84-misc-1', 'ของตกแต่งเมือง ข้อ 1 ถึง 12', sec('ตลาด', 1, 6)+sec('บ้านคน', 7, 12)); page('85-misc-2', 'ของตกแต่งเมือง ข้อ 13 ถึง 24', sec('ริมน้ำ', 13, 16)+sec('วัดและวัง', 17, 20)+sec('กลางคืนและงานวัด', 21, 24))
page('89-misc-3', 'ของตกแต่งเมือง ข้อ 25 ถึง 36', sec('ร้านและของกิน', 25, 30)+sec('งานช่างและของป่า', 31, 36)); page('90-misc-4', 'ของตกแต่งเมือง ข้อ 37 ถึง 48', sec('เด็ก สัตว์ การละเล่น', 37, 42)+sec('วัด งานบุญ แสงไฟ', 43, 48))
page('86-street-1', 'ถนนริมคลอง ใส่ของชุดแรก', col([('s11', 'กลางวัน', 'แผงร่ม หาบผลไม้ ธงราว เรือเก็บบัว'), ('s12', 'คืนวันงาน', 'โคมลอยเต็มฟ้า โคมราวติดไฟ')])); page('91-street-2', 'ถนนริมคลอง ใส่ของชุดที่สอง', col([('s21', 'กลางวัน', 'ร่มแขวนเหนือถนน ร้านหลังคาจาก และเรือไฟพญานาค'), ('s22', 'คืนวันงาน', 'โคมราว โคมดอกบัว และโคมลอย')]))
page('92-first-quests', 'เควสช่วงแรก บ้านสีทาถึงลพบุรี', col([('quest1', 'ตามจับม้าที่โจรทิ้งไว้', 'ตามรอยกีบไปในทุ่ง ถือหญ้าค่อย ๆ เดินเข้าหา'), ('quest2', 'ขี่กลับหมู่บ้าน', 'ม้าเป็นของเราแล้ว'), ('quest3', 'บุกรังโจรก่อนถึงลพบุรี', 'ลูกน้องห้าคน และมินิบอสหนึ่งตัว ในภาพใช้แบบ 1')]))
page('93-miniboss', 'มินิบอสโจร เลือก 1 แบบ', ''.join(trio('f%d' % i, 'b%d' % i, 'h%d' % i, t, p, i) for i, t, p in ((1, 'โจรเขาควาย', 'หัวควายสวมหัว แอกพาดบ่า สากตำข้าวยักษ์ ตีช้าแต่แรง'), (2, 'โจรไก่ชน', 'หงอนแดง หางไก่ ดาบเดือยไก่คู่ วิ่งไว ฟันรัว'), (3, 'โจรหน้ากากผี', 'หน้ากากผีตาโขน หวดนึ่งข้าว คบไฟกับหม้อไฟ พื้นติดไฟ'), (4, 'โจรหนังจระเข้', 'คลุมหนังจระเข้ ฉมวกสามง่าม แทงไกล'))))
page('94-uncle-seng', 'ลุงเส็ง ช่างตีเหล็กบ้านสีทา', trio('s1', 's2', 's3', 'ลุงเส็ง', 'พุงใหญ่ หนวดหนา ผ้าขาวม้าพาดบ่า ตีดาบทองแดงเล่มแรกให้เรา'))
