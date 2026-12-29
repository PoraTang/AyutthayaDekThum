import sys; mode=sys.argv[1]; src=open('draw2.py',encoding='utf8').read(); exec(src[:src.index("if sys.argv[1]=='map'")])
A='D:/RobloxGame/Ayut/AyutthayaDekThum/concepts/skill_masters/'
# (ชื่อ, ที่, เลเวล, บททดสอบ, สกิล, ผลสกิล, สี, รูป, x,z, ใหม่?, ทางไป)
L=[('ครูหมัดเหล็ก','ลานเสา แม่น้ำป่าสัก',5,'ต่อยบนยอดเสา ชนะ 3 ยก','จระเข้ฟาดหาง',0xE0372C,5,(603,186),1,'ข้ามสะพานตะวันออก ลงท่าน้ำเดิม'),
('ครูเสือผา','ยอดผาเสือดำ',6,'ไต่ผาหลบซุงใน 90 วินาที','เสือตะปบ',0xE8892B,1,(800,-1990),1,'ผ่านค่ายลาวและรังเสือคำ'),
('ฤๅษีตาไฟ','ห้องไฟ ถ้ำลพบุรี',7,'ฝ่าช่องไฟ โดนได้ไม่เกิน 2 ครั้ง','พ่นเพลิง',0xF26A1E,3,(272,-2235),0,'เข้าถ้ำที่หมู่บ้านลพบุรี ห้องขวามือ'),
('แม่เฒ่าเงา','ป่าช้า เฉพาะกลางคืน',8,'เดินตามโคม ห้ามหันหลัง','กำบังกาย',0x9A5BE0,2,(-1072,-470),0,'ข้ามสะพานตะวันตก ไปทางป่าช้า'),
('พ่อเฒ่าหิน','โบราณสถานร้าง',10,'จำลายแผ่นหิน แล้วเดินให้ถูก','กายศิลา',0x8A938E,6,(1010,-705),0,'ข้ามสะพานตะวันออก ขึ้นไปทางเหนือ'),
('พรานเหยี่ยว','สะพานเหว เขาบางสะพาน',12,'ยิงโดน 8 จาก 10 เป้า','เหยี่ยวโฉบ',0x5FA23A,7,(-1400,1535),1,'ขึ้นเขาจากหมู่บ้านบางสะพาน'),
('แม่ย่านาค','ใต้น้ำ ถ้ำนาคา',14,'ดำเก็บมุก 3 เม็ดก่อนหมดลม','คลื่นนาคา',0x2BA6CF,4,(1018,1576),0,'พักที่ด่านทหาร แล้วเข้าถ้ำ ดำลงบ่อ'),
('ขุนอัสนี','ยอดเขาฟ้าผ่า',15,'หลบฟ้าผ่าให้รอด 60 วินาที','อัสนีบาต',0x3E8BF0,8,(-1200,-2270),1,'ผ่านหมู่บ้านช้าง ก่อนถึงวัดร้างเลี้ยวขวา')]
C3=lambda h:(h>>16&255,h>>8&255,h&255)
# ---- ภูเขาใหม่ เหว ----
H=d['H']; gz,gx=np.mgrid[0:H.shape[0],0:H.shape[1]]; gx=gx*C+X0; gz=gz*C+Z0; rs=np.random.RandomState(3)
n=np.asarray(Image.fromarray((rs.rand(76,56)*255).astype('uint8')).resize((H.shape[1],H.shape[0]),3))/255.-.5
def hill(x,z,r,h,steep): t=np.hypot(gx-x,gz-z)/r+n*.28; np.maximum(H,h*np.clip((1-t)*steep,0,1),out=H)
hill(-1200,-2270,205,150,1.7); hill(800,-1990,66,70,4)
m=(abs(gz-1535-n*14)<19)&(gx>-1500)&(gx<-1290); H[m]=np.minimum(H[m],2)
NEWR=[[(784,120),(655,130)],[(702,-1860),(745,-1885),(778,-1925)],[(-1332,-1645),(-1300,-1810),(-1240,-1960),(-1215,-2085)],[(-1012,-575),(-1062,-520)],[(868,-756),(960,-753),(995,-734)],[(-1268,1380),(-1335,1420),(-1390,1478)]]
P['roads']+=[(r,12 if r[0][0]==784 else 16,'path') for r in NEWR]
def dist(p,a,b): a,b,p=map(np.array,(a,b,p)); t=np.clip((p-a)@(b-a)/((b-a)@(b-a)),0,1); return np.hypot(*(p-a-t*(b-a)))
RAD=[0,62,0,52,0,0,0,190]
def free(t):
    p=np.array(t[:2],float)
    for l,r in zip(L,RAD):
        if r and np.hypot(*(p-l[7]))<r+t[2]: return False
    return all(dist(p,a,b)>8+t[2] for r in NEWR for a,b in zip(r,r[1:]))
k0=len(trees_new); trees_new=[t for t in trees_new if free(t)]; print('trees removed',k0-len(trees_new))
for r in NEWR:   # ถนนใหม่ต้องไม่ทับบ้าน
    for a,b in zip(r,r[1:]):
        for hs in P['houses']:
            c=np.mean(hs[1],0)
            if dist(c,a,b)<20: print('!! near house',r[0],c)
for l in L:
    for t in P['fields']:
        c=np.mean(t,0)
        if np.hypot(*(c-l[7]))<70 : print('!! field',l[0],c)
def sites(D,q,S):
    disc=lambda x,z,a,b,c,o=None,w=2:D.ellipse([*q((x-a,z-b)),*q((x+a,z+b))],fill=c,outline=o,width=max(1,int(w*S)))
    def box(x,z,w,h,c,o=(80,60,40)): D.rectangle([*q((x-w/2,z-h/2)),*q((x+w/2,z+h/2))],fill=c,outline=o,width=max(1,int(1.2*S)))
    r=np.random.RandomState(1)
    x,z=L[0][7]     # เสาในน้ำ
    for i in range(-3,4):
        for j in range(-3,4):
            if abs(i)+abs(j)<4: disc(x+i*10+r.uniform(-1.5,1.5),z+j*10+r.uniform(-1.5,1.5),3.6,3.6,(206,150,90),(104,66,36))
    D.line([q((622,140)),q((610,158))],fill=(142,96,52),width=max(2,int(7*S)))
    for a,b in((-30,-26),(26,-30),(-30,28),(28,28)): disc(x+a,z+b,3,3,(214,44,36),(255,255,255))
    x,z=L[1][7]; disc(x,z-6,26,22,(150,180,96),(90,80,60))     # ผา
    for i,(a,b) in enumerate(((-8,50),(14,42),(-10,34),(12,27))): box(x+a-8,z+b,16,4,(150,96,50))
    disc(x+16,z-16,8,8,(66,120,60)); D.line([q((x-14,z-6)),q((x-14,z-20)),q((x-4,z-16)),q((x-14,z-12))],fill=(232,137,43),width=max(2,int(2*S)))
    import math as M
    def cave(c,rooms,tuns):   # ถ้ำใต้เขา
        for a,b in tuns: D.line([q(a),q(b)],fill=c,width=max(2,int(20*S)))
        for (a,b),w,h in rooms: disc(a,b,w/2,h/2,c)
    cave((84,62,54),[((152,-2150),82,62),((27,-2240),52,48),((272,-2235),52,48),((152,-2315),60,50)],[((152,-1925),(152,-2315)),((152,-2160),(27,-2240)),((152,-2160),(272,-2235))])
    x,z=L[2][7]
    for i in range(3):
        for j in range(3): disc(x-14+14*i,z-10+10*j,3.4,3.4,(255,170,40),(230,80,20))
    x,z=L[3][7]; disc(x,z,52,46,(112,106,124),(70,62,84))      # ป่าช้า
    for k in range(9): t=k*.7; disc(x-26+6.4*k,z+14*M.sin(t),2.2,2.2,(214,120,255),(90,40,130))
    for a,b in((-30,-24),(-12,-30),(10,-28),(30,-20),(-34,24),(-10,32),(16,30),(34,18)): box(x+a,z+b,5,8,(176,176,186),(60,56,70))
    x,z=L[4][7]; box(x,z,58,58,(150,140,118),(96,86,70))    # แผ่นหิน
    for i in range(5):
        for j in range(5): box(x-22+11*i,z-22+11*j,9,9,(255,226,110) if (i,j) in((0,4),(1,4),(1,3),(2,3),(2,2),(3,2),(3,1),(4,1),(4,0)) else (190,182,164),(120,110,92))
    x,z=L[5][7]     # สะพานเหว
    e=np.random.RandomState(5).uniform(-4,4,24); up=[(x-92+16.7*k,z-20+e[k]) for k in range(12)]; dn=[(x-92+16.7*k,z+20+e[k+12]) for k in range(12)]; tip=[(x-112,z)]; D.polygon([q(v) for v in tip+up+[(x+108,z)]+dn[::-1]],fill=(74,58,48),outline=(52,40,34)); D.polygon([q((a,z+(b-z)*.45)) for a,b in tip+up+[(x+100,z)]+dn[::-1]],fill=(60,98,120))
    D.line([q((x,z-27)),q((x,z+27))],fill=(150,98,54),width=max(3,int(9*S)))
    for k in range(-24,25,6): D.line([q((x-5,z+k)),q((x+5,z+k))],fill=(86,54,30),width=max(1,int(1.4*S)))
    for a in(-46,-30,30,46): disc(x+a,z,5,5,(250,246,236),(214,44,36),2.4); disc(x+a,z,1.8,1.8,(214,44,36))
    cave((52,72,88),[((1098,1434),64,56),((1216,1502),58,52),((1030,1565),68,62),((1158,1668),94,92)],[((1043,1221),(1098,1434)),((1098,1434),(1216,1502)),((1098,1434),(1043,1565)),((1216,1502),(1158,1668)),((1043,1575),(1158,1668))])
    x,z=L[6][7]; disc(x,z,28,24,(48,160,205),(150,230,245))
    for a,b in((-14,-6),(13,-9),(3,13)): disc(x+a,z+b,3.6,3.6,(255,255,255),(120,190,215))
    x,z=L[7][7]; disc(x,z,52,46,(86,84,104),(54,52,74)); disc(x,z,36,31,(110,108,132),(54,52,74))
    for a,b in((-22,-8),(20,6),(0,20)): disc(x+a,z+b,8,7,None,(240,60,50),2)
    for s in(-1,1): D.line([q((x+s*30,z-40)),q((x+s*20,z-24)),q((x+s*28,z-22)),q((x+s*14,z-4))],fill=(140,235,255),width=max(2,int(3*S)))
def face(im,xy,r,i,n):
    l=L[i]; p=Image.open(A+f'part_t{l[6]}.png').convert('RGB').crop((70,70,330,330)); R=int(r); p=p.resize((2*R,2*R),1); mk=Image.new('L',(8*R,8*R),0); ImageDraw.Draw(mk).ellipse([0,0,8*R,8*R],fill=255); mk=mk.resize((2*R,2*R),1); x,y=map(int,xy); D=ImageDraw.Draw(im); w=max(5,R//9); D.ellipse([x-R-w,y-R-w,x+R+w,y+R+w],fill=C3(l[5])); im.paste(p,(x-R,y-R),mk); D=ImageDraw.Draw(im); badge(D,(x-R*.74,y-R*.74),str(n),F(int(R*.52)))
DARK,RED,TX=(70,40,26),(170,44,30),(100,78,56)
if mode=='map':
    box=(-1980,-2500,1480,2240); S=.8; im,D,q=draw(True,box,S); sites(D,q,S); f=F(27)
    for r in NEWR: 
        for a,b in zip(r,r[1:]): D.line([q(a),q(b)],fill=(255,90,40),width=6)
    for x,z,t in((-44,-300,'กรุงศรีอยุธยา'),(-560,1110,'หมู่บ้านญี่ปุ่น'),(-40,1440,'หมู่บ้านโปรตุเกส'),(150,-1870,'หมู่บ้านลพบุรี'),(-1240,1330,'หมู่บ้านบางสะพาน'),(455,-1665,'ค่ายลาว'),(702,-1800,'รังเสือคำ'),(1108,-1050,'ค่ายขเมร'),(-1240,180,'ค่ายพม่า'),(-1168,-745,'ผีหลวง'),(-1080,-1165,'หมู่บ้านช้าง'),(-1470,-1690,'วัดร้าง'),(930,1010,'ด่านทหาร'),(600,1890,'ท่าสำเภา'),(500,1190,'เรือข้ามฟาก')): tag(D,q((x,z)),t,f)
    OFF=[(170,40),(130,-150),(0,30),(150,110),(170,30),(-170,-120),(190,60),(0,30)]
    for i,l in enumerate(L):
        a=q(l[7]); b=(a[0]+OFF[i][0]*S,a[1]+OFF[i][1]*S)
        if i in(2,7): b=(a[0]+(150 if i==2 else 175)*S,a[1])
        D=ImageDraw.Draw(im); D.line([a,b],fill=C3(l[5]),width=9); D.ellipse([a[0]-13,a[1]-13,a[0]+13,a[1]+13],fill=C3(l[5]),outline=(255,255,255),width=4); face(im,b,66,i,i+1)
    PW=1130; sh=Image.new('RGB',(im.width+80+PW,im.height+150),(246,238,220)); sh.paste(im,(40,110)); D=ImageDraw.Draw(sh); D.text((40,26),'แผนที่จุดเรียนสกิลกับอาจารย์ 8 จุด บนผังเมืองใหม่ (ร่างให้ดู)',font=F(50),fill=DARK)
    X=im.width+80; ch=(im.height)//8
    for i,l in enumerate(L):
        y=110+i*ch; D.rounded_rectangle([X,y,X+PW-40,y+ch-22],radius=22,fill=(236,224,198)); face(sh,(X+140,y+ch//2-8),104,i,i+1); D=ImageDraw.Draw(sh); tx=X+290
        D.text((tx,y+20),l[0],font=F(48),fill=DARK); lv=f'เลเวล {l[2]}'; w=D.textlength(lv,font=F(34)); D.rounded_rectangle([X+PW-80-w-28,y+22,X+PW-66,y+76],radius=16,fill=C3(l[5])); D.text((X+PW-80-w-7,y+26),lv,font=F(34),fill=(255,255,255))
        D.text((tx,y+88),l[1]+('  (สร้างใหม่)' if l[8] else '  (ใช้ที่เดิม)'),font=F(36),fill=RED)
        for k,(h,t) in enumerate((('ทดสอบ: ',l[3]),('ได้สกิล: ',l[4]),('ทางไป: ',l[9]))): D.text((tx,y+148+k*52),h,font=F(33),fill=TX); D.text((tx+D.textlength(h,font=F(33)),y+148+k*52),t,font=F(33,False),fill=TX)
    D.line([(1990,62),(2070,62)],fill=(255,90,40),width=12); D.text((2090,38),'ทางเดินใหม่ที่ต้องเพิ่ม',font=F(36,False),fill=TX)
    sh.save('sheet_m1.png'); print(sh.size)
else:
    cw,ch=760,620; M=34; full=ch+190; sh=Image.new('RGB',(cw*4+M*5,2*full+130),(246,238,220)); D0=ImageDraw.Draw(sh); D0.text((M,26),'ภาพขยายที่ตั้งแต่ละจุด (ร่างให้ดู)',font=F(50),fill=DARK)
    VR=[190,200,230,200,190,210,270,300]; OF=[(60,-20),(-30,30),(-60,85),(20,-10),(-10,10),(20,-25),(50,-70),(0,70)]
    for i,l in enumerate(L):
        r=VR[i]; hh=r*ch/cw; x,z=l[7][0]+OF[i][0],l[7][1]+OF[i][1]; z=max(z,-2500+hh); S=cw/(2*r); im,D,q=draw(True,(x-r,z-hh,x+r,z+hh),S); sites(D,q,S)
        t=Image.open(A+f'part_l{l[6]}.png').convert('RGB'); t=t.crop((0,0,900,600)).resize((300,200),1); im.paste((255,255,255),(cw-314,ch-214,cw-6,ch-6)); im.paste(t,(cw-310,ch-210))
        a,b=M+(i%4)*(cw+M),120+(i//4)*full; sh.paste(im,(a,b)); face(sh,(a+74,b+ch+30),62,i,i+1); D0=ImageDraw.Draw(sh); D0.text((a+160,b+ch+10),f'{l[0]} เลเวล {l[2]}',font=F(38),fill=DARK); D0.text((a+160,b+ch+64),l[1],font=F(30),fill=RED); D0.text((a+160,b+ch+108),l[9],font=F(27,False),fill=TX)
    sh.save('sheet_m2.png'); print(sh.size)
