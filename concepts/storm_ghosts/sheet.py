from PIL import Image,ImageDraw,ImageFont
F=lambda s,b=True:ImageFont.truetype('C:/Windows/Fonts/'+('tahomabd.ttf' if b else 'tahoma.ttf'),s)
src=open('../plan/draw2.py',encoding='utf8').read(); i=src.index("_t=ImageDraw"); j=src.index("ImageDraw.ImageDraw.text=thai"); exec(src[i:j]+"ImageDraw.ImageDraw.text=thai")
M=30; cw,ch=620,775; cap=128; bw=cw*2+M; H=2*(ch+cap)+M
bh=H-190; big=Image.open('g7.png').convert('RGB')
W=M*5+bw+3*cw; sh=Image.new('RGB',(W,150+H+M),(16,20,30)); D=ImageDraw.Draw(sh)
D.text((M,34),'ผีพายุ  ออกเฉพาะตอนฝนฟ้าคะนอง',font=F(62),fill=(190,224,255)); D.text((M+1130,58),'(ภาพร่างให้ดู ยังไม่อยู่ในเกม)',font=F(34,False),fill=(130,150,176))
k=max(bw/big.width,bh/big.height); g=big.resize((int(big.width*k)+1,int(big.height*k)+1),1); x=(g.width-bw)//2; y=(g.height-bh)//2; sh.paste(g.crop((x,y,x+bw,y+bh)),(M,150))
D.text((M+6,150+bh+18),'1  เปรตยักษ์',font=F(58),fill=(255,150,110)); D.text((M+6,150+bh+92),'สูงกว่าต้นตาล มองเห็นแต่ไกล',font=F(34,False),fill=(214,222,234)); D.text((M+6,150+bh+136),'ก้าวทีพื้นสั่น เอื้อมมือลงมาคว้าคน',font=F(34,False),fill=(214,222,234))
T=[('g1','2  ผีฟ้าผ่า','เรียกสายฟ้าลงใส่จุดที่ยืน','ตีมันตอนตัวเรืองแสงจะโดนช็อต'),('g2','3  พรายสายฝน','ผุดจากแอ่งน้ำ ดึงคนลงไป','อยู่ใกล้คลองยิ่งอันตราย'),('g3','4  ขุนศึกหัวขาด','ฟันดาบหนัก แล้วขว้างหัวตามมา','หัวที่ขว้างจะไล่กัดเอง'),('g4','5  ปอบคลั่ง','คลานเร็วมาก กระโจนใส่','กัดแล้วดูดเลือดฟื้นตัวเอง'),('g5','6  กองกอยพายุ','กระโดดขาเดียวจากหลังต้นไม้','ปากหลอดดูดความอึดจนวิ่งไม่ไหว'),('g6','7  รามสูร เจ้าพายุ','บอสพายุ ขว้างขวานเป็นฟ้าผ่า','ต้องช่วยกันหลายคนถึงล้มได้')]
for i,(f,t,a,b) in enumerate(T):
    x=M*2+bw+M//2+(i%3)*(cw+M); y=150+(i//3)*(ch+cap+M); sh.paste(Image.open(f+'.png').convert('RGB').resize((cw,ch),1),(x,y)); D.text((x+4,y+ch+8),t,font=F(38),fill=(255,206,110) if i==5 else (170,216,255)); D.text((x+4,y+ch+56),a,font=F(26,False),fill=(214,222,234)); D.text((x+4,y+ch+90),b,font=F(26,False),fill=(160,172,190))
sh.save('sheet.png'); print(sh.size)
