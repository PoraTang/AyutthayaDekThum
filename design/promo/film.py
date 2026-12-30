"""python film.py <shot> preview|full [part/of]"""
import sys,time,os; sys.path.insert(0,os.environ['P']+'/pr')
from lib import *
ez=lambda u:(lambda u:u*u*(3-2*u))(max(0,min(1,u)))
pt=lambda t,a,b:max(0,min(1,(t-a)/(b-a)))
mix=lambda a,b,u:np.array(a,float)*(1-u)+np.array(b,float)*u
def path(t,keys):   # keys: (t, pos...) เส้นโค้งนุ่ม
    k=[(q[0],np.array(q[1],float)) for q in keys]
    if t<=k[0][0]: return k[0][1]
    for i in range(len(k)-1):
        if t<=k[i+1][0]:
            u=(t-k[i][0])/(k[i+1][0]-k[i][0]); a,b=k[i][1],k[i+1][1]; p=k[i-1][1] if i else a; n=k[i+2][1] if i+2<len(k) else b; return .5*(2*a+(b-p)*u+(2*p-5*a+4*b-n)*u*u+(3*a-p-3*b+n)*u**3)
    return k[-1][1]
# ---------- ฝุ่น ไฟ ประกาย ----------
class Puffs:
    def __init__(s,n,mat):
        s.o=[]; q=rawmesh('pf',[(-1,-1,0),(1,-1,0),(1,1,0),(-1,1,0)],[[0,1,2,3]],mat=mat,link=False); uv=q.data.uv_layers.new(name='UV'); uv.data.foreach_set('uv',[0,0,1,0,1,1,0,1])
        for i in range(n): o=bpy.data.objects.new('p',q.data); o.visible_shadow=False; o.visible_diffuse=False; o.visible_glossy=False; bpy.context.scene.collection.objects.link(o); s.o.append(o)
    def set(s,L):   # (pos, r, alpha, spin)
        cm=np.array(bpy.context.scene.camera.matrix_world); L=[q for q in L if q[2]>.01 and np.linalg.norm(C@np.array(q[0])-cm[:3,3])>q[1]*.6]
        for i,o in enumerate(s.o):
            if i>=len(L): o.hide_render=True; continue
            p,r,a,sp=L[i]; o.hide_render=False; c,d=math.cos(sp),math.sin(sp); M=np.eye(4); X,Y=cm[:3,0],cm[:3,1]; M[:3,0]=(X*c+Y*d)*r; M[:3,1]=(-X*d+Y*c)*r; M[:3,2]=cm[:3,2]; M[:3,3]=C@np.array(p,float); o.matrix_world=Matrix(M); o.color=(1,1,1,a)
def puffmat(name,col,k,soft=True):
    m=bpy.data.materials.new(name); m.use_nodes=True; nt=m.node_tree; n=nt.nodes; l=nt.links; n.remove(n['Principled BSDF']); uv=n.new('ShaderNodeTexCoord'); vm=n.new('ShaderNodeVectorMath'); vm.operation='DISTANCE'; vm.inputs[1].default_value=(.5,.5,0); l.new(uv.outputs['UV'],vm.inputs[0]); r=n.new('ShaderNodeMapRange'); r.inputs['From Min'].default_value=.5; r.inputs['From Max'].default_value=.05 if soft else .3; r.interpolation_type='SMOOTHSTEP'; l.new(vm.outputs['Value'],r.inputs[0]); last=r.outputs[0]
    oi=n.new('ShaderNodeObjectInfo')
    if soft:
        z=n.new('ShaderNodeTexNoise'); z.noise_dimensions='4D'; z.inputs['Scale'].default_value=3.2; z.inputs['Detail'].default_value=3; l.new(uv.outputs['UV'],z.inputs['Vector']); q=n.new('ShaderNodeMath'); q.operation='MULTIPLY'; q.inputs[1].default_value=40; l.new(oi.outputs['Random'],q.inputs[0]); l.new(q.outputs[0],z.inputs['W']); y=n.new('ShaderNodeMapRange'); y.inputs['From Min'].default_value=.36; y.inputs['From Max'].default_value=.62; l.new(z.outputs[0],y.inputs[0]); w=n.new('ShaderNodeMath'); w.operation='MULTIPLY'; l.new(last,w.inputs[0]); l.new(y.outputs[0],w.inputs[1]); last=w.outputs[0]
    f=n.new('ShaderNodeMath'); f.operation='MULTIPLY'; l.new(last,f.inputs[0]); l.new(oi.outputs['Alpha'],f.inputs[1]); e=n.new('ShaderNodeEmission'); e.inputs[0].default_value=(*lin(col),1); e.inputs[1].default_value=k; t=n.new('ShaderNodeBsdfTransparent'); x=n.new('ShaderNodeMixShader'); l.new(f.outputs[0],x.inputs[0]); l.new(t.outputs[0],x.inputs[1]); l.new(e.outputs[0],x.inputs[2]); l.new(x.outputs[0],n['Material Output'].inputs[0]); m.cycles.emission_sampling='NONE'; return m
class Burst:   # อนุภาคคำนวณจากเวลาโดยตรง
    def __init__(s,seed,n,t0,span,pos,box,vel,spread,life,r0,r1,alpha,g=0,drag=0):
        r=np.random.default_rng(seed); s.t=t0+r.uniform(0,1,n)*span; s.p=np.array(pos,float)+r.uniform(-1,1,(n,3))*np.array(box); s.v=np.array(vel,float)+r.normal(0,1,(n,3))*np.array(spread); s.l=r.uniform(*life,n); s.r0,s.r1,s.a,s.g,s.d=r0,r1,alpha,g,drag; s.k=r.uniform(.7,1.4,n); s.sp=r.uniform(0,6,n)
    def at(s,t):
        o=[]
        for i in range(len(s.t)):
            a=t-s.t[i]; u=a/s.l[i]
            if 0<=u<1: q=(1-math.exp(-s.d*a))/s.d if s.d else a; p=s.p[i]+s.v[i]*q+np.array([0,s.g*a*a/2,0]); p[1]=max(p[1],.05); o.append((p,(s.r0+(s.r1-s.r0)*u**.6)*s.k[i],s.a*min(1,u*8)*(1-u),s.sp[i]+a*.4))
        return o
class Trail:
    def __init__(s,col=0xFFF0C8,k=9,n=14):
        s.n=n; s.o=rawmesh('trail',np.zeros((n*2,3)),[[2*i,2*i+1,2*i+3,2*i+2] for i in range(n-1)]); m=bpy.data.materials.new('trail'); m.use_nodes=True; nt=m.node_tree; nt.nodes.remove(nt.nodes['Principled BSDF']); a=nt.nodes.new('ShaderNodeAttribute'); a.attribute_name='a'; e=nt.nodes.new('ShaderNodeEmission'); e.inputs[0].default_value=(*lin(col),1); e.inputs[1].default_value=k; t=nt.nodes.new('ShaderNodeBsdfTransparent'); x=nt.nodes.new('ShaderNodeMixShader'); nt.links.new(a.outputs['Fac'],x.inputs[0]); nt.links.new(t.outputs[0],x.inputs[1]); nt.links.new(e.outputs[0],x.inputs[2]); nt.links.new(x.outputs[0],nt.nodes['Material Output'].inputs[0]); m.cycles.emission_sampling='NONE'; s.o.data.materials.append(m)
        at=s.o.data.attributes.new('a','FLOAT','POINT'); at.data.foreach_set('value',[((1-i/(n-1))**1.5)*(.75 if j else .12) for i in range(n) for j in (0,1)]); s.o.visible_shadow=False; s.o.visible_diffuse=False
    def set(s,pts):   # [(โคน,ปลาย)] ใหม่ไปเก่า
        s.o.hide_render=pts is None
        if pts is None: return
        v=[]
        for a,b in pts: v+=[C@a,C@b]
        s.o.data.vertices.foreach_set('co',np.array(v,'f4').ravel()); s.o.data.update()
class Boss:
    def __init__(s,n,k,pos,yaw=0):
        z=np.load(f'{P}/pr/d/{n}.npz'); s.z={q:z[q] for q in ('p','s','R')}; N=len(z['k']); s.k=k; s.pos=np.array(pos,float); a=math.radians(yaw); s.Y=np.array([[math.cos(a),0,math.sin(a)],[0,1,0],[-math.sin(a),0,math.cos(a)]]); c=[lin(int(q[0])<<16|int(q[1])<<8|int(q[2])) for q in z['col'].clip(0,255)]
        s.b=Blob(n,[(str(z['k'][i]),z['s'][0,i],c[i],int(z['neon'][i]),i,np.eye(3),np.zeros(3)) for i in range(N)])
    def at(s,t,dy=0):
        f=int(min(len(s.z['p'])-1,max(0,t*24))); R=s.z['R'][f]*(s.z['s'][f]/s.z['s'][0])[:,None,:]*s.k; s.b.pose(np.einsum('ij,njk->nik',s.Y,R),np.einsum('ij,nj->ni',s.Y,s.z['p'][f]*s.k)+s.pos+[0,dy,0])
def yant(name,col,k,size,pos,flat=True,yaw=0):
    m=bpy.data.materials.new('y'); m.use_nodes=True; nt=m.node_tree; nt.nodes.remove(nt.nodes['Principled BSDF']); im=nt.nodes.new('ShaderNodeTexImage'); im.image=bpy.data.images.load(f'{P}/pr/d/{name}.png'); im.image.colorspace_settings.name='Non-Color'; e=nt.nodes.new('ShaderNodeEmission'); e.inputs[0].default_value=(*lin(col),1); e.inputs[1].default_value=k; oi=nt.nodes.new('ShaderNodeObjectInfo'); q=nt.nodes.new('ShaderNodeMath'); q.operation='MULTIPLY'; nt.links.new(im.outputs[0],q.inputs[0]); nt.links.new(oi.outputs['Alpha'],q.inputs[1]); t=nt.nodes.new('ShaderNodeBsdfTransparent'); x=nt.nodes.new('ShaderNodeMixShader'); nt.links.new(q.outputs[0],x.inputs[0]); nt.links.new(t.outputs[0],x.inputs[1]); nt.links.new(e.outputs[0],x.inputs[2]); nt.links.new(x.outputs[0],nt.nodes['Material Output'].inputs[0]); m.cycles.emission_sampling='NONE'
    o=rawmesh('yant',[(-1,-1,0),(1,-1,0),(1,1,0),(-1,1,0)],[[0,1,2,3]],mat=m); uv=o.data.uv_layers.new(name='UV'); uv.data.foreach_set('uv',[0,0,1,0,1,1,0,1]); o.visible_shadow=False
    def st(a,size=size,pos=pos,rot=0): o.color=(1,1,1,a); o.hide_render=a<.01; o.location=tuple(C@np.array(pos,float)); o.scale=(size,)*3; o.rotation_euler=(0,0,rot) if flat else (math.pi/2,0,math.radians(yaw)+rot)
    st(0); return st
# ---------- สัตว์ยันต์ ----------
YM={}; OFF={}
def ymesh():
    if YM: return
    with bpy.data.libraries.load(REPO+'/concepts/class_yant/models/yantra_models.blend') as (a,b): b.objects=[n for n in a.objects if n.split('_')[0] in ('tiger','naga','wing','petal')]
    for o in b.objects: YM[o.name]=o.data
    for n in list(YM):
        q=YM[n.replace('_glow','')]; v=np.empty(len(q.vertices)*3,'f4'); q.vertices.foreach_get('co',v); x=v[::3]; OFF[YM[n].name]=TR(-x.min() if n.startswith('wing') else -(x.min()+x.max())/2)
    for m in set(m for d in YM.values() for m in d.materials):
        nt=m.node_tree; b=nt.nodes.get('Principled BSDF'); out=[n for n in nt.nodes if n.type=='OUTPUT_MATERIAL'][0]
        if b: b.inputs['Roughness'].default_value=.45; fogwrap(nt,b.outputs[0],out)
DD=np.array([[-1.,0,0,0],[0,0,1,0],[0,1,0,0],[0,0,0,1]])
class Rig:
    def __init__(s,defs,emit=0,col=0xFFB040):
        ymesh(); s.o=[]; C4=np.eye(4); C4[:3,:3]=C; s.C=C4
        for n,M,tag in defs:
            for q in (n,n+'_glow'):
                if q in YM: o=bpy.data.objects.new(q,YM[q]); bpy.context.scene.collection.objects.link(o); s.o.append((o,M,tag))
        s.emit(emit,col)
    def emit(s,k,col):
        for m in set(m for o,_,_ in s.o for m in o.data.materials):
            b=m.node_tree.nodes.get('Principled BSDF')
            if b and not m.name.startswith('g'):
                if b.inputs['Base Color'].links: m.node_tree.links.new(b.inputs['Base Color'].links[0].from_socket,b.inputs['Emission Color'])
                b.inputs['Emission Strength'].default_value=k
    def at(s,W,pose=None,show=True):
        for o,M,tag in s.o:
            o.hide_render=not show; A=s.C@W@M@(pose(tag) if pose and pose(tag) is not None else np.eye(4))
            # เมชเก็บเป็นพิกัด Blender แล้ว
            o.matrix_world=Matrix(A@np.linalg.inv(s.C)@OFF[o.data.name])
def TR(x=0,y=0,z=0): m=np.eye(4); m[:3,3]=(x,y,z); return m
def RX(a): c,s=math.cos(a),math.sin(a); return np.array([[1,0,0,0],[0,c,-s,0],[0,s,c,0],[0,0,0,1.]])
def RY(a): c,s=math.cos(a),math.sin(a); return np.array([[c,0,s,0],[0,1,0,0],[-s,0,c,0],[0,0,0,1.]])
def RZ(a): c,s=math.cos(a),math.sin(a); return np.array([[c,-s,0,0],[s,c,0,0],[0,0,1,0],[0,0,0,1.]])
def SC(k): return np.diag([k,k,k,1.])
MX=np.diag([-1.,1,1,1])
def tiger(): return Rig([('tiger_body',np.eye(4),'b')]+[('tiger_leg' if z<0 else 'tiger_hind',TR(x,2.65,z),i) for i,(x,z) in enumerate(((.62,-1.45),(-.62,-1.45),(.62,1.95),(-.62,1.95)))],.35)
def gallop(w,a):
    def f(tag): return RX(math.sin(w)*a*.12) if tag=='b' else RX(math.sin(w+(2.5 if tag>1 else 0)+(tag%2)*.7)*a)
    return f
def naga_at(rig,pts,k):   # pts: เส้นทางหัว->หาง
    pass
def rocks(n,seed,ring,h,mat,y=0):
    r=np.random.default_rng(seed); parts=[]
    for i in range(n):
        a=r.uniform(0,6.283); d=r.uniform(*ring); s=r.uniform(*h); q=np.linalg.qr(r.normal(size=(3,3)))[0]; q=q*np.sign(np.linalg.det(q))
        for j in range(3): parts.append(('b',np.array([s*r.uniform(.6,1.1),s*r.uniform(.6,1.3),s*r.uniform(.6,1.1)]),lin(mat)*r.uniform(.7,1.15),0,0,q@np.array(RY(j*.8)[:3,:3]),np.array([math.cos(a)*d+r.uniform(-.4,.4)*s,s*.2+y,math.sin(a)*d+r.uniform(-.4,.4)*s])))
    return parts
def torch(x,z,h=6): return [('c',np.array([h,.5,.5]),lin(0x5A3A22),0,0,RZ(math.pi/2)[:3,:3],np.array([x,h/2,z])),('c',np.array([.8,1.1,1.1]),lin(0x3A2A20),0,0,RZ(math.pi/2)[:3,:3],np.array([x,h,z])),('e',np.array([.8,1.9,.8]),lin(0xFF9A3A),1,0,np.eye(3),np.array([x,h+1,z])),('e',np.array([.45,1.2,.45]),lin(0xFFE08A),1,0,np.eye(3),np.array([x,h+.9,z]))]
S={}
def shot(n,dur,t0=0.): 
    def d(f): S[n]=(f,dur,t0); return f
    return d
def war_ground(): ground(groundmat('dirt',0x7E5A34,0xA67C4A,0x6B7634,.045,.6))
# ================= ช็อต =================
@shot('01',2.9)
def _(h):
    d=Dump('s1'); sky(0x3E77BC,0xF6BE84,(.75,.42,-.75),0xFFD09A,6,1.,.55); fog(0xEDB988,.0034); war_ground(); grass(46000,(-34,34,-70,16)); hills(); plant('palm',scatter(26,1,(-150,150),(-210,-90),lambda x,z:abs(x)<30),1); plant('round',scatter(30,2,(-160,160),(-220,-90),lambda x,z:abs(x)<44),2)
    du=Puffs(90,puffmat('du',0xE0B488,.95)); B=Burst(3,150,-1,4.4,(0,1,-58),(40,1,12),(0,3,22),(3,1.5,5),(1.,2.2),2,8,.55); hide_held(d)
    def go(t):
        h.pose(d.at(t*24,np.zeros(3)),d.B); h.face('Face',Worried=ez(pt(t,1,1.3))); cam(path(t,[(0,(3.0,5.6,14)),(1.4,(2.4,3.4,11.5)),(2.9,(1.9,2.3,11))])+shake(t,.03+.16*ez(pt(t,1,2.8))),path(t,[(0,(0,5,-10)),(1.4,(.2,5.8,-20)),(2.9,(.4,7.4,-20))]),58,-2,11,9); du.set(B.at(t))
    return go
def hide_held(d):
    if d.mv: 
        i=np.isin(d.mv.G,list(d.held_all)); d.mv.V[i]=[0,-900,0]
@shot('02',2.1)
def _(h):
    d=Dump('s2'); sky(0x4A86C8,0xF4C48E,(.5,.6,-.9),0xFFD8A8,5.5,1.05,.5); fog(0xEFC498,.0042); war_ground(); grass(26000,(-30,30,-4,60)); hills(); plant('palm',scatter(20,5,(-120,120),(90,200),lambda x,z:abs(x)<20),1); hide_held(d); du=Puffs(60,puffmat('du',0xE6BC92,1.)); B=Burst(5,90,-1,3,(0,1,40),(30,1,8),(0,3,-15),(3,1.5,4),(1,2),2,7,.55)
    def go(t):
        h.pose(d.at(t*24,np.zeros(3)),d.B); f=t>.95; h.face('Face_Frightened' if f else 'Face',Worried=1); c=ez(pt(t,.9,1.12)); cam(mix((1.6,5.0,-7.2),(.5,4.75,-4.3),c)+shake(t,.03+.05*f),mix((-.6,5.1,2),(0,4.75,0),c),mix([44],[42],c)[0],3*c,None if False else mix([7.4],[4.2],c)[0],16); du.set(B.at(t))
    return go
@shot('03',3.3)
def _(h):
    d=Dump('s3'); sky(0x4C8FD0,0xFFD59A,(-.6,.5,-.9),0xFFD9A2,5.2,1.1,.5); fog(0xF6CF9C,.0036); ground(groundmat('dirt',0x7E8A3C,0x9AA048,0xB08A50,.03,.5),y=-.04); grass(30000,(-46,46,-64,30),skip=lambda x,z:np.abs(x)<9); hills(5); plant('palm',scatter(22,7,(-110,110),(-46,34),lambda x,z:abs(x)<24),2); plant('round',scatter(22,8,(-130,130),(-56,34),lambda x,z:abs(x)<30),3); hide_held(d); mo=Puffs(40,puffmat('mo',0xFFE2A8,3,False)); B=Burst(8,60,-2,6,(0,8,-36),(12,8,12),(1,.4,0),(.5,.4,.5),(2,4),.05,.07,.9)
    def go(t):
        h.pose(d.at(t*24,np.zeros(3)),d.B); h.face('Face',Worried=.6); u=ez(pt(t,0,3.1)); cam(path(t,[(0,(-1.4,3.0,-42)),(1.2,(-1.6,6.5,-47)),(3.3,(-3.6,12.5,-60))]),path(t,[(0,(-3,8,0)),(1.2,(0,17,20)),(3.3,(1,17,30))]),mix([60],[58],u)[0],0,None); mo.set(B.at(t))
    return go
@shot('04',3.2)
def _(h):
    d=Dump('s4'); hide_held(d); village((14,-14),7,0,True); sky(0x5CA0DC,0xFCE6BE,(-.7,.62,-.7),0xFFE2B4,5,1.15,.5); fog(0xF7E3BC,.0035); mo=Puffs(30,puffmat('mo',0xFFF0C0,3,False)); B=Burst(8,40,-2,6,(0,4,0),(7,4,8),(.6,.2,0),(.4,.3,.4),(2,4),.03,.05,.9); sp=Puffs(30,puffmat('sp',0xFFB040,16,False)); H=[Burst(9+i,22,x,.05,(3.4,2.7,.6),(.1,.1,.1),(0,5,0),(4,3,4),(.3,.6),.06,.02,1,-22) for i,x in enumerate((.72,1.97))]
    def go(t):
        h.pose(d.at(t*24,np.zeros(3)),d.B); h.face('Face',Worried=0); z=6-5.5*t; cam((1.6-.5*t,4.9,z-12.5+.6*t),(0,4.0,z+3),54,0,12,30); mo.set(B.at(t)); sp.set([q for b in H for q in b.at(t)])
    return go
def village(o,clear=0,cz=0,anvil=False):
    pr=[]; 
    for k,x,y,z,sx,sy,sz,*q in json.load(open(P+'/hud/sita.json'))[1]['parts']:
        R=np.array(q[:9]).reshape(3,3); col,n=q[9],q[10]; s=np.array([sx,sy,sz],float)
        if k=='c': s=s[[1,0,2]]; R=np.stack([R[:,1],-R[:,0],R[:,2]],1)
        if math.hypot(x,z+10)<9 or y<-3 or (math.hypot(x-o[0],z-o[1]-cz)<clear and max(s)<30): continue
        pr.append((k,s,lin(col)*1.05,n,0,R,np.array([x-o[0],y,z-o[1]])))
    pr+=[('b',np.array([1.6,.9,1.0]),lin(0x4A4E56),0,0,np.eye(3),np.array([3.4,2.2,.6])),('c',np.array([1.8,1.3,1.3]),lin(0x6A4426),0,0,RZ(math.pi/2)[:3,:3],np.array([3.4,.9,.6]))] if anvil else []; Blob('vil',pr,MAT['set']).pose(np.eye(3)[None],np.zeros((1,3))); ground(groundmat('vg',0x6E8A38,0x84983E,0xB08C54,.05,.4),y=.02); grass(26000,(-36,36,-22,40),h=(.3,.8),skip=lambda x,z:np.abs(x)<3.2+np.sin(z*.4)); hills(5); plant('palm',[(-22,34),(20,52),(-36,60),(44,30),(2,72),(-52,20)],3); plant('round',[(-34,44),(30,66),(-60,48),(58,56),(10,90)],4)
@shot('05',1.3)
def _(h):
    d=Dump('s5'); village((14,-14)); sky(0x5CA0DC,0xFCE6BE,(-.8,.5,-.6),0xFFDCA8,6,1.1,.5); fog(0xF7E3BC,.004); gl=Puffs(6,puffmat('gl',0xFFFFFF,14,False))
    def go(t):
        H=d.at(t*24,np.zeros(3)); s=h.pose(H,d.B); d.at(t*24,s); h.face('Face',Worried=0); a,b=tip(d,h); cam((2.4-.5*t,3.0+.2*t,-7.4+.8*t),(.4,5.4+.5*ez(t/.8),0),46,-4,7.2,12); g=pt(t,.55,1.0); gl.set([(a*(1-g)+b*g,.35*math.sin(math.pi*g),1,0)] if 0<g<1 else [])
    return go
def tip(d,h):   # โคนกับปลายดาบ
    i=np.isin(d.mv.G,list(d.held_all)); v=np.empty(len(d.mv.V)*3,'f4'); d.mv.me.vertices.foreach_get('co',v); v=v.reshape(-1,3)[i]@C; k=np.linalg.norm(v-h.palm,axis=1).argmax(); return h.palm+(v[k]-h.palm)*.3,v[k]
def sword_trail(d,h,tr,t,on,n=None):
    if not any(a<=t<=b for a,b in on): tr.set(None); return
    q=[]
    for i in range(tr.n): tt=max(0,t-i*.013); H=d.at(tt*24,np.zeros(3)); s=h.pose(H,d.B); d.at(tt*24,s); q.append(tip(d,h))
    tr.set(q)
@shot('06',3.05)
def _(h):
    d=Dump('s6'); village((14,-20),17,-4); sky(0x5A97D4,0xFFD9A0,(.8,.45,.5),0xFFD09A,6,1.05,.5); fog(0xF4D2A0,.005); tr=Trail(); sp=Puffs(70,puffmat('sp',0xFFC860,16,False)); du=Puffs(40,puffmat('du',0xD8B488,1.)); X=[(1,-5,.92),(4.4,-7.5,1.72),(-.6,-12.6,2.62)]; F=[Burst(i,40,t,.04,(x,3.6,z+1),(.2,.3,.2),(0,3,-4),(8,6,8),(.25,.55),.09,.02,1,-24) for i,(x,z,t) in enumerate(X)]; D=[Burst(20+i,16,t+.25,.2,(x,.4,z-4),(1.4,.2,1.4),(0,1.5,0),(3,.6,3),(.6,1.2),.6,2.4,.5) for i,(x,z,t) in enumerate(X)]
    def go(t):
        sword_trail(d,h,tr,t,((.72,1.12),(1.52,1.92),(2.35,2.8))); H=d.at(t*24,np.zeros(3)); s=h.pose(H,d.B); d.at(t*24,s); h.face('Face',Worried=0); z=h.chest[2]; k=sum(math.exp(-((t-x[2])/.09)**2) if t>x[2] else 0 for x in X); zz=path(t,[(0,(12,)),(.6,(0,)),(1.6,(-3.6,)),(2.5,(-7,)),(3.3,(-10,))])[0]; cam(path(t,[(0,(3.6,3.2,11.5)),(.9,(4.6,3.4,10.5)),(1.7,(-4.8,4.6,10)),(2.5,(-5.6,2.6,8.6)),(3.3,(-4.6,2.4,8))])+[0,0,zz]+shake(t,.04+.3*k),path(t,[(0,(0,3.6,-6)),(.9,(.6,3.4,-5)),(1.7,(1.2,3.4,-4)),(2.5,(.2,4,-5)),(3.3,(0,3.6,-6))])+[0,0,zz],58,4*math.sin(t*2),None); sp.set([q for b in F for q in b.at(t)]); du.set([q for b in D for q in b.at(t)])
    return go
@shot('07',3.5)
def _(h):
    d=Dump('s7'); village((14,-20),19,0); sky(0x4478B4,0xFFB878,(.7,.32,.75),0xFFB878,6,.95,.6); fog(0xF0B884,.006); tr=Trail(); du=Puffs(90,puffmat('du',0xD8AC7C,.9)); sp=Puffs(60,puffmat('sp',0xFFC860,16,False)); D=Burst(2,60,1.08,.05,(0,.6,-2.6),(1.6,.3,1.2),(0,3,0),(9,2,9),(.7,1.7),.9,4.2,.8,0,2.5); K=Burst(4,40,1.08,.04,(0,.5,-2.6),(1,.2,1),(0,9,0),(7,4,7),(.5,1.),.12,.1,1,-26); F=Burst(5,60,2.72,.05,(0,4.6,-6),(.4,.6,.4),(0,3,-2),(9,7,9),(.3,.7),.1,.02,1,-20)
    def go(t):
        sword_trail(d,h,tr,t,((2.5,3.0),)); s=h.pose(d.at(t*24,np.zeros(3)),d.B); d.at(t*24,s); h.face('Face',Worried=1-ez(pt(t,1.7,2.2))); k=(math.exp(-(t-1.08)*5) if t>1.08 else 0)+(math.exp(-(t-2.72)*6) if t>2.72 else 0); cam(path(t,[(0,(-4.0,2.0,11)),(1.0,(-3.6,2.0,10)),(2.0,(-6.5,3.0,10.5)),(3.5,(-8.4,3.6,6.4))])+shake(t,.03+.4*k),path(t,[(0,(.2,5.6,-7)),(1.0,(.5,5.0,-6)),(2.0,(.8,4.6,-3)),(3.5,(.2,4.8,-6))]),60,-3,None); du.set(D.at(t)); sp.set(F.at(t)+K.at(t))
    return go
@shot('08',4.4)
def _(h):
    d=Dump('s8'); hide_held(d); h.wear(False,False); sky(0x0C1A3C,0x24365E,(-.4,.7,.5),0xA8C0FF,.35,.55,.4,0x2A3A5E,.4,True); fog(0x1E2E52,.012); ground(groundmat('st',0x3A3630,0x544C42,0x2E3A24,.1,.7)); pr=[]; cd=[]
    for i in range(16): a=i/16*6.283; x,z=math.cos(a)*7.2,math.sin(a)*7.2+1; hh=.7+.5*((i*7)%5)/5; cd.append((x,z,hh)); pr+=[('c',np.array([hh,.34,.34]),lin(0xF4E2B0),0,0,RZ(math.pi/2)[:3,:3],np.array([x,hh/2,z])),('e',np.array([.2,.5,.2]),lin(0xFFB04A),1,0,np.eye(3),np.array([x,hh+.28,z]))]
    pr+=rocks(26,3,(14,26),(1.6,5),0x4A4C54)+[q for i in range(6) for q in (pillar(15*math.cos(i*.62),15*math.sin(i*.62)+2,0x6A6258))]; Blob('sh',pr,MAT['set']).pose(np.eye(3)[None],np.zeros((1,3))); [lamp((x*.93,hh+.7,z*.93),0xFFA850,60,.2) for x,z,hh in cd[::2]]; g=lamp((0,1.0,0),0xFFC860,0,1.2); g2=lamp((0,6,-5),0xFFD890,150,1.5)
    Y=yant('w1',0xFF9A14,2.6,5.2,(0,.06,0)); Y2=yant('w10',0xFF9414,2.4,5.4,(0,6,3.2),False,180); em=Puffs(110,puffmat('em',0xFFC040,14,False)); B=Burst(3,150,1.4,3.4,(0,.2,0),(5,.1,5),(0,3.4,0),(.5,1.2,.5),(1,2.2),.05,.05,1); plant('round',scatter(12,3,(-50,50),(18,60)),4)
    def go(t):
        h.pose(d.at(t*24,np.zeros(3)),d.B); on=ez(pt(t,1.0,2.0)); up=ez(pt(t,2.2,3.2)); h.face('Face',Worried=0); g.data.energy=700*on+1500*up; g.location=(0,0,1+2*up); Y(on,5.2,(0,.06,0),t*.35); Y2(up,2+4.6*up,(0,h.chest[1]+.8,3.2)); em.set(B.at(t)); an=path(t,[(0,(2.4,)),(2.2,(.9,)),(4.4,(.05,))])[0]; r=path(t,[(0,(9.5,)),(2.2,(11,)),(4.4,(14.5,))])[0]; cam((math.sin(an)*r,path(t,[(0,(2.0,)),(2.2,(5.5,)),(4.4,(3.4,))])[0],-math.cos(an)*r),(0,path(t,[(0,(2.6,)),(2.2,(3.2,)),(4.4,(6.4,))])[0],0),54,0,None)
    return go
def pillar(x,z,c): return [('b',np.array([2.6,1,2.6]),lin(c)*.8,0,0,np.eye(3),np.array([x,.5,z])),('b',np.array([1.7,9+(x*3)%4,1.7]),lin(c),0,0,np.eye(3),np.array([x,4.5,z])),('b',np.array([2.2,.6,2.2]),lin(c)*1.1,0,0,np.eye(3),np.array([x,7,z]))]
@shot('09',3.2)
def _(h):
    d=Dump('s9'); h.wear(False); sky(0x27406E,0xE88A5A,(-.6,.22,-.9),0xFF9A5A,4,.8,.65,0xE8A088); fog(0xA87C80,.0045); war_ground(); grass(30000,(-26,26,-60,14)); hills(); plant('palm',scatter(20,1,(-120,120),(-170,-70)),1); T=tiger(); em=Puffs(120,puffmat('em',0xFF8A30,14,False)); du=Puffs(60,puffmat('du',0xD89A70,.7)); Y=yant('d6',0xFF6A10,5,4.5,(0,7,2),False,180); L=lamp((0,6,0),0xFF9040,0,2)
    pos=lambda t:(lambda u:np.array([1.2*math.sin(u*2),.2+6.2*math.sin(math.pi*min(1,u*1.55))*(u<.65),4-60*u]))((t-.55)/2.45 if t>.55 else 0); E=Burst(4,20,.3,.6,(0,6,2),(3,3,.2),(0,1,0),(3,3,3),(.4,1),.09,.03,1); D=Burst(5,70,1.5,1.8,(0,1,-26),(12,.5,12),(0,3,-4),(4,2,4),(.7,1.6),1,4,.6)
    def go(t):
        s=h.pose(d.at(t*24,np.zeros(3)),d.B); d.at(t*24,s); h.face('Face',Worried=0); a=ez(pt(t,.1,.45))*(1-ez(pt(t,.8,1.2))); Y(a,3+4*pt(t,.1,1.1),(0,6.4,3.4)); on=t>.55; p=pos(t); dv=pos(t+.04)-p; W=TR(*p)@RY(-math.atan2(dv[0],-dv[2]) if on else 0)@RX(math.atan2(dv[1],max(.1,-dv[2]))*.6)@SC(1.9*ez(pt(t,.5,.8))+.001); T.at(W,gallop(t*15,.75),on); L.location=tuple(C@(p+[0,4,0])); L.data.energy=5000 if on else 2500*a
        tl=[(pos(t-.02*i)+[math.sin(i*5.1)*1.4,2.4+math.cos(i*3.3)*1.6,2+i*.3],.16+.05*(i%3),max(0,1-i/34),0) for i in range(34)] if on else []; em.set(E.at(t)+tl); du.set(D.at(t))
        q=pos(t)+[0,3.4,0]; cam(path(t,[(0,(-3.4,2.4,11)),(.8,(-6.5,2.2,10.5)),(1.35,(9,3.4,-4)),(1.9,(17,3.4,-34)),(2.6,(8,3.0,-68)),(3.2,(4.5,2.8,-86))])+shake(t,.12*(t>1.5)),mix((0,5.6,0),q,ez(pt(t,.5,1.0))),60,2,None)
    return go
def bossshot(n,k,pos,setup,dump='s10',dy=None):
    def f(h):
        d=Dump(dump); h.wear(False); setup(h); b=Boss(n,k,pos,180); du=Puffs(80,puffmat('du',DUST[n],1.)); sp=Puffs(70,puffmat('sp',SPK[n],15,False)); hx=np.array(pos)+[-1.4*k,0,3.2*k]; D=Burst(2,56,1.1,.06,hx+[0,1,0],(2,.3,2),(0,4,0),(12,3,12),(.7,1.5),1.2,5,.8,0,2.2); K=Burst(3,60,1.1,.06,hx+[0,.6,0],(1.5,.2,1.5),(0,13,0),(11,6,11),(.5,1.1),.16,.1,1,-28)
        def go(t):
            s=h.pose(d.at(t*24,np.zeros(3)),d.B); d.at(t*24,s); h.face('Face',Worried=0); b.at(t,(dy(t) if dy else 0)); q=math.exp(-(t-1.1)*4.5) if t>1.1 else 0; CAM[n](t,q); du.set(D.at(t)); sp.set(K.at(t))
        return go
    return f
DUST=dict(v1=0xD8A070,s3=0x3E8A80,y1=0x4E8A70); SPK=dict(v1=0xFFC040,s3=0x50FFD0,y1=0x50FFB0)
def camp_(h):
    sky(0x30508C,0xFF9A5A,(-.7,.28,.6),0xFFA868,5,.9,.6,0xFFC098); fog(0xE09468,.005); war_ground(); pr=[]; [pr.extend(torch(x,z)) for x,z in ((-13,-14),(13,-14),(-17,-2),(17,-2))]
    for i in range(40): a=math.pi*(1.02+.96*i/39); x,z=34*math.cos(a),34*math.sin(a)-4; hh=9+(i*37%7)*.4; pr+=[('c',np.array([hh,1.9,1.9]),lin(0x6E4A2C)*(.8+.05*(i%5)),0,0,RZ(math.pi/2)[:3,:3],np.array([x,hh/2,z]))]
    for x in (-24,24): pr+=[('b',np.array([.5,17,.5]),lin(0x4A3020),0,0,np.eye(3),np.array([x,8.5,-22])),('b',np.array([.2,6,4.4]),lin(0xB02420),0,0,RY(1.2)[:3,:3],np.array([x+2,13.5,-22]))]
    Blob('camp',pr,MAT['set']).pose(np.eye(3)[None],np.zeros((1,3))); [lamp((x,7.6,z),0xFF9038,900,.5) for x,z in ((-13,-13),(13,-13))]; grass(12000,(-26,26,-30,12),h=(.3,.8)); hills()
def crypt_(h):
    sky(0x08161E,0x12343A,(.5,.6,.7),0x70D8E0,.5,.5,.6,0x1C4A50,.5); fog(0x0E2E34,.02); ground(groundmat('cr',0x2C3234,0x424A4A,0x1E2A28,.12,.8)); pr=rocks(30,5,(24,40),(3,9),0x3A4448)
    for i in range(8): x,z=(-1)**i*(11+(i//2)*1.5),-22+(i//2)*8; pr+=pillar(x,z,0x4E5A5A)+[('e',np.array([1,2.2,1]),lin(0x48F0C8),1,0,np.eye(3),np.array([x*.8,2.0,z+2])),('b',np.array([2.0,1,2.0]),lin(0x2A3030),0,0,np.eye(3),np.array([x*.8,.5,z+2]))]
    Blob('cr',pr,MAT['set']).pose(np.eye(3)[None],np.zeros((1,3))); [lamp((x,4,z),0x40F0D0,1500,.8) for x,z in ((-9,-18),(9,-18),(-10,-4),(10,-4))]; lamp((0,9,8),0x90B8FF,1400,3); lamp((0,4,-24),0x30FFC0,3500,2)
def cave_(h):
    sky(0x061410,0x0C2A22,(.4,.8,.7),0x80E8C0,.4,.5,.2,0x0C2A22,.2); fog(0x0E2A24,.013); ground(groundmat('cv',0x2A3430,0x44504A,0x1A2A24,.09,.9)); pr=rocks(70,7,(32,46),(8,17),0x37433F)+rocks(40,8,(30,42),(6,12),0x323E3A,18); r=random.Random(3)
    for i in range(24): a=r.uniform(3.3,6.1); x,z=26*math.cos(a),24*math.sin(a); q=RZ(r.uniform(-.5,.5))@RX(r.uniform(-.4,.4)); s=r.uniform(1.5,4.5); pr+=[('b',np.array([s*.35,s,s*.35]),lin(0x3CF0B0),.35,0,q[:3,:3]@RY(.78)[:3,:3],np.array([x,s*.4,z]))]
    Blob('cv',pr,MAT['set']).pose(np.eye(3)[None],np.zeros((1,3))); [lamp(p,0x40FFB0,e,1.5) for p,e in (((-18,5,-16),4200),((18,5,-18),4200),((0,22,-26),6000))]; lamp((8,16,14),0xFFD8A8,6500,4)
CAM=dict(v1=lambda t,q:cam(path(t,[(0,(3.4,1.6,10)),(1.0,(2.6,1.5,9)),(2.4,(2.2,2.2,8.4))])+shake(t,.03+.6*q),(-.3,9.4,-9),62,-4,None),
 s3=lambda t,q:cam(path(t,[(0,(-3.6,2.0,9.4)),(2.4,(-2.2,1.6,8.0))])+shake(t,.03+.5*q),(.2,7.6,-9),60,4,None),
 y1=lambda t,q:cam(path(t,[(0,(6.5,2.4,14)),(1.1,(5,1.6,12)),(2.4,(3.4,3,11.6))])+shake(t,.03+.8*q),path(t,[(0,(0,10,-10)),(2.4,(0,9.4,-10))]),64,-3,None))
S['10']=(bossshot('v1',2.0,(0,0,-13),camp_),2.1,0); S['11']=(bossshot('s3',1.75,(0,.6,-12),crypt_,'s10',lambda t:.5*math.sin(t*3)),2.0,0); S['12']=(bossshot('y1',2.5,(0,0,-19),cave_,'s11'),2.4,0)
@shot('13',3.6)
def _(h):
    d=Dump('s12'); h.wear(False); sky(0x3F8CD8,0xFFE0AC,(.75,.5,-.6),0xFFDDA8,5.5,1.15,.6); fog(0xF6DDB0,.0032); ground(groundmat('rice',0x86A03A,0xA8B048,0x6E8A34,.03,.3)); road=rawmesh('road',[(-4.6,-60,.03),(4.6,-60,.03),(4.6,260,.03),(-4.6,260,.03)],[[0,1,2,3]],mat=groundmat('rd',0xA87C4C,0xC09460,0x8E6A3E,.1,.5)); grass(90000,(-46,46,-150,20),h=(.6,1.7),cols=(0x7FA034,0xA8BC48,0xD0C458),skip=lambda x,z:np.abs(x)<4.9+.5*np.sin(z)); hills(5,(420,700)); plant('palm',[(s*(9+(i*7)%9),-i*11+8) for i in range(17) for s in (-1,1)],3,(.8,1.15)); plant('round',scatter(30,5,(-150,150),(-260,-20),lambda x,z:abs(x)<34),4)
    chedi((26,-210),1.6); chedi((44,-196),.9); du=Puffs(60,puffmat('du',0xE8C898,1.))
    def go(t):
        s=h.pose(d.at(t*24,np.zeros(3)),d.B); d.at(t*24,s); h.face('Face',Worried=0); z=-34*t; r=np.random.default_rng(1); L=[]
        for i in range(60): a=r.uniform(0,1); tt=t-a*1.1; L.append((np.array([r.uniform(-7,7),.4+a*2,-34*tt+r.uniform(2,8)]),.6+2.6*a,.42*(1-a),i))
        du.set(L); cam(path(t,[(0,(8.5,2.0,-15)),(1.4,(9.5,3.6,-9.5)),(2.4,(10,6.4,-7)),(3.6,(9,10.5,-9))])+[0,0,z]+shake(t,.05),path(t,[(0,(0,6.4,0)),(2.0,(0,7.2,0)),(3.6,(0,8.4,0))])+[0,0,z],58,-3,None)
    return go
def chedi(o,k):
    pr=[]; w=lin(0xF2E6D0); g=lin(0xE0A63C); add=lambda y,hh,r,c:pr.append(('c',np.array([hh,2*r,2*r])*k,c,0,0,RZ(math.pi/2)[:3,:3],np.array([o[0],(y+hh/2)*k,o[1]])))
    for i in range(4): add(i*2,2.02,17-i*2.2,w*(.95+.03*(i%2)))
    for i in range(9): u=i/8; add(8+i*1.5,1.52,9.2*math.sqrt(max(.12,1-.72*u*u)),w)
    pr.append(('b',np.array([8,3,8])*k,w,0,0,np.eye(3),np.array([o[0],23*k,o[1]]))); [add(24.5+i*1.3,1.1,4.2*(1-i/15)+.3,w if i<9 else g) for i in range(14)]; add(42.6,7,.35,g); Blob('chedi',pr,MAT['set']).pose(np.eye(3)[None],np.zeros((1,3)))
@shot('14',3.0)
def _(h):
    d=Dump('s13'); h.wear(False); sky(0x34609C,0xFFAE68,(.6,.3,-.9),0xFFB878,6,1.,.6,0xFFD0A8); fog(0xF0A870,.0055); war_ground(); grass(40000,(-40,40,-90,20)); hills(); du=Puffs(90,puffmat('du',0xE8B080,1.)); B=Burst(3,150,-1,4.4,(0,1,-24),(40,1,34),(0,2.5,0),(3,1.5,4),(1.,2.),1.6,6,.5)
    def go(t):
        s=h.pose(d.at(t*24,np.zeros(3)),d.B); d.at(t*24,s); h.face('Face',Worried=0); z=-20*t; du.set(B.at(t)); cam(path(t,[(0,(17,5,-30)),(1.2,(15.5,12,-23)),(3.0,(12.5,19.5,-17))])+[0,0,z]+shake(t,.12),path(t,[(0,(-1,11,0)),(3.0,(-1.5,14.5,1))])+[0,0,z],56,-4,None)
    return go
@shot('15',4.8)
def _(h):
    d=Dump('s14'); h.wear(False); sky(0x2E4C80,0xFF9850,(-.75,.26,-.5),0xFFA860,6.5,1.3,.7,0xFFC090); fog(0xDCA480,.0042); war_ground(); grass(24000,(-44,44,-40,40),h=(.3,.9)); hills(); tr=Trail(0xFFE0A0,10); du=Puffs(110,puffmat('du',0xE0A070,.95)); sp=Puffs(110,puffmat('sp',0xFFD070,18,False)); D=Burst(2,70,1.0,1.4,(0,1,0),(9,1,9),(0,3,0),(5,2,5),(1.2,2.4),1.6,6,.65,0,.8); K=Burst(3,120,1.18,.10,(.8,13.4,0),(.3,.5,.3),(0,1.5,0),(5,4,5),(.6,1.4),.12,.04,1,-5,.6); A=Burst(6,60,0,4.8,(0,1,0),(40,1,40),(0,2,0),(2,1,2),(1.2,2),1.6,5,.4)
    def go(t):
        sword_trail(d,h,tr,t,((1.0,1.9),(2.6,3.2))); s=h.pose(d.at(t*24,np.zeros(3)),d.B); d.at(t*24,s); h.face('Face',Worried=0); q=math.exp(-(t-1.18)*3) if t>1.18 else 0; du.set(D.at(t)+A.at(t)); sp.set(K.at(t))
        sh=shake(t,.05+.35*q)
        if t<1.6: cam(path(t,[(0,(62,13,10)),(1.0,(50,13,3)),(1.6,(45,13,0))])+sh,path(t,[(0,(0,12,2)),(1.6,(0,12.5,0))]),58,-2,None)
        elif t<3.0: cam(path(t,[(1.6,(8.2,18.6,1.5)),(3.0,(6.2,19.4,3.4))])+sh*.6,path(t,[(1.6,(0,16.6,13)),(3.0,(-.4,16.8,13))]),50,4,None)
        else: cam(path(t,[(3.0,(30,19,34)),(4.8,(36,17,30))])+sh,path(t,[(3.0,(0,12.5,2)),(4.8,(0,12,0))]),56,-3,None)
    return go
@shot('16',4.2)
def _(h):
    d=Dump('s15'); h.wear(False); sky(0x1E3468,0xFF8848,(0,.16,1),0xFFA050,3.2,1.0,.65,0xFFB080,2.2); fog(0xE8804C,.0065); war_ground(); hl=[('b',np.array([15-i*2.6,.8,12-i*2]),lin((0x8A4A30,0x9A5636)[i%2]),0,0,np.eye(3),np.array([0,.4+i*.8,0])) for i in range(4)]; Blob('hl',hl,MAT['set']).pose(np.eye(3)[None],np.zeros((1,3))); lamp((-7,8,-12),0xFFC890,3800,2.5); lamp((9,5,-9),0x90A8FF,900,3); hills(); plant('palm',scatter(16,3,(-90,90),(70,140)),2)
    ymesh(); W=Rig([('wing_garuda',np.eye(4),'R'),('wing_garuda',MX,'L')],1.6); em=Puffs(120,puffmat('em',0xFFB040,14,False)); B=Burst(3,170,.6,3.8,(0,3,2),(8,3,2),(0,3,0),(1.5,1.4,1),(1,2.2),.05,.06,1); L=lamp((0,8,2),0xFFB050,0,2); Y=yant('w10',0xFF9A20,2.2,7,(0,10,6),False,180)
    def go(t):
        s=h.pose(d.at(t*24,np.zeros(3)),d.B); d.at(t*24,s); h.face('Face',Worried=0); o=ez(pt(t,.85,1.5)); f=.95*(1-o)+.30*o+.07*math.sin(t*2.4); c=h.chest; base=TR(c[0],c[1]+.2,c[2]+.75)@SC(.02+.80*o); W.at(base,lambda k:RZ(f)@TR(.5,0,0),o>.02); L.data.energy=3000*o; Y(.5*o,8,(0,9.5,7),t*.1); em.set(B.at(t)); cam(path(t,[(0,(1.6,7.2,-6.2)),(1.0,(1.2,6.4,-8)),(2.2,(.4,5.2,-16)),(4.2,(0,5.0,-20))])+shake(t,.02),path(t,[(0,(0,8.2,0)),(1.0,(0,8.2,0)),(2.2,(0,9.4,0)),(4.2,(0,10.4,0))]),52,0,None)
    return go
@shot('17',6.0)
def _(h):
    d=Dump('s16'); h.wear(False); sky(0x162450,0xF08A5C,(.12,.1,1),0xFF9A5C,2.6,.95,.6,0xE88870,1.6,True); fog(0xC87860,.0042); ground(groundmat('dirt',0x4E5A30,0x64683A,0x7A5C3C,.03,.5),y=-.04); grass(26000,(-30,30,-66,-20),skip=lambda x,z:np.abs(x)<8,h=(.5,1.5)); hills(5); plant('palm',scatter(22,7,(-110,110),(-46,34),lambda x,z:abs(x)<24),2); plant('round',scatter(18,8,(-130,130),(-50,34),lambda x,z:abs(x)<32),3); em=Puffs(70,puffmat('em',0xFFC060,10,False)); B=Burst(3,110,-2,8,(0,3,-52),(14,3,12),(.4,.9,0),(.4,.5,.4),(2,4),.05,.05,1); [lamp((x,3,-30),0xFFA050,800,.8) for x in (-12,14)]; lamp((-8,9,-64),0xFFC0A0,1500,4)
    def go(t):
        s=h.pose(d.at(1,np.zeros(3)),d.B); d.at(1,s); h.face('Face_Neutral'); em.set(B.at(t)); cam(path(t,[(0,(-1,4.2,-63)),(6,(-1.6,6.4,-70))]),path(t,[(0,(0,14,0)),(6,(0,21,0))]),58,0,None)
    return go
if __name__=='__main__':
    n,mode=sys.argv[1],sys.argv[2]; f,dur,t0=S[n]; full=mode=='full'; h=init(*(tuple(map(int,os.environ.get('RES','720,1280,4').split(','))) if full else (360,640,6))); h.wear(); 
    cy=bpy.context.scene.cycles; cy.denoising_quality='BALANCED' if full else 'FAST'; cy.denoising_prefilter='FAST'
    if 'GPU' in os.environ: cy.device='GPU'; cy.denoising_use_gpu=True; cy.denoising_prefilter='ACCURATE'
    go=f(h); N=int(round(dur*24)); out=f"{P}/pr/{'fr' if full else 'pv'}/{n}"; os.makedirs(out,exist_ok=True); t1=time.time(); bpy.context.scene.render.image_settings.file_format='JPEG'; bpy.context.scene.render.image_settings.quality=96
    if full:
        bpy.context.scene.render.use_persistent_data=False
        for i in range(N):
            p=f'{out}/{i:04d}.jpg'
            if os.path.exists(p): continue
            cy.seed=i; go(i/24); render(p)
    else:
        ts=[float(x) for x in sys.argv[3].split(',')] if len(sys.argv)>3 else [dur*u for u in (.03,.34,.66,.97)]
        for i,t in enumerate(ts): go(t); render(f'{out}/{i}.jpg')
    print('##',n,N,'avg',round((time.time()-t1)/max(1,N if full else 4),2),flush=True)
