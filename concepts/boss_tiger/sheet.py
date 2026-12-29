import os, sys; sys.path.insert(0, os.path.join('..', 'skill_masters')); _d=os.getcwd(); 
from PIL import Image, ImageDraw
import importlib.util as u
src=open(os.path.join('..','skill_masters','sheets.py'),encoding='utf8').read().split('# ชื่ออาจารย์')[0]; exec(src)
BR, CR_, RED_, TXT = '#3a2415', '#f3ebd9', '#8c2a1c', '#6b513a'
D=[('แบบ 1 ขุนโจรหนังเสือ','หัวหน้าโจร สวมหัวและหนังเสือลาย','ใช้ขวานคู่ หน้ามีแผลเป็น เข็มขัดทองทับทิม'),
   ('แบบ 2 เสือดำแห่งผา','หนังเสือดำทั้งตัว ปิดปาก ตาเรืองแสง','ขวานเหล็กดำคมทอง ยันต์กลางอกเรืองแสง'),
   ('แบบ 3 เสือสมิง','ครึ่งคนครึ่งเสือ มีหางและเขี้ยว','ไม่ใช้ขวาน ตะปบด้วยเล็บ กำไลทอง'),
   ('แบบ 4 ขุนศึกกระดูกเสือ','หัวกะโหลกเสือ มีเขา เกราะซี่โครง','ขวานคมกระดูก หนังเสือขาวพาดหลัง')]
W=1800; H=720+130; I=Image.new('RGB',(2*W+30,90+2*(H+10)),BR); d=ImageDraw.Draw(I); label(d,24,16,'เสือคำ บอสผาเสือดำ: เลือกแบบที่ชอบ',F(46,1),'#f7dc96')
for i,a in enumerate(D):
    x=10+(i%2)*(W+10); y=90+i//2*(H+10)
    for s,o in (('f',0),('b',760),('h',1280)): I.paste(Image.open(f'part_{s}{i+1}.png'),(x+o,y))
    d.rectangle((x,y+720,x+W-1,y+H-1),fill=CR_); label(d,x+24,y+738,a[0],F(50,1),BR); label(d,x+760,y+734,a[1],F(33),RED_); label(d,x+760,y+782,a[2],F(33),TXT)
I.save('../../design/58-boss-tiger.png')
S=[('ฟันขวานคู่','ฟันครึ่งวงด้านหน้า ถอยหรือกลิ้งหลบ'),('พุ่งชน','แถบแดงบอกทางที่จะพุ่ง หลบออกข้าง'),('หมุนฟัน','ฟันรอบตัวสองที หนีออกนอกวงแดง')]
J=Image.new('RGB',(3*950+10,90+640+130),BR); d=ImageDraw.Draw(J); label(d,24,16,'ท่าโจมตีบนลานผาเสือดำ (ใช้ได้กับทุกแบบ ภาพนี้ใช้แบบ 1)',F(44,1),'#f7dc96')
for i,(a,b) in enumerate(S):
    x=10+i*950; J.paste(Image.open(f'part_s{i+1}.png'),(x,90)); d.rectangle((x,730,x+939,849),fill=CR_); label(d,x+20,738,a,F(42,1),BR); label(d,x+20,796,b,F(30),TXT)
J.save('../../design/58-boss-tiger-moves.png')
