import sys, os
P=r'D:\RobloxGame\Ayut\AyutthayaDekThum\concepts\class_yant'; sys.path.insert(0,P); sys.dont_write_bytecode=True
O=os.path.dirname(os.path.abspath(__file__)); os.chdir(P)
import classes as K, numpy as np
from PIL import Image
import inspect
def R():
    import k3; return k3.render
def go(i):
    m=K.L[i][3](); r=R(); g=r.__globals__; o=[]
    # ตัดแท่นยืนออก
    m=type(m)(m) if not isinstance(m,list) else m; body=[q for q in m if q[1][1]>.02 or q[2][1]>1]
    for v in (0.,255.):
        old=g['rgb']; g['rgb']=lambda c,v=v: np.array([v,v,v]); o.append(np.asarray(r(body,700,860,-26,7,2,.97,False)).astype(float)); g['rgb']=old
    al=np.clip(1-(o[1]-o[0]).mean(2)/255,0,1); c=o[0]/np.maximum(al,.01)[...,None]
    Image.fromarray(np.dstack([np.clip(c*1.12,0,255),al*255]).astype(np.uint8),'RGBA').save(f'{O}/c{i+1}.png'); return i,len(m)-len(body)
if __name__=='__main__':
    from multiprocessing import Pool
    with Pool(4) as p: print(p.map(go,range(4),1))
