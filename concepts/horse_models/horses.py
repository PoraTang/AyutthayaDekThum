"""แบบโมเดลม้า 6 แบบ (ยังไม่ต่อกับเกม)  รัน: python horses.py [ขนาดย่อ]  ได้ horses.png และภาพแยก
ใช้เฉพาะรูปทรงที่ Roblox มี: b=บล็อก e=ทรงรี (SpecialMesh Sphere) c=ทรงกระบอกแกน Y   หน้าม้าหันไป -Z พื้นอยู่ที่ y=0"""
import numpy as np, math, sys, random
from PIL import Image, ImageDraw, ImageFont
V=lambda *a: np.array(a,float)
def rot(x=0,y=0,z=0):
    x,y,z=map(math.radians,(x,y,z)); c,s=math.cos,math.sin
    return np.array([[c(y),0,s(y)],[0,1,0],[-s(y),0,c(y)]])@np.array([[1,0,0],[0,c(x),-s(x)],[0,s(x),c(x)]])@np.array([[c(z),-s(z),0],[s(z),c(z),0],[0,0,1]])
def rgb(h,f=1): return np.clip(V(h>>16&255,h>>8&255,h&255)*f,0,255)
class M(list):
    def p(s,k,c,size,col,r=(0,0,0),f=1): s.append((k,V(*c),V(*size),r if isinstance(r,np.ndarray) else rot(*r),rgb(col,f)))
    def limb(s,k,a,b,w,d,col,over=.3,f=1):
        """ชิ้นยาวจาก a ไป b"""
        a,b=V(*a),V(*b); y=b-a; L=np.linalg.norm(y); y/=L; x=np.cross(y,V(0,0,1)); x=V(1,0,0) if np.linalg.norm(x)<1e-3 or abs(y[0])<1e-6 else x/np.linalg.norm(x)
        s.p(k,(a+b)/2,(w,L*(1+over),d),col,np.stack([x,y,np.cross(x,y)],1),f)
G,LEA,RED=0xD9A233,0x5A2F1C,0x9C1F1B

def rounded(coat,mane,hoof=0x4A3728,muz=.6,points=None,eye=0x120D0A,flow=1.):
    m=M(); c=coat; lo=points or coat
    m.p('e',(0,4.8,.1),(2.55,2.75,6.6),c); m.p('e',(0,4.85,-2.0),(2.3,3.0,2.9),c); m.p('e',(0,5.05,2.15),(2.45,2.6,3.3),c); m.p('e',(0,5.75,-1.5),(1.2,1.2,3.4),c)
    for x in (-1,1):
        m.p('e',(x*.68,4.65,-2.05),(1.25,3.2,2.0),c,(-16,0,0)); m.p('e',(x*.62,4.55,2.4),(1.45,3.3,2.5),c,(14,0,0)); m.p('e',(x*.3,4.55,-2.85),(1.35,2.3,1.5),c,(-12,0,0))
    # คอโค้ง
    N=[(4.9,-2.35,1.75,3.0),(5.9,-2.95,1.5,2.7),(6.85,-3.6,1.25,2.2),(7.7,-4.15,1.05,1.75),(8.3,-4.65,.95,1.4)]
    for a,b in zip(N,N[1:]): m.limb('e',(0,a[0],a[1]),(0,b[0],b[1]),(a[2]+b[2])/2,(a[3]+b[3])/2,c,1.15)
    m.limb('e',(0,4.7,-2.3),(0,8.4,-4.5),1.12,1.95,c,.12)
    # หัว
    m.p('e',(0,8.1,-4.95),(1.12,1.45,1.6),c); m.limb('e',(0,8.35,-4.8),(0,7.05,-6.65),.95,1.08,c,.12); m.p('e',(0,7.72,-5.15),(1.0,1.45,1.35),c,(-25,0,0)); m.limb('e',(0,8.45,-5.1),(0,7.35,-6.75),.62,.6,c,.1)
    m.p('e',(0,7.02,-6.62),(.78,.86,.98),c,(-35,0,0),muz); m.p('e',(0,6.75,-6.45),(.55,.42,.7),c,(-20,0,0),muz*.9)
    for x in (-1,1):
        m.p('e',(x*.3,7.08,-6.95),(.16,.26,.2),0x120D0A); m.p('e',(x*.47,8.22,-5.5),(.2,.32,.36),eye); m.p('e',(x*.52,8.3,-5.58),(.09,.09,.1),0xFFFFFF); m.p('e',(x*.44,8.42,-5.45),(.24,.16,.5),c,(-35,0,0),.88)
        m.p('e',(x*.32,9.05,-4.65),(.34,1.0,.42),c,(-6,0,-x*10)); m.p('e',(x*.33,9.05,-4.8),(.18,.72,.2),c,(-6,0,-x*10),.45)
    # ขา
    for x in (-.74,.74):
        z=-2.35+(-.25 if x>0 else .25)
        m.limb('e',(x,4.5,-2.2),(x,2.45,z),.98,1.25,c,.25); m.p('e',(x,2.42,z),(.64,.8,.7),lo); m.limb('e',(x,2.45,z),(x,.95,z+.05),.44,.52,lo,.35); m.p('e',(x,.95,z+.05),(.5,.6,.57),lo); m.limb('e',(x,1.0,z+.05),(x,.42,z-.18),.46,.5,lo,.3)
        m.p('c',(x,.34,z-.2),(.68,.34,.8),hoof,(8,0,0)); m.p('c',(x,.13,z-.25),(.75,.26,.87),hoof,f=.94)
        z=3.0+(.3 if x>0 else -.3)
        m.limb('e',(x,4.6,2.4),(x,3.0,z-.2),1.15,1.75,c,.35); m.limb('e',(x,3.6,2.65),(x,2.35,z+.15),.72,.95,c,.3); m.p('e',(x,2.4,z+.15),(.6,.85,.72),lo,(18,0,0)); m.limb('e',(x,2.45,z+.12),(x,.95,z),.46,.55,lo,.32); m.p('e',(x,.95,z),(.5,.62,.58),lo); m.limb('e',(x,1.0,z),(x,.42,z-.22),.46,.5,lo,.3)
        m.p('c',(x,.34,z-.24),(.68,.34,.8),hoof,(8,0,0)); m.p('c',(x,.13,z-.29),(.75,.26,.87),hoof,f=.94)
    # แผงคอทั้งสองข้าง ผมหน้า หาง
    r=random.Random(5)
    for i in range(12):
        u=i/11; y,z=8.75-u*3.0,-4.35+u*2.35; m.p('e',(0,y+.12,z+.42),(.5,.95,1.1),mane,(-38,0,0),r.uniform(.88,1.06))
        for x in (-1,1): L=(1.2+.55*u)*flow*r.uniform(.85,1.15); m.p('e',(x*(.43+.33*u),y-L*.2+.1,z+.38),(.42,L*1.1,.8),mane,(-14,0,x*(10+6*u)),r.uniform(.8,1.08))
    for x,L in ((-.16,.95),(.16,1.05),(0,1.2)): m.p('e',(x,8.75-L*.3,-5.25-L*.14),(.26,L,.24),mane,(38,0,x*60),r.uniform(.9,1.08))
    for i in range(7): x=(i-3)*.13; m.limb('e',(x*.4,5.75,3.6),(x,4.4,4.45+.1*(i%2)),.42,.5,mane,.25,r.uniform(.85,1.05)); m.limb('e',(x,4.7,4.4),(x*1.5,1.5-.35*(i%3)*flow,4.3+.12*(i%2)),.36,.55,mane,.15,r.uniform(.8,1.06))
    return m
def ring(m,c,w,h,t,col,r=(0,0,0)): m.p('c',c,(w,t,h),col,rot(*r)@rot(90))       # สายรัดรอบตัว (แกน Z)
def bridle(m,col=LEA,metal=0xC9CDD2):
    a=math.degrees(math.atan2(1.3,1.85)); d=V(0,-1.3,-1.85)/math.hypot(1.3,1.85)
    ring(m,V(0,8.35,-4.8)+d*1.62+V(0,-.05,0),1.0,1.16,.17,col,(-a,0,0)); m.p('c',(0,7.98,-5.05),(1.24,.17,1.75),col,rot(24)@rot(0))
    m.p('b',(0,8.72,-5.42),(.7,.16,.12),col,(-35,0,0)); m.limb('b',(.33,8.72,-5.4),(.56,8.45,-5.0),.1,.16,col,.1); m.limb('b',(-.33,8.72,-5.4),(-.56,8.45,-5.0),.1,.16,col,.1)
    for x in (-1,1): m.limb('b',(x*.55,8.1,-5.25),(x*.5,7.42,-5.95),.08,.15,col,.05); m.p('e',(x*.54,7.3,-5.95),(.16,.32,.32),metal); m.p('e',(x*.6,8.35,-4.95),(.14,.36,.36),metal); m.limb('c',(x*.55,7.25,-5.95),(x*.84,6.15,-3.1),.09,.09,col,.02); m.limb('c',(x*.84,6.15,-3.1),(x*.2,6.8,-1.0),.09,.09,col,.03)
def cloth(m,col,edge,z=.25,L=3.0,drop=2.1,fringe=True):
    m.p('b',(0,6.18,z),(1.5,.16,L),col)
    for x in (-1,1):
        R=rot(0,0,x*24); m.p('b',(x*.98,5.72,z),(.16,1.15,L),col,rot(0,0,x*40)); m.p('b',(x*1.36,4.72,z),(.14,drop*.72,L),col,(0,0,x*5))
        m.p('b',(x*1.44,4.72-drop*.36+.12,z),(.1,.22,L+.02),edge,(0,0,x*5))
        for q in (-1,1): m.p('b',(x*1.4,4.8,z+q*(L/2-.12)),(.14,drop*.7,.2),edge,(0,0,x*5))
        if fringe:
            for i in range(int(L/.24)): m.p('b',(x*1.44,4.72-drop*.36-.12,z-L/2+.14+i*.24),(.09,.32,.13),edge,f=.92+.12*(i%2))
def saddle(m,col=LEA,horn=True,metal=0xC9CDD2):
    m.p('e',(0,6.42,.2),(1.5,.55,2.1),col); m.p('e',(0,6.75,1.15),(1.6,1.15,.5),col,(-18,0,0),1.1); m.p('e',(0,6.75,-.75),(1.2,1.0,.55),col,(15,0,0),1.1)
    if horn: m.p('c',(0,7.3,-.9),(.24,.5,.24),col); m.p('e',(0,7.58,-.92),(.5,.22,.5),col,f=1.2)
    for x in (-1,1):
        m.p('e',(x*1.32,5.3,.15),(.32,1.9,1.35),col,(0,0,x*13),1.15); m.limb('b',(x*1.52,4.7,.1),(x*1.6,3.7,.1),.1,.2,col,0); m.p('b',(x*1.6,3.12,.1),(.4,.1,.7),metal)
        for q in (-1,1): m.limb('b',(x*1.6,3.75,.1+q*.06),(x*1.6,3.12,.1+q*.32),.12,.1,metal,.05)
def breast(m,col,metal):
    for x in (-1,1): m.limb('b',(x*1.3,5.35,-1.2),(x*1.18,4.55,-2.75),.12,.3,col,.04); m.limb('b',(x*1.18,4.6,-2.7),(x*.3,4.15,-3.62),.12,.3,col,.1); m.p('e',(x*1.24,4.62,-2.62),(.2,.4,.4),metal)
    m.p('e',(0,4.12,-3.62),(.5,.5,.2),metal)
def crupper(m,col,metal):
    for x in (-1,1):
        for a,b in (((1.0,5.95,1.7),(1.38,5.0,2.5)),((1.38,5.0,2.5),(1.22,4.85,3.3)),((1.22,4.85,3.3),(.2,4.9,3.95)),((.15,6.4,2.2),(1.0,5.9,2.6)),((1.0,5.9,2.6),(1.38,5.0,2.5)),((.15,6.3,2.7),(.95,5.7,3.2)),((.95,5.7,3.2),(1.22,4.85,3.3))): m.limb('b',(x*a[0],*a[1:]),(x*b[0],*b[1:]),.1,.2,col,.04)
        m.p('e',(x*1.4,5.0,2.5),(.18,.36,.36),metal); m.p('e',(x*1.25,4.85,3.3),(.18,.32,.32),metal)
def tassel(m,x,y,z,col,L=.8): m.p('e',(x,y,z),(.24,.24,.24),G); m.p('c',(x,y-L*.5,z),(.2,L*.85,.2),col)

def block(c,mane,hoof,nose=.75,sock=None):
    m=M(); s=sock or c
    m.p('b',(0,4.75,.1),(2.3,2.3,5.2),c); m.p('b',(0,4.75,-2.05),(2.5,2.75,2.1),c,(8,0,0),1.03); m.p('b',(0,4.95,2.1),(2.5,2.55,2.3),c,(-8,0,0),.98); m.p('b',(0,5.85,-1.3),(1.5,.5,2.6),c,(4,0,0))
    m.p('b',(0,3.6,.2),(2.0,.4,4.2),c,f=.88)
    m.p('b',(0,6.0,-2.9),(1.6,2.7,2.1),c,(-34,0,0)); m.p('b',(0,7.3,-3.85),(1.4,2.2,1.8),c,(-30,0,0),1.03)
    m.p('b',(0,8.15,-4.8),(1.35,1.5,1.7),c,(-28,0,0)); m.p('b',(0,7.65,-5.85),(1.1,1.12,1.5),c,(-28,0,0),1.03); m.p('b',(0,7.2,-6.7),(1.16,1.1,.75),c,(-28,0,0),nose)
    for x in (-1,1):
        m.p('b',(x*.6,8.45,-5.15),(.2,.36,.36),0x120D0A,(-28,0,0)); m.p('b',(x*.66,8.55,-5.25),(.12,.12,.12),0xFFFFFF,(-28,0,0)); m.p('b',(x*.3,7.3,-7.05),(.2,.2,.1),0x1A120D,(-28,0,0)); m.p('b',(x*.42,9.15,-4.3),(.36,.85,.3),c,(-10,0,-x*8)); m.p('b',(x*.42,9.12,-4.45),(.2,.55,.08),c,(-10,0,-x*8),.6)
        X=x*.78
        m.p('b',(X*1.02,4.25,-2.2),(1.05,2.3,1.5),c,(-6,0,0),.97); m.p('b',(X*1.0,4.3,2.35),(1.1,2.6,1.9),c,(10,0,0),.95)
        up=x>0; z=-2.3
        if up: m.limb('b',(X,3.6,-2.3),(X,2.45,-2.9),.82,.9,c,.25); m.limb('b',(X,2.5,-2.9),(X,1.15,-2.45),.66,.7,s,.12); h=(X,.95,-2.35,-22)
        else: m.limb('b',(X,3.6,-2.2),(X,2.2,-2.1),.82,.9,c,.15); m.limb('b',(X,2.3,-2.1),(X,.6,-2.0),.66,.7,s,.05); h=(X,.28,-2.05,0)
        m.p('b',h[:3],(.84,.55,.95),hoof,(h[3],0,0)); m.p('b',(h[0],h[1]+.38,h[2]+.02),(.78,.26,.84),s,(h[3],0,0),.92)
        q=.35 if up else -.35
        m.limb('b',(X,3.7,2.5),(X,2.3,3.05+q),.85,1.05,c,.2); m.limb('b',(X,2.45,3.05+q),(X,.6,2.85+q),.66,.74,s,.08); m.p('b',(X,.28,2.8+q),(.84,.55,.95),hoof); m.p('b',(X,.66,2.83+q),(.78,.26,.84),s,f=.92)
    for i in range(7): u=i/6; m.p('b',(0,8.95-u*2.9,-3.95+u*2.0),(.5,.95,.85),mane,(-32,0,0),.9+.14*(i%2)); m.p('b',(.7+.14*u,8.35-u*2.7,-3.7+u*1.9),(.26,1.2+.3*u,.62),mane,(-22,0,8),.85+.14*(i%2))
    m.p('b',(0,8.95,-5.0),(.6,.3,.95),mane,(-28,0,0)); m.p('b',(0,8.55,-5.68),(.45,.75,.2),mane,(-20,0,0),.92)
    m.limb('b',(0,5.8,3.1),(0,4.9,3.95),.62,.65,mane,.2); m.limb('b',(0,5.0,3.9),(0,3.1,4.25),.85,.85,mane,.1,.93); m.limb('b',(0,3.2,4.25),(0,1.7,4.15),.6,.6,mane,.05,.86)
    return m
def royal(m,plume=RED):
    cloth(m,RED,G,.2,3.2,2.3); m.p('b',(0,6.4,.1),(1.35,.4,1.9),0x6B1512); m.p('b',(0,6.8,1.05),(1.4,.85,.22),G,(-14,0,0)); m.p('b',(0,6.7,-.85),(1.1,.6,.2),G,(14,0,0))
    for x in (-1,1): m.p('e',(x*1.45,4.85,.2),(.16,1.0,1.0),G); m.p('e',(x*1.52,4.85,.2),(.12,.55,.55),0x1F6B57)

def h1(): return block(0x8A4D2C,0x3A1F13,0x33190E)
def h2():
    m=block(0x3B2A24,0x17110F,0x14100E,sock=0xD9CDB8); royal(m)
    for x in (-1,1):
        m.limb('b',(x*1.27,5.6,-1.4),(x*1.3,4.4,-3.05),.14,.3,RED,.04); tassel(m,x*1.38,4.6,-2.6,G); tassel(m,x*1.38,5.1,-2.0,G)
        m.limb('b',(x*.7,8.75,-4.75),(x*.6,7.35,-5.9),.1,.2,RED,.03); m.p('e',(x*.74,8.05,-5.0),(.16,.36,.36),G)
    m.p('b',(0,4.35,-3.18),(2.6,.32,.14),RED); m.p('e',(0,4.3,-3.28),(.6,.6,.16),G); m.p('b',(0,7.62,-6.2),(1.2,1.2,.2),RED,(-28,0,0))
    m.p('c',(0,9.35,-4.75),(.3,.4,.3),G); m.p('e',(0,10.0,-4.7),(.4,1.2,.45),RED,(8,0,0)); return m
def h3():
    m=rounded(0xEDE6DA,0xD9C79B,0x7A6252,.55,flow=1.15); cloth(m,0xA8482A,0xD8993F,.35,2.9,2.0); saddle(m); breast(m,LEA,0xC9CDD2); crupper(m,LEA,0xC9CDD2); bridle(m); return m
def h4():
    m=rounded(0x8A4A26,0x1C1310,0x2A1C14,.45,points=0x2B1A13); royal(m); breast(m,RED,G); crupper(m,RED,G); bridle(m,RED,G)
    for x in (-1,1):
        for y,z in ((4.95,-2.0),(4.42,-2.95),(4.95,2.5)): tassel(m,x*1.42 if z>-2.5 else x*1.1,y-.2,z,G,.7)
    m.p('c',(0,9.2,-4.95),(.3,.35,.3),G); m.p('e',(0,9.85,-4.9),(.42,1.25,.5),RED,(8,0,0)); return m
def h5():
    m=rounded(0x8C97A3,0xE3E9EF,0x3B4048,.45,points=0x4B535D,eye=0x4FA8FF,flow=1.35); r=random.Random(2)
    for c,s,a in (((.62,4.55,2.4),(1.45,3.3,2.5),14),((.68,4.65,-2.05),(1.25,3.2,2.0),-16),((0,4.8,.1),(2.55,2.75,6.6),0)):
        for x in (-1,1):
            for _ in range(13):
                th,ph=r.uniform(-.55,.95),r.uniform(-.75,.75); n=V(x*math.cos(th)*math.cos(ph),math.sin(th),math.cos(th)*math.sin(ph)); d=r.uniform(.3,.5); q=V(x*c[0],*c[1:])+rot(a)@(n*V(*s)/2)*1; N=rot(a)@(n/V(*s)); N/=np.linalg.norm(N); X=np.cross(N,V(0,0,1)); X/=np.linalg.norm(X); m.p('e',q,(d,.05,d),0xA9B4C0,np.stack([X,N,np.cross(X,N)],1))
    cloth(m,0x1D2C4D,0xB9C4D2,.25,2.8,1.9); saddle(m,0x2A2320,False); bridle(m,0x2A2320); breast(m,0x2A2320,0xC9CDD2); return m
def h6():
    m=rounded(0xC58A48,0xF1E3BF,0x6A5140,.6,points=0xEFE6D6,flow=1.2); m.limb('e',(0,8.55,-5.25),(0,7.5,-6.72),.3,.42,0xF4EEE2,.1); cloth(m,0x2E5A3A,0xC9A24A,.3,2.6,1.7,False); saddle(m,0x6B3B20,False); bridle(m,0x6B3B20,G); return m
HORSES=[('1','บล็อกน้ำตาล','เรียบ อ่านง่าย เข้ากับเกมบล็อก',h1),('2','บล็อกม้าศึก','ผ้าแดงทอง พู่ และขนนกบนหัว',h2),('3','ม้าขาวอานหนัง','ตัวโค้งมน อานและสายหนังครบชุด',h3),('4','ม้าทรงขุนนาง','เครื่องม้าแดงทองแนวไทย',h4),('5','ม้าสีหมอก','เทาลายจุด แผงคอขาว ตาฟ้า',h5),('6','ม้าทองชาวบ้าน','ขนทอง ขาขาว อานเรียบ',h6)]

def trace(P,O,D,best=None,anyhit=False):
    """ยิงเส้นขนานจาก O (n,3) ทิศ D ใส่ทุกชิ้น"""
    n=len(O); T=np.full(n,1e9); N=np.zeros((n,3)); I=np.full(n,-1); hit=np.zeros(n,bool)
    ax=np.cross(D,[.3,1,.2]); ax/=np.linalg.norm(ax); ay=np.cross(D,ax); oa,ob=O@ax,O@ay
    for i,(k,c,s,R,_) in enumerate(P):
        rad=np.linalg.norm(s)/2; idx=np.nonzero((abs(oa-c@ax)<rad)&(abs(ob-c@ay)<rad)&(~hit if anyhit else True))[0]
        if not len(idx): continue
        h=s/2; o=(O[idx]-c)@R/h; d=D@R/h
        with np.errstate(all='ignore'):
            if k=='b':
                a=(-1-o)/d; b=(1-o)/d; lo=np.minimum(a,b); t=lo.max(1); ok=t<=np.maximum(a,b).min(1); w=lo.argmax(1); nn=np.zeros((len(idx),3)); nn[np.arange(len(idx)),w]=-np.sign(d[w])
            else:
                m=V(1,1,1) if k=='e' else V(1,0,1); A=(d*d*m).sum(); B=(o*d*m).sum(1); C=(o*o*m).sum(1)-1; q=B*B-A*C; ok=q>=0; t=(-B-np.sqrt(np.maximum(q,0)))/A; nn=(o+t[:,None]*d)*m
                if k=='c':
                    side=ok&(abs(o[:,1]+t*d[1])<=1); t2=(-np.sign(d[1])-o[:,1])/d[1]; p=o+t2[:,None]*d; cap=(p[:,0]**2+p[:,2]**2<=1)&~side; t=np.where(cap,t2,t); nn[cap]=V(0,-np.sign(d[1]),0); ok=side|cap
        if anyhit: hit[idx[ok&(t>.02)]]=True; continue
        g=ok&(t<T[idx]); j=idx[g]; T[j]=t[g]; I[j]=i; v=nn[g]/h@R.T; N[j]=v/np.linalg.norm(v,axis=1,keepdims=True)
    return hit if anyhit else (T,N,I)
def render(P,W,H,yaw,el,sc,ss=2):
    w,h=W*ss,H*ss; y,e=math.radians(yaw),math.radians(el); f=V(-math.sin(y)*math.cos(e),-math.sin(e),math.cos(y)*math.cos(e))     # yaw 0 = มองหน้าม้าตรง
    r=np.cross(f,[0,1,0]); r/=np.linalg.norm(r); u=np.cross(r,f); cen=V(0,4.75,-1.0)
    gx,gy=np.meshgrid((np.arange(w)+.5-w/2)/(sc*ss),(h/2-np.arange(h)-.5)/(sc*ss)); O=cen+gx.reshape(-1,1)*r+gy.reshape(-1,1)*u-f*30
    T,N,I=trace(P,O,f); L=r*-.45+V(0,.85,0)-f*.55; L/=np.linalg.norm(L); hor=gy.ravel()
    k=np.clip((gy.ravel()*sc/H*2+1)/2,0,1)[:,None]; img=rgb(0xD8C7A0)*(1-k)+rgb(0xF3EBD9)*k
    tg=-O[:,1]/f[1]; Pg=O+tg[:,None]*f; near=(I<0)&(abs(Pg[:,0])<9)&(abs(Pg[:,2])<11); j=np.nonzero(near)[0]; sh=np.zeros(len(j))
    for a,b in ((0,0),(.09,.03),(-.06,.08),(-.05,-.09)): l=L+r*a+V(0,0,b); l/=np.linalg.norm(l); sh+=trace(P,Pg[j],l,anyhit=True)/4
    img[j]*=1-.42*sh[:,None]
    j=np.nonzero(I>=0)[0]; n=N[j]; p=O[j]+T[j,None]*f; s=trace(P,p+n*.05,L,anyhit=True); col=np.array([x[4] for x in P])[I[j]]
    dif=np.maximum(n@L,0)*np.where(s,.18,1); hv=L-f; hv/=np.linalg.norm(hv); sp=np.maximum(n@hv,0)**28*np.where(s,0,1)*.16; rim=(1+n@f).clip(0,1)**3*.12
    sky=.5+.5*n[:,1]; img[j]=col*(.34+.24*sky+.66*dif)[:,None]*V(1.02,1,.96)+255*(sp+rim*.5)[:,None]
    return Image.fromarray(np.clip(img,0,255).reshape(h,w,3).astype(np.uint8)).resize((W,H),Image.LANCZOS)
def job(a):
    P=HORSES[a[0]][3](); return render(P,int(640*a[1]),int(600*a[1]),a[2],11,49*a[1],2 if a[1]==1 else 1),len(P)
if __name__=='__main__':
    from multiprocessing import Pool
    q=float(sys.argv[1]) if len(sys.argv)>1 else 1; side=len(sys.argv)>2; final=q==1 and not side
    F=lambda s,b=0:ImageFont.truetype(r'C:\Windows\Fonts\%s.ttf'%('LeelaUIb' if b else 'LeelawUI'),s)
    w,h=640,600; S=Image.new('RGB',(w*3+40,(h+100)*2+30),'#3a2415'); d=ImageDraw.Draw(S)
    with Pool(3) as pool: out=pool.map(job,[(i,q,float(sys.argv[2]) if side else 38) for i in range(6)])
    for i,((k,n,t,_),(im,c)) in enumerate(zip(HORSES,out)):
        im=im.resize((w,h)); x,y=10+i%3*(w+10),10+i//3*(h+110); S.paste(im,(x,y)); d.rectangle((x,y+h,x+w-1,y+h+99),fill='#f3ebd9'); d.text((x+20,y+h+10),f'{k}. {n}',font=F(34,1),fill='#3a2415'); d.text((x+20,y+h+56),t,font=F(23),fill='#6b513a'); print(k,n,c,'ชิ้น')
        if final: im.save(f'horse_{k}.png')
    S.save('horses.png' if final else 'test.png')
