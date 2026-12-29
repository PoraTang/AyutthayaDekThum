"""รวมภาพจากเกมจริงเป็นแผ่นเดียว"""
from PIL import Image, ImageDraw, ImageFont
T=[('fight1','สู้จริง กล้องล็อกเป้า'),('win','ชนะบอส'),('k1a','1 ผ่าผา: ตั้งท่า เตือนพื้นแดง'),('k1b','1 ผ่าผา: ฟาดพื้นแตก'),('k2','2 กรงเล็บฟ้าฟาด'),('k3','3 สามเงาเสือดำ'),('k4','4 ขวานพายุ'),('k5','5 คำรามถล่มผา'),('k6b','6 ร่างเสือดำยักษ์: กระโจน'),('k6c','6 ร่างเสือดำยักษ์: หอบ ตีคืน')]
W,H,L=1000,522,54; F=ImageFont.truetype('C:/Windows/Fonts/leelawdb.ttf',30); S=Image.new('RGB',(W*2+30,(H+L)*5+20),(48,30,20)); D=ImageDraw.Draw(S)
for i,(n,t) in enumerate(T):
    m=Image.open(f'build/shots/p_{n}.png').convert('RGB'); m=m.crop((0,0,m.size[0]-20,m.size[1]-22)).resize((W,H)); x,y=10+i%2*(W+10),10+i//2*(H+L); D.text((x+8,y+6),t,font=F,fill=(255,226,150)); S.paste(m,(x,y+L-6))
S.save('demo/เสือคำ-ภาพจากเกมจริง.png')
