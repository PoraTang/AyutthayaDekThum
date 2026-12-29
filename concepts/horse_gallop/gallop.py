"""ตัวอย่างท่าม้าควบ (ยังไม่ต่อกับเกม)  รัน: python gallop.py  ได้ gallop.gif และ poses.png
แกนเดียวกับเกม: หน้าม้าหันไป -Z  ขาแต่ละข้างมี 3 ท่อน: ท่อนบน ท่อนล่าง กีบ"""
import numpy as np, math
from PIL import Image, ImageDraw, ImageFont
C=0x7A4B2B; DK=0x3A2314; UP,LO,HIP=2.2,2.0,4.05
# เส้นทางข้อเท้าเทียบกับสะโพก: (จังหวะ, ไปหน้า, สูงจากพื้น)  0-.25 = เท้าแตะพื้น
FORE=[(0,1.45,0),(.125,-.1,0),(.25,-1.65,0),(.38,-1.75,1.2),(.52,-.9,2.35),(.68,.6,2.3),(.86,1.85,1.0),(1,1.45,0)]
HIND=[(0,1.35,0),(.125,-.2,0),(.25,-1.75,0),(.38,-2.0,.95),(.52,-1.3,1.65),(.7,.3,1.35),(.87,1.6,.5),(1,1.35,0)]
START=(.30,.42,0,.11)          # จังหวะที่แต่ละขาแตะพื้น: หน้าซ้าย หน้าขวา หลังซ้าย หลังขวา
def path(K,p):
    i=next(i for i in range(len(K)-1) if K[i][0]<=p<=K[i+1][0]); a,b=K[i],K[i+1]; u=(p-a[0])/(b[0]-a[0])
    n=len(K)-1; pr=K[i-1] if i else (K[n-1][0]-1,*K[n-1][1:]); nx=K[i+2] if i+2<=n else (K[1][0]+1,*K[1][1:])
    def f(j):
        h=b[0]-a[0]; m0=(b[j]-pr[j])/(b[0]-pr[0])*h; m1=(nx[j]-a[j])/(nx[0]-a[0])*h
        return (2*u**3-3*u*u+1)*a[j]+(u**3-2*u*u+u)*m0+(3*u*u-2*u**3)*b[j]+(u**3-u*u)*m1
    return f(1),(0 if p<=.25 else max(0,f(2)))
def body(t): return .34*max(0,math.sin((t-.62)/.42*math.pi)) if .62<t<1.04 else 0, math.radians(4.5)*math.sin(2*math.pi*(t+.12))
def Rx(a): c,s=math.cos(a),math.sin(a); return np.array([[1,0,0],[0,c,-s],[0,s,c]])
def hexc(h,f=1): return np.array([(h>>16&255),(h>>8&255),h&255])*f
def seg(p,q,w,d,c,ov=.12):
    p,q=np.array(p),np.array(q); v=q-p; L=np.linalg.norm(v); a=math.atan2(-v[2],-v[1])   # ท่อนชี้ลงตามแกน -Y
    return ((p+q)/2,(w,L+ov*2,d),Rx(a),c)
def pose(t):
    B=[]; bob,pit=body(t); R=Rx(pit); O=np.array([0,4.7+bob,0])
    w=lambda x,y,z: O+R@np.array([x,y-4.7,z])
    def b(x,y,z,sx,sy,sz,c=C,r=0): B.append((w(x,y,z),(sx,sy,sz),R@Rx(math.radians(r)),c))
    nod=6*math.sin(2*math.pi*(t+.05))
    b(0,4.7,0,2.5,2.6,5.6); b(0,4.85,-2.5,2.6,2.9,2.1,r=12); b(0,4.95,2.5,2.7,2.8,2.3,r=-10); b(0,4.2,.6,2.3,2.2,3.2,0x70452A)
    P=np.array([0,5.7,-3.1]); N=Rx(math.radians(nod))
    def nk(x,y,z,sx,sy,sz,c=C,r=0): q=P+N@(np.array([x,y,z])-P); B.append((w(*q),(sx,sy,sz),R@N@Rx(math.radians(r)),c))
    nk(0,6.5,-3.8,1.5,3.6,2.0,r=-42); nk(0,7.75,-5.0,1.25,2.2,1.5,r=-42); nk(0,8.1,-6.1,1.2,1.45,2.2,r=-34); nk(0,7.35,-7.15,.95,1.05,1.5,0x5F3A21,r=-34)
    for x in (-.36,.36): nk(x,9.05,-5.45,.3,.85,.3,r=-15); nk(x*1.72,8.3,-6.0,.1,.32,.32,0x15100D)
    for i in range(5): nk(0,6.3+i*.55,-2.35-i*.62,.4,1.1,1.0,DK,r=-20+8*math.sin(2*math.pi*t+i))
    y,z,a=5.9,3.5,math.radians(66)
    for i in range(4):
        a2=a+math.radians(12*math.sin(2*math.pi*t-i*.9)+i*6); q=(0,y-math.cos(a2)*1.25,z+math.sin(a2)*1.25)
        B.append(seg(w(0,y,z),w(*q),(.75,.85,.7,.4)[i],(.7,.8,.6,.35)[i],DK)); y,z=q[1:]
    b(0,6.15,.1,2.8,.45,2.7,0x8C2A22); b(0,6.5,1.3,2.4,.8,.5,0xE0A92E)
    for i,(x,z0) in enumerate(((-.8,-2.4),(.8,-2.4),(-.85,2.5),(.85,2.5))):
        fore=i<2; p=(t-START[i])%1; f,h=path(FORE if fore else HIND,p); H=w(x,HIP,z0); A=np.array([H[0],h+.55,z0-f])
        d=A-H; L=min(np.linalg.norm(d),UP+LO-.02); A=H+d/np.linalg.norm(d)*L
        base=math.atan2(-d[2],-d[1]); k=math.acos((UP*UP+L*L-LO*LO)/(2*UP*L)); a=base+(k if fore else -k)
        J=H+np.array([0,-math.cos(a),-math.sin(a)])*UP; s=C if x>0 else 0x613A20
        B.append(seg(H,J,.95,1.15 if fore else 1.4,s)); B.append(seg(J,A,.62,.66,s)); B.append((J,(.72,.74,.74),np.eye(3),s))
        lo=math.atan2(-(A-J)[2],-(A-J)[1]); sw=min(1,h/1.0); th=lo*.5*(1-sw)+sw*(lo-math.radians(38)); 
        F=A+np.array([0,-math.cos(th),-math.sin(th)])*.55; B.append(seg(A,F,.74,.86,0x1E1612,0))
    return B
FA=[((1,0,0),[(1,1,1),(1,1,-1),(1,-1,-1),(1,-1,1)]),((-1,0,0),[(-1,1,1),(-1,1,-1),(-1,-1,-1),(-1,-1,1)]),((0,1,0),[(1,1,1),(1,1,-1),(-1,1,-1),(-1,1,1)]),((0,-1,0),[(1,-1,1),(1,-1,-1),(-1,-1,-1),(-1,-1,1)]),((0,0,1),[(1,1,1),(1,-1,1),(-1,-1,1),(-1,1,1)]),((0,0,-1),[(1,1,-1),(1,-1,-1),(-1,-1,-1),(-1,1,-1)])]
def render(t,W,H,yaw,el,sc,scroll=0):
    """วาดด้วย z-buffer; yaw 0 = มองจากด้านขวา หัวม้าอยู่ขวาของภาพ"""
    W2,H2=W*2,H*2; sc*=2; y,e=math.radians(yaw),math.radians(el)
    f=np.array([-math.cos(y)*math.cos(e),-math.sin(e),math.sin(y)*math.cos(e)]); r=np.cross(f,[0,1,0]); r/=np.linalg.norm(r); u=np.cross(r,f)
    img=np.empty((H2,W2,3)); img[:]=hexc(0xEFE5CF); zb=np.full((H2,W2),1e9); L=np.array([.45,.85,-.3]); L/=np.linalg.norm(L); cen=np.array([0,4.3,-.8])
    def quad(P,col,sh=False):
        q=(np.array(P)-cen); s=np.stack([W2/2+q@r*sc,H2/2-q@u*sc],1); dep=q@f
        x0,y0=np.maximum(np.floor(s.min(0)).astype(int),0); x1,y1=np.minimum(np.ceil(s.max(0)).astype(int)+1,(W2,H2))
        if x1<=x0 or y1<=y0: return
        gx,gy=np.meshgrid(np.arange(x0,x1)+.5,np.arange(y0,y1)+.5); ps=ng=np.ones(gx.shape,bool)
        for i in range(4):
            a,b=s[i],s[(i+1)%4]; c=(b[0]-a[0])*(gy-a[1])-(b[1]-a[1])*(gx-a[0]); ps=ps&(c>=0); ng=ng&(c<=0)
        M=np.c_[s[:3],np.ones(3)]
        if abs(np.linalg.det(M))<1e-6: return
        k=np.linalg.solve(M,dep[:3]); z=k[0]*gx+k[1]*gy+k[2]; zz=zb[y0:y1,x0:x1]; m=(ps|ng)&(z<zz)
        if sh: img[y0:y1,x0:x1][m]=col
        else: zz[m]=z[m]; img[y0:y1,x0:x1][m]=col
    G=40
    for k in range(-8,9): z=k*4+scroll%4; quad([(-5,0,z),(5,0,z),(5,0,z+.25),(-5,0,z+.25)],hexc(0xCDBB95),True)
    B=pose(t)
    for c,s,R,_ in B:
        P=[c+R@(np.array(v)*np.array(s)/2) for v in FA[2][1]]; P=[np.array([p[0]-p[1]*.25,0.01,p[2]]) for p in P]; quad(P,hexc(0xB7A47C),True)
    for c,s,R,col in B:
        for n,vs in FA:
            n=R@np.array(n)
            if n@f>=0: continue
            quad([c+R@(np.array(v)*np.array(s)/2) for v in vs],np.clip(hexc(col)*(.62+.62*max(0,n@L)),0,255))
    return Image.fromarray(img.astype(np.uint8)).resize((W,H),Image.LANCZOS)
if __name__=='__main__':
    F=lambda s:ImageFont.truetype(r'C:\Windows\Fonts\LeelawUI.ttf',s); N=20; fr=[]
    for i in range(N):
        t=i/N; im=Image.new('RGB',(1200,480),'#efe5cf'); im.paste(render(t,640,480,0,6,35,t*12),(0,0)); im.paste(render(t,560,480,-42,16,33,t*12),(640,0)); fr.append(im)
    fr[0].save('gallop.gif',save_all=True,append_images=fr[1:],duration=30,loop=0)
    T=[(.03,'หลังซ้ายแตะพื้น'),(.18,'หลังขวารับน้ำหนัก'),(.36,'หน้าซ้ายแตะพื้น'),(.54,'หน้าขวาส่งตัว'),(.76,'ลอยตัว ขาพับใต้ท้อง (ท่าในภาพ)'),(.90,'เหยียดขาหลังเตรียมลง')]
    S=Image.new('RGB',(1560,900),'#efe5cf'); d=ImageDraw.Draw(S)
    for i,(t,n) in enumerate(T): x,y=i%3*520,i//3*450; S.paste(render(t,520,390,0,6,29),(x,y+50)); d.text((x+24,y+16),f'{i+1}. {n}',font=F(24),fill='#3a2415')
    S.save('poses.png')
