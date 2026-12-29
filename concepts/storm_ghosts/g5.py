import sys,os; sys.path.insert(0,os.path.dirname(os.path.abspath(__file__)))
from sk import *
reset()
# กองกอยพายุ: ขาเดียว ปากหลอดดูด ขนเปียก หูใหญ่
E_=glow('eyey',0xFFB020,3.2); M='fur'
body([(0,.1,2.9,.6,.55,2.4),(0,.05,3.5,1.05,.95,2.6),(0,0,4.4,1.3,1.12,2.6),(0,.05,5.4,1.25,1.0,2.6),(0,.1,6.0,.7,.6,2.4)],M)
tube([(0,.1,3.2),(.1,-.25,2.2),(0,.25,1.15),(0,.05,.45)],[.68,.5,.36,.3],M,16,4); ball((.08,-.2,2.05),.45,M)
for i in range(4): x=(i-1.5)*.3; tube([(x*.5,.1,.35),(x*1.3,-.65,.2),(x*1.8,-1.15,.12)],[.24,.18,.13],'fur2',10,3); cone((x*1.8,-1.1,.14),(x*2.1,-1.75,.03),.13,'claw')
tube([(0,.2,.35),(0,.85,.15)],[.22,.14],'fur2',10,2); cone((0,.8,.15),(0,1.3,.03),.12,'claw')
c=V((0,-.35,6.6)); ball(c,1.12,M,(1.05,.95,.92),26); ball(c+V((0,-.55,-.05)),.82,'dead',(1.02,.72,.8),24)
for s in (-1,1):
    ball(c+V((s*.42,-1.02,.22)),.36,'claw',(1,.6,1)); ball(c+V((s*.42,-1.14,.18)),.21,E_,(1,.6,1)); ball(c+V((s*.40,-1.27,.18)),.06,'claw',(.6,.5,2.4)); beam(c+V((s*.06,-1.24,.3)),c+V((s*.88,-1.02,.66)),.24,.26,M)
    P=[c+V((s*.85,.05,.2)),c+V((s*1.55,.1,.65)),c+V((s*2.35,.2,1.25))]; loft([(*P[0],.18,.35),(*P[1],.12,.55),(*P[2],.02,.05)],M,14,up=(0,1,0)); loft([(*(P[0]+V((0,-.14,0))),.1,.2),(*(P[1]+V((0,-.12,0))),.06,.34),(*(P[2]+V((-s*.2,-.05,-.1))),.01,.02)],'gum',12,up=(0,1,0))
# ปากหลอด
lathe([(.36,0),(.26,.35),(.2,.8),(.22,1.15),(.34,1.4),(.3,1.44),(.16,1.3),(.1,.9)],'gum',20,tuple(c+V((0,-1.02,-.38))),(108,0,0))
for i in range(9): a=i*2*math.pi/9; o=V((math.cos(a)*.27,0,math.sin(a)*.27)); p=c+V((0,-2.36,-.82))+o; cone(p,p+V((-o.x*.6,-.28,-o.z*.6-.05)),.055,'tooth')
for i in range(260): # ขนเปียกชี้ลง
    a=R.uniform(0,2*math.pi); z=R.uniform(3.1,6.1); r_=(.7 if z<3.5 else 1.15 if z<5.6 else .85); p=V((math.cos(a)*r_*1.05,.05+math.sin(a)*r_*.9,z)); d=V((math.cos(a)*.35,math.sin(a)*.35,-.75))*R.uniform(.6,1.1); cone(p,p+d,.13,'fur2' if R.random()<.4 else M,5)
for i in range(80):
    a=R.uniform(0,2*math.pi); e=R.uniform(.25,1.4); d=V((math.cos(a)*math.cos(e),math.sin(a)*math.cos(e),math.sin(e)))
    if d.y<-.55 and e<.8: continue
    p=c+V((d.x*1.08,d.y*1.0,d.z*.95)); cone(p,p+d*.35+V((d.x*.2,.15,-.3+.55*d.z)),.13,'fur2' if R.random()<.4 else M,5)
for s in (-1,1):
    sh=V((s*1.2,0,5.4)); el=V((s*2.5,-.3,4.6)) if s<0 else V((2.6,-.5,4.9)); wr=V((-2.7,-1.4,2.9)) if s<0 else V((2.35,-2.2,5.7)); ball(sh,.45,M); tube([sh,el],[.42,.3],M,14,3); ball(el,.34,M); tube([el,wr],[.32,.24],M,14,3)
    for k in range(34): t=R.random(); p=(sh.lerp(el,t) if k%2 else el.lerp(wr,t)); a=R.uniform(0,6.28); o=V((math.cos(a),math.sin(a),0))*.25; cone(p+o,p+o*1.8+V((0,.05,-.5)),.1,'fur2' if k%3==0 else M,5)
    hand(wr,(0,-.45,-1) if s<0 else (-.3,-.9,.45),(s*.3,-1,.3) if s<0 else (0,.35,1),.62,'dead','claw',.7,.3 if s<0 else .5,1.4,s if s<0 else -s)
for _ in range(12): a=R.uniform(0,6.28); p=V((math.cos(a)*1.25,math.sin(a)*1.05,R.uniform(4,5.8))); strand([p,p+V((0,-.05,-.5)),p+V((.05,0,-R.uniform(.9,1.5)))],.06,'moss')
lamp((0,-3.0,6.8),0xFFC840,30,.1); lamp((0,-2,.8),0xE0B060,40)
for r_ in (1.7,2.5): ring((0,0,.02),r_,.03,'pale',flat=.5)
scene(out('g5.png'),(0,-.2,4.3),17,-18,4,lens=50,rim=0x9FC4FF,bgs=2)
