"""แผ่นตรวจภาพเกมตอนนี้ จากภาพถ่ายในเกมจริง + ตารางแบบ"""
import os, sys
D = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, D+'/../world_models'); from k3 import label; from PIL import Image, ImageDraw, ImageFont
F = lambda s, b=0: ImageFont.truetype(r'C:\Windows\Fonts\%s.ttf' % ('LeelaUIb' if b else 'LeelawUI'), s); SH = D+'/../../build/shots/'
def now():
    W, w, h = 1960, 960, 540; S = Image.new('RGB', (W, 1400), '#1d1712'); d = ImageDraw.Draw(S); label(d, 24, 18, 'ภาพในเกมตอนนี้', F(50, 1), '#ffd98a')
    A = [('p_spawn', (335, 200, 1525, 869), 'กลางเมือง กลางวัน', ((900, 235, 1), (430, 700, 2), (1370, 700, 3))), ('p_stable', (335, 200, 1525, 869), 'ริมน้ำ กลางวัน', ((1300, 240, 1), (590, 470, 4), (1330, 780, 2)))]
    for k, (n, box, t, P) in enumerate(A):
        x0 = 10+k*(w+20); im = Image.open(SH+n+'.png').convert('RGB').crop(box).resize((w, h), Image.LANCZOS); S.paste(im, (x0, 100)); label(d, x0+14, 652, t, F(30, 1), '#f3ebd9'); q = w/(box[2]-box[0])
        for a, b, i in P: X, Y = x0+(a-box[0])*q, 100+(b-box[1])*q; d.ellipse((X-27, Y-27, X+27, Y+27), fill='#c8321e', outline='white', width=4); f = F(36, 1); d.text((X, Y-2), str(i), font=f, fill='white', anchor='mm')
    T = [('1  ท้องฟ้า', 'ฟ้าสีเดียวทั้งผืน สดเกินจนแย่งสายตาจากเมือง', 'ไล่สีจากฟ้าเข้มลงมาเป็นสีอ่อนใกล้ขอบฟ้า'), ('2  หญ้ากับดิน', 'ลายพื้นหยาบ จุดเหลืองเยอะ หญ้าขึ้นเป็นหย่อมตัดขอบ', 'ลายเรียบขึ้น สีเขียวชุดเดียวกัน หญ้าไล่จากเตี้ยไปสูง'), ('3  อิฐ', 'ส้มแดงจัด ลายเบลอตอนมองเฉียง', 'ลดความสด เพิ่มทรายกับตะไคร่ตามขอบ'), ('4  น้ำ', 'ฟ้าสดเหมือนสระว่ายน้ำ', 'เขียวหยกแบบแม่น้ำจริง สะท้อนเมืองชัดขึ้น'), ('5  แสงกับระยะ', 'แดดแบน ของใกล้กับไกลสว่างเท่ากัน', 'แดดเฉียงอุ่น เงายาว ของไกลจางลงเล็กน้อย')]
    label(d, 330, 716, 'ตอนนี้', F(30, 1), '#ff9a80'); label(d, 1110, 716, 'ควรเป็น', F(30, 1), '#a8e07a')
    for i, (a, b, c) in enumerate(T): y = 772+i*94; d.line((20, y-8, W-20, y-8), fill='#4a3a2a', width=2); label(d, 24, y+16, a, F(33, 1), '#ffd98a'); label(d, 330, y+18, b, F(29), '#f3ebd9'); label(d, 1110, y+18, c, F(29), '#f3ebd9')
    y = 772+5*94; d.line((20, y-8, W-20, y-8), fill='#4a3a2a', width=2); label(d, 24, y+14, 'ที่ดีอยู่แล้ว', F(33, 1), '#a8e07a'); label(d, 330, y+16, 'เงาสะท้อนในน้ำ ก้อนเมฆ บ้านทรงไทย กลางคืนมีโคมกับหิ่งห้อย และแสงเปลี่ยนตามเวลา', F(29), '#f3ebd9'); S.save(D+'/now_review.png')
def sheet(L, title, out, src, n):
    w, h = 960, 540; R = -(-len(L)//n); S = Image.new('RGB', (n*(w+20)+20, 100+R*(h+110)), '#1d1712'); d = ImageDraw.Draw(S); label(d, 24, 18, title, F(50, 1), '#ffd98a')
    for i, (k, t, s) in enumerate(L): x, y = 20+i % n*(w+20), 100+i//n*(h+110); S.paste(Image.open(f'{src}/look_{k}.png').resize((w, h), Image.LANCZOS), (x, y)); label(d, x+6, y+h+6, t, F(36, 1), '#ffd98a'); label(d, x+6, y+h+54, s, F(28), '#f3ebd9')
    S.save(f'{D}/{out}.png')
if __name__ == '__main__':
    now(); sheet([('gold', 'แบบ 1  กรุงศรีสีทอง', 'แดดบ่ายอุ่น หญ้าเขียวอมทอง น้ำสีหยก'), ('rain', 'แบบ 2  หน้าฝนเขียวชุ่ม', 'ฟ้าใส เมฆเยอะ หญ้าเขียวจัด พื้นเปียกมีแอ่งน้ำ'), ('paint', 'แบบ 3  ภาพวาดแฟนตาซี', 'สีสดนุ่ม เงาอมม่วง ดูเป็นการ์ตูน')], 'เลือกแนวภาพ', 'styles', D, 3); sheet([('dawn', 'เช้า', 'หมอกบาง แดดส้มอ่อน'), ('gold', 'กลางวันถึงบ่าย', 'แดดอุ่น เงาชัด'), ('dusk', 'เย็น', 'ฟ้าม่วงส้ม โคมเริ่มติด'), ('night', 'กลางคืน', 'แสงจันทร์ โคมลอย หิ่งห้อย')], 'แบบ 1 ทั้งวัน', 'day_cycle', D, 2)
