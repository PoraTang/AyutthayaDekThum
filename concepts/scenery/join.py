"""ต่อภาพเทียบ 3 วิธีทำ"""
import sys; sys.path.insert(0,'../world_models')
from k3 import *
F=lambda s,b=0: ImageFont.truetype(r'C:\Windows\Fonts\%s.ttf'%('LeelaUIb' if b else 'LeelawUI'),s)
one={'bodhi':'trees_one_1','tan':'trees_one_3','bridge':'bridges_one_1','lamp':'props_one_1'}
W,H=640,522; S=Image.new('RGB',(4*(W+10)+10,3*(H+70)+10),'#3a2415'); d=ImageDraw.Draw(S)
for r,(t,s) in enumerate((('ก. บล็อก','เข้ากับตัวละครและบ้านในเกมที่สุด ไม่ต้องอัปโหลด'),('ข. Blender เหลี่ยมน้อย','เส้นโค้งสวยขึ้น ยังเข้ากับบล็อก ต้องอัปโหลด'),('ค. Blender ละเอียด','เห็นใบและอิฐทุกก้อน หนักที่สุด ต้องอัปโหลด'))):
    y=10+r*(H+70); label(d,24,y+8,t,F(34,1),'#ffe08a'); label(d,470,y+14,s,F(27),'#f3ebd9')
    for i,n in enumerate(one):
        im=Image.open(one[n]+'.png' if r==0 else f'bl_{n}_{("low","fine")[r-1]}.png').convert('RGB')
        if r==0: im=im.crop((0,0,760,im.height-100))
        k=(max if im.height>500 else min)(W/im.width,H/im.height); im=im.resize((round(im.width*k),round(im.height*k)),Image.LANCZOS)
        if im.height<H: c=Image.new('RGB',(W,H),im.getpixel((2,2))); c.paste(im.resize((W,im.height)),(0,(H-im.height)//2)); c.paste(im.crop((0,im.height-3,W,im.height-2)).resize((W,H-(H+im.height)//2+1)),(0,(H+im.height)//2-1)); im=c
        a,b=(im.width-W)//2,(im.height-H)//2; S.paste(im.crop((a,b,a+W,b+H)),(10+i*(W+10),y+60))
S.save('compare.png')
