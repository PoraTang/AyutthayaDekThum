"""แบบ / ในเกมก่อนแก้ / ในเกมหลังแก้   python pair_sheet.py <ใหม่> <เก่า> out.html"""
import sys, io, base64
from PIL import Image
new, old, out = sys.argv[1:4]
def im(d, k): f = io.BytesIO(); Image.open(f'{d}/{k}.png').convert('RGB').resize((560, 560)).save(f, 'JPEG', quality=88); return 'data:image/jpeg;base64,'+base64.b64encode(f.getvalue()).decode()
G = [('หัวหน้า แก้เยอะสุด', [('buffalo', 'โจรเขาควาย', 'เขาติดหัวแล้ว ตัว หัว และกระบองขยายครบ'), ('kong', 'จ่าฝูงลิง', 'ตัว หัว และกระบองขยายครบ')]),
     ('ลูกน้องโจรและลิง', [('sb1', 'ลูกน้องโจร ถือมีด', 'คมมีดหันออกจากขา'), ('sb2', 'ลูกน้องโจร ถือขวาน', 'ขวานเล็กลงเท่าแบบ'), ('mk1', 'ลิงหนังสติ๊ก', ''), ('mk2', 'ลิงมีดพร้า', 'คมมีดหันออกจากขา'), ('mk3', 'ลิงไม้พลอง', 'กล้วยกลับมา เหน็บที่เอว')]),
     ('ชาวบ้าน', [('bua', 'ยายบัว', ''), ('seng', 'ลุงเส็ง ช่างตีเหล็ก', ''), ('cham', 'ลุงแช่ม', '')]),
     ('ฉากเปิดเรื่อง', [('hero', 'เรา ใส่เกราะเงิน', ''), ('black', 'ขุนศึกเกราะดำ', 'ปลายเขาหมวกกลับมาติดหัว'), ('lord', 'แม่ทัพ', ''), ('s1', 'ทหารข้าศึก ชุดแดง', ''), ('s2', 'ทหารข้าศึก ชุดน้ำเงิน', ''), ('s3', 'ทหารข้าศึก ชุดดำ', ''), ('cap', 'เรา ตอนถูกจับ', 'หน้าและผมใช้ของผู้เล่นเอง')])]
n = 0; h = ''
for t, L in G:
    h += f'<h2>{t}</h2><div class=g>'
    for k, name, note in L: n += 1; h += f'<div class=c><div class=p>'+''.join(f'<figure class={c}><img src="{im(d, k+e)}"><figcaption>{s}</figcaption></figure>' for c, d, e, s in (('a', new, '_a', 'แบบ'), ('o', old, '_b', 'ก่อนแก้'), ('w', new, '_b', 'หลังแก้')))+f'</div><p><b>{n}</b> {name}{"<i>"+note+"</i>" if note else ""}</p></div>'
    h += '</div>'
open(out, 'w', encoding='utf8').write('''<!doctype html><meta charset=utf8><style>*{box-sizing:border-box;margin:0}body{width:1400px;padding:44px;background:#F4E8D3;color:#2E1F16;font-family:"Noto Sans Thai","Noto Sans Thai Looped","Loma","Garuda",sans-serif}h1{font-size:50px;line-height:1.5}h2{font-size:36px;margin:34px 0 14px;line-height:1.5}.s{font-size:26px;color:#6b5545;line-height:1.5}.g{display:grid;gap:20px}.c{background:#FFFBF1;border:3px solid #2E1F16;border-radius:14px;overflow:hidden}.bad{border-color:#B3261E}.p{display:flex}figure{position:relative;flex:1}figure+figure{border-left:3px solid #2E1F16}img{width:100%;display:block}figcaption{position:absolute;left:10px;top:10px;background:#2E1F16;color:#fff;font-size:23px;padding:2px 14px;border-radius:8px}p{font-size:28px;padding:10px 16px 14px;line-height:1.5}b{display:inline-block;background:#B3261E;color:#fff;border-radius:22px;min-width:44px;text-align:center;margin-right:6px}i{font-style:normal;color:#2F6B3A;margin-left:18px}.w figcaption{background:#2F6B3A}.o figcaption{background:#8a7a6a}</style><h1>Part 1 แก้ตัวละครให้เหมือนแบบ</h1><p class=s style="padding:0">รูปในเกมวาดจากข้อมูลจริงของเกม ไม่ใช่ภาพถ่ายจาก Roblox</p>'''+h)
