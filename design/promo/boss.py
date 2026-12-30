"""ท่าบอสทุกเฟรม -> npz"""
import sys,os,pickle,math,numpy as np
R='/home/user/AyutthayaDekThum/concepts/'; [sys.path.insert(0,R+d) for d in ('horse_models','boss_giant','boss_spirit','boss_general','boss_tiger','war_gate','npcs','mini_boss')]
sys.path.insert(0,'/home/user/AyutthayaDekThum/tools'); os.chdir('/home/user/AyutthayaDekThum')
import giant,spirit,general
if __name__=='__main__':
    for n,m in (('v1',general.v1()),('s3',spirit.s3()),('y1',giant.y1())):
        q=m[0]; print(n,len(m),type(m),q,set(x[0] for x in m)); a=np.array([x[1] for x in m]); print(a.min(0).round(1),a.max(0).round(1),max(np.max(x[4]) for x in m if hasattr(x[4],'__len__')))
    import inspect; print(inspect.signature(spirit.s3)); print(inspect.getsource(spirit.s3)[:700]); print(inspect.getsource(general.hold)); 
    def e(u): u=max(0,min(1,u)); return u*u*(3-2*u)
    def L(a,b,u): return tuple(x+(y-x)*u for x,y in zip(a,b))
    turn=np.array([[0,-1,0],[1,0,0],[0,0,1.]])
    def clip(name,fn,glow,n=62):
        fr=[]; gl=[np.array([(g>>16)&255,(g>>8)&255,g&255],float) for g in glow]
        for f in range(n):
            t=f/24; m=fn(t); row=[]
            for q in m:
                k,p,s,Ro,c=q[:5]; p,s,Ro=np.array(p,float),np.array(s,float),np.array(Ro,float)
                if k=='c': s=s[[1,0,2]]; Ro=np.stack([Ro[:,1],-Ro[:,0],Ro[:,2]],1)
                row.append((k,p,s,Ro,np.array(c,float)))
            fr.append(row)
        assert len(set(len(r) for r in fr))==1,(name,[len(r) for r in fr]); r0=fr[0]
        col=np.array([np.clip(q[4],0,255) for q in r0]); neon=np.array([any(np.abs(np.clip(g*x,0,255)-c).max()<6 for g in gl for x in (1,1.1,1.2)) for c in col])
        np.savez(os.environ['P']+f'/pr/d/{name}.npz',k=np.array([q[0] for q in r0]),col=col,neon=neon,p=np.array([[q[1] for q in r] for r in fr]),s=np.array([[q[2] for q in r] for r in fr]),R=np.array([[q[3] for q in r] for r in fr])); print(name,len(r0),neon.sum())
    def gen(t):
        u,d=e(t/.8),e((t-.95)/.18); w=L((0,-5),(34,-12),u); return general.v1(R=L(L((2.7,2.4,-1.1),(2.3,4.7,-.2),u),(1.4,1.9,-2.3),d),L=L((-2.7,2.2,-.9),(-2.4,3.4,-1.4),u),wpn=L(w,(-98,0),d))
    def spi(t):
        u,d=e(t/.8),e((t-.95)/.2); return spirit.s3(R=L(L((2.7,2.7,-1.3),(3.2,4.6,-.2),u),(-.6,2.2,-2.0),d),L=L(L((-2.7,2.7,-1.3),(-3.2,4.6,-.2),u),(.6,2.7,-2.0),d),pR=L(L((-16,-18),(30,-40),u),(-86,60),d),pL=L(L((-16,18),(30,40),u),(-86,-60),d))
    def gia(t):
        u,d=e(t/.85),e((t-1.0)/.18); return giant.y1(wpn=L(L((0,-8),(40,-10),u),(-96,0),d),R=L(L((2.8,2.4,-1.1),(2.3,4.9,.1),u),(1.2,1.7,-2.5),d),L=L((-2.7,2.2,-.9),(-3.1,3.3,-1.2),u))
    clip('v1',gen,(0xD8382E,)); clip('s3',spi,(spirit.GN,spirit.GN2)); clip('y1',gia,(giant.EM,giant.AQ,0xFFC23A))
