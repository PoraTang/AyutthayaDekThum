import sys,os; sys.path.insert(0,os.path.dirname(os.path.abspath(__file__)))
from nk import *
reset()
EY=glow('e',0xFF6A50,3); SK='palew'
lady(SK,'mdress','msash',hem=.05)
# แขนซ้ายกลายเป็นกิ่งไม้
arm(1,(1.3,-.3,3.6),(1.05,-1.3,3.2),(-.1,-1,-.25),(0,-.2,1),SK,curl=.3)
a=V((-.86,0,4.6)); el=V((-1.5,-.3,3.75)); wr=V((-2.0,-1.0,4.35)); ball(a,.27,SK); tube([a,el],[.24,.17],SK,12,3); ball(el,.2,'bark'); tube([el,wr],[.19,.15],'bark',8,4); ball(wr,.2,'bark')
for i in range(5): t=(i-2)*.32; b=wr+V((-.35+.12*i,-.5,.35+.3*math.cos(t))); c=b+V((t*.7-.2,-.35,.45)); strand([wr,b,c,c+V((t*.4,-.25,-.05))],.1,'bark'); strand([b,b+V((t*.8,-.2,.3))],.05,'bark')
for i in range(7): p=el.lerp(a,.12*i)+V((R.uniform(-.1,.1),-.18,R.uniform(-.1,.1))); strand([p-V((.1,-.05,.15)),p,p+V((.12,.08,.2))],.06,'bark')
with at((0,-.1,6.05),(8,-12,8)):
    head(SK,EY,'thin',iris=.08,sock=.19); longhair('wethair',(3.0,4.6),150,40,.05,(.25,.25),.14)
    for i in range(11): # เปลือกไม้กินหน้าครึ่งซีก
        x=-.42-.035*(i%4); zz=-.6+.115*i; ball((x-.06,-.47+.1*abs(zz),zz),.17,'bark',(.8,.62,.95),8,(0,0,R.uniform(-20,20)))
    for k in range(4): strand([(-.5,-.55,-.35+.25*k),(-.3,-.71,-.3+.22*k),(-.12-.05*(k%2),-.775,-.33+.2*k)],.032,'bark')
    ball((-.3,-.725,.1),.065,EY,(1,.6,1),12)
    for s in (0,1): tube([(.3,-.755,-.02),(.31,-.74,-.3),(.27,-.66,-.62)],[.014,.022,.008],'claw',6,3)
    ring((0,.06,.5),.79,.06,'ogold',(-8,0,0),flat=1.5); [ball((.66+.13*math.cos(q),-.42,.42+.13*math.sin(q)),.09,'msash',(1,.5,1),10) for q in [i*1.256 for i in range(5)]]
# ต้นตะเคียนใหญ่ผูกผ้า
T=V((2.9,3.2,0)); tube([T,T+V((-.1,0,5)),T+V((.2,.1,16))],[2.0,1.7,1.5],'bark',26,5,p=2)
for i in range(12): q=i*math.pi/6; strand([T+V((math.cos(q)*1.5,math.sin(q)*1.5,2.6)),T+V((math.cos(q)*2.2,math.sin(q)*2.2,.8)),T+V((math.cos(q)*4+R.uniform(-.6,.6),math.sin(q)*3.6,.0))],.75,'bark')
for i in range(26): q=R.uniform(0,6.28); strand([T+V((math.cos(q)*1.78,math.sin(q)*1.78,R.uniform(1,4))),T+V((math.cos(q+.1)*1.74,math.sin(q+.1)*1.74,6)),T+V((math.cos(q)*1.62,math.sin(q)*1.62,R.uniform(8,13)))],.13,'bark')
for k,m in enumerate(('msash','cream','gdress')): lathe([(1.88,0),(1.98,.2),(1.94,.55),(1.86,.6)],m,30,tuple(T+V((-.08,0,3.6+.62*k))))
for k in range(3): ribbon(lines([T+V((-.5+.4*k,-1.85,3.9)),T+V((-.55+.45*k,-2.1,2.9)),T+V((-.4+.4*k,-2.2,1.7))]),('msash','cream','gdress')[k],.34,.04,out=lambda p:(0,-1,0))
for i in range(12): q=i*.55; strand([(math.cos(q)*.9,math.sin(q)*.75,.5),(math.cos(q)*1.3,math.sin(q)*1.1,.18),(math.cos(q)*2.3+R.uniform(-.3,.3),math.sin(q)*1.9,.02)],.13,'bark')
lamp((.2,-2.4,5.9),0xFFC0A8,13,.3); lamp((-.4,1.3,3.2),0xFF7A70,45); lamp((-1,-2.6,.7),0xE8A8A0,24); lamp((1,.2,7),0x9CB8E8,60,.6)
night('n6.png',(.1,0,4.1),14,yaw=-14,pitch=1,moon=(-.32,.7),stage=1.3)
