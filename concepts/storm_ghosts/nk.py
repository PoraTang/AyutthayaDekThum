"""ฉากคืนเดือนหงาย + ชิ้นส่วนผีหญิง"""
from sk import *
import sk
MATS['sil']=(0x0B1016,0,1,.1,None)
MATS.update(palew=(0xC9C4B8,0,.45,.1,'hide'), palec=(0xA9A596,0,.5,.18,'hide'), paleg=(0x9DB59A,0,.45,.14,'hide'), tan=(0x5A3B28,0,.45,.18,'hide'), whitehair=(0xA9A8A2,0,.5,.12,None), gdress=(0x24543A,0,.7,.15,'cloth'), gsash=(0x5E8A4C,0,.7,.15,'cloth'), mdress=(0x6A1B34,0,.65,.15,'cloth'), msash=(0x9A3B4E,0,.65,.12,'cloth'), ogold=(0x8E6A2C,1,.42,.2,None), bark=(0x3B2A20,0,.85,.35,'wood'), btrunk=(0x6F8A55,0,.6,.25,None), bleaf=(0x3D6B2E,0,.5,.25,None), blossom=(0x4E1A33,0,.5,.2,None), wicker=(0x8E7646,0,.8,.3,'wood'), rice=(0x5E6A33,0,.85,.3,None), flesh=(0x7A2226,0,.28,.25,None), lung=(0x8E4A48,0,.35,.2,None), ink=(0x14202A,0,.6,0,None), lipd=(0x4A1519,0,.4,.1,None), crease=(0x4A443C,0,.7,.1,None))
MATS.update(bruise=(0x4A3B44,0,.6,.25,None), bruisel=(0x5E4E54,0,.55,.2,None), brow=(0x1A1412,0,.7,.1,None))
def head(m, eye, mouth='thin', iris=.085, sock=.17, w=1., old=False, lip='lipd'):
    """หัวกลางที่ (0,0,0) หน้าหัน -Y  ตาลึกมีรอยคล้ำ แก้มตอบ"""
    body([(0,-.2,-.86,.24*w,.26,2.4),(0,-.15,-.66,.42*w,.48,2.6),(0,-.06,-.28,.6*w,.68,2.8),(0,0,.08,.74*w,.74,2.9),(0,.03,.45,.76*w,.76,2.8),(0,.06,.75,.55*w,.6,2.6),(0,.07,.88,.25,.28,2.3)],m,28)
    loft([(0,-.7,.16,.055,.05),(0,-.79,-.05,.075,.075),(0,-.8,-.17,.1,.07),(0,-.7,-.22,.06,.04)],m,12,up=(0,1,0)); [ball((s*.045,-.835,-.2),.028,'claw',n=8) for s in (-1,1)]
    for s in (-1,1):
        ball((s*.31*w,-.655,.07),sock*1.22,'bruisel',(1.15,.5,.98)); ball((s*.31*w,-.685,.1),sock*.95,'claw',(1.2,.5,.72)); ball((s*.3*w,-.755,.1),iris,eye,(1.1,.4,.9),14); ball((s*.3*w,-.785,.1),iris*.36,'claw',(.8,.5,1.2),8)
        tube([(s*.1*w,-.775,.24),(s*.32*w,-.785,.34),(s*.58*w,-.66,.3)],[.045,.045,.012],'brow',8,3)
        for k in range(3): strand([(s*(.42+.06*k)*w,-.7+.05*k,-.06),(s*(.44+.09*k)*w,-.65+.06*k,-.2),(s*(.38+.1*k)*w,-.62+.07*k,-.34)],.012,'bruise')
    if mouth=='thin': tube([(-.21,-.6,-.42),(-.09,-.655,-.475),(0,-.665,-.465),(.09,-.655,-.475),(.21,-.6,-.41)],[.01,.034,.026,.034,.01],lip,8,3); strand([(.1,-.655,-.47),(.12,-.62,-.62),(.11,-.5,-.8)],.022,lip)
    if mouth=='slit': tube([(-.47,-.47,-.24),(-.24,-.61,-.42),(0,-.66,-.47),(.24,-.61,-.42),(.47,-.47,-.24)],[.01,.04,.055,.04,.01],'claw',8,3); teeth((0,-.665,-.425),.27,.06,11,curve=.13,r=.02); teeth((0,-.66,-.51),.24,.05,10,up=-1,curve=.12,r=.018)
    if mouth=='open': ball((0,-.55,-.5),.22,'claw',(.95,.6,1.25)); teeth((0,-.67,-.33),.14,.11,4,r=.03,curve=.1); teeth((0,-.64,-.7),.11,.09,3,up=-1,r=.028,curve=.1)
def longhair(m, L=(2.6,4), n=120, gap=38, r=.05, flow=(0,.25), spread=.25, front=0):
    """ผมยาวแสกกลาง เปิดหน้าไว้ gap องศา"""
    ball((0,.03,.56),.83,m,(1,1,.56),24); ball((0,.26,.1),.8,m,(1.02,.82,1.05),24)
    for s_ in (-1,1):
        ball((s_*.6,-.22,.42),.36,m,(.75,1.1,1.1),14)
        for k in range(16): t=k/15; strand([(s_*.03,-.1-.35*t,1.02-.02*t),(s_*(.42-.1*t),-.62+.1*t,.78-.12*t),(s_*(.72+.03*t),-.62+.25*t,.2),(s_*(.68+.06*t),-.6+.3*t,-.6),(s_*(.72+.1*t),-.55+.4*t,-R.uniform(1.6,2.7))],r*1.25,m)
    for i in range(n):
        a=math.radians(R.uniform(-90+gap,270-gap)); ca,sa=math.cos(a),math.sin(a); l=R.uniform(*L)
        strand([(ca*.06,.1+sa*.05,1.0),(ca*.55,.1+sa*.55,.82),(ca*.84,.1+sa*.84,.15),(ca*(.88+spread*.3)+flow[0]*.2,.12+sa*.9+flow[1]*.2,-l*.35),(ca*(.88+spread)+flow[0]*.6+R.uniform(-.08,.08),.15+sa*(.9+spread)+flow[1]*.6,-l*.7),(ca*(.85+spread*1.5)+flow[0]+R.uniform(-.18,.18),.2+sa*(.85+spread*1.4)+flow[1],-l)],R.uniform(.7,1.2)*r*1.5,m)
    for i in range(front): x=-.62+i*.075+R.uniform(-.02,.02); strand([(x*.2,-.02,1.02),(x*.7,-.62,.72),(x*1.05,-.8,.1),(x*1.1,-.82,-.7),(x*1.15,-.72,-R.uniform(1.4,2.4))],r*1.1,m)
def lady(skin, dress, sash, hem=.15, waist=3.0, sh=4.75, k=1.):
    """ชุดไทยผ้านุ่งยาว ผ้าแถบ สไบ"""
    body([(0,0,hem,1.05,.85,2.8),(0,0,hem+.6,.98,.8,2.8),(0,0,waist-1.0,.92,.72,2.8),(0,0,waist-.3,.9,.66,2.8),(0,0,waist,.7,.5,2.8)],dress,36,fold=(11,.035))
    body([(0,0,waist-.15,.7,.5,2.8),(0,-.02,waist+.5,.78,.56,2.8),(0,-.04,waist+1.15,.9,.62,2.8),(0,0,sh-.42,.93,.56,2.8)],sash); body([(0,0,sh-.5,.92,.54,2.8),(0,.02,sh-.05,.8,.44,2.6),(0,0,sh+.18,.34,.32,2.4),(0,-.04,sh+.6,.27,.27,2.2)],skin)
    ring((0,0,waist-.08),.76,.1,'ogold',flat=1.2); ribbon(lines([(-.15,-.74,waist-.1),(-.12,-.86,waist-1.2),(-.1,-.9,hem+.4)]),'ogold',.3,.05,out=lambda p:(0,-1,0))
    ribbon(lines([(.72,-.3,sh-.02),(.45,-.66,sh-.45),(-.2,-.74,waist+.9),(-.7,-.42,waist+.35)]),sash,.55,.07,out=lambda p:(0,-1,.25)); ribbon(lines([(.72,-.25,sh),(.85,.25,sh-.05),(.95,.6,sh-1.2),(1.0,.75,sh-2.8),(1.15,.85,sh-3.7)]),sash,.55,.06,out=lambda p:(.2,1,.1))
def arm(s, el, wr, d, up, skin, sh=4.6, size=.36, curl=.3, L=1.35, nail='claw', spread=.4, cuff=True):
    a=V((s*.86,0,sh)); el,wr=V(el),V(wr); ball(a,.27,skin); tube([a,a.lerp(el,.5),el],[.24,.2,.16],skin,12,3); ball(el,.17,skin); tube([el,el.lerp(wr,.4),wr],[.16,.16,.1],skin,12,3); hand(wr,d,up,size,skin,nail,spread,curl,L,-s)
    if cuff: q=el.lerp(wr,.86); dd=(wr-el).normalized(); ring(q,.15,.045,'ogold',[math.degrees(x) for x in dd.to_track_quat('Z','Y').to_euler()])
def banana(x,y,h=7,k=1.,bl=True):
    tube([(x,y,0),(x+.1,y,h*.5),(x,y,h)],[.55*k,.44*k,.3*k],'btrunk',16,4); [strand([(x+math.cos(a)*.5*k,y+math.sin(a)*.5*k,h*R.uniform(.3,.8)),(x+math.cos(a)*.62*k,y+math.sin(a)*.62*k,h*.4),(x+math.cos(a)*.7*k,y+math.sin(a)*.7*k,h*.1)],.1*k,'wicker') for a in [R.uniform(0,6.28) for _ in range(6)]]
    for i in range(8):
        a=i*2.4+x; ln=R.uniform(3,4.6)*k; el=R.uniform(.2,1.1); P=[V((x,y,h-.1)),V((x+math.cos(a)*ln*.35,y+math.sin(a)*ln*.35,h+ln*.42*el)),V((x+math.cos(a)*ln*.75,y+math.sin(a)*ln*.75,h+ln*.3*el)),V((x+math.cos(a)*ln*1.05,y+math.sin(a)*ln*1.05,h-ln*.25))]; Q=lines(P,5); strand(P,.09*k,'btrunk'); n=len(Q)-1; q=V((-math.sin(a),math.cos(a),0)); wd=lambda t:.62*k*math.sin(math.pi*min(1,t*1.02+.03))**.6
        vs=[]; 
        for j,p in enumerate(Q): w=wd(j/n)*(1 if j%3 else .8); vs+=[p-q*w-V((0,0,.18*k)),p,p+q*w-V((0,0,.18*k))]
        obj('leaf',vs,[(j*3+b,j*3+b+1,j*3+b+4,j*3+b+3) for j in range(n) for b in (0,1)],'bleaf',30,[('SOLIDIFY',dict(thickness=.03))])
    if bl: strand([(x,y,h),(x+.5*k,y-.9*k,h+.1),(x+.6*k,y-1.2*k,h-1.4*k)],.1*k,'btrunk'); lathe([(.01,-.75),(.3,-.35),(.34,0),(.2,.35),(.05,.5)],'blossom',16,(x+.6*k,y-1.2*k,h-1.7*k),k=k)
def night(name, target, dist, yaw=-18, pitch=3, lens=50, rim=0x88A8E0, field='grass', moon=(.27,.62), samples=70, fill=6.5, stage=None):
    """ฉากคืนเดือนหงาย ไม่มีฝน"""
    S=bpy.context.scene; t=V(target); a,b=math.radians(yaw),math.radians(pitch); f=V((math.sin(a)*math.cos(b),-math.cos(a)*math.cos(b),math.sin(b))); side=V((math.cos(a),math.sin(a),0)); back=V((-f.x,-f.y,0)).normalized(); up=side.cross(-f)*-1
    up=(-f).cross(side)*-1
    glow('moon',0xD8CFA0,.62); q=t-f*dist*2.6+side*dist*moon[0]*2.2+V((0,0,1))*dist*moon[1]*1.5; ball(q,dist*.17,'moon',n=48); fz=(t+f*dist-q).normalized(); MATS['crat']=(0x2A2C30,0,1,0,None); glow('crat2',0xB0A880,.45); [ball(q+fz*dist*.158+side*dist*u*.17+V((0,0,dist*v*.17)),dist*w_*.17,'crat2',(1,.12,1),16) for u,v,w_ in ((-.35,.3,.2),(.2,.42,.13),(.3,-.1,.24),(-.2,-.35,.16),(.1,.1,.1),(-.55,-.05,.11))]
    for k in range(13): p_=t+back*dist*1.75+side*dist*(-1.3+2.6*k/12); p_.z=0; ball(p_,dist*R.uniform(.34,.48),'sil',(1.2,.5,1),10)
    MATS['sil']=(0x0B1016,0,1,.1,None); MATS['g1']=(0x33421F,0,.8,.3,None)
    for _ in range(420 if field=='rice' else 210):
        k=R.uniform(-.45,.9); q=t+back*k*dist+side*R.uniform(-.62,.62)*dist*(1+max(0,k)); q.z=0
        if stage and (V((q.x,q.y,0))-V((t.x,t.y,0))).length<stage: continue
        h=dist*(.075 if field=='rice' else .035)
        for _ in range(5): e=V((R.uniform(-.4,.4),R.uniform(-.4,.4),R.uniform(.7,1.2)))*h; strand([q,q+e*.6,q+e+V((R.uniform(-.3,.3),0,-.12))*h],dist*.0017,'rice' if field=='rice' else 'g1')
    old=sk.glow
    # ปิดฝน/ฟ้าผ่า ใช้ฉากเดิม
    scene(out(name),target,dist,yaw,pitch,lens,samples=samples,rim=rim,key=0xB9C8E6,rain=0,boltbg=False)
_finish=sk.finish
def merged():
    """รวมชิ้นที่วัสดุเดียวกันก่อน จะได้เร็ว"""
    G={}
    for o in list(bpy.context.scene.objects):
        if o.type=='MESH' and not o.modifiers and o.data.materials: G.setdefault((o.data.materials[0].name,o.get('smooth',40)),[]).append(o)
    for (m,sm),L in G.items():
        if len(L)<3: continue
        vs=[];fs=[]
        for o in L:
            k=len(vs); M_=o.matrix_world; vs+=[tuple(M_@v.co) for v in o.data.vertices]; fs+=[tuple(k+i for i in p.vertices) for p in o.data.polygons]
        for o in L: bpy.data.objects.remove(o)
        me=bpy.data.meshes.new('j'); me.from_pydata(vs,[],fs); me.materials.append(bpy.data.materials[m]); o=bpy.data.objects.new('j',me); bpy.context.scene.collection.objects.link(o); o['smooth']=sm; o['g']='all'
    return _finish()
sk.finish=merged
