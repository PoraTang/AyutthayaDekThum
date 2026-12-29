import sys,os
T=os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0,T+'/concepts/npcs')
import body, ghosts; from PIL import Image
if __name__=='__main__':
    from multiprocessing import Pool
    ids=[int(i) for i in (sys.argv[1].split('.') if '.' in sys.argv[1] else sys.argv[1])]; ys=[-24,150] if len(sys.argv)<3 else [int(v) for v in sys.argv[2].split(',')]
    J=[(getattr(ghosts,'x%d'%i),y,2,(3.4,8.6,0)) for y in ys for i in ids]
    with Pool(6) as p: R=p.map(body._job,J,1)
    S=Image.new('RGB',(560*len(ids),640*len(ys)))
    for k,(im,n) in enumerate(R): S.paste(im,(k%len(ids)*560,k//len(ids)*640))
    S.save(T+'/v.png'); print([n for _,n in R])
