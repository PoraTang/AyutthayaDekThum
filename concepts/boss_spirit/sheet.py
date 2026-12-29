src=open('../boss_tiger/sheet.py',encoding='utf8').read().split('D=[')[0]; exec(src)
Y='#f7dc96'; W=1300
D=[('แบบ 1 พญาผีชฎาทอง (แนะนำ)','หัวกะโหลก ชฎาทองยอดสูง ซี่โครงเรืองแสง','ดาบวิญญาณและดวงไฟ'),('แบบ 2 เปรตหลวง','ผอมสูง แขนยาวถึงพื้น','กรงเล็บ'),('แบบ 3 จอมกระดูก','โครงกระดูกกษัตริย์ เกราะทอง','ดาบวิญญาณคู่'),('แบบ 4 ผีโซ่ตรวน','หน้ากากเหล็ก ล่ามโซ่ทั้งตัว','ลูกตุ้มเหล็กและตะขอ'),('แบบ 5 นางพญาผี','ผมยาวลากพื้น สไบแดง ร้องไห้เป็นเลือด','เล็บยาว'),('แบบ 6 ยมทูตเฝ้ากรุ','ชุดคลุมดำ เขาควาย หน้ากะโหลก','เคียวและโคมแดง')]
SH=930; H=860+124; I=Image.new('RGB',(3*(W+10)+10,90+2*(H+10)+90+SH+124+10),BR); d=ImageDraw.Draw(I); label(d,24,16,'ผีหลวงเฝ้ากรุ บอสป่าช้า: เลือกแบบที่ชอบ',F(48,1),Y)
for i,(a,b,c) in enumerate(D):
    x=10+i%3*(W+10); y=90+i//3*(H+10)
    for s,o in (('f',0),('b',760)): I.paste(Image.open(f'sp_{s}{i+1}.png'),(x+o,y))
    d.rectangle((x,y+860,x+W-1,y+H-1),fill=CR_); label(d,x+22,y+882,a,F(46,1),RED_ if 'แนะ' in a else BR); label(d,x+720,y+868,b,F(33),TXT); label(d,x+720,y+914,'อาวุธ: '+c,F(33),RED_)
y=90+2*(H+10); label(d,24,y+16,'เลือกขนาด วัดถึงยอดชฎา (ผู้เล่นยืนเทียบ ใช้ได้กับทุกแบบ)',F(48,1),Y); y+=90; im=Image.open('sp_size.png'); fw=3920; bg=im.resize((fw,int(930*fw/2600))); k=Image.new('RGB',(fw,SH)); g=im.resize((1,930)).resize((fw,SH)); 
import numpy as np
e=np.asarray(im)[:,:1]; k=Image.fromarray(np.repeat(e,fw,1)); k.paste(im,(660,0)); I.paste(k,(10,y)); d.rectangle((10,y+SH,fw+9,y+SH+123),fill=CR_)
for x,t,s in ((325,'ก. เท่าเดิม','ราว 10 studs'),(720,'ข. ใหญ่','ราว 14 studs'),(1270,'ค. ใหญ่มาก (แนะนำ)','ราว 18 studs'),(2035,'ง. ยักษ์','ราว 23 studs')):
    x=10+660+x; f=F(40,1); label(d,x-d.textlength(t,f)/2,y+SH+8,t,f,RED_ if 'แนะ' in t else BR); f=F(32); label(d,x-d.textlength(s,f)/2,y+SH+68,s,f,TXT)
I.save('../../design/61-boss-spirit.png')
# แผ่นสกิลอยู่ใน boss_spirit/sheet_skills.py
