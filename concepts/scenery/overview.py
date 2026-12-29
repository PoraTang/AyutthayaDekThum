"""แผนที่รวมทั้งเกม: แผนที่ที่อยู่ในเกมแล้ว + ของที่เลือกไว้แต่ยังไม่ลงเกม -> design/77-map-overview-new.png"""
import os, math
from PIL import Image, ImageDraw, ImageFont
os.chdir(os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', '..'))
F = lambda s, b=1: ImageFont.truetype(r'C:\Windows\Fonts\%s.ttf' % ('tahomabd' if b else 'tahoma'), s)
BG, INK, SUB = (246, 238, 220), (58, 34, 22), (110, 82, 60); GOLD, RED, GRN, PUR = (222, 140, 20), (176, 30, 30), (20, 122, 70), (98, 58, 168)
m = Image.open('design/70-map-now.png').convert('RGB').crop((40, 110, 2808, 3902)); W, H = m.size; D = ImageDraw.Draw(m)
q = lambda x, z: ((x+1980)*.8, (z+2500)*.8)
def tag(x, z, t, c, s=27): X, Y = q(x, z); w = D.textlength(t, font=F(s)); D.rounded_rectangle([X-w/2-14, Y-22, X+w/2+14, Y+22], 10, c, (255, 255, 255), 3); D.text((X, Y), t, font=F(s), fill='white', anchor='mm')
# ครูสอนสกิล: เปลี่ยนตัวเลขเดิมเป็นคำว่า ครู เลขจะได้ไม่ชนกับเลขเมือง
for a, b in ((1054, 1130), (1133, 259), (921, 161), (383, 867), (1216, 773), (251, 1671), (1219, 1686), (332, 147)):
    X, Y = a*2-40, b*2-110; D.ellipse([X-37, Y-37, X+37, Y+37], (255, 255, 255)); D.ellipse([X-31, Y-31, X+31, Y+31], (40, 96, 190)); D.text((X, Y), 'ครู', font=F(28), fill='white', anchor='mm')
# ค่ายบางระจัน + ทางเข้า
CAMP = (-770, -1470); D.line([q(-775, -1190), q(-770, -1410)], (160, 130, 90), 20); D.line([q(-775, -1190), q(-770, -1410)], (236, 212, 160), 15)
cx, cz = q(*CAMP); D.ellipse([cx-66, cz-56, cx+66, cz+56], (110, 62, 34)); D.ellipse([cx-57, cz-47, cx+57, cz+47], (226, 184, 124))
for i in range(40):
    a = i*math.pi/20; X, Y = cx+61*math.cos(a), cz+51*math.sin(a); abs(X-cx) < 12 and Y > cz or D.ellipse([X-5, Y-5, X+5, Y+5], (150, 92, 52))
D.rectangle([cx-8, cz+40, cx+8, cz+60], (226, 184, 124)); D.rectangle([cx-4, cz-34, cx+24, cz+8], (206, 88, 44)); D.line([cx+10, cz-34, cx+10, cz+8], (240, 180, 50), 4)
for a, b in ((-40, -20), (-44, 12), (40, 14), (-20, 28)): D.rectangle([cx+a-9, cz+b-7, cx+a+9, cz+b+7], (196, 156, 84), (110, 70, 30), 2)
tag(-862, -371, 'ด่านพม่าบุกกรุง', PUR); tag(-358, 20, 'โรงม้า 1', (120, 70, 40), 24); tag(330, -1405, 'โรงม้า 2', (120, 70, 40), 24)
T = [('เมือง 1  หมู่บ้านเหนือ', 'ปั้นหม้อ เตาเผา หม้อยักษ์', (-150, -1240), 1, 0), ('เมือง 2  หมู่บ้านเลี้ยงช้าง', 'เพนียดไม้ซุง ช้างอาบน้ำ', (-1080, -1330), 1, 1), ('เมือง 3  ชานเมืองตะวันตก', 'ทอผ้า ผ้าสีตากเต็มทาง', (-790, 260), 1, 2), ('เมือง 4  ชานเมืองตะวันออก', 'ตลาดน้ำ ลานนวดข้าว', (790, 330), 1, 3),
     ('เมือง 5  บ้านบาทหลวง', 'โบสถ์หลังคาฟ้า สวนสมุนไพร', (650, 840), 2, 0), ('เมือง 6  ท่าสำเภา', 'ย่านจีน ศาลเจ้า โคมแดง', (490, 1720), 2, 1), ('เมือง 7  ด่านทหาร', 'ระเนียด หอคอย ลานฝึก', (925, 930), 2, 2), ('เมือง 8  ลพบุรี', 'ปรางค์สามยอด ลิง ทานตะวัน', (152, -1830), 2, 3),
     ('เมือง 9  บางสะพาน', 'ถ้ำทอง คนร่อนทอง', (-1270, 1240), 3, 0), ('เมือง 10  หมู่บ้านญี่ปุ่น', 'เจดีย์ห้าชั้น ซากุระ', (-548, 940), 3, 1), ('เมือง 11  หมู่บ้านฮอลันดา', 'ตึกอิฐแดง เรือกำปั่น', (-215, 1230), 3, 2), ('เมือง 12  หมู่บ้านโปรตุเกส', 'โบสถ์ขาว บ้านหลังคาส้ม', (142, 1300), 3, 3)]
S = {i: Image.open('design/76-towns-%d.png' % i).convert('RGB') for i in (1, 2, 3)}
def pic(i): s, k = T[i][3:]; a, b = k % 2*1250+12, k//2*935+12; return S[s].crop((a, b, a+1236, b+796))
camp = Image.open('design/75-bangrachan-1-camp.png').convert('RGB').crop((0, 0, 2174, 1400))
# ของชิ้นเล็ก 24 แบบ: (ชื่อ, จุดที่เสนอ)
I = [('กระดานประกาศ', (-30, 100)), ('ที่ผูกม้า', (-330, -205)), ('หุ่นไล่กา', (-1040, 520)), ('ระหัดวิดน้ำ', (-452, 1330)), ('หมาวัด', (300, 100)), ('แมวไทย', (-190, 90)), ('ไก่กับสุ่ม', (-300, -1215)), ('ฝูงเป็ด', (110, 1200)), ('แม่ค้าหาบเร่', (40, -205)), ('ครัวข้างทาง', (-70, 170)), ('ราวตากปลา', (445, 1850)), ('ตั่งหมากรุก', (-130, 290)),
     ('กี่ทอผ้า', (-720, 470)), ('ชั้นอาวุธ', (850, 1010)), ('ช่างซ่อมกำแพง', (505, 250)), ('เปลใต้ต้นไม้', (800, 480)), ('เด็กเล่นว่าว', (1150, 420)), ('กลดพระธุดงค์', (-1390, -1850)), ('กระทง', (560, -520)), ('ตะคันไฟ', (400, -480)), ('ช้างหินปูนปั้น', (-960, -1290)), ('กระสอบกับไห', (590, 1650)), ('ดอกไม้กับหิน', (-880, 780)), ('ระฆังเล็ก', (330, 290))]
for i, (n, p) in enumerate(I): X, Y = q(*p); D.ellipse([X-22, Y-22, X+22, Y+22], GRN, (255, 255, 255), 4); D.text((X, Y), str(i+1), font=F(25), fill='white', anchor='mm')
CW, G, TOP, BOT = 800, 60, 190, 560; X0 = CW+G+90; sh = Image.new('RGB', (W+2*X0, H+TOP+BOT), BG); sh.paste(m, (X0, TOP)); D = ImageDraw.Draw(sh); D.rectangle([X0-6, TOP-6, X0+W+5, TOP+H+5], outline=INK, width=6)
D.text((60, 36), 'ภาพรวมแผนที่ทั้งเกม', font=F(84), fill=INK); D.text((sh.width-60, 60), 'กรอบสีส้มและสีแดง กับวงสีเขียว = ของใหม่ที่เลือกไว้ ยังไม่ลงเกม', font=F(52), fill=GOLD, anchor='ra')
left, right = [7, 0, 'c', 1, 2, 9, 8], [6, 3, 4, 10, 11, 5]
left, right = ['c', 1, 0, 2, 9, 8], [7, 3, 4, 6, 10, 11, 5]
P = []
def col(L, x, side):
    n = len(L); h = H/n; ch = int(min(h-24, 610))
    for j, i in enumerate(L):
        y = int(TOP+j*h+(h-ch)/2); c = RED if i == 'c' else GOLD; im = camp if i == 'c' else pic(i); t, s, p = ('ค่ายบางระจัน', 'เควสพิเศษ 6 ตอน', CAMP) if i == 'c' else T[i][:3]; ph = ch-118
        k = max((CW-12)/im.width, ph/im.height); im = im.resize((int(im.width*k), int(im.height*k)), Image.LANCZOS); a, b = (im.width-CW+12)//2, (im.height-ph)//2; im = im.crop((a, b, a+CW-12, b+ph))
        X, Y = q(*p); X += X0; Y += TOP; ex = x+CW if side < 0 else x; ey = y+int(ch*(.96 if i == 7 else .5)); r = 72 if i == 'c' else 36
        d = math.hypot(ex-X, ey-Y); a = (X+(ex-X)*r/d, Y+(ey-Y)*r/d); D.line([(ex, ey), a], (255, 255, 255), 15); D.line([(ex, ey), a], c, 8)
        P.append((i, X, Y, c))
        D.rounded_rectangle([x, y, x+CW, y+ch], 16, c); sh.paste(im, (x+6, y+6)); D.text((x+24, y+ph+12), t, font=F(46), fill='white'); D.text((x+24, y+ph+66), s, font=F(34, 0), fill='white')
def pin(i, X, Y, c):
        if i != 'c': D.rounded_rectangle([X-36, Y-36, X+36, Y+36], 14, c, (255, 255, 255), 6); D.text((X, Y-2), str(i+1), font=F(44), fill='white', anchor='mm')
        else: w = 200; D.rounded_rectangle([X-w/2-6, Y-112, X+w/2+6, Y-64], 10, c, (255, 255, 255), 3); D.text((X, Y-88), 'ค่ายบางระจัน', font=F(32), fill='white', anchor='mm')
col(left, 60, -1); col(right, sh.width-60-CW, 1); [pin(*a) for a in P]
y = TOP+H+44; D.text((60, y), 'ของชิ้นเล็ก 24 แบบ (วงเขียว = จุดตัวอย่าง ของจริงวางได้หลายจุด)', font=F(48), fill=GRN)
cw = (sh.width-120)/8
for i, (n, p) in enumerate(I): x, yy = 60+i % 8*cw, y+92+i//8*78; D.ellipse([x, yy, x+56, yy+56], GRN); D.text((x+28, yy+27), str(i+1), font=F(30), fill='white', anchor='mm'); D.text((x+72, yy+27), n, font=F(38), fill=INK, anchor='lm')
yy = y+92+3*78+26; x = 60
for c, t in (((40, 96, 190), 'ครู = อาจารย์สอนสกิล 8 คน'), ((186, 30, 30), 'บอส 4 ตัว (ออกแบบแล้ว ร่างใหม่ยังไม่ลงเกม)'), (PUR, 'ประตูศึกและด่านพม่าบุกกรุง'), ((150, 84, 24), 'ค่ายกองโจร'), ((255, 222, 40), 'คนให้เควส')): D.rounded_rectangle([x, yy, x+64, yy+44], 10, c); D.text((x+80, yy+22), t, font=F(38, 0), fill=INK, anchor='lm'); x += 150+D.textlength(t, font=F(38, 0))
print(x, sh.size); sh.save('design/77-map-overview-new.png')
