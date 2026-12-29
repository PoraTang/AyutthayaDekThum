import sys,os; sys.path.insert(0,os.path.dirname(os.path.abspath(__file__)))
from nk import *
reset()
EY=glow('e',0xB8FF70,3.4); SK='paleg'
with at((0,0,1.1),(0,0,0),1.12):
    lady(SK,'gdress','gdress',hem=.2)
    for i in range(30): # ชายกระโปรงกลายเป็นใบตองกับราก
        a=i*math.pi/15+R.uniform(-.05,.05); P=[(math.cos(a)*.8,math.sin(a)*.62,2.7),(math.cos(a)*1.25,math.sin(a)*1.0,1.7),(math.cos(a)*1.5,math.sin(a)*1.25,.5),(math.cos(a)*1.9,math.sin(a)*1.6,R.uniform(-.7,.1))]; ribbon(lines(P),'bleaf' if i%4 else 'gdress',.36,.05,out=lambda p,a=a:(math.cos(a),math.sin(a),.3))
    for s in (-1,1):
        for k in range(4): P=[(s*.65,.1,4.85),(s*(1.1+.1*k),.15+.1*k,5.15-.2*k),(s*(1.65+.12*k),.3+.12*k,4.95-.42*k)]; ribbon(lines(P),'bleaf',.42,.05,out=lambda p:(0,-.3,1))
    arm(-1,(-1.7,-.25,3.6),(-1.75,-1.3,3.2),(.05,-1,-.15),(0,-.1,1),SK,curl=.3,spread=.55,L=1.5,size=.4); arm(1,(1.6,-.3,3.6),(1.5,-1.35,3.1),(-.05,-1,-.2),(0,-.1,1),SK,curl=.3,L=1.5,size=.4)
    ring((0,-.02,4.85),.5,.09,'ogold',(12,0,0)); [cone((math.cos(a)*.62,math.sin(a)*.5-.12,4.72),(math.cos(a)*.75,math.sin(a)*.62-.16,4.35),.11,'ogold') for a in [math.radians(210+i*20) for i in range(7)]]
    with at((0,-.12,6.1),(10,0,0)):
        head(SK,EY,'slit',iris=.08,sock=.2); longhair('wethair',(3.4,5),150,42,.05,(0,.3),.18)
        ring((0,.06,.55),.77,.08,'ogold',(-8,0,0),flat=1.6); lathe([(.6,0),(.63,.1),(.45,.25),(.48,.36),(.3,.6),(.33,.7),(.16,1.05),(.19,1.12),(.01,1.9)],'ogold',20,(0,.1,.82),(-6,0,0))
        for i in range(9): a=math.radians(180+22.5*i); p=V((math.cos(a)*.78,.06+math.sin(a)*.78,.62)); cone(p,p+V((math.cos(a)*.1,math.sin(a)*.1,.5+.25*math.sin(math.pi*i/8))),.1,'ogold')
        for s in (-1,1): tube([(s*.42,-.74,-.02),(s*.45,-.68,-.35),(s*.4,-.58,-.65)],[.014,.02,.008],'claw',6,3)
for i in range(18): a=i*.35; strand([(math.cos(a)*1.4,math.sin(a)*1.2,1.0),(math.cos(a)*2.0,math.sin(a)*1.6,.3),(math.cos(a)*3.0+R.uniform(-.5,.5),math.sin(a)*2.3,.03)],.15,'btrunk' if i%2 else 'bark')
banana(-3.7,2.0,8.8,1.15); banana(3.9,2.4,9.4,1.2); banana(1.2,4.4,10,1.2); banana(-1.8,4.8,9.6,1.1,False)
lamp((.2,-2.8,7.8),0xC8FF90,20,.3); lamp((0,1.6,4),0x9CFF7C,95); lamp((0,-3.2,.9),0xB8E890,45)
night('n5.png',(0,0,5.2),17.2,yaw=12,pitch=-2,moon=(-.36,.66),rim=0xA8E0A8,stage=2)
