from PIL import Image,ImageDraw,ImageFont
F=lambda s,b=True:ImageFont.truetype('C:/Windows/Fonts/'+('tahomabd.ttf' if b else 'tahoma.ttf'),s)
src=open('../plan/draw2.py',encoding='utf8').read(); i=src.index("_t=ImageDraw"); j=src.index("ImageDraw.ImageDraw.text=thai"); exec(src[i:j]+"ImageDraw.ImageDraw.text=thai")
T=[('x10','2  ผีฟ้าผ่า','ตัวไหม้ดำ มีรอยแตกเรืองแสง เรียกฟ้าผ่า'),('x11','3  พรายสายฝน','ผุดจากแอ่งน้ำ ผมเปียกปิดหน้า'),('x12','4  ขุนศึกหัวขาด','คอเป็นไฟ มือหนึ่งถือหัวตัวเอง'),('x13','5  ปอบคลั่ง','คลานสี่ขา ปากกว้างเต็มฟัน'),('x14','6  กองกอยพายุ','ขาเดียว ขนรุงรัง ปากเป็นท่อดูด'),('x15','7  รามสูร เจ้าพายุ','ตัวใหญ่สุดในชุดพายุ ยืนบนเมฆ ถือขวาน')]
w=700; M=28; cap=108; H=2*(w+cap)+M; BW=int((H-cap)*.62); sh=Image.new('RGB',(BW+3*w+5*M,120+H+M),(14,17,27)); D=ImageDraw.Draw(sh)
D.text((M,28),'ผีพายุ และเปรตยักษ์ แบบเหลี่ยม เข้าธีมเกม',font=F(54),fill=(190,224,255)); D.text((1330,48),'(ถ่ายจากเกมไฟล์ทดลอง ฝนกับฟ้าแลบใส่เพื่อถ่ายรูป)',font=F(32,False),fill=(205,214,228))
def put(n,x,y,W_,H_,box,t,s):
    im=Image.open(f'keep/p_{n}.png').convert('RGB').crop(box).resize((W_,H_),1).point(lambda v:min(255,int(255*(v/255)**.88))); sh.paste(im,(x,y)); D.text((x+4,y+H_+8),t,font=F(40),fill=(255,206,110)); D.text((x+4,y+H_+62),s,font=F(28,False),fill=(205,214,228))
h=1030; b=int(h*.62); put('x9',M,120,BW,H-cap,(1110-b//2,110,1110+b//2,110+h),'1  เปรตยักษ์','สูงกว่าคนประมาณ 9 เท่า ก้มลงมาจ้องคนข้างล่าง')
for i,(n,t,s) in enumerate(T):
    c=1000; cx={'x12':1060,'x15':1130,'x10':1090}.get(n,1110); y0=40 if n!='x15' else 0; put(n,2*M+BW+(i%3)*(w+M),120+(i//3)*(w+cap+M),w,w,(cx-c//2,y0,cx+c//2,y0+c),t,s)
sh.save('sheet52.png'); print(sh.size)
