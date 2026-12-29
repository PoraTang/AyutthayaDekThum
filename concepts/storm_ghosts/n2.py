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
EY=glow('e',0xF0B030,3.4); HT=glow('heart',0xA06018,.9); FL=glow('fly',0xFFE07A,9)
with at((0,0,5.6),(10,8,-12)):
    head('palec',EY,'open',iris=.06,sock=.19,w=.93,old=True)
    for i in range(3): tube([(-.36,-.64+.04*i,.52+.1*i),(0,-.74+.05*i,.5+.1*i),(.36,-.64+.04*i,.52+.1*i)],.018,'crease',6,3)
    for s in (-1,1): tube([(s*.17,-.74,-.2),(s*.33,-.64,-.42),(s*.3,-.55,-.7)],.02,'crease',6,3); tube([(s*.14,-.7,-.03),(s*.32,-.68,-.08),(s*.48,-.58,0)],.018,'crease',6,3); pass
    strand([(.03,-.66,-.56),(.05,-.9,-.68),(.12,-.94,-1.1),(.02,-.88,-1.5)],.09,'gum')
    pass
    for i in range(85): a=math.radians(R.uniform(-40,220)); ca,sa=math.cos(a),math.sin(a); l=R.uniform(1.6,3.6); strand([(ca*.3,.14+sa*.3,.88),(ca*.72,.14+sa*.7,.55),(ca*.86,.14+sa*.84,-.1),(ca*.98,.3+sa*.95,-l*.5),(ca*1.1+R.uniform(-.25,.25),.6+sa,-l)],.045,'whitehair')
with at((0,0,5.6),(0,0,-12)): tube([(0,-.02,-.6),(0,.08,-1.3)],[.22,.15],'palec',14,2); [tube([(s*.12,-.2,-.62),(s*.1,-.1,-1.2)],.035,'palec',6,2) for s in (-1,1)]; guts(-1.1,2.3)
flies((0,0,4),18,2.6); lamp((.1,-1.4,4.0),0xFFB040,12,.2); lamp((0,1.6,4.6),0xFFD070,40); lamp((1.4,-2.2,1.2),0xFFD070,20)
night('n2.png',(0,.1,4.0),10.6,field='rice',yaw=16,moon=(-.27,.6))
