import pickle,math,random,re; import numpy as np; from PIL import Image,ImageDraw
from scipy.ndimage import distance_transform_edt as edt, gaussian_filter
d=pickle.load(open('../tn/audit.pkl','rb')); B=pickle.load(open('boxes.pkl','rb'))
src=open('../tn/tools/world.py',encoding='utf8').read().split('\n')
ns=dict(math=math,np=np,Image=Image,ImageDraw=ImageDraw)
def grab(a): # run just the plan constants
    i=next(k for k,l in enumerate(src) if l.startswith(a)); return i
exec('\n'.join(src[grab('X0, Z0'):grab('ISLAND =')+1]),ns)
for k in ('CAN_H','ROAD_H','CAN_V','ROAD_V','PALACE'): exec(src[grab(k)],ns)
i=grab('PATHS'); j=i
while not src[j].rstrip().endswith(']]'): j+=1
exec('\n'.join(src[i:j+1]),ns)
W=ns['W']; WALL=[W(p) for p in ns['WALL']]; off=lambda q:[W(p) for p in ns['offset'](ns['WALL'],q)]
X0,Z0,C=d['X0'],d['Z0'],d['C']; G=2 # occupancy cell = 2 studs
WATER=np.kron(d['WATER'],np.ones((2,2)))>0; NZ,NX=WATER.shape
H=np.kron(d['H'],np.ones((2,2)))
cx=lambda x:(x-X0)/G; cz=lambda z:(z-Z0)/G
def pmask(pts):
    m=Image.new('L',(NX,NZ)); ImageDraw.Draw(m).polygon([(cx(x),cz(z)) for x,z in pts],fill=1); return np.asarray(m)>0
def lmask(pts,w):
    m=Image.new('L',(NX,NZ)); D=ImageDraw.Draw(m); q=[(cx(x),cz(z)) for x,z in pts]; D.line(q,fill=1,width=max(1,round(w/G)))
    for x,y in q: r=w/G/2; D.ellipse([x-r,y-r,x+r,y+r],fill=1)
    return np.asarray(m)>0
rect=lambda x0,z0,x1,z1:[(x0,z0),(x1,z0),(x1,z1),(x0,z1)]
prect=lambda r,g=0:rect(*[v+s*g for v,s in zip((*W(r[:2]),*W(r[2:])),(-1,-1,1,1))])
INW=pmask(WALL); dwall=edt(INW)*G; doutside=edt(~INW)*G
# ---------- roads ----------
roads=[] # (pts,width,kind)
MH=[*W(ns['MAHATHAT'][:2]),*W(ns['MAHATHAT'][2:])]
for y,a,b,w in ns['ROAD_H']:
    if y==662:
        roads+=[([W((a,y)),(MH[0]-6,W((0,y))[1])],w*2,'city'),([(MH[2]+6,W((0,y))[1]),W((b,y))],w*2,'city')]
    else: roads.append(([W((a,y)),W((b,y))],w*2,'city'))
for x,a,b,w in ns['ROAD_V']: roads.append(([W((x,a)),W((x,b))],w*2,'city'))
ring=[]
for (x,z),(wx,wz) in zip(off(-19),WALL): ring.append((wx-23,z) if x>0 and -800<z<-385 else (x,z))
ring=[p for p in ring if p[1]<800 ]
# start the ring at the southern tip so that it is one open line
k=max(range(len(ring)),key=lambda i:math.dist(ring[i],ring[i-1])); ring=ring[k:]+ring[:k]
RL=[[]]
for p in ring:
    if (p[0]>0 and 140<p[1]<505) or (p[0]<0 and 140<p[1]<240): RL.append([]) if RL[-1] else None
    else: RL[-1].append(p)
RINGS=[q for q in RL if len(q)>2]
for q in RINGS: roads.append((q,14,'ring'))
L=lambda *q:roads.append(([W(p) for p in q],12,'lane'))
L((178,235),(250,235)); L((185,235),(185,300)); L((140,340),(250,340)); L((250,215),(250,440)); L((262,152),(462,152))
L((505,195),(655,195)); L((575,140),(575,240)); L((615,770),(608,808)); L((185,780),(196,808)); L((160,703),(185,703))
PS=[q for q in ns['PATHS'] if (858,285) not in q]+[[(772,520),(812,400),(816,310),(822,215),(862,148),(935,80)]]
out=[([W(p) for p in q],22,'path') for q in PS]
out+=[([W((748,520)),W((772,520))],22,'path'),([W((62,1048)),W((112,1066)),W((122,1092)),W((114,1130)),W((100,1160))],22,'path'),([W((706,960)),W((700,1000))],22,'path')]
roads+=out
NEW=[('west',[(-744,-240),(-790,-420),(-805,-760),(-795,-960),(-770,-1180),(-560,-1265),(-330,-1262)]),
 ('east',[(222,-1222),(330,-1218),(470,-1232),(600,-1250),(800,-1228),(890,-1120),(956,-984)]),
 ('ferryW',[(142,1224),(200,1196),(262,1186)]),('ferryE',[(632,720),(598,742),(585,850),(560,960),(566,1060),(560,1120)]),
 ('eleph',[(-770,-1180),(-900,-1250),(-1010,-1290)]),('ruin',[(-1150,-1370),(-1260,-1500),(-1330,-1640),(-1410,-1735)]),
 ('port',[(142,1224),(128,1300),(150,1420),(235,1570),(330,1660),(462,1700)]),('fish',[(440,1590),(462,1700),(455,1800),(432,1900)]),
 ('south',[(330,1660),(120,1790),(-200,1830),(-600,1740),(-900,1560),(-1080,1400),(-1230,1345)])]
roads+=[(q,20 if n in('fish',) else 22,'path') for n,q in NEW]
ROAD=np.zeros((NZ,NX),bool)
for q,w,_ in roads: ROAD|=lmask(q,w)
# ---------- fixed things ----------
KEEP=[]; occ=np.zeros((NZ,NX),bool)
drop={'ThaiHouse','BambooHut','HouseCluster','Shophouse','MarketRow','JapaneseHouse','PortugueseHouse','NobleHouse','NobleHouse2','RiceBarn','RiceBarnEast','RiceBarnWest','MarketRowNorth','NobleHouseNorth','GreatCannon8','Stall'}
for k,b in B.items():
    t,m,_=k
    if t in('Nature','Labels','Caves','NPCs','Herbs','Ores','Mounts','Props','Vehicles') and m not in('PlazaGarden','DutchShip'): continue
    if m is None or m in('G',) or str(m).startswith(('Tree_','Bush')) or m in drop: continue
    KEEP.append((t,m,b)); g=5
    if t!='Props' and 'Bridge' not in m: occ|=pmask(rect(b[0]-g,b[1]-g,b[2]+g,b[3]+g))
for r in('PALACE','WAT','MAHATHAT','PLAZA'): occ|=pmask(prect(ns[r],8))
for n in d['data']['npcs']: occ|=pmask(rect(n[3]-16,n[5]-16,n[3]+16,n[5]+16))
for c in d['data']['camps']: x,z=c['pos']; occ|=pmask(rect(x-75,z-75,x+75,z+75))
for b in d['data']['bosses']: r=b[3]*2; occ|=pmask(rect(b[1]-r,b[2]-r,b[1]+r,b[2]+r))
EX=[]
def keepout(x,z,a,b): 
    global occ
    occ|=pmask([(x+a*math.cos(t/12*math.pi),z+b*math.sin(t/12*math.pi)) for t in range(24)])
keepout(-1080,-1330,88,72); keepout(-1470,-1800,92,84); keepout(925,930,78,66); keepout(500,1700,34,48)
near=lambda m,s:edt(~m)*G<s
base=near(WATER,7)|near(ROAD,3)|(INW&(dwall<27))|(~INW&(doutside<120))
free=~(occ|base)
houses=[]; R=random.Random(7)
def quad(x,z,ux,uz,w,dp): # centre, frontage direction u, size
    vx,vz=-uz,ux; return [(x+a*w/2*ux+b*dp/2*vx,z+a*w/2*uz+b*dp/2*vz) for a,b in((-1,-1),(1,-1),(1,1),(-1,1))]
def tryput(x,z,ux,uz,w,dp,kind,pad=6):
    q=quad(x,z,ux,uz,w+pad,dp+pad); xs=[p[0] for p in q]; zs=[p[1] for p in q]
    i0,i1,j0,j1=int(cz(min(zs))),int(cz(max(zs)))+2,int(cx(min(xs))),int(cx(max(xs)))+2
    if i0<0 or j0<0 or i1>NZ or j1>NX: return False
    m=Image.new('L',(j1-j0,i1-i0)); ImageDraw.Draw(m).polygon([(cx(a)-j0,cz(b)-i0) for a,b in q],fill=1); m=np.asarray(m)>0
    if not free[i0:i1,j0:j1][m].all(): return False
    free[i0:i1,j0:j1][m]=False; houses.append((kind,quad(x,z,ux,uz,w,dp),(x,z),(w,dp))); return True
SZ=dict(noble=(41,38),shop=(24,30),smith=(30,28),folk=(36,32),army=(31,28),canal=(36,31),village=(35,31),jp=(29,27),pt=(28,25),barn=(50,48))
def walk(pts,step):
    acc=0
    for a,b in zip(pts,pts[1:]):
        l=math.dist(a,b)
        if l<1e-6: continue
        u=((b[0]-a[0])/l,(b[1]-a[1])/l); t=-acc
        t=acc
        while t<l: yield a[0]+u[0]*t,a[1]+u[1]*t,u; t+=step
        acc=t-l
def row(pts,hw,kindf,front=6,alley=4,gap=8):
    for side in(1,-1):
        run=0; last=None
        for x,z,u in walk(pts,2):
            if last and math.dist(last[0],(x,z))<last[1]: continue
            vx,vz=-u[1]*side,u[0]*side
            kd=kindf(x+vx*40,z+vz*40)
            if not kd: continue
            w,dp=SZ[kd]; g=2 if kd=='shop' else gap; o=hw+front+dp/2+3
            if tryput(x+vx*o,z+vz*o,*u,w,dp,kd,pad=2 if kd=='shop' else 6):
                run+=1; last=((x,z),w+g+(14 if run%alley==0 else 0))
def kind(x,z):
    if z<-385: return 'noble' if x<150 else 'army'
    if z<-232+0: return 'shop' if z>-300 else 'canal'
    if z<190: return 'smith' if x<-232 and z>-105 else ('shop' if x<190 else 'folk')
    if z>600: return 'army'
    return 'folk'
main=[r for r in roads if r[2]=='city']
for q,w,_ in main: row(q,w/2,lambda x,z:'shop' if abs(z+240)<48 else kind(x,z))
for q,w,kd in roads:
    if kd=='lane': row(q,w/2,kind)
for q in RINGS: row(q,7,kind,front=5)
for y,a,b in ns['CAN_H']: row([W((a,y)),W((b,y))],12,lambda x,z:'canal' if z>-385 else kind(x,z),front=7)
for x,a,b in ns['CAN_V']: row([W((x,a)),W((x,b))],12,lambda x,z:'canal' if z>-385 else kind(x,z),front=7)
# ---------- villages ----------
free|=False
VC=[('jp',(-548,940),96,72),('pt',(142,1300),92,62),('pt',(632,760),120,105),('village',(152,-1868),95,78),('village',(-1270,1300),84,78),]
yards=[]
VC+=[('village',(-1080,-1330),118,100)]
for kd,(x,z),rx,rz in VC:
    yards.append((x,z,rx-42,rz-34)); free[pmask([(x+(rx-34)*math.cos(t/12*math.pi),z+(rz-26)*math.sin(t/12*math.pi)) for t in range(24)])]=False
    for scale,n in((1,14),(1.62,20)):
        for t in range(n):
            a=2*math.pi*(t+.5*(scale>1))/n; px,pz=x+rx*scale*math.cos(a),z+rz*scale*math.sin(a)
            tx,tz=-rx*math.sin(a),rz*math.cos(a); l=math.hypot(tx,tz); tryput(px,pz,tx/l,tz/l,*SZ[kd],kd)
def vk(lo,hi,side=None): return lambda x,z:'village' if lo<=z<=hi and (side is None or side(x)) else None
P=[[W(p) for p in q] for q in ns['PATHS']]
row(P[0],11,vk(-150,470),front=8,gap=14); row(P[4],11,vk(-150,420),front=8,gap=14)
row(P[5],11,vk(-1430,-1240),front=8,gap=10); row(P[15],11,vk(-1430,-1240),front=8,gap=10)
row([(-330,-1262),(215,-1262)],9,vk(-1430,-1240),front=8,gap=10); roads.append(([(-330,-1262),(205,-1262)],18,'path')); ROAD|=lmask(roads[-1][0],18)
row(NEW[7][1],10,lambda x,z:'canal' if not(1660<z<1745 and x>465) else None,front=7,gap=9)
row(NEW[6][1][3:],11,lambda x,z:'village',front=8,gap=10)
# ---------- back yards ----------
yd=[]
def spot(k,w,h,n,dist,z0,z1):
    ok=0
    for _ in range(6000):
        x,z=R.uniform(-420,440),R.uniform(z0,z1); m=pmask_fast(x,z,w+5,h+5)
        if m is None or not free[m].all() or any(q[0]==k and math.dist(q[1:3],(x,z))<dist for q in yd): continue
        free[m]=False; yd.append((k,x,z,w,h)); ok+=1
        if ok>=n: break
def pmask_fast(x,z,w,h): return (slice(int(cz(z-h/2)),int(cz(z+h/2))+1),slice(int(cx(x-w/2)),int(cx(x+w/2))+1))
spot('play',46,30,3,200,200,600); spot('well',12,12,9,95,195,620); spot('garden',30,20,16,48,195,620)
# ---------- rice fields ----------
fields=[]
def field(x,z,nx,nz,w=64,h=46):
    for i in range(nx):
        for j in range(nz):
            a,b=x+i*(w+5),z+j*(h+5); q=rect(a,b,a+w,b+h); m=pmask(rect(a-1,b-1,a+w+1,b+h+1))
            if free[m].all() and not ROAD[m].any(): fields.append(q); free[m]=False
field(-1140,210,3,7); field(-1040,-160,4,4); field(935,-60,4,9); field(560,-1700,4,7); field(-330,-1620,6,6); field(-1130,900,3,4); field(1010,560,3,5); field(-280,1420,5,3)
# ---------- trees ----------
for k_ in yd: occ|=pmask(rect(k_[1]-k_[3]/2-3,k_[2]-k_[4]/2-3,k_[1]+k_[3]/2+3,k_[2]+k_[4]/2+3))
trees=[]; TF=free&~near(ROAD,8)
def tree(x,z,r,sp=0):
    i,j=int(cz(z)),int(cx(x))
    if not(0<=i<NZ and 0<=j<NX) or not TF[i,j]: return
    k=int((r*.7+sp)/G)+1; s=TF[max(0,i-1):i+2,max(0,j-1):j+2]
    if not s.all(): return
    trees.append((x,z,r)); TF[max(0,i-k):i+k+1,max(0,j-k):j+k+1]=False
for q,w,kd in roads:
    if kd=='path':
        for s in(1,-1):
            for x,z,u in walk(q,34): tree(x-u[1]*s*(w/2+13),z+u[0]*s*(w/2+13),11)
TF2=TF.copy(); TF[:]=(~occ&INW&~near(WATER,4)&~near(ROAD,1)&(dwall>9)); 
hm=np.zeros((NZ,NX),bool)
for h in houses: hm|=pmask(h[1]) if False else False
im=Image.new('L',(NX,NZ)); D=ImageDraw.Draw(im)
for h in houses: D.polygon([(cx(a),cz(b)) for a,b in h[1]],fill=1)
HM=np.asarray(im)>0; TF&=~near(HM,6)
for x,z,u in (v for q in RINGS for v in walk(q,38)):
    c=(0,-150); n=(-u[1],u[0]); s=1 if (x-c[0])*n[0]+(z-c[1])*n[1]>0 else -1; tree(x+n[0]*s*15,z+n[1]*s*15,8)
for _ in range(9000): x,z=R.uniform(-540,540),R.uniform(-1040,830); tree(x,z,R.uniform(7,11),16)
city_trees=len(trees)
keepT=TF; TF=TF2&~INW&~near(HM,10)
rs=np.random.RandomState(4); f=gaussian_filter(rs.randn(NZ,NX),62); f/=f.std(); f2=gaussian_filter(rs.randn(NZ,NX),16); f2/=f2.std()
vil=np.zeros((NZ,NX),bool)
for q in fields: vil|=pmask(q)
forest=((f+.35*f2>.55)|pmask([(-1470+250*math.cos(t/12*math.pi),-1800+215*math.sin(t/12*math.pi)) for t in range(24)]))&~near(HM|vil,60)&(doutside>170)&~near(ROAD,34)&~near(WATER,20)
for _ in range(60000):
    x,z=R.uniform(-1960,1450),R.uniform(-2460,2200); i,j=int(cz(z)),int(cx(x))
    if forest[i,j]: tree(x,z,R.uniform(11,17),6)
n_for=len(trees)-city_trees
TF&=~near(forest,30)
for _ in range(1500): x,z=R.uniform(-1960,1450),R.uniform(-2460,2200); tree(x,z,R.uniform(9,13),60)
# ---------- rafts, piers, carts, herbs ----------
bl=np.zeros((NZ,NX),bool)
for t,m,b in KEEP:
    if t in('Bridges','Villages') or m in('WaterGate','PomPhet','DutchShip'): bl|=pmask(rect(b[0]-14,b[1]-14,b[2]+14,b[3]+14))
rafts=[]; wl=off(26); last=None; run=0
for x,z,u in walk(wl+wl[:1],2):
    zone=(-190<z<230) or (380<z<720) or (-900<z<-420)
    if not zone or (last and math.dist(last[0],(x,z))<last[1]): continue
    q=quad(x,z,*u,34,26); m=pmask(q)
    if WATER[m].all() and not bl[m].any(): rafts.append(q); run+=1; last=((x,z),40+(70 if run%4==0 else 0)); bl|=pmask(quad(x,z,*u,36,28))
carts=[(-167,124,'ตลาดกลาง'),(479,-262,'ประตูตะวันออก'),(-505,-216,'ประตูตะวันตก'),(236,-1216,'ท่าช้างเหนือ'),(-772,470,'ชานเมืองตะวันตก'),(188,-1795,'บ้านลพบุรี')]
CR=[(x,z) for x,z,_ in carts]
herbs=[]; fe=~near(occ,8)&near(forest,14)&~forest&~WATER&~ROAD&(H<14)&~near(HM,8)
ii,jj=np.nonzero(fe); rr=np.random.RandomState(3).permutation(len(ii))
for k in rr:
    x,z=X0+jj[k]*G,Z0+ii[k]*G
    if len(herbs)<34 and abs(x)<1500 and all(math.dist((x,z),h)>170 for h in herbs): herbs.append((x,z))
NR=np.zeros((NZ,NX),bool)
for n,q in NEW:
    m=lmask(q,22); wet=int((m&WATER).sum())
    hit=[k[1] for k in KEEP if k[0]!='Bridges' and (m&pmask(rect(*[k[2][i] for i in(0,1,2,3)]))).any()]
    print('road',n,'water cells',wet,'hits',hit,'maxH',round(float(H[m].max()),1))
# ---------- checks ----------
cnt=np.zeros((NZ,NX),int)
for h in houses: cnt+=pmask(h[1])
print('houses',len(houses),{k:sum(h[0]==k for h in houses) for k in SZ},'overlap cells',int((cnt>1).sum()),'on road',int((cnt.astype(bool)&ROAD).sum()),'on water',int((cnt.astype(bool)&WATER).sum()),'on kept',int((cnt.astype(bool)&occ).sum()))
inc=sum(INW[int(cz(h[2][1])),int(cx(h[2][0]))] for h in houses); print('in city',inc,'fields',len(fields),'trees',len(trees),'city',city_trees,'forest',n_for,'rafts',len(rafts),'herbs',len(herbs))
pickle.dump(dict(roads=roads,houses=houses,keep=KEEP,fields=fields,trees=trees,rafts=rafts,carts=carts,herbs=herbs,yards=yards,WALL=WALL,npcs=[(n[3],n[5]) for n in d['data']['npcs']],camps=[c['pos'] for c in d['data']['camps']],bosses=[b[1:4] for b in d['data']['bosses']],rect={r:prect(ns[r]) for r in('PALACE','WAT','MAHATHAT','PLAZA')},CAN_H=ns['CAN_H'],CAN_V=ns['CAN_V'],RH=ns['ROAD_H'],RV=ns['ROAD_V'],PATHS=P,yd=yd,NEW=NEW),open('plan2.pkl','wb'))
