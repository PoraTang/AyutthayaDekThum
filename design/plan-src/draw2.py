import pickle,math,sys; import numpy as np; from PIL import Image,ImageDraw,ImageFont,ImageFilter
d=pickle.load(open('../tn/audit.pkl','rb')); B=pickle.load(open('boxes.pkl','rb')); P=pickle.load(open('plan2.pkl','rb'))
X0,Z0,C=d['X0'],d['Z0'],d['C']; F=lambda s,b=True:ImageFont.truetype('C:/Windows/Fonts/'+('tahomabd.ttf' if b else 'tahoma.ttf'),s)
COL=dict(noble=(146,74,150),shop=(214,120,38),smith=(70,72,84),folk=(176,74,48),army=(52,92,148),canal=(30,140,136),village=(158,96,58),jp=(196,62,92),pt=(120,110,60),old=(176,74,48))
_t=ImageDraw.ImageDraw.text
def thai(self,xy,t,font=None,fill=None):
    base='';up=[]
    for i,c in enumerate(t):
        if 0x0E48<=ord(c)<=0x0E4C and i:
            hi=t[i-1] in '\u0e31\u0e34\u0e35\u0e36\u0e37\u0e4d' or t[i+1:i+2]=='\u0e33'
            k=i-1
            while k>0 and 0x0E31<=ord(t[k])<=0x0E4E and t[k] not in '\u0e32\u0e33\u0e30': k-=1
            up.append((font.getlength(base)-(font.size*.13 if t[k] in '\u0e1b\u0e1d\u0e1f' else 0),font.size*.2 if hi else 0,c))
        else: base+=c
    _t(self,xy,base,font=font,fill=fill)
    for x,u,c in up: _t(self,(xy[0]+x,xy[1]-u),c,font=font,fill=fill)
ImageDraw.ImageDraw.text=thai
def light(c,k): return tuple(int(min(255,v+(255-v)*k)) if k>0 else int(v*(1+k)) for v in c)
def base(box,S):
    x0,z0,x1,z1=box; w,h=int((x1-x0)*S),int((z1-z0)*S); H=d['H']; hh=np.clip(H,0,120)/120
    c=np.zeros((*H.shape,3)); c[:]=(150,182,112); c=c*(1-hh[...,None])+np.array((138,122,98))*hh[...,None]
    gy,gx=np.gradient(np.clip(H,0,400)); c*=np.clip(1-(gx+gy)*.045,.7,1.2)[...,None]
    crop=((x0-X0)/C,(z0-Z0)/C,(x1-X0)/C,(z1-Z0)/C)
    im=Image.fromarray(np.clip(c,0,255).astype('uint8')).resize((w,h),2,box=crop)
    wm=Image.fromarray((d['WATER']*255).astype('uint8')).filter(ImageFilter.GaussianBlur(.7)).resize((w,h),2,box=crop)
    sand=wm.point(lambda v:255 if v>70 else 0); core=wm.point(lambda v:255 if v>125 else 0)
    im.paste((214,200,150),(0,0),sand); im.paste((96,160,188),(0,0),core); return im
def extras(D,q,S,bld,R):
    def box(x,z,w,h,c,o=(80,60,40)): D.rectangle([*q((x-w/2,z-h/2)),*q((x+w/2,z+h/2))],fill=c,outline=o,width=max(1,int(1.2*S)))
    def disc(x,z,a,b,c,o=None): D.ellipse([*q((x-a,z-b)),*q((x+a,z+b))],fill=c,outline=o,width=max(1,int(2*S)))
    def house(x,z,w,h,c): bld(R((x-w/2,z-h/2,x+w/2,z+h/2)),c)
    def boat(x,z,l,w,c=(120,72,40)): # points along z
        D.polygon([q(v) for v in((x,z-l/2),(x+w/2,z-l/4),(x+w/2,z+l/3),(x+w/4,z+l/2),(x-w/4,z+l/2),(x-w/2,z+l/3),(x-w/2,z-l/4))],fill=c,outline=(70,40,24)); D.line([q((x,z-l/3)),q((x,z+l/3))],fill=(220,190,140),width=max(1,int(2*S)))
    # 1 elephant village: ring of posts, bathing pond, elephants
    x,z=-1080,-1330; disc(x,z,86,70,(206,178,124)); disc(x+38,z+22,30,20,(96,160,188),(150,130,90))
    for k in range(40):
        t=k*math.pi/20
        if abs(t-.55)>.17: disc(x-26+44*math.cos(t),z-10+40*math.sin(t),2.6,2.6,(94,58,34))
    for a,b in((-44,-22),(-18,-4),(-34,10),(38,20),(50,-26)): disc(x+a,z+b,8,5.5,(116,112,116),(60,58,62)); disc(x+a+8,z+b,3.6,3.6,(134,130,134))
    # 1 ruined temple in the forest
    x,z=-1470,-1800; disc(x,z,90,82,(178,178,122)); D.rectangle([*q((x-66,z-56)),*q((x+66,z+56))],outline=(150,112,86),width=max(2,int(4*S)))
    for a,b in((-30,-56),(66,-20),(20,56),(-66,30)): box(x+a,z+b,22,14,(178,178,122),(178,178,122))
    disc(x-4,z-18,25,25,(186,120,84),(110,66,48)); disc(x-4,z-18,12,12,(214,160,116))
    for a,b in((-44,-36),(40,-36),(-44,34)): disc(x+a,z+b,9,9,(176,112,80),(110,66,48))
    box(x+14,z+30,46,20,(198,170,136),(120,84,60)); 
    for k in range(5): disc(x-6+k*10,z+30,2,2,(120,84,60))
    # 2 junk port
    box(500,1700,60,84,(196,150,98)); 
    for b in(1672,1700,1728): box(558,b,70,9,(142,96,52))
    for a,b in((484,1676),(494,1676),(486,1722),(500,1722),(512,1690)): box(a,b,8,8,(222,176,96))
    boat(612,1660,78,24); boat(614,1752,78,24); boat(580,1714,30,9)
    for b in(1600,1625,1790,1820,1850,1880): boat(548 if b>1700 else 530,b,26,8,(150,100,58))
    # 4 ferry
    for a,b,w in((284,1184,46),(500,1118,92)): box(a,b,abs(w),26,(142,96,52))
    n=16
    for k in range(n):
        if k%2==0: u,v=[(312+(450-312)*t,1182+(1120-1182)*t) for t in(k/n,(k+1)/n)]; D.line([q(u),q(v)],fill=(255,255,255),width=max(2,int(3*S)))
    x,z=381,1151; D.polygon([q(v) for v in((x-38,z-15),(x+38,z-15),(x+46,z),(x+38,z+15),(x-38,z+15),(x-46,z))],fill=(172,112,62),outline=(80,46,26))
    for k in range(-3,4): D.line([q((x+k*10,z-14)),q((x+k*10,z+14))],fill=(140,88,48),width=max(1,int(S)))
    box(x-20,z,16,9,(214,160,84)); disc(x-6,z,5,2.6,(92,64,46)); disc(x+12,z-5,5,2.6,(92,64,46)); disc(x+14,z+7,2.2,2.2,(255,222,40)); disc(x+24,z+3,2.2,2.2,(255,222,40))
    # 5 guard post
    x,z=925,930; disc(x,z,74,60,(206,178,124))
    for a,b,w,h in((-40,-58,62,5),(-70,-10,5,70),(-30,56,80,5),(66,-36,5,40),(70,34,5,30)): box(x+a,z+b,w,h,(110,60,50))
    for a,b in((-40,-28),(-44,8),(-24,34)): house(x+a,z+b,24,20,COL['army'])
    disc(x-10,z,5,5,(240,130,40),(90,50,30)); house(x+46,z+34,26,20,(112,82,58)); box(x+40,z-40,11,11,(128,72,54))
    # 6 back yards
    for k,x,z,w,h in P['yd']:
        if k=='well': disc(x,z,6,6,(180,170,150),(90,80,66)); disc(x,z,3.2,3.2,(60,110,140))
        elif k=='garden':
            box(x,z,w,h,(142,104,66),(100,72,44))
            for i in range(4): D.line([q((x-w/2+3,z-h/2+4+i*4)),q((x+w/2-3,z-h/2+4+i*4))],fill=(88,168,66),width=max(1,int(2*S)))
        else:
            disc(x,z,w/2,h/2,(230,204,150),(180,140,90)); disc(x-10,z,5,5,None,(196,84,50)); box(x+10,z-3,12,3,(196,84,50)); disc(x+4,z+8,2.4,2.4,(240,200,40))
def draw(new,box,S,trees=True):
    im=base(box,S); D=ImageDraw.Draw(im); q=lambda p:((p[0]-box[0])*S,(p[1]-box[1])*S); r4=lambda b:[*q(b[:2]),*q(b[2:])]
    W=lambda p:((p[0]-384)*2,(p[1]-640)*2)
    def road(pts,w,c):
        t=[q(p) for p in pts]; D.line(t,fill=c,width=max(1,int(w*S)))
        for x,y in t: r=w*S/2; D.ellipse([x-r,y-r,x+r,y+r],fill=c)
    # ground of the walled city a little lighter
    if new: rl=P['roads']
    else: rl=[([W((a,y)),W((b,y))],w*2,'city') for y,a,b,w in P['RH']]+[([W((x,a)),W((x,b))],w*2,'city') for x,a,b,w in P['RV']]+[(p,22,'path') for p in P['PATHS']]
    for p in P['fields'] if new else []:
        a=[q(v) for v in p]; D.polygon(a,fill=(206,208,96),outline=(146,130,70)); (l,t),(r,b)=a[0],a[2]
        for k in range(1,6): y=t+(b-t)*k/6; D.line([l+2,y,r-2,y],fill=(184,192,78),width=max(1,int(S)))
    if new:
        for x,z,a,b in P['yards']: D.ellipse(r4((x-a,z-b,x+a,z+b)),fill=(216,188,138))
    for p,w,k in rl: road(p,w+5,(150,118,78))
    for p,w,k in rl: road(p,w,(232,208,160) if k!='lane' else (222,200,158))
    # canals over roads, then bridges
    wm=Image.fromarray((d['WATER']*255).astype('uint8')).resize(im.size,0,box=((box[0]-X0)/C,(box[1]-Z0)/C,(box[2]-X0)/C,(box[3]-Z0)/C))
    im.paste((96,160,188),(0,0),wm.point(lambda v:255 if v>127 else 0)); D=ImageDraw.Draw(im)
    if new:
        wa=np.asarray(d['WATER'])
        for p,w,k in rl:
            run=[]
            pts=[(u[0]+(v[0]-u[0])*i/n,u[1]+(v[1]-u[1])*i/n) for u,v in zip(p,p[1:]) for n in [int(math.dist(u,v)/3)+1] for i in range(n)]+[None]
            for t in pts:
                if t and wa[int((t[1]-Z0)/C),int((t[0]-X0)/C)]: run.append(t)
                elif run: D.line([q(run[0]),q(run[-1])],fill=(142,96,52),width=max(2,int(w*1.15*S))); run=[]
    pal=P['rect']
    for r_,c,o in(('PALACE',(240,222,160),(196,148,40)),('WAT',(236,230,212),(170,150,110)),('MAHATHAT',(236,230,212),(170,150,110)),('PLAZA',(236,212,160),(236,212,160))):
        a=[*q(pal[r_][0]),*q(pal[r_][2])]; D.rectangle(a,fill=c,outline=o,width=max(1,int(5*S)))
    if not new: D.rectangle(r4((*W((505,657.5)),*W((572,666.5)))),fill=(232,208,160))
    if trees:
        for t in trees_new if new else trees_old:
            x,y=q(t[:2]); r=t[2]*S
            if -r<x<im.width+r and -r<y<im.height+r: D.ellipse([x-r+2*S,y-r+3*S,x+r+2*S,y+r+3*S],fill=(98,128,72)); D.ellipse([x-r,y-r,x+r,y+r],fill=(66,120,60)); D.ellipse([x-r*.6,y-r*.7,x+r*.35,y+r*.25],fill=(96,150,78))
    def bld(p,c):
        a=[q(v) for v in p]; s=3*S; D.polygon([(x+s,y+s*1.3) for x,y in a],fill=(92,98,66)); D.polygon(a,fill=c)
        m1=((a[0][0]+a[3][0])/2,(a[0][1]+a[3][1])/2); m2=((a[1][0]+a[2][0])/2,(a[1][1]+a[2][1])/2)
        D.polygon([a[0],a[1],m2,m1],fill=light(c,.28)); D.line([m1,m2],fill=light(c,-.35),width=max(1,int(1.6*S)))
    R=lambda b:[(b[0],b[1]),(b[2],b[1]),(b[2],b[3]),(b[0],b[3])]
    wall=[q(p) for p in P['WALL']]; D.line(wall+wall[:2],fill=(104,58,44),width=int(13*S),joint='curve'); D.line(wall+wall[:2],fill=(168,104,80),width=int(6*S),joint='curve')
    for t,m,b in P['keep']:
        m=str(m)
        if t=='Bridges' and m=='Bridge': D.rectangle(r4(b),fill=(142,96,52))
        elif t=='Walls': D.rectangle(r4(b),fill=(128,72,54) if m!='WaterGate' else (90,60,48),outline=(84,44,34),width=max(1,int(2*S)))
        elif t=='Palace' and 'Gate' not in m: bld(R(b),(222,164,44))
        elif t in('Temples',) or m in('Chedi','Prang','BigBuddha','WatNorth','Ruin','RuinWithHead'):
            if b[2]-b[0]<20: continue
            if 'hedi' in m or 'rang' in m or m=='WatRatchaburana':
                D.ellipse(r4(b),fill=(250,246,232),outline=(150,130,90),width=max(1,int(2*S))); g=(b[2]-b[0])*.27; D.ellipse(r4((b[0]+g,b[1]+g,b[2]-g,b[3]-g)),fill=(214,190,130))
            else: bld(R(b),(214,96,52)) if False else bld(R(b),(236,226,200))
        elif t in('City','Outskirts','Villages') and b[2]-b[0]>=20 and m not in('Bridge','BridgeTrim','Pier','PierTrim','Palisade','Tent','Forge') : bld(R(b),COL['smith'] if 'Smithy' in m else (112,82,58) if 'Stable' in m else COL['pt'] if new else COL['old'])
        elif m in('Pier','Bridge'): D.rectangle(r4(b),fill=(142,96,52))
        elif m in('Palisade','Tent','Forge'): D.rectangle(r4(b),fill=(110,60,50))
    if new:
        for k,p,c,s in P['houses']: bld(p,COL[k])
        for p in P['rafts']: bld(p,COL['canal'])
    else:
        for (t,m,i),b in B.items():
            m=str(m)
            if m in OLD: bld(R(b),COL['old'])
            elif m=='RaftHouse': bld(R(b),COL['canal'])
    if new: extras(D,q,S,bld,R)
    x0,z0=pal['PLAZA'][0]; x1,z1=pal['PLAZA'][2] # market stalls
    import random; rr=random.Random(2)
    for (t,m,i),b in B.items():
        if m in('Stall','Sala','GrannyStall') and t=='City': D.rectangle(r4(b),fill=(222,84,60) if rr.random()<.5 else (240,180,70),outline=(120,70,40))
    return im,D,q
OLD={'ThaiHouse','BambooHut','HouseCluster','Shophouse','MarketRow','JapaneseHouse','PortugueseHouse','NobleHouse','NobleHouse2','RiceBarn','RiceBarnEast','RiceBarnWest','MarketRowNorth','NobleHouseNorth'}
trees_new=sorted(P['trees'],key=lambda t:t[1]); trees_old=sorted([((b[0]+b[2])/2,(b[1]+b[3])/2,min(b[2]-b[0],b[3]-b[1])/2) for k,b in B.items() if str(k[1]).startswith('Tree_')],key=lambda t:t[1])
print('old trees',len(trees_old))
def tag(D,xy,t,f,bg=(48,38,30),fg=(255,248,230)):
    b=D.textbbox((0,0),t,font=f); w,h=b[2]-b[0],b[3]-b[1]; x,y=xy; p=f.size*.32
    D.rounded_rectangle([x-w/2-p,y-h/2-p*.8,x+w/2+p,y+h/2+p*.8],radius=p,fill=bg); D.text((x-w/2-b[0],y-h/2-b[1]),t,font=f,fill=fg)
def marks(D,q,S,f):
    for x,z,_ in P['carts']: a,b=q((x,z)); r=f*.62; D.ellipse([a-r,b-r,a+r,b+r],fill=(200,40,40),outline=(255,255,255),width=3)
    for x,z in P['npcs']: a,b=q((x,z)); r=f*.62; D.ellipse([a-r,b-r,a+r,b+r],fill=(255,222,40),outline=(50,40,20),width=3)
    for x,z in P['herbs']: a,b=q((x,z)); r=f*.5; D.polygon([(a,b-r),(a+r,b),(a,b+r),(a-r,b)],fill=(240,110,190),outline=(255,255,255))
def legend(D,items,x,y,f,dx,cols):
    for i,(k,c,t) in enumerate(items):
        a,b=x+(i%cols)*dx,y+(i//cols)*int(f.size*1.9); s=f.size
        if k=='r': D.rectangle([a,b,a+s*1.3,b+s],fill=c,outline=(70,60,50))
        elif k=='o': D.ellipse([a+s*.15,b,a+s*1.15,b+s],fill=c,outline=(50,40,30),width=2)
        elif k=='d': D.polygon([(a+s*.65,b),(a+s*1.2,b+s/2),(a+s*.65,b+s),(a+s*.1,b+s/2)],fill=c)
        D.text((a+s*1.7,b-s*.14),t,font=f,fill=(50,40,32))

def badge(D,xy,t,f):
    x,y=xy; r=f.size*.85; D.ellipse([x-r,y-r,x+r,y+r],fill=(206,44,36),outline=(255,255,255),width=max(3,int(f.size/10))); w=D.textlength(t,font=f); D.text((x-w/2,y-f.size*.62),t,font=f,fill=(255,255,255))
LG=[('r',COL['noble'],'บ้านขุนนาง'),('r',COL['shop'],'ร้านค้า / ตึกแถว'),('r',COL['smith'],'โรงช่าง'),('r',COL['folk'],'บ้านชาวบ้าน'),('r',COL['canal'],'บ้านริมน้ำ / เรือนแพ'),('r',COL['army'],'บ้านทหาร'),('r',COL['village'],'บ้านนอกเมือง'),('r',COL['jp'],'บ้านญี่ปุ่น'),('r',COL['pt'],'บ้านฝรั่ง'),('r',(206,208,96),'นาข้าว'),('o',(255,222,40),'คนให้เควส (ที่เดิม)'),('o',(200,40,40),'จุดจอดเกวียน'),('d',(240,110,190),'จุดเก็บสมุนไพร')]
P['npcs_']=P['npcs']
if sys.argv[1]=='map':
    box=(-1980,-2500,1480,2240); im,D,q=draw(True,box,.8); marks(D,q,.8,18); f=F(32)
    for x,z,t in((-44,-300,'กรุงศรีอยุธยา'),(-560,1110,'หมู่บ้านญี่ปุ่น'),(-215,1345,'หมู่บ้านฮอลันดา'),(-40,1440,'หมู่บ้านโปรตุเกส'),(455,745,'บ้านบาทหลวง'),(152,-2015,'หมู่บ้านลพบุรี'),(-1270,1455,'หมู่บ้านบางสะพาน'),(-60,-1160,'หมู่บ้านเหนือ'),(-1292,215,'ค่ายกองโจรพม่า'),(1108,-1060,'ค่ายกองโจรเขมร'),(452,-1665,'ค่ายกองโจรลาว'),(702,-1960,'บอส เสือคำ'),(-1608,-75,'บอส แม่ทัพอังวะ'),(-1168,-775,'บอส ผีหลวง'),(1160,1390,'ถ้ำนาคา'),(-1010,-30,'ชานเมืองตะวันตก'),(1010,470,'ชานเมืองตะวันออก'),(-1080,-1170,'หมู่บ้านเลี้ยงช้าง'),(-1470,-1690,'วัดร้างกลางป่า'),(700,1960,'ท่าสำเภา หมู่บ้านประมง'),(1120,985,'ด่านทหารพักทัพ'),(395,1235,'เรือข้ามฟาก')): a,b=q((x,z)); tag(D,(a,b),t,f)
    g=F(44)
    for n,x,z in((1,-1080,-1470),(1,-1470,-1930),(2,700,1890),(3,-805,-640),(3,690,-1240),(3,-300,1800),(4,395,1070),(5,1040,900),(6,40,290)): badge(D,q((x,z)),str(n),g)
    items=['1  ที่เที่ยวตะวันตกเฉียงเหนือ','2  ท่าสำเภาและหมู่บ้านประมง','3  ถนนวนรอบเมือง','4  เรือข้ามฟาก','5  ด่านทหารก่อนถึงถ้ำนาคา','6  หลังบ้านในเมือง']
    sh=Image.new('RGB',(im.width+80,im.height+110+290),(246,238,220)); D=ImageDraw.Draw(sh); D.text((40,26),'แผนที่ทั้งหมด แบบที่ 2 เพิ่ม 6 จุด (ร่างให้ดู)',font=F(46),fill=(70,40,26)); sh.paste(im,(40,104))
    for i,t in enumerate(items): D.text((40+(i%3)*900,im.height+122+(i//3)*48),t,font=F(30),fill=(180,40,32))
    legend(D,LG,40,im.height+230,F(27,False),540,5); sh.save('sheet3.png')
else:
    V=[('1','หมู่บ้านเลี้ยงช้าง','มีคอกช้าง สระให้ช้างอาบน้ำ และบ้านล้อมรอบ',(-1080,-1330),190),('1','วัดร้างกลางป่า','เจดีย์เก่ากับกำแพงพัง ซ่อนอยู่ในป่าทึบ',(-1470,-1800),190),('2','ท่าสำเภา หมู่บ้านประมง','เรือใหญ่จอดเทียบท่า บ้านเรียงริมแม่น้ำ',(500,1730),235),('3','ถนนวนรอบเมือง','ตัวอย่างช่วงเหนือ มีสะพานใหม่ข้ามแม่น้ำ',(640,-1190),340),('4','เรือข้ามฟาก','แพใหญ่ คน ม้า และเกวียนข้ามได้หมด',(400,1130),235),('5','ด่านทหารก่อนถึงถ้ำนาคา','มีเต็นท์ กองไฟ คอกม้า และหอยาม',(925,940),165),('6','หลังบ้านในเมือง','บ่อน้ำ สวนผัก และลานเด็กเล่น',(20,400),235)]
    cw,ch=860,700; M=36; sh=Image.new('RGB',(cw*3+M*4,3*(ch+130)+130),(246,238,220)); D0=ImageDraw.Draw(sh); D0.text((M,24),'ภาพขยาย 6 จุดที่เพิ่ม (ร่างให้ดู)',font=F(46),fill=(70,40,26))
    for i,(n,t,s_,(x,z),r_) in enumerate(V):
        S=cw/(2*r_)*1.0; hh=r_*ch/cw; im,D,q=draw(True,(x-r_,z-hh,x+r_,z+hh),S); marks(D,q,S,22); im=im.resize((cw,ch))
        a,b=M+(i%3)*(cw+M),120+(i//3)*(ch+130); sh.paste(im,(a,b+92)); badge(D0,(a+34,b+44),n,F(36)); D0.text((a+80,b),t,font=F(34),fill=(70,40,26)); D0.text((a+80,b+46),s_,font=F(27,False),fill=(90,74,60))
    legend(D0,LG,M+cw+M+40,120+2*(ch+130)+100,F(32,False),560,3); sh.save('sheet4.png')
