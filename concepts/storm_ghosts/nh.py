import sys,os; sys.path.insert(0,os.path.dirname(os.path.abspath(__file__)))
from nk import *
reset()
def guts(z0,L,m='flesh'):
    P=[(0,.12,z0),(0,.2,z0-.8),(.04,.16,z0-1.7),(0,.3,z0-2.6)]; tube(P,[.11,.1,.09,.05],'bone',8,4)
    for i in range(11): t=i/10.5; p=V(cr([V(q) for q in P],t)); box((.3-.012*i,.24,.12),tuple(p),'bone',b=.04)
    for s in (-1,1): ball((s*.27,-.05,z0-.75),.26,'lung',(.8,.75,1.45)); tube([(0,-.02,z0-.15),(s*.18,-.03,z0-.45)],[.07,.05],m,8,2)
    ball((.06,-.2,z0-1.0),.2,HT,(1,.85,1.15)); ball((0,.02,z0-1.5),.24,m,(1.4,.8,.7))
    for i in range(7): a=i*.9; x=math.cos(a)*.16; y=math.sin(a)*.1; l=L*R.uniform(.7,1.15); strand([(x,y,z0-1.4),(x*2.2,y*2-.1,z0-1.9),(x*1.0+.15*math.sin(i),y+.1,z0-2.3),(x*2.4,y*2+.25,z0-2.4-l*.5),(x*1.6+.2*math.cos(i*2),y+.6,z0-2.4-l)],.075,m)
def flies(c,n,r):
    for _ in range(n): p=V(c)+V((R.uniform(-1,1)*r,R.uniform(-.8,.8)*r*.6,R.uniform(-1,.8)*r)); ball(p,.035,FL,n=8)
