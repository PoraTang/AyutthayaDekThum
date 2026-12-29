import sys, os
sys.path.insert(0, r'D:\RobloxGame\Ayut\AyutthayaDekThum\concepts\war_gate'); sys.dont_write_bytecode=True
O=os.path.dirname(os.path.abspath(__file__)); os.chdir(r'D:\RobloxGame\Ayut\AyutthayaDekThum\concepts\war_gate')
import war as W, numpy as np
from PIL import Image
def cut(a):
    n,fn,w,h,yaw,el,ss=a; m=fn(); g=W.render.__globals__; o=[]
    for v in (0.,255.):
        old=g['rgb']; g['rgb']=lambda c,v=v: np.array([v,v,v]); o.append(np.asarray(W.render(m,w,h,yaw,el,ss,.97,False)).astype(float)); g['rgb']=old
    al=np.clip(1-(o[1]-o[0]).mean(2)/255,0,1); c=o[0]/np.maximum(al,.01)[...,None]
    Image.fromarray(np.dstack([np.clip(c,0,255),al*255]).astype(np.uint8),'RGBA').save(f'{O}/{n}.png'); return n
if __name__=='__main__':
    from multiprocessing import Pool
    L=[(f'b{i+1}',s[2],1400,900,-24,s[3],2) for i,s in enumerate(W.S[:5])]+[(f'h{i+1}',f,560,700,-22,6,2) for i,f in enumerate(W.HERO)]+[('gate',W.G[0][2],1000,800,-24,12,2)]
    with Pool(5) as p: print(p.map(cut,L,1))
