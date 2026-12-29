import sys,os; sys.path.insert(0,os.path.dirname(os.path.abspath(__file__)))
from nk import *
reset()
EY=glow('e',0x8CFF9C,2.6); SK='paleg'
lady(SK,'gdress','gsash',hem=.05)
arm(-1,(-1.25,-.15,3.45),(-1.3,-.55,2.35),(-.05,-.25,-1),(-.3,-1,.2),SK); arm(1,(1.35,-.35,3.7),(1.0,-1.45,3.85),(-.12,-1,.12),(0,0,1),SK,curl=.35)
with at((0,-.1,6.05),(9,17,-6)): head(SK,EY,'slit',iris=.08,sock=.2); longhair('wethair',(3.2,4.6),150,30,.05,(0,.1),.08,front=0); [strand([(-.05-x*.2,-.02,1.02),(-.12-x*.6,-.66,.68),(-.16-x*.75,-.84,.05),(-.2-x*.8,-.86,-.8),(-.22-x*.8,-.7,-2.1)],.055,'wethair') for x in [i*.09 for i in range(7)]]
ball((.7,-.45,6.65),.12,'white',(1,.6,1)); [ball((.7+.17*math.cos(a),-.47,6.65+.17*math.sin(a)),.1,'cream',(1,.4,1)) for a in [i*1.256 for i in range(5)]]
for i in range(9): a=i*.7; strand([(math.cos(a)*.9,math.sin(a)*.75,.5),(math.cos(a)*1.3,math.sin(a)*1.1,.15),(math.cos(a)*2.1+R.uniform(-.3,.3),math.sin(a)*1.7,.02)],.12,'btrunk')
banana(-2.7,1.6,7.4); banana(2.9,2.3,8.2,1.1); banana(.6,3.6,8.6,1.05); banana(-4.6,4.2,7.6,1.,False)
lamp((.2,-2.4,5.9),0xA8FFB0,14,.3); lamp((0,1.4,3),0x7CFF9C,60); lamp((-1,-2.5,.7),0x9CE8A8,26)
night('n4.png',(0,0,4.1),14,yaw=-14,pitch=1,moon=(.36,.7),rim=0x9CD8B8,stage=1.3)
