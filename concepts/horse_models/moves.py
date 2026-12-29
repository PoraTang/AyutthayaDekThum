"""ท่าเดินและท่ากระโดดของม้าแบบ 1 และ 2 (ยังไม่ต่อกับเกม)  รัน: python moves.py  ได้ walk.gif jump.gif moves.png"""
import os,math,numpy as np, run, horses as H
from PIL import Image,ImageDraw,ImageFont
def curve(K,u,loop=False):
    """เส้นโค้งผ่านจุด K=[(เวลา,ค่า...)]"""
    n=len(K)-1; i=next(i for i in range(n) if u<=K[i+1][0]); a,b=K[i],K[i+1]; h=b[0]-a[0]; x=(u-a[0])/h
    P=K[i-1] if i else (K[n-1][0]-1,*K[n-1][1:]) if loop else a; N=K[i+2] if i+2<=n else (K[1][0]+1,*K[1][1:]) if loop else b
    def f(j):
        A=(b[j]-a[j])/h; B=(a[j]-P[j])/(a[0]-P[0]) if P is not a else A; C=(N[j]-b[j])/(N[0]-b[0]) if N is not b else A     # ไม่ให้เลยจุด
        m0=0 if A*B<=0 else 2*A*B/(A+B); m1=0 if A*C<=0 else 2*A*C/(A+C)
        return (2*x**3-3*x*x+1)*a[j]+(x**3-2*x*x+x)*m0*h+(3*x*x-2*x**3)*b[j]+(x**3-x*x)*m1*h
    return [f(j) for j in range(1,len(a))]
# เดิน: เท้าแต่ละข้างแตะพื้น 62% ของรอบ ลงทีละข้าง หลังซ้าย หน้าซ้าย หลังขวา หน้าขวา
def walk(t):
    ft=[]
    for i,s in enumerate((.25,.75,0,.5)):
        p=(t-s)%1; r=1.05 if i<2 else 1.0
        if p<.62: ft.append((r-2*r*p/.62,0))
        else: u=(p-.62)/.38; ft.append((-r+2*r*(3*u*u-2*u**3),(.95 if i<2 else .7)*math.sin(math.pi*u)**1.3))
    return dict(bob=.4+.05*math.cos(4*math.pi*(t-.06)),pit=1.1*math.sin(4*math.pi*(t+.05)),nod=4+3.5*math.sin(4*math.pi*(t+.1)),lift=0,feet=ft,tail=30,curl=-5,wag=5)
# กระโดด: ย่อ ถีบ ลอย ยื่นขาหน้า ลงพื้น   (เวลา, ย่อตัว, มุมตัว, มุมคอ)
BODY=[(0,.45,0,0),(.12,-.45,-3,-8),(.25,-.25,15,4),(.32,0,17,0),(.5,0,6,-10),(.66,0,-9,-2),(.8,-.1,-10,8),(.89,-.6,-2,5),(1,.45,0,0)]
FL=[(0,0,0),(.12,.1,0),(.2,.5,1.3),(.32,.9,2.1),(.5,.5,2.35),(.66,1.2,.9),(.78,1.05,0),(.89,-.1,0),(.94,-.2,.35),(1,0,0)]
HL=[(0,0,0),(.12,.55,0),(.25,-.5,0),(.31,-1.35,0),(.4,-2.1,.8),(.55,-1.1,1.75),(.7,.4,1.6),(.8,1.0,.9),(.88,.8,0),(1,0,0)]
UPH=5.0
def jump(u):
    b,p,n=curve(BODY,u); q=(u-.3)/.48; lift=UPH*4*q*(1-q) if 0<q<1 else 0; ft=[]
    for i in range(4):
        K=FL if i<2 else HL; f,h=curve(K,min(1,max(0,u-(.02 if i%2 else 0)*(1 if 0<u<1 else 0)))); ft.append((f,max(0,h)))
    return dict(bob=b,pit=p,nod=n,lift=lift,feet=ft,tail=25+45*math.sin(math.pi*u),curl=2,wag=5)
NW,NJ=16,24
def job(a):
    mv,k,i=a; S=walk(i/NW) if mv=='walk' else jump(i/(NJ-1)); t=i/NW if mv=='walk' else i/NJ; m,low=run.frame(k,t,S)
    hgt,sc=(528,38) if mv=='walk' else (640,27); return H.render(m,624,hgt,90 if k==0 else 48,9,sc,1).resize((520,hgt*5//6),Image.LANCZOS),low
if __name__=='__main__':
    from multiprocessing import Pool
    J=[('walk',k,i) for i in range(NW) for k in (0,1)]+[('jump',k,i) for i in range(NJ) for k in (0,1)]
    with Pool(max(2,min(6,(os.cpu_count() or 4)-2))) as p: R=p.map(job,J,chunksize=3)
    def gif(rs,name,ms):
        fr=[]
        for i in range(0,len(rs),2): a,b=rs[i][0],rs[i+1][0]; im=Image.new('RGB',(1050,a.height+10),'#3a2415'); im.paste(a,(5,5)); im.paste(b,(525,5)); fr.append(im)
        fr[0].save(name,save_all=True,append_images=fr[1:],duration=ms,loop=0); return fr
    w=gif(R[:2*NW],'walk.gif',55); j=gif(R[2*NW:],'jump.gif',[40]*(NJ-1)+[500])
    F=ImageFont.truetype(r'C:\Windows\Fonts\LeelaUIb.ttf',26); S=Image.new('RGB',(1590,2*(533+44)+440+44+10),'#f3ebd9'); d=ImageDraw.Draw(S)
    for c,i in enumerate((0,4,10)): S.paste(w[i].crop((5,5,525,445)),(5+c*528,44)); d.text((20+c*528,6),f'เดิน {c+1}',font=F,fill='#3a2415')
    for c,(i,n) in enumerate(((3,'ย่อตัว'),(5,'ยกขาหน้า ถีบขาหลัง'),(8,'พุ่งขึ้น'),(12,'ลอยสูงสุด ขาพับ'),(16,'ยื่นขาหน้ารอลง'),(20,'ขาหลังลง ย่อรับแรง'))):
        x,y=5+c%3*528,528+c//3*577; S.paste(j[i].crop((5,5,525,538)),(x,y)); d.text((x+15,y-40),f'กระโดด {c+1}. {n}',font=F,fill='#3a2415')
    S.save('moves.png')
    print('เดิน กีบต่ำสุด/สูงสุด',round(min(r[1] for r in R[:2*NW]),2),round(max(r[1] for r in R[:2*NW]),2)); print('กระโดด กีบต่ำสุดรายเฟรม',[float(round(R[2*NW+2*i][1],1)) for i in range(NJ)])
