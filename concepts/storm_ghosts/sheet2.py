from PIL import Image,ImageDraw,ImageFont
F=lambda s,b=True:ImageFont.truetype('C:/Windows/Fonts/'+('tahomabd.ttf' if b else 'tahoma.ttf'),s)
src=open('../plan/draw2.py',encoding='utf8').read(); i=src.index("_t=ImageDraw"); j=src.index("ImageDraw.ImageDraw.text=thai"); exec(src[i:j]+"ImageDraw.ImageDraw.text=thai")
T=[('krasue',(730,390,1010,740),'กระสือสาว','หน้าซีด ตาแดง ลอยเงียบๆ ในทุ่งนา'),('krasue',(1150,390,1430,740),'กระสือเฒ่า','ผมขาวบาง หน้าเหี่ยว ลิ้นยาว'),('krahang',(850,310,1410,750),'กระหัง','เขี้ยวยาว กรงเล็บ สากสะพายหลัง'),('tani',(730,300,1080,850),'ผีตานี','ผมบังหน้าครึ่งหนึ่ง เท้าเป็นรากไม้'),('tani',(1160,220,1540,900),'นางพญาตานี','ชฎาทอง กระโปรงเป็นใบตอง'),('takian',(850,270,1310,830),'นางตะเคียน','แขนกลายเป็นกิ่งไม้ ยืนใต้ต้นตะเคียน')]
w,h=800,1000; M=28; cap=112; sh=Image.new('RGB',(3*w+4*M,124+2*(h+cap+M)),(14,17,27)); D=ImageDraw.Draw(sh); D.text((M,30),'ผีคืนปกติ แบบใหม่',font=F(54),fill=(190,224,255)); D.text((M+590,48),'(ภาพร่างให้ดู รูปเล็กคือแบบเดิมในเกม)',font=F(32,False),fill=(130,150,176))
for i,(n,b,t,s) in enumerate(T):
    x,y=M+(i%3)*(w+M),124+(i//3)*(h+cap+M); sh.paste(Image.open(f'n{i+1}.png').convert('RGB').resize((w,h),1),(x,y))
    o=Image.open(f'p_{n}2.png').convert('RGB').crop(b); k=min(210/o.width,230/o.height); o=o.resize((int(o.width*k),int(o.height*k)),1); ox,oy=x+w-o.width-12,y+h-o.height-12; D.rectangle([ox-4,oy-38,ox+o.width+3,oy+o.height+3],fill=(238,226,200)); sh.paste(o,(ox,oy)); D.text((ox+4,oy-37),'แบบเดิม',font=F(24),fill=(70,46,30))
    D.text((x+4,y+h+8),t,font=F(40),fill=(255,206,110)); D.text((x+4,y+h+62),s,font=F(28,False),fill=(205,214,228))
sh.save('sheet2.png')
