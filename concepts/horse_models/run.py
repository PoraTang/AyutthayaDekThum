"""ม้าแบบ 1 และ 2 กับท่าควบ (ยังไม่ต่อกับเกม)  รัน: python run.py  ได้ run_1_2.gif และ run_poses.png"""
import sys,os,math; sys.path.insert(0,os.path.join(os.path.dirname(os.path.abspath(__file__)),'..','horse_gallop'))
import numpy as np, horses as H, gallop as g
from PIL import Image,ImageDraw,ImageFont
V=H.V; N=16
COL={0:(0x8A4D2C,0x8A4D2C,0x33190E,0x3A1F13),1:(0x3B2A24,0xD9CDB8,0x14100E,0x17110F)}   # ตัว ขาล่าง กีบ หาง
def still(k):
    """ชิ้นส่วนลำตัว แยกขาท่อนล่างและหางออก (สร้างใหม่ตามจังหวะ)"""
    B,Hd=[],[]
    for p in H.HORSES[k][3]():
        c,s=p[1],p[2]
        leg=abs(c[0])>.6 and abs(c[0])<.95 and c[1]<3.75 and s[0]<.9 and p[0]=='b' and s[1]<2.4 and not(k==1 and s[0]<.2)
        if leg or (abs(c[0])<.01 and c[2]>3.3 and p[0]=='b'): continue
        (Hd if c[1]>5.9 and c[2]<-2.3 else B).append(p)
    return B,Hd
def frame(k,t,S=None):
    """S = ท่าอื่นที่ไม่ใช่ควบ: dict(bob,pit,nod,lift,feet=[(ไปหน้า,สูง)]*4,tail)"""
    c,sock,hoof,tail=COL[k]; B,Hd=still(k); bob,pit=(S['bob']+S['lift'],math.radians(S['pit'])) if S else g.body(t); R=g.Rx(pit); C=V(0,4.7,0); O=C+V(0,bob,0); w=lambda p:O+R@(V(*p)-C)
    Q=g.Rx(math.radians(S['nod'] if S else 6*math.sin(2*math.pi*(t+.05)))); P0=V(0,5.7,-2.4); m=H.M()
    for p in B: m.append((p[0],w(p[1]),p[2],R@p[3],p[4]))
    for p in Hd: m.append((p[0],w(P0+Q@(p[1]-P0)),p[2],R@Q@p[3],p[4]))
    q=w((0,5.75,3.05)); a=math.radians(S['tail'] if S else 62)
    for i in range(4):
        a+=math.radians((S['curl'] if S else 5)+(S['wag'] if S else 10)*math.sin(2*math.pi*t-i*.9)); n=q+V(0,-math.cos(a),math.sin(a))*1.2; m.limb('b',q,n,(.62,.8,.7,.45)[i],(.62,.78,.62,.4)[i],tail,.12,1-.05*i); q=n
    low=9
    for i,(x,z0) in enumerate(((-.78,-2.25),(.78,-2.25),(-.78,2.4),(.78,2.4))):
        fore=i<2; f,h=S['feet'][i] if S else g.path(g.FORE if fore else g.HIND,(t-g.START[i])%1); hp=w((x,g.HIP,z0)); A=V(x,h+.55,z0-f)
        if S and S['lift']>0: q_=min(1,S['lift']/1.5); A=A*(1-q_)+w(A)*q_+V(0,S['lift']*(1-q_),0)   # ลอยอยู่: เท้าเอียงไปกับตัว
        d=A-hp; L=min(np.linalg.norm(d),g.UP+g.LO-.02); A=hp+d/np.linalg.norm(d)*L
        k_=math.acos((g.UP**2+L*L-g.LO**2)/(2*g.UP*L)); a=math.atan2(-d[2],-d[1])+(k_ if fore else -k_); J=hp+V(0,-math.cos(a),-math.sin(a))*g.UP
        m.limb('b',hp,J,.84,.95 if fore else 1.1,c,.18); m.limb('b',J,A,.68,.74,sock,.14)
        lo=math.atan2(-(A-J)[2],-(A-J)[1]); sw=min(1,h); th=lo*.12*(1-sw)+sw*(lo-math.radians(35)); u=V(0,-math.cos(th),-math.sin(th))
        m.p('b',A+u*.02,(.78,.26,.84),sock,g.Rx(th),.92); m.p('b',A+u*.28,(.84,.54,.95),hoof,g.Rx(th)); low=min(low,(A+u*.55)[1])
    return m,low
def job(a): k,t,yaw=a; m,low=frame(k,t); return H.render(m,624,528,yaw,9,38,1).resize((520,440),Image.LANCZOS),low
if __name__=='__main__':
    from multiprocessing import Pool
    jobs=[(k,i/N,y) for i in range(N) for k in (0,1) for y in (90,42)]
    with Pool(max(2,min(6,(os.cpu_count() or 4)-2))) as p: out=p.map(job,jobs,chunksize=4)
    fr=[]
    for i in range(N):
        im=Image.new('RGB',(1050,890),'#3a2415')
        for j in range(4): im.paste(out[i*4+j][0],(5+j%2*520,5+j//2*440))
        fr.append(im)
    fr[0].save('run_1_2.gif',save_all=True,append_images=fr[1:],duration=35,loop=0)
    S=Image.new('RGB',(1560,890),'#3a2415')
    for r in (0,1):
        for c,i in enumerate((2,6,12)): S.paste(out[i*4+r*2][0].resize((515,436)),(5+c*518,5+r*442))
    S.save('run_poses.png'); lows=[o[1] for o in out]; print('กีบต่ำสุด',round(min(lows),2),'สูงสุดตอนลอย',round(max(lows),2),'ชิ้น',[len(frame(k,0)[0]) for k in (0,1)])
