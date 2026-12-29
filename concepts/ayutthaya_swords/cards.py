"""การ์ดภาพอาวุธครบทุกชิ้น (แบบร่าง ยังไม่ต่อกับเกม)  รัน: python cards.py [ชื่อไฟล์...]  ได้ cards/*.png"""
import os,sys,random,subprocess,tempfile,pathlib,math
import draw as d
from draw import o,P,bar,ring,pommel,wrap,leaf,scab,blade,lg
def split():
    """แยกอาวุธแต่ละเล่มออกจากแผ่นรวม"""
    out,cur,dep=[],None,0
    for e in o:
        if e.startswith('<g'):
            dep+=1
            if dep==1: cur=[]; continue
        elif e=='</g>':
            dep-=1
            if dep==0: out.append(''.join(cur)); cur=None; continue
        if cur is not None: cur.append(e)
    return out
S=split()                      # ทหาร, คู่1, คู่2, ขุนนาง, ฝัก, ด้ามยาว
import weapons as w
W=split()                      # ขวาน2, หอก, ง้าว, คาบชุด, คาบศิลา, ปืนพก2
def rec(f): o.clear(); f(); return ''.join(o)
def machete():
    blade(520,-14,34,74,60,fuller=False); bar(-230,230,34,28,'url(#wood)'); wrap(-60,-14,29,29,'#c9a873',8); ring(0,36,12,'iron'); ring(-226,38,9,'iron')
    for x in (-180,-110): w.dot(x,0,4,'url(#iron)')
def fafuen():
    blade(900,78,36,48,170,steel='blue',fuller=False)
    pts=[(80+i*8.2,-78*((80+i*8.2)/900)**2+1) for i in range(85)]
    o.append('<path id="yan" d="M'+'L'.join(f'{x:.1f} {y+4:.1f}' for x,y in pts)+'" fill="none"/>')
    for k in (-10,13): o.append('<polyline points="'+' '.join(f'{x:.1f},{y+k:.1f}' for x,y in pts)+'" fill="none" stroke="#1c4f96" stroke-width="1.8"/>')
    o.append('<text font-size="17" fill="#123f86" font-weight="700" letter-spacing="5.5"><textPath href="#yan">'+'นะ โม พุท ธา ยะ ๛ '*3+'</textPath></text>')
    bar(-330,330,38,31,'url(#black)'); wrap(-215,-92,36,33,'#3b2f2a',10)
    w.tube(-330,-225,-22,22,'gold'); leaf(-324,-282,40,'#6b3f06',20); leaf(-274,-228,40,'#6b3f06',22); w.tube(-84,-8,-20,20,'gold'); leaf(-83,-50,36,'#6b3f06',16); leaf(-41,-11,36,'#6b3f06',15)
    for x in (-330,-278,-222,-88,-46,-8): ring(x,50,8)
    pommel(-334,46); ring(4,66,13); w.path('M12 -19 L58 -15 Q36 -4 74 0 Q36 6 58 17 L12 19Z','url(#gold)')
def fascab():
    scab(900,78,36,48,170,'url(#black)',bands=((0,.12),(.3,.09),(.62,.09),(.88,.2)))
    for u in (.06,.345,.665):
        x=u*870; y=-78*(x/900)**2; o.append(f'<path d="M{x-26} {y} Q{x} {y-34} {x+26} {y} Q{x} {y+34} {x-26} {y}Z M{x-13} {y} Q{x} {y-15} {x+13} {y} Q{x} {y+15} {x-13} {y}Z" fill="none" stroke="#6b3f06" stroke-width="2.4"/>')
M,F,FS=rec(machete),rec(fafuen),rec(fascab)
metal=lambda s,m: s.replace('url(#steel)',f'url(#{m})')
# (ภาพ, จุดกลางในพิกัดอาวุธ, ตำแหน่งบนการ์ด, องศา, ขยาย, พลิก)
def one(s,cx,cy=0,sc=1.05,r=13,x=800,y=600,f=1): return (s,cx,cy,x,y,r,sc,f)
sw=[(-190,0,1.9),(20,0,2.6),(800,-50,2.4)]
CARDS=[
('01_machete','มีดพร้า','มีดคู่กายชาวบ้าน อาวุธแรกของทุกคน','แรง 12',[one(M,150,sc=1.5)],[(-130,0,2.2),(0,0,3),(430,14,2.4)]),
('02_spear','หอก','ด้ามไม้ไผ่ ใบสองคม แทงได้ไกล','แรง 16',[one(W[2],655)],[(300,0,3),(900,0,2.4),(1170,0,2.2)]),
('03_copper_sword','ดาบทองแดง','ดาบเล่มแรกจากแร่ถ้ำลพบุรี','แรง 20',[one(metal(S[0],'copper'),277)],sw),
('04_twin_swords','ดาบคู่','ถือมือละเล่ม ฟันเร็วที่สุด','แรง 24',[one(S[1],245,r=24,sc=1.15,y=590),one(S[2],245,r=-14,sc=1.15,y=640)],[(-150,0,2.2),(10,0,2.8),(660,-34,2.6)]),
('05_bronze_sword','ดาบสำริด','ทองแดงผสมดีบุก แข็งกว่าเดิม','แรง 28',[one(metal(S[0],'bronze'),277)],sw),
('06_iron_sword','ดาบเหล็ก','ดาบทหารกรุงศรี ด้ามพันเชือก','แรง 36',[one(S[0],277)],sw),
('07_glaive','ง้าวขอ','ใบดาบบนด้ามยาว เหมาะกับสู้บนหลังช้าง','แรง 46',[one(W[3],635)],[(300,0,3),(890,40,2),(1140,-20,2.1)]),
('08_gold_sword','ดาบทองคำ','ดาบขุนนาง ลงรักแดงหุ้มทอง พร้อมฝัก','แรง 56',[one(S[4],430,-25,y=745,x=890,r=8),one(metal(S[3],'goldb'),262,y=570)],[(-160,0,2.2),(20,0,2.6),(800,-55,2.4)]),
('09_long_hilt','ดาบด้ามยาว','จับสองมือ จากช่างหมู่บ้านญี่ปุ่น','อาวุธใหม่',[one(S[5],37)],[(-300,0,2.4),(0,0,2.5),(570,-45,2.5)]),
('10_twin_axes','ขวานคู่','ถือมือละเล่ม ใบใหญ่หน้า ใบเล็กหลัง','อาวุธใหม่',[one(W[0],290,30,1.3,26,560,600),one(W[1],290,30,1.3,-30,1040,630)],[(130,0,2.4),(432,100,1.6),(432,-20,2.4)]),
('11_matchlock','ปืนคาบชุด','จุดยิงด้วยสายชนวนติดไฟ แรงแต่บรรจุช้า','อาวุธใหม่',[one(W[4],390)],[(-140,20,2.1),(30,-20,2),(960,0,2.6)]),
('12_flintlock','ปืนคาบศิลา','นกสับหินเหล็กไฟ ประทับบ่ายิง','อาวุธใหม่',[one(W[5],296,15)],[(-240,50,1.9),(30,-15,2.2),(880,0,2.6)]),
('13_twin_pistols','ปืนพกคู่','คาบศิลาขนาดเล็ก ยิงได้มือละนัด','อาวุธใหม่',[one(W[6],97,30,1.2,14,500,560),one(W[7],97,30,1.2,-10,1080,670,-1)],[(-140,90,2),(20,-15,2.3),(320,0,2.7)]),
('14_fa_fuen','ดาบฟ้าฟื้น','ดาบคู่กายขุนแผน ชื่อหมายถึงเสียงฟ้าร้อง','ดาบพิเศษ หายากที่สุด',[one(FS,430,-30,y=765,x=760,r=7),one(F,262,y=560)],[(-190,0,2.1),(420,-12,2.6),(20,0,2.6)]),
]
def chedi(x,y,s,c): return f'<path transform="translate({x} {y}) scale({s})" fill="{c}" d="M-90 0L-90 -22L-74 -22L-74 -44L-60 -44L-60 -62L-48 -62C-46 -110 -38 -132 -22 -142L-22 -160L-13 -160L-9 -190L-7 -230L0 -300L7 -230L9 -190L13 -160L22 -160L22 -142C38 -132 46 -110 48 -62L60 -62L60 -44L74 -44L74 -22L90 -22L90 0Z"/>'
def roof(x,y,s,c): return f'<path transform="translate({x} {y}) scale({s})" fill="{c}" d="M-130 0L-130 -50L-160 -44C-120 -70 -104 -90 -96 -112L-112 -108C-70 -140 -40 -180 -10 -240L0 -290L10 -240C40 -180 70 -140 112 -108L96 -112C104 -90 120 -70 160 -44L130 -50L130 0Z"/>'
def bg(fa):
    r=random.Random(7); s='<rect width="1600" height="1240" fill="#0d0a09"/><rect width="1600" height="480" fill="url(#sky)"/>'
    s+=f'<circle cx="640" cy="120" r="42" fill="#f3e2b8" opacity=".85"/><circle cx="640" cy="120" r="110" fill="#f3e2b8" opacity=".16" filter="url(#b40)"/>'
    a,b=('#1b2740','#0e1626') if fa else ('#4a3018','#24160c')
    s+='<g filter="url(#b3)">'+chedi(520,480,1.0,a)+chedi(830,480,.8,a)+roof(680,480,.85,a)+'</g>'
    s+='<ellipse cx="700" cy="470" rx="800" ry="50" fill="%s" opacity=".3" filter="url(#b40)"/>'%('#4a78c0' if fa else '#c98a45')
    s+=roof(300,490,1.35,b)+chedi(90,490,1.4,b)
    s+='<g filter="url(#b3)" fill="#0b0908">'+''.join(f'<ellipse cx="{r.randint(-20,1640)}" cy="{r.randint(445,480)}" rx="{r.randint(50,130)}" ry="{r.randint(16,44)}"/>' for _ in range(30))
    s+=''.join(f'<ellipse cx="{r.randint(-60,130)}" cy="{r.randint(-20,110)}" rx="{r.randint(30,80)}" ry="{r.randint(16,34)}"/>' for _ in range(16))+'</g>'
    s+='<g><rect y="478" width="1600" height="462" fill="#4a2a15"/><rect y="478" width="1600" height="462" filter="url(#grain)" opacity=".75"/>'
    for y in (478,540,630,755): s+=f'<rect y="{y}" width="1600" height="4" fill="#0d0603" opacity=".8"/><rect y="{y+4}" width="1600" height="2" fill="#c98a50" opacity=".28"/>'
    s+='</g><rect y="478" width="1600" height="462" fill="url(#pool)"/>'
    return s
def use(i,W): s,cx,cy,x,y,r,sc,f=W; return f'<g transform="translate({x} {y}) rotate({r}) scale({sc*f} {sc}) translate({-cx} {-cy})">{{}}<use href="#w{i}"/></g>'
def bolt(r,x0,y0,x1,y1,j=26,n=9):
    p=[(x0+(x1-x0)*k/n+(r.uniform(-j,j) if 0<k<n else 0),y0+(y1-y0)*k/n+(r.uniform(-j,j) if 0<k<n else 0)) for k in range(n+1)]
    q='M'+'L'.join(f'{x:.0f} {y:.0f}' for x,y in p); return f'<path d="{q}" fill="none" stroke="#2f7dff" stroke-width="9" opacity=".55" filter="url(#b3)"/><path d="{q}" fill="none" stroke="#dff0ff" stroke-width="2.4"/>'
def flame():
    t,b=blade(900,78,36,48,170,grow=1); g='M'+'L'.join(f'{x:.0f} {y:.0f}' for x,y in t+b[::-1])+'Z'; r=random.Random(3)
    s=f'<path d="{g}" fill="#1668ff" stroke="#1668ff" stroke-width="60" opacity=".55" filter="url(#b40)"/><g filter="url(#fire)">'
    for _ in range(46):
        x=r.uniform(20,880); y=-78*(x/900)**2-18; h=r.uniform(40,125); k=r.uniform(-50,10); up=1 if r.random()<.75 else -.6
        y=y if up>0 else y+36
        s+=f'<path d="M{x-24:.0f} {y+8*up:.0f} C{x-14:.0f} {y-h*.4*up:.0f} {x+k-14:.0f} {y-h*.6*up:.0f} {x+k:.0f} {y-h*up:.0f} C{x+k+6:.0f} {y-h*.5*up:.0f} {x+26:.0f} {y-h*.4*up:.0f} {x+24:.0f} {y+8*up:.0f}Z" fill="{r.choice(["#2b7bff","#4ea0ff","#1a55e0"])}" opacity="{r.uniform(.18,.45):.2f}"/>'
    return s+f'<path d="{g}" fill="none" stroke="#7cc4ff" stroke-width="16" opacity=".8"/></g>'
CH='<g fill="none" stroke="#d9a53a">'
def page(c):
    key,name,sub,stat,obs,foc=c; fa=key.endswith('fa_fuen'); main=len(obs)-1
    if len(obs)==2 and not (fa or key.startswith('08')): main=0
    sky=('#070d1d','#1d355f') if fa else ('#120d0b','#6b4420')
    df=d.D+w.D+lg('copper','#7a3517','#e79a63','#b05c2c','#f4bd90')+lg('bronze','#5f4a1a','#cfae5c','#93752c','#ecd592')+lg('goldb','#9a6410','#ffe694','#dba32c','#fff3c0')+lg('blue','#4b7fc0','#cfe8ff','#7fb2ea','#f2faff')+lg('black','#0b0807','#4a3a32','#0a0706')+lg('title','#fff0b8','#e0a83e','#9a6217')+lg('sky',*sky)
    df+=f'''<radialGradient id="pool" cx=".5" cy=".3" r=".75"><stop offset="0" stop-color="{'#5b9dff' if fa else '#ffc27a'}" stop-opacity=".3"/><stop offset=".55" stop-color="#000" stop-opacity=".25"/><stop offset="1" stop-color="#000" stop-opacity=".88"/></radialGradient>
<filter id="b3" x="-50%" y="-50%" width="200%" height="200%"><feGaussianBlur stdDeviation="3"/></filter><filter id="b40" x="-100%" y="-300%" width="300%" height="700%"><feGaussianBlur stdDeviation="36"/></filter>
<filter id="grain" x="0" y="0" width="100%" height="100%"><feTurbulence type="fractalNoise" baseFrequency=".003 .11" numOctaves="5" seed="4"/><feColorMatrix values="0 0 0 0 .07  0 0 0 0 .03  0 0 0 0 .015  2.6 0 0 0 -.95"/></filter>
<filter id="fire" filterUnits="userSpaceOnUse" x="-150" y="-330" width="1250" height="600"><feTurbulence type="fractalNoise" baseFrequency=".012 .02" numOctaves="3" seed="9" result="n"/><feDisplacementMap in="SourceGraphic" in2="n" scale="70" xChannelSelector="R" yChannelSelector="G"/><feGaussianBlur stdDeviation="4"/></filter>
<filter id="lit" filterUnits="userSpaceOnUse" x="-700" y="-250" width="2200" height="600" color-interpolation-filters="sRGB"><feGaussianBlur in="SourceAlpha" stdDeviation="4" result="h"/><feDiffuseLighting in="h" surfaceScale="5" diffuseConstant="1.15" lighting-color="{'#dfeaff' if fa else '#ffe6c4'}" result="df"><feDistantLight azimuth="265" elevation="52"/></feDiffuseLighting><feComposite in="SourceGraphic" in2="df" operator="arithmetic" k1="1.05" result="m"/><feSpecularLighting in="h" surfaceScale="5" specularConstant=".7" specularExponent="24" lighting-color="#fff2dc" result="sp"><feDistantLight azimuth="265" elevation="45"/></feSpecularLighting><feComposite in="m" in2="sp" operator="arithmetic" k2="1" k3=".55" result="q"/><feComposite in="q" in2="SourceAlpha" operator="in"/></filter>
<filter id="sh" filterUnits="userSpaceOnUse" x="-200" y="-200" width="2000" height="1640"><feDropShadow dx="6" dy="20" stdDeviation="11" flood-color="#000" flood-opacity=".85"/></filter>'''
    df+=''.join(f'<g id="w{i}" filter="url(#lit)">{x[0]}</g>' for i,x in enumerate(obs))
    s=bg(fa)
    for i,x in enumerate(obs):
        g=use(i,x)
        if fa and i==main: s+=g.format(flame()).replace(f'<use href="#w{i}"/>','')
        s+='<g filter="url(#sh)">'+g.format('')+'</g>'
    if fa:
        r=random.Random(12)
        for a in ((760,500,1010,640),(1010,640,1330,800),(1130,640,1440,700),(620,540,800,470)): s+=bolt(r,*a)
        for _ in range(60): s+=f'<circle cx="{r.gauss(1000,230):.0f}" cy="{r.gauss(570,110):.0f}" r="{r.uniform(1,3.2):.1f}" fill="#a9d6ff" opacity="{r.uniform(.3,.95):.2f}"/>'
    s+=f'<rect x="940" width="660" height="470" fill="url(#pt)"/><text x="1255" y="150" text-anchor="middle" font-size="96" font-weight="700" fill="url(#title)">{name}</text><text x="1255" y="215" text-anchor="middle" font-size="31" fill="#f0dfba">{sub}</text>'
    s+=f'<path d="M1010 252H1225M1285 252H1500" stroke="#d9a53a" stroke-width="2"/><path d="M1255 240L1267 252L1255 264L1243 252Z" fill="#d9a53a"/><text x="1255" y="312" text-anchor="middle" font-size="34" font-weight="700" fill="{"#8cc6ff" if fa else "#ffd77a"}">{stat}</text>'
    df+='<radialGradient id="pt"><stop offset="0" stop-color="#000" stop-opacity=".6"/><stop offset="1" stop-color="#000" stop-opacity="0"/></radialGradient><radialGradient id="pb"><stop offset="0" stop-color="%s"/><stop offset="1" stop-color="#0c0807"/></radialGradient>'%('#12305f' if fa else '#5b3719')
    for k,(fx,fy,sc) in enumerate(foc):
        x=k*533.4; df+=f'<clipPath id="c{k}"><rect x="{x:.0f}" y="940" width="533" height="300"/></clipPath>'
        fl=flame() if fa and k==1 else ''
        s+=f'<g clip-path="url(#c{k})"><rect x="{x:.0f}" y="940" width="534" height="300" fill="url(#pb)"/><g transform="translate({x+267:.0f} 1090) rotate(-16) scale({sc}) translate({-fx} {-fy})">{fl}<use href="#w{main}"/></g></g>'
    s+='<path d="M0 940H1600M533 940V1240M1067 940V1240" stroke="#d9a53a" stroke-width="3"/><rect x="2" y="2" width="1596" height="1236" fill="none" stroke="#d9a53a" stroke-width="4"/>'
    return f'<meta charset="utf-8"><style>body{{margin:0;background:#000}}text{{font-family:"Leelawadee UI",Tahoma,sans-serif}}</style><svg xmlns="http://www.w3.org/2000/svg" width="1600" height="1240" style="display:block"><defs>{df}</defs>{s}</svg>'
if __name__=='__main__':
    from PIL import Image
    here=pathlib.Path(__file__).parent.resolve(); out=here/'cards'; out.mkdir(exist_ok=True); tmp=pathlib.Path(tempfile.mkdtemp())
    for c in CARDS:
        if sys.argv[1:] and not any(a in c[0] for a in sys.argv[1:]): continue
        h=tmp/(c[0]+'.html'); h.write_text(page(c),encoding='utf-8'); png=out/(c[0]+'.png')
        subprocess.run([r'C:\Program Files (x86)\Microsoft\Edge\Application\msedge.exe','--headless','--disable-gpu','--hide-scrollbars',f'--user-data-dir={tmp/"p"}','--window-size=1600,1240',f'--screenshot={png}',h.as_uri()],capture_output=True,timeout=90)
        print(c[0],png.exists())
    fs=sorted(out.glob('[01]*.png')); im=Image.new('RGB',(4*600+50,-(-len(fs)//4)*475+10),'#0c0807')
    for i,f in enumerate(fs): im.paste(Image.open(f).convert('RGB').resize((600,465)),(10+i%4*610,10+i//4*475))
    im.save(here/'all_weapons.png')
