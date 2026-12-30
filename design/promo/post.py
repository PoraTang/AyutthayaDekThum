"""รวมเฟรม+ซับ+เสียง  post.py <ชื่อ a|n> <ออก> [frames dir]"""
import numpy as np,os,sys,glob,subprocess
from multiprocessing import Pool
from PIL import Image
from scipy.ndimage import gaussian_filter,zoom
P=os.environ['P']+'/pr/'; V=sys.argv[1]; OUT=sys.argv[2]; pre=len(sys.argv)>3
D=[2.9,2.1,3.3,3.2,1.3,3.05,3.5,4.4,3.2,2.1,2.0,2.4,3.6,3.0,4.8,4.2,6.0]; N=[int(round(d*24)) for d in D]; F=[(s+1,i) for s,n in enumerate(N) for i in range(n)]
OV={}
def ov(k):
    if k not in OV: a=np.asarray(Image.open(f'{P}ov_{k}.png').convert('RGBA')).astype('f4')/255; ys=np.where(a[...,3].max(1)>0)[0]; y0,y1=ys[0],ys[-1]+1; OV[k]=(Image.fromarray((np.dstack([a[y0:y1,:,:3],a[y0:y1,:,3]])*255).astype('u1')),y0,y1)
    return OV[k]
WARM=np.array([1.03,1.0,.96],'f4'); yy,xx=np.mgrid[0:1920,0:1080].astype('f4'); VIG=(1-.34*np.clip(((xx/540-1)**2*.55+(yy/960-1)**2*.75)-.25,0,1))[...,None]
FLASH={3,6,7,9,10,11,12,13,14,16}; HIT={2:[1.0],7:[1.08,2.72],8:[2.35],9:[.55],10:[1.1],11:[1.1],12:[1.1],15:[1.18,2.75],16:[1.15]}
def put(x,k,a,s=1,dy=0):
    if a<=.004: return
    im,y0,y1=ov(k); 
    if abs(s-1)>.002: im=im.resize((int(1080*s),int((y1-y0)*s)),Image.BILINEAR)
    o=np.asarray(im).astype('f4')/255; h,w=o.shape[:2]; cy=(y0+y1)/2+dy; t=int(round(cy-h/2)); l=(1080-w)//2; cx=max(0,-l); o=o[:,cx:cx+min(w,1080)]; l=max(0,l); al=o[...,3:]*a; x[t:t+h,l:l+o.shape[1]]=x[t:t+h,l:l+o.shape[1]]*(1-al)+o[...,:3]*al
def one(j):
    n,(s,i)=j; t=i/24; d=N[s-1]/24; f=f'{P}fr/{s:02d}/{i:04d}.jpg'
    if pre and not os.path.exists(f): f=sorted(glob.glob(f'{P}pv/{s:02d}/*.jpg'))[min(3,int(t/d*4))]
    im=Image.open(f).convert('RGB').resize((1080,1920),Image.LANCZOS); x=np.asarray(im).astype('f4')/255
    sm=np.asarray(im.resize((270,480),Image.BOX)).astype('f4')/255; b=np.clip(sm-.72,0,1)*1.6; b=gaussian_filter(b,(5,5,0))*.7+gaussian_filter(b,(18,18,0))*.8; b=np.asarray(Image.fromarray((np.clip(b,0,1)*255).astype('u1')).resize((1080,1920),Image.BILINEAR)).astype('f4')/255
    bl=np.asarray(Image.fromarray((x*255).astype('u1')).resize((540,960),Image.BOX).resize((1080,1920),Image.BILINEAR)).astype('f4')/255; x=x+(x-bl)*.45
    x=1-(1-np.clip(x,0,1))*(1-np.clip(b,0,1)*.55); g=x.mean(-1,keepdims=True); x=g+(x-g)*1.13; x=np.clip(x,0,1)**.92*(WARM if s!=17 else np.array([.93,1.0,1.12],'f4')); x=np.clip(x,0,1); x=x*.82+(x*x*(3-2*x))*.18+.0; x*=VIG
    if s==1: x*=min(1,t/.35)**1.2
    if s in FLASH and t<.17: x=x+(1-x)*(.55*(1-t/.17))
    for h in HIT.get(s,()):
        u=(t-h)/.16
        if 0<=u<1: x=x+(np.array([1,.95,.85])-x)*(.5*(1-u))
    if s==8 and t<.3: x*=t/.3
    if s==17: x*=min(1,.15+t/.45)*min(1,max(0,(d-.02-t)/.5))
    sh=np.clip((yy-1050)/420,0,1)[...,None]*np.clip((1920-yy)/420+.35,0,1)[...,None]
    if s<17: x*=1-(.38*sh if s not in(8,15) else .38*np.clip((760-yy)/500,0,1)[...,None]); e=lambda u:1-(1-max(0,min(1,u)))**3; t0=.12 if s not in(1,2,8) else {1:.7,2:.9,8:1.6}[s]; q=(t-t0)/.22; a=max(0,min(1,q))*max(0,min(1,(d-t)/.10)); put(x,f'{s:02d}',a,1.22-.22*e(q)+.012*t)
    else:
        e=lambda u:1-(1-max(0,min(1,u)))**3; q=(t-.45)/.3; out=1 if t<d-.5 else max(0,(d-t)/.5); put(x,'17'+V,max(0,min(1,q))*out,1.3-.3*e(q)+.006*t); q=(t-2.5)/.4; put(x,'17b',max(0,min(1,q))*out,1,30*(1-e(q)))
    r=np.random.default_rng(n); x=x+(r.normal(0,1,(960,540)).repeat(2,0).repeat(2,1)[...,None]*.008).astype('f4')
    return (np.clip(x,0,1)*255+.5).astype('u1').tobytes()
if __name__=='__main__':
    if pre and sys.argv[3]!='p':
        J=[(n,F[n]) for n in map(int,sys.argv[3].split(','))]; s=Image.new('RGB',(360*len(J),640))
        for k,j in enumerate(J): s.paste(Image.frombytes('RGB',(1080,1920),one(j)).resize((360,640),Image.LANCZOS),(k*360,0))
        s.save(OUT); sys.exit()
    ff=subprocess.Popen(f'ffmpeg -v error -y -f rawvideo -pix_fmt rgb24 -s 1080x1920 -r 24 -i - -i {P}snd.wav -c:v libx264 -preset medium -crf 18 -maxrate 14M -bufsize 28M -pix_fmt yuv420p -color_primaries bt709 -color_trc bt709 -colorspace bt709 -c:a aac -b:a 192k -shortest -movflags +faststart {OUT}'.split(),stdin=subprocess.PIPE)
    with Pool(4) as p:
        for b in p.imap(one,list(enumerate(F)),4): ff.stdin.write(b)
    ff.stdin.close(); print(ff.wait(),len(F))
