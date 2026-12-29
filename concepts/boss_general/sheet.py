src=open('../boss_tiger/sheet.py',encoding='utf8').read().split('D=[')[0]; exec(src)
Y='#f7dc96'; W=1300
D=[('แบบ 1 แม่ทัพทองคำ','เกราะทอง หมวกยอดเจดีย์','ง้าวใหญ่'),('แบบ 2 ขุนศึกงาช้าง','หมวกหัวช้าง บ่ามีงา','ค้อนศึกยักษ์'),('แบบ 3 แม่ทัพเพลิง (แนะนำ)','เกราะดำแดง มงกุฎไฟ หน้ากากเหล็ก','ง้าวเพลิง'),('แบบ 4 ขุนพลธงศึก','ธงศึกหกผืนกลางหลัง','ดาบคู่'),('แบบ 5 ราชสีห์อังวะ','หัวราชสีห์แผงคอทอง','สามง่ามและโล่กลม'),('แบบ 6 แม่ทัพปืนใหญ่','เกราะเหล็ก สะพายถังดินปืน','ปืนใหญ่ติดแขนและดาบ')]
SH=930; H=860+124; I=Image.new('RGB',(3*(W+10)+10,90+2*(H+10)+90+SH+124+10),BR); d=ImageDraw.Draw(I); label(d,24,16,'แม่ทัพอังวะ บอสทัพหลวงพม่า: เลือกแบบที่ชอบ',F(48,1),Y)
for i,(a,b,c) in enumerate(D):
    x=10+i%3*(W+10); y=90+i//3*(H+10)
    for s,o in (('f',0),('b',760)): I.paste(Image.open(f'gen_{s}{i+1}.png'),(x+o,y))
    d.rectangle((x,y+860,x+W-1,y+H-1),fill=CR_); label(d,x+22,y+882,a,F(46,1),RED_ if 'แนะ' in a else BR); label(d,x+720,y+868,b,F(33),TXT); label(d,x+720,y+914,'อาวุธ: '+c,F(33),RED_)
y=90+2*(H+10); label(d,24,y+16,'เลือกขนาด (ผู้เล่นยืนเทียบ ใช้ได้กับทุกแบบ)',F(48,1),Y); y+=90; im=Image.open('gen_size.png'); fw=3920; bg=im.resize((fw,int(930*fw/2600))); k=Image.new('RGB',(fw,SH)); g=im.resize((1,930)).resize((fw,SH)); 
import numpy as np
e=np.asarray(im)[:,:1]; k=Image.fromarray(np.repeat(e,fw,1)); k.paste(im,(660,0)); I.paste(k,(10,y)); d.rectangle((10,y+SH,fw+9,y+SH+123),fill=CR_)
for x,t,s in ((435,'ก. เท่าเดิม','ราว 10 studs'),(772,'ข. ใหญ่','ราว 15 studs'),(1284,'ค. ใหญ่มาก (แนะนำ)','ราว 20 studs'),(1953,'ง. ยักษ์','ราว 27 studs')):
    x=10+660+x; f=F(40,1); label(d,x-d.textlength(t,f)/2,y+SH+8,t,f,RED_ if 'แนะ' in t else BR); f=F(32); label(d,x-d.textlength(s,f)/2,y+SH+68,s,f,TXT)
I.save('../../design/60-boss-general.png')
# แผ่นสกิลอยู่ใน boss_spirit/sheet_skills.py
