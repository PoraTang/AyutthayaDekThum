"""ดนตรีกับเสียงประกอบ สังเคราะห์เองทั้งหมด -> snd.wav"""
import numpy as np, os, wave
from scipy.signal import butter,sosfilt,fftconvolve
SR=44100; P=os.environ['P']+'/pr/'; D=[2.9,2.1,3.3,3.2,1.3,3.05,3.5,4.4,3.2,2.1,2.0,2.4,3.6,3.0,4.8,4.2,6.0]; N=[int(round(d*24)) for d in D]; T=np.r_[0,np.cumsum(N)]/24; A=lambda s,t=0:T[s-1]+t; L=T[-1]+.4
dry=np.zeros((int(L*SR)+SR*4,2)); wet=np.zeros_like(dry); rng=np.random.default_rng(4)
def tt(d): return np.arange(int(d*SR))/SR
def put(x,t,g=1,pan=0,rv=.25):
    i=int(max(0,t)*SR); j=min(len(dry),i+len(x)); x=x[:j-i]*g; s=np.c_[x*np.sqrt((1-pan)/2),x*np.sqrt((1+pan)/2)]*1.41; dry[i:j]+=s; wet[i:j]+=s*rv
def flt(x,k,f,o=2): return sosfilt(butter(o,np.array(f)/(SR/2),k,output='sos'),x)
nz=lambda d:rng.normal(0,1,int(d*SR))
def drum(f=62,d=.7,k=1.): t=tt(d); return np.sin(2*np.pi*(f*t+f*1.6*.035*(1-np.exp(-t/.035))))*np.exp(-t/(d*.28))+.35*k*flt(nz(d),'bandpass',(180,1400))*np.exp(-t/.02)
def tapon(f=150,d=.35): t=tt(d); return (np.sin(2*np.pi*(f*t+f*.02*(1-np.exp(-t/.02))))*np.exp(-t/.09)+.4*np.sin(2*np.pi*f*1.59*t)*np.exp(-t/.05)+.25*flt(nz(d),'bandpass',(600,3500))*np.exp(-t/.008))
def ching(o=True): d=1.1 if o else .12; t=tt(d); return sum(a*np.sin(2*np.pi*f*t+f) for f,a in ((3120,1),(4470,.7),(6810,.5),(8230,.3)))*np.exp(-t/(d*.25))*.3
def gong(f=92,d=5): t=tt(d); return sum(a*np.sin(2*np.pi*f*r*t*(1+.004*np.exp(-t*3))+r)*np.exp(-t/(d*q)) for r,a,q in ((1,1,.35),(1.51,.6,.25),(2.02,.5,.2),(2.74,.4,.14),(3.8,.3,.09),(5.2,.2,.05)))*.5*np.minimum(1,t/.006)
F0=293.7; nt=lambda n:F0*2**(n/7)          # บันไดเสียงไทย 7 เสียงเท่า
def ranat(n,d=.7,g=1): f=nt(n); t=tt(d); return g*(np.sin(2*np.pi*f*t)*np.exp(-t/.2)+.3*np.sin(2*np.pi*f*3.9*t)*np.exp(-t/.04)+.12*np.sin(2*np.pi*f*9.2*t)*np.exp(-t/.012))
def roll(n,d): r=np.zeros(int((d+.6)*SR)); [r.__setitem__(slice(int(k*.0625*SR),int(k*.0625*SR)+int(.5*SR)),r[int(k*.0625*SR):int(k*.0625*SR)+int(.5*SR)]+ranat(n-7*(k%2),.5)*(.5+.5*k*.0625/d)) for k in range(int(d/.0625))]; return r
def pad(ns,d,a=.6,r=.8,br=1200,det=.004):
    t=tt(d+r); x=np.zeros(len(t))
    for n in ns:
        for q in (-1,0,1): p=(nt(n)*(1+q*det)*t+rng.uniform())%1; x+=2*p-1
    return flt(x/len(ns)/3,'lowpass',br)*np.minimum(1,t/a)*np.clip((d+r-t)/r,0,1)
def horn(ns,d,br=1500): t=tt(d+.3); x=np.zeros(len(t)); [x.__iadd__(((nt(n)*t*(1+q)+rng.uniform())%1*2-1)) for n in ns for q in (-.003,.003)]; e=np.minimum(1,t/.05)*np.clip((d+.3-t)/.3,0,1); return (flt(x,'lowpass',500)*.6+flt(x,'lowpass',br)*np.exp(-t/.4))/len(ns)/2*e
def whoosh(d=.5,lo=300,hi=3000,pk=.6): t=tt(d); u=t/d; e=np.where(u<pk,(u/pk)**2,((1-u)/(1-pk))**1.5); x=nz(d); return (flt(x,'bandpass',(lo,hi))*e+flt(x,'bandpass',(hi*.7,hi*2.2))*e**3*.6)*.8
def boom(d=2.4,f=44): t=tt(d); return np.tanh(2*np.sin(2*np.pi*(f*t+f*3*.06*(1-np.exp(-t/.06))))*np.exp(-t/(d*.25)))+.5*flt(nz(d),'lowpass',900)*np.exp(-t/.16)
def shing(d=1.2,up=1): t=tt(d); return sum(a*np.sin(2*np.pi*(f*t+60*up*t*t)) for f,a in ((2650,.6),(3910,.6),(5480,.5),(7330,.4),(9120,.25)))*np.minimum(1,t/.02)*np.exp(-t/.25)*.4+flt(nz(d),'highpass',5000)*np.exp(-t/.06)*.4
def clang(d=.8): t=tt(d); return sum(a*np.sin(2*np.pi*f*t) for f,a in ((1180,.7),(1930,.8),(3270,.7),(4710,.6),(6950,.4)))*np.exp(-t/.13)*.4+flt(nz(d),'highpass',2500)*np.exp(-t/.015)*.8
def riser(d): t=tt(d); u=t/d; return flt(nz(d),'bandpass',(500,6000))*u**2.5*.5+np.sin(2*np.pi*(90*t+160*t*t/d))*u**2*.4
def roar(d=1.5,f=78): t=tt(d); u=t/d; p=2*np.pi*np.cumsum(f*(1+.5*np.sin(np.pi*u)+.05*np.interp(t,np.arange(0,d+.1,.02),rng.normal(0,1,len(np.arange(0,d+.1,.02))))))/SR; x=np.tanh(3*np.sin(p)+2*np.sin(p*.5+1)+nz(d)*.9); return (flt(x,'bandpass',(180,900))*1.3+flt(x,'bandpass',(1100,2600))*.5)*np.sin(np.pi*u**.6)**.8
def trumpet(d=1.1,f=430): t=tt(d); u=t/d; p=2*np.pi*np.cumsum(f*(1+.7*np.sin(np.pi*u**.7)+.025*np.sin(2*np.pi*31*t)))/SR; x=np.tanh(2.2*np.sin(p)+np.sin(2*p)+nz(d)*.35); return flt(x,'bandpass',(400,4200))*np.sin(np.pi*np.minimum(1,u*1.02))**.6
def crowd(d): t=tt(d); x=sum(flt(nz(d),'bandpass',(f*.9,f*1.12))*(1+.5*np.sin(2*np.pi*rng.uniform(1,4)*t+i)) for i,f in enumerate((310,430,620,900,1300))); return x*np.sin(np.pi*t/d)**.7*.6
def rumble(d): return flt(nz(d),'lowpass',110)*2.2
def hoof(t,g): put(tapon(105,.2),t,g,rng.uniform(-.3,.3),.1)
def melody(t0,seq,b,g,oct=0,ov=True):
    t=t0
    for n,l in seq:
        if n is not None:
            if l>=2 and ov: put(roll(n+oct,l*b*.95),t,g*.8,-.15,.35)
            else: put(ranat(n+oct),t,g,-.15,.3); put(ranat(n+oct-7),t,g*.5,.15,.3)
        t+=l*b
def beat(t0,t1,b,lv):
    k=0; t=t0
    while t<t1-.05:
        s=k%8
        if s in(0,3,6) : put(drum(58,.8),t,.75*lv,0,.2)
        if s in(2,4,7): put(tapon(150+30*(s==7)),t,.42*lv,.25)
        if s in(1,5): put(tapon(210,.2),t,.22*lv,-.3)
        if s==4: put(drum(84,.5,2),t,.5*lv,0,.3)
        if s%4==0: put(ching(k%8==4),t,.13*lv,.4,.3)
        k+=1; t+=b
# 1-2 กองทัพ
put(rumble(5.2)*np.minimum(1,tt(5.2)/2.6),0,.75,0,.1); put(pad((-14,-10),4.6,1.5,.4,500),0,.5); [put(drum(52,.5),x,.5*(1+i*.12)) for i,x in enumerate((.05,.33,1.05,1.33,1.95,2.2))]; put(crowd(3.4),1.2,.35,0,.5); put(trumpet(1.2,360),1.5,.22,.3,.8); put(riser(1.6),1.25,.4); put(boom(1.6),A(2),.7); [hoof(.4+i*.085+rng.uniform(0,.03),.10+.012*i) for i in range(48)]
put(whoosh(.3),A(2,.85),.5); put(boom(1.2,60),A(2,1.0),.45); [put(drum(50,.3,.2),A(2,x),.6) for x in (1.05,1.25,1.65,1.85)]
# 3 กรุงศรี
put(gong(82,6),A(3),.85,0,.7); put(whoosh(.7,200,2000),A(3,-.5),.4); put(pad((-7,-3,0,4,7),6.3,.8,.6,1500),A(3),.55,0,.5); put(horn((-7,-3,0,4),2.8),A(3,.1),.35,0,.5); put(boom(2.5),A(3),.5); melody(A(3,.5),[(7,.5),(8,.5),(9,1),(11,2.6)],.55,.35)
# 4-5 หมู่บ้าน
melody(A(4),[(4,1),(5,1),(7,1),(5,1),(8,1),(7,1),(5,1),(4,1),(5,1),(7,1),(9,1),(8,1),(7,2)],.25,.4); [put(tapon(160 if i%2 else 110),A(4,i*.5),.28) for i in range(7)]; [put(ching(i%2==1),A(4,i*.5),.10,.4) for i in range(7)]; [put(clang(.5),A(4,.72+1.25*i),.18,.5,.4) for i in range(2)]
put(shing(1.4),A(5,.35),.5,0,.6); put(riser(1.2),A(5,.05),.3); put(drum(50,1),A(5),.6)
# 6-7 สู้โจร บอสแรก
beat(A(6),A(7),.19,.95); melody(A(6),[(4,1),(4,1),(7,1),(8,1),(9,2),(8,1),(7,1),(8,1),(8,1),(11,1),(9,1),(8,2),(7,2)],.19,.34,0,False); [(put(whoosh(.28),A(6,x-.16),.55),put(clang(),A(6,x),.42,0,.35),put(boom(.7,70),A(6,x),.4)) for x in (.92,1.72,2.62)]
put(horn((-14,-7,-3),1.0),A(7),.55,0,.4); put(roar(1.1,62),A(7,.05),.45,0,.4); put(whoosh(.45,200,1800),A(7,.68),.5); put(boom(2.6),A(7,1.08),1.05,0,.4); beat(A(7,1.4),A(8,-.1),.19,.8); put(whoosh(.5),A(7,1.55),.35); put(shing(.8),A(7,2.5),.35); put(clang(1),A(7,2.72),.55,0,.5); put(boom(1.6,55),A(7,2.72),.8,0,.4)
# 8 ลงยันต์
put(gong(110,5),A(8),.4,0,.9); put(pad((-14,-7,-3,0),4.3,1.2,.3,700),A(8),.7,0,.7); [put(sum(np.sin(2*np.pi*nt(n)*2*r*tt(1.6))*np.exp(-tt(1.6)/(.4/r)) for r in (1,2.76)),A(8,.4+i*.42),.09,(-1)**i*.5,1) for i,n in enumerate((4,7,8,11,9,11,14,16,18))]; put(riser(2.3),A(8,.6),.4); put(boom(2.2,50),A(8,2.35),.7,0,.6); put(pad((0,4,7,11),1.8,.2,.4,3500),A(8,2.35),.45,0,.8); put(riser(1.2),A(8,3.2),.5)
# 9 เสือ
put(whoosh(.5),A(9,.1),.6); put(roar(1.7),A(9,.45),.95,0,.45); put(boom(2,48),A(9,.55),.7); beat(A(9,.8),A(10),.19,1); [put(boom(.7,65),A(9,x),.5) for x in (1.45,1.75,2.1)]; put(crowd(1.4),A(9,1.4),.25); put(horn((-7,0,4),1.2),A(9,1.6),.4,0,.4)
# 10-12 บอส
for s,n,sl in ((10,(-14,-10,-7),1.1),(11,(-13,-9,-6),1.1),(12,(-12,-8,-5),1.1)):
    put(horn(n,1.1),A(s),.6,0,.4); put(boom(1.2,50),A(s),.55); beat(A(s),A(s,sl-.1),.19,.7); put(whoosh(.4,200,2500,.8),A(s,sl-.36),.6); put(boom(1.8,42),A(s,sl),1.05,0,.4); put(clang(.7),A(s,sl),.25,0,.6); beat(A(s,sl+.38),A(s+1,-.05),.19,.8)
put(flt(nz(2),'highpass',4000)*np.exp(-tt(2)/.3),A(11,.95),.12,0,.8); put(roar(1.4,48),A(12,.05),.6,0,.6)
# 13 ขี่ม้า
MEL=[(4,1),(5,1),(7,2),(8,1),(9,1),(11,2),(9,1),(8,1),(7,1),(8,1),(9,2),(7,2)]
put(gong(98,3),A(13),.5,0,.5); put(pad((-7,-3,0,4),3.4,.15,.3,1900),A(13),.6,0,.4); melody(A(13),MEL,.225,.42); beat(A(13),A(14),.225,.65); [hoof(A(13,i*.45+q),.38) for i in range(8) for q in (0,.13,.24)]; put(whoosh(1,200,1200),A(13,1.6),.2)
# 14-15 ศึก
put(trumpet(1.3,400),A(14,.1),.42,-.2,.6); put(crowd(3),A(14),.5,0,.5); beat(A(14),A(15),.1875,1.1); put(horn((-7,-3,0,4),1.4),A(14),.55,0,.4); put(horn((-6,-2,1,5),1.4),A(14,1.5),.6,0,.4); put(rumble(4.2),A(14),.6)
put(riser(1.2),A(15),.7); beat(A(15),A(15,1.0),.125,.9); put(trumpet(1.1,470),A(15,.35),.45,.3,.7); put(boom(3.4,38),A(15,1.18),1.2,0,.6); put(gong(62,5),A(15,1.18),.6,0,.8); put(clang(1.4),A(15,1.2),.5,0,.8); put(pad((-14,-7,0,4),1.6,.3,.3,900),A(15,1.4),.55,0,.8); put(shing(1.2),A(15,2.15),.4,0,.8); put(whoosh(.5),A(15,2.35),.7); put(clang(1),A(15,2.75),.6,0,.6); put(boom(2,46),A(15,2.75),.95,0,.5); beat(A(15,3.1),A(16,-.1),.1875,1); put(trumpet(1.5,330),A(15,3.0),.35,.4,.7); put(crowd(1.8),A(15,3),.6,0,.5); put(riser(1.0),A(16,-1.0),.4)
# 16 ฮีโร่
put(gong(82,6),A(16),.6,0,.7); put(shing(1.4),A(16,.55),.5,0,.7); put(whoosh(.7,200,2500),A(16,.6),.6); put(boom(2.6,46),A(16,1.15),.9,0,.5); put(pad((-7,-3,0,4,7),1.2,.2,.2,1500),A(16),.45,0,.5); put(pad((-7,0,4,7,11),3.2,.1,.4,2600),A(16,1.15),.7,0,.5); put(horn((-7,0,4,7),2.6,2200),A(16,1.15),.5,0,.5); melody(A(16,1.15),[(7,1),(8,1),(9,2),(11,2),(14,1),(13,1),(11,3.2)],.25,.45); beat(A(16,1.15),A(17,-.1),.25,.8); put(crowd(2.6),A(16,1.3),.4,0,.5)
# 17 ปิดท้าย
put(gong(73,7),A(17),.9,0,.8); put(boom(2.4,44),A(17,.5),.8,0,.5); put(pad((-14,-7,0,4,7),3.6,.4,2.2,1300),A(17),.7,0,.7); melody(A(17,.7),[(4,1),(7,1),(8,1),(11,2.4)],.3,.38); melody(A(17,2.6),[(9,1),(8,1),(7,1),(4,1),(7,3)],.3,.3); put(gong(110,3),A(17,2.55),.35,0,.8); put(drum(50,1.2),A(17,2.55),.7,0,.5)
t=tt(2.6); ir=np.c_[rng.normal(0,1,len(t)),rng.normal(0,1,len(t))]*np.exp(-t/.55)[:,None]; ir=np.c_[flt(ir[:,0],'bandpass',(180,5500)),flt(ir[:,1],'bandpass',(180,5500))]; ir/=np.sqrt((ir**2).sum(0)); w=np.c_[fftconvolve(wet[:,0],ir[:,0]),fftconvolve(wet[:,1],ir[:,1])][:len(dry)]
x=(dry+w*.55)[:int(L*SR)]; x=np.c_[flt(x[:,0],'highpass',28),flt(x[:,1],'highpass',28)]; w=int(.12*SR); e=np.sqrt(np.convolve((x**2).mean(1),np.ones(w)/w,'same'))+1e-4; g=np.minimum(3,(.20/e)**.45); g=np.convolve(g,np.ones(w)/w,'same'); x=np.tanh(x*g[:,None]*1.25)*.93; x[-int(1.2*SR):]*=np.linspace(1,0,int(1.2*SR))[:,None]
o=wave.open(P+'snd.wav','wb'); o.setnchannels(2); o.setsampwidth(2); o.setframerate(SR); o.writeframes((x*32000).astype('<i2').tobytes()); o.close(); print('len',L,T.round(2).tolist()); r=np.sqrt((x**2).mean(1)); print([round(float(20*np.log10(np.sqrt((x[int(a*SR):int(b*SR)]**2).mean()))),1) for a,b in zip(T[:-1],T[1:])],'clip',(np.abs(x)>.92).mean())
