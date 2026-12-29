from PIL import Image,ImageDraw,ImageFont
F=lambda s,b=True:ImageFont.truetype('C:/Windows/Fonts/'+('tahomabd.ttf' if b else 'tahoma.ttf'),s)
src=open('../plan/draw2.py',encoding='utf8').read(); i=src.index("_t=ImageDraw"); j=src.index("ImageDraw.ImageDraw.text=thai"); exec(src[i:j]+"ImageDraw.ImageDraw.text=thai")
T=[('x1','กระสือสาว','ยิ้มฉีก ตาแดงในเบ้าดำ ไส้ห้อยยาว'),('x2','กระสือเฒ่า','ตาเหลือข้างเดียว ลิ้นยาวปนเลือด'),('x3','กระหัง','ปีกกระด้งขาด สร้อยกระดูก สากสะพายหลัง'),('x4','ผีตานี','ผมปิดครึ่งหน้า แขนยาวเกือบถึงพื้น เท้าเป็นราก'),('x5','นางพญาตานี','ตัวใหญ่สุด ชฎาหมอง ใบตองขาดกางหลัง'),('x6','นางตะเคียน','ครึ่งตัวกลายเป็นไม้ แขนซ้ายเป็นกิ่ง')]
w,h=800,800; M=28; cap=112; sh=Image.new('RGB',(3*w+4*M,124+2*(h+cap+M)),(14,17,27)); D=ImageDraw.Draw(sh); D.text((M,30),'ผีกลางคืนแบบเหลี่ยม เข้าธีมเกม',font=F(54),fill=(190,224,255)); D.text((M+960,50),'(ถ่ายจากเกมไฟล์ทดลอง คู่กับตัวละครเรา)',font=F(32,False),fill=(205,214,228))
for i,(n,t,s) in enumerate(T):
    x,y=M+(i%3)*(w+M),124+(i//3)*(h+cap+M); im=Image.open(f'build/shots/p_{n}.png').convert('RGB'); c=880; cx=1160; y0={'x3':70,'x5':50}.get(n,100); im=im.crop((cx-c//2,y0,cx+c//2,y0+c)).resize((w,h),1); im=im.point(lambda v:min(255,int(255*(v/255)**.85))); sh.paste(im,(x,y))
    D.text((x+4,y+h+8),t,font=F(40),fill=(255,206,110)); D.text((x+4,y+h+62),s,font=F(28,False),fill=(205,214,228))
sh.save('sheet43.png')
