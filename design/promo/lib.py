import bpy, os, sys, math, json, random, numpy as np
from mathutils import Matrix, Vector
P=os.environ['P']; REPO=os.environ.get('REPO','/home/user/AyutthayaDekThum')
C=np.array([[1,0,0],[0,0,-1],[0,1,0]],float)            # studs (y up, -z หน้า) -> Blender
R180=np.diag([-1.,-1.,1.])
def lin(h):
    c=np.array([(h>>16)&255,(h>>8)&255,h&255])/255. if not isinstance(h,str) else np.array([int(h[i:i+2],16) for i in (0,2,4)])/255.
    return np.where(c<=.04045,c/12.92,((c+.055)/1.055)**2.4)
# ---------- ทรงพื้นฐาน: จุด = ทิศ*ครึ่งขนาด - เยื้อง*มุมมน ----------
def _box():
    V=[];O=[]; idx={}
    for sx in (-1,1):
        for sy in (-1,1):
            for sz in (-1,1):
                for a in range(3): idx[sx,sy,sz,a]=len(V); V.append((sx,sy,sz)); o=[sx,sy,sz]; o[a]=0; O.append(o)
    F=[]; S=(-1,1)
    for a in range(3):
        b,c=(a+1)%3,(a+2)%3
        for s in S:
            q=[]
            for (u,v) in ((-1,-1),(1,-1),(1,1),(-1,1)): t=[0,0,0]; t[a]=s;t[b]=u;t[c]=v; q.append(idx[(*t,a)])
            F.append(q if s>0 else q[::-1])
    for a in range(3):   # ขอบมน
        b,c=(a+1)%3,(a+2)%3
        for u in S:
            for v in S:
                def k(w,ax): t=[0,0,0]; t[a]=w;t[b]=u;t[c]=v; return idx[(*t,ax)]
                q=[k(-1,b),k(1,b),k(1,c),k(-1,c)]; F.append(q if u*v<0 else q[::-1])
    for sx in S:
        for sy in S:
            for sz in S: q=[idx[sx,sy,sz,0],idx[sx,sy,sz,1],idx[sx,sy,sz,2]]; F.append(q if sx*sy*sz>0 else q[::-1])
    return np.array(V,float),np.array(O,float),F
def _cyl(n=20):   # แกน X ขอบมน
    V=[];O=[];F=[]
    for s in (-1,1):
        for r in (0,1):
            for i in range(n): a=2*math.pi*i/n; V.append((s,math.cos(a),math.sin(a))); O.append((0,math.cos(a),math.sin(a)) if r==0 else (s,0,0))
    R=lambda s,r,i:(0 if s<0 else 2*n)+r*n+i%n
    for i in range(n):
        F.append([R(-1,1,i),R(-1,1,i+1),R(1,1,i+1),R(1,1,i)][::-1]); F.append([R(1,1,i),R(1,1,i+1),R(1,0,i+1),R(1,0,i)][::-1]); F.append([R(-1,0,i),R(-1,0,i+1),R(-1,1,i+1),R(-1,1,i)][::-1])
    F.append([R(1,0,i) for i in range(n)]); F.append([R(-1,0,i) for i in range(n)][::-1]); return np.array(V,float),np.array(O,float),F
def _sph(n=16,m=10):
    V=[(0,1,0)];F=[]
    for j in range(1,m):
        for i in range(n): a,b=math.pi*j/m,2*math.pi*i/n; V.append((math.sin(a)*math.cos(b),math.cos(a),math.sin(a)*math.sin(b)))
    V.append((0,-1,0)); k=lambda j,i:1+(j-1)*n+i%n
    for i in range(n):
        F.append([0,k(1,i+1),k(1,i)]); F.append([len(V)-1,k(m-1,i),k(m-1,i+1)])
        for j in range(1,m-1): F.append([k(j,i),k(j,i+1),k(j+1,i+1),k(j+1,i)])
    V=np.array(V,float); return V,V*0,F
def _wedge():
    V=[(-1,-1,-1),(1,-1,-1),(1,-1,1),(-1,-1,1),(-1,1,1),(1,1,1)]; return np.array(V,float),np.zeros((6,3)),[[0,1,2,3],[3,2,5,4],[0,4,5,1],[0,3,4],[1,5,2]]
def _corner(): V=[(-1,-1,-1),(1,-1,-1),(-1,-1,1),(1,-1,1),(1,1,-1)]; return np.array(V,float),np.zeros((5,3)),[[0,1,3,2],[0,4,1],[1,4,3],[0,2,4],[2,3,4]]
T={'b':_box(),'c':_cyl(),'e':_sph(),'w':_wedge(),'k':_corner()}; T['h']=T['H']=T['e']
class Blob:
    """กองชิ้นส่วนรวมเป็นเมชเดียว ขยับเป็นกลุ่ม"""
    def __init__(s,name,parts,mat=None,static=False,collection=None):   # parts: (kind,size,col lin,neon,group,R,p)
        s.name=name; V=[];L=[];Fv=[];Fl=[];Cc=[];Nn=[];Gg=[];Sm=[]; base=0; s.held=[]
        by={}
        for q in parts: by.setdefault(q[0],[]).append(q)
        for k,qs in by.items():
            tv,to,tf=T[k]; n=len(qs); S=np.array([q[1] for q in qs]); r=np.minimum(.09,S.min(1)*.18); r[S.min(1)<.02]=0
            v=tv[None]*S[:,None]/2-to[None]*r[:,None,None]; R=np.array([q[5] for q in qs]); p=np.array([q[6] for q in qs]); w=np.einsum('nij,nvj->nvi',R,v)+p[:,None]
            V.append(w.reshape(-1,3)); L.append(v.reshape(-1,3)+np.repeat(np.array([[(i*7.3)%50,(i*3.1)%50,(i*5.7)%50] for i in range(n)]),len(tv),0))
            Cc.append(np.repeat(np.array([q[2] for q in qs]),len(tv),0)); Nn.append(np.repeat([float(q[3]) for q in qs],len(tv))); Gg.append(np.repeat([q[4] for q in qs],len(tv)))
            lens=np.array([len(f) for f in tf]); flat=np.concatenate([np.array(f) for f in tf]); Fv.append((flat[None]+base+np.arange(n)[:,None]*len(tv)).ravel()); Fl.append(np.tile(lens,n)); Sm.append(np.full(len(tf)*n,k in 'ech' or k=='H')); base+=n*len(tv)
        s.V=np.concatenate(V); s.G=np.concatenate(Gg).astype(int); fv=np.concatenate(Fv); fl=np.concatenate(Fl); m=bpy.data.meshes.new(name); s.me=m
        m.vertices.add(len(s.V)); m.loops.add(len(fv)); m.polygons.add(len(fl)); m.loops.foreach_set('vertex_index',fv.astype('i4')); m.polygons.foreach_set('loop_start',np.r_[0,np.cumsum(fl)[:-1]].astype('i4')); m.polygons.foreach_set('use_smooth',np.concatenate(Sm)); m.vertices.foreach_set('co',(s.V@C.T).astype('f4').ravel()); m.update(calc_edges=True)
        a=m.color_attributes.new('c','FLOAT_COLOR','POINT'); a.data.foreach_set('color',np.c_[np.concatenate(Cc),np.concatenate(Nn)].astype('f4').ravel())
        a=m.attributes.new('lp','FLOAT_VECTOR','POINT'); a.data.foreach_set('vector',np.concatenate(L).astype('f4').ravel())
        m.materials.append(mat or MAT['part']); s.ob=bpy.data.objects.new(name,m); (collection or bpy.context.scene.collection).objects.link(s.ob)
    def pose(s,gr,gp,shift=None):   # gr[g]=R, gp[g]=p
        w=np.einsum('vij,vj->vi',gr[s.G],s.V)+gp[s.G]
        if shift is not None: w+=shift[s.G]
        s.me.vertices.foreach_set('co',(w@C.T).astype('f4').ravel()); s.me.update()
def rig12(a): a=np.array(a); return a[3:].reshape(3,3),a[:3]
class Dump:
    def __init__(s,sid):
        P_=[];s.F=[];s.H=[]; s.held=set()
        for l in open(f'{P}/pr/d/{sid}.txt'):
            if l[:2]=='P|': a=l.strip().split('|'); R,p=rig12([float(x) for x in a[7].split(',')]); g=int(a[1]); P_.append((a[2],np.array([float(x) for x in a[3].split(',')]),lin(a[4]),int(a[5]),g,R,p)); s.held|={g} if a[6]=='1' else set(); s.held_all=s.held
            elif l[:2]=='F|':
                a=l.strip().split('|'); s.H.append(np.array([[float(x) for x in q.split(',')] for q in a[2].split(';')])); d={}
                for q in a[3].split(' '):
                    if q: i,v=q.split(':'); d[int(i)]=np.array(v.split(','),float)
                s.F.append(d)
            elif l[:2]=='B|': s.B={q.split('=')[0]:np.array([float(x) for x in q.split('=')[1].split(',')]) for q in l.strip()[2:].split(';')}
        s.n=max(p[4] for p in P_)+1; n=len(s.F); A=np.full((n,s.n,12),np.nan)
        for i,d in enumerate(s.F):
            for g,v in d.items(): A[i,g]=v
        bad=np.isnan(A[:,:,0]); A[bad]=[0,-900,0,1e-3,0,0,0,1e-3,0,0,0,1e-3]; s.A=A; st=np.ptp(A,axis=0).max(1)<1e-4
        mv=[p for p in P_ if not st[p[4]]]; fx=[p for p in P_ if st[p[4]]]; s.mv=Blob(sid+'mv',mv) if mv else None
        if fx: s.fx=Blob(sid+'fx',fx,MAT['set']); s.fx.pose(A[0,:,3:].reshape(-1,3,3),A[0,:,:3])
    def at(s,f,shift):   # f ทศนิยมได้
        i=int(max(0,min(len(s.F)-1,f))); j=min(i+1,len(s.F)-1); u=f-i; a=s.A[i]*(1-u)+s.A[j]*u; jump=np.abs(s.A[i][:,1]-s.A[j][:,1])>100; a[jump]=s.A[i][jump]
        if s.mv: sh=np.zeros((s.n,3)); [sh.__setitem__(g,shift) for g in s.held]; s.mv.pose(a[:,3:].reshape(-1,3,3),a[:,:3],sh)
        return s.H[i]*(1-u)+s.H[j]*u
# ---------- ตัวเอก (โมเดลของเจ้าของ) ----------
BONES="LowerTorso UpperTorso Head LeftUpperArm LeftLowerArm LeftHand RightUpperArm RightLowerArm RightHand LeftUpperLeg LeftLowerLeg LeftFoot RightUpperLeg RightLowerLeg RightFoot".split()
def rotto(a,b): return np.array(Vector(a).rotation_difference(Vector(b)).to_matrix())
class Hero:
    def __init__(s):
        s.rig=bpy.data.objects['Rig_R15']; s.rig.data.pose_position='POSE'; s.rest={b.name:np.array(b.matrix_local) for b in s.rig.data.bones}; s.par={b.name:b.parent.name if b.parent else None for b in s.rig.data.bones}; s.s=3.
        s.fix={}
        for b in s.rig.data.bones:
            d=np.array(b.tail_local-b.head_local); s.fix[b.name]=rotto(d,(0,0,-1)) if any(k in b.name for k in ('Arm','Leg','Hand')) else np.eye(3)
        for k in ('LeftHand','RightHand'): s.fix[k]=s.fix[k.replace('Hand','LowerArm')]
        s.faces={k:bpy.data.objects[k] for k in ('Face','Face_Frightened','Face_Neutral','Face_Worried')}; s.obs=[o for o in bpy.data.objects if o.parent==s.rig and o.name!='HumanoidRootPart']
        for pb in s.rig.pose.bones: pb.rotation_mode='QUATERNION'
    def face(s,n,**k):
        for a,o in s.faces.items(): o.hide_render=a!=n
        sk=s.faces['Face'].data.shape_keys
        for b in sk.key_blocks[1:]: b.value=k.get(b.name,0)
    def wear(s,bag=True,jacket=True): bpy.data.objects['Backpack'].hide_render=not bag; bpy.data.objects['Jacket'].hide_render=not jacket
    def show(s,on=True):
        for o in s.obs: o.hide_render=not on
    def pose(s,H,B):
        g={n:rig12(H[i]) for i,n in enumerate(BONES)}; hip=sum(g[q+'UpperLeg'][1]+g[q+'UpperLeg'][0]@np.array([0,B[q+'UpperLeg'][1]/2,0]) for q in ('Left','Right'))/2
        M={}; W={n:C@g[n][0]@C.T@R180@s.fix[n]@s.rest[n][:3,:3] for n in BONES}; W['HumanoidRootPart']=W['LowerTorso']; k=s.s
        up=C@g['LowerTorso'][0]@np.array([0,1.,0]); loc={'LowerTorso':(C@hip)/k+up*.06}; loc['HumanoidRootPart']=loc['LowerTorso']-up*.12
        for n in ['HumanoidRootPart']+BONES:
            p=s.par[n]
            if n not in loc: loc[n]=(M[p]@np.linalg.inv(s.rest[p])@s.rest[n])[:3,3]
            m=np.eye(4); m[:3,:3]=W[n]; m[:3,3]=loc[n]; M[n]=m
            base=np.linalg.inv(M[p]@np.linalg.inv(s.rest[p])@s.rest[n])@m if p else np.linalg.inv(s.rest[n])@m; s.rig.pose.bones[n].matrix_basis=Matrix(base)
        s.rig.scale=(k,)*3; palm=(M['RightHand']@np.array([0,.10,0,1]))[:3]*k; s.palm=C.T@palm; s.head=C.T@((M['Head']@np.array([0,.2,0,1]))[:3]*k); s.chest=C.T@((M['UpperTorso']@np.array([0,.3,0,1]))[:3]*k); s.M=M
        return s.palm-g['RightHand'][1]
# ---------- วัสดุ ----------
MAT={}
def fogwrap(nt,shader,out):
    g=nt.nodes.new('ShaderNodeGroup'); g.node_tree=FOG; nt.links.new(shader,g.inputs[0]); nt.links.new(g.outputs[0],out.inputs['Surface'])
def mkfog():
    global FOG; FOG=bpy.data.node_groups.new('fog','ShaderNodeTree'); FOG.interface.new_socket('S',in_out='INPUT',socket_type='NodeSocketShader'); FOG.interface.new_socket('S',in_out='OUTPUT',socket_type='NodeSocketShader'); n=FOG.nodes; l=FOG.links; i=n.new('NodeGroupInput'); o=n.new('NodeGroupOutput')
    cd=n.new('ShaderNodeCameraData'); m=n.new('ShaderNodeMath'); m.operation='MULTIPLY'; m.inputs[1].default_value=-.004; m.name='den'; e=n.new('ShaderNodeMath'); e.operation='EXPONENT'; s=n.new('ShaderNodeMath'); s.operation='SUBTRACT'; s.inputs[0].default_value=1; lp=n.new('ShaderNodeLightPath'); k=n.new('ShaderNodeMath'); k.operation='MULTIPLY'; em=n.new('ShaderNodeEmission'); em.name='col'; mx=n.new('ShaderNodeMixShader')
    l.new(cd.outputs['View Distance'],m.inputs[0]); l.new(m.outputs[0],e.inputs[0]); l.new(e.outputs[0],s.inputs[1]); l.new(s.outputs[0],k.inputs[0]); l.new(lp.outputs['Is Camera Ray'],k.inputs[1]); l.new(k.outputs[0],mx.inputs[0]); l.new(i.outputs[0],mx.inputs[1]); l.new(em.outputs[0],mx.inputs[2]); l.new(mx.outputs[0],o.inputs[0])
def fog(col,den,k=1.): FOG.nodes['col'].inputs[0].default_value=(*lin(col),1); FOG.nodes['col'].inputs[1].default_value=k; FOG.nodes['den'].inputs[1].default_value=-den
def partmat(name,rough=.62,bump=.12,scale=3.,var=.16,neon=6.):
    m=bpy.data.materials.new(name); m.use_nodes=True; nt=m.node_tree; n=nt.nodes; l=nt.links; b=n['Principled BSDF']; out=n['Material Output']
    a=n.new('ShaderNodeAttribute'); a.attribute_name='c'; lp=n.new('ShaderNodeAttribute'); lp.attribute_name='lp'; nz=n.new('ShaderNodeTexNoise'); nz.inputs['Scale'].default_value=scale; nz.inputs['Detail'].default_value=4; l.new(lp.outputs['Vector'],nz.inputs['Vector'])
    hs=n.new('ShaderNodeHueSaturation'); mr=n.new('ShaderNodeMapRange'); mr.inputs['To Min'].default_value=1-var; mr.inputs['To Max'].default_value=1+var; mr.inputs['From Min'].default_value=.3; mr.inputs['From Max'].default_value=.7; l.new(nz.outputs[0],mr.inputs[0]); l.new(mr.outputs[0],hs.inputs['Value']); l.new(a.outputs['Color'],hs.inputs['Color']); l.new(hs.outputs[0],b.inputs['Base Color'])
    b.inputs['Roughness'].default_value=rough; bp=n.new('ShaderNodeBump'); bp.inputs['Strength'].default_value=bump; bp.inputs['Distance'].default_value=.05; l.new(nz.outputs[0],bp.inputs['Height']); l.new(bp.outputs[0],b.inputs['Normal'])
    l.new(a.outputs['Color'],b.inputs['Emission Color']); mu=n.new('ShaderNodeMath'); mu.operation='MULTIPLY'; mu.inputs[1].default_value=neon; l.new(a.outputs['Alpha'],mu.inputs[0]); l.new(mu.outputs[0],b.inputs['Emission Strength'])
    fogwrap(nt,b.outputs[0],out); MAT[name]=m; return m
def glowmat(name,col,k=8,alpha=1.):
    m=bpy.data.materials.new(name); m.use_nodes=True; nt=m.node_tree; nt.nodes.remove(nt.nodes['Principled BSDF']); e=nt.nodes.new('ShaderNodeEmission'); e.inputs[0].default_value=(*lin(col),1); e.inputs[1].default_value=k; o=nt.nodes['Material Output']
    if alpha<1: t=nt.nodes.new('ShaderNodeBsdfTransparent'); x=nt.nodes.new('ShaderNodeMixShader'); x.name='mix'; x.inputs[0].default_value=alpha; nt.links.new(t.outputs[0],x.inputs[1]); nt.links.new(e.outputs[0],x.inputs[2]); nt.links.new(x.outputs[0],o.inputs[0])
    else: nt.links.new(e.outputs[0],o.inputs[0])
    m.cycles.emission_sampling='NONE' if alpha<1 else 'AUTO'; MAT[name]=m; return m
def groundmat(name,c1,c2,c3,scale=.05,bump=.5):
    m=bpy.data.materials.new(name); m.use_nodes=True; nt=m.node_tree; n=nt.nodes; l=nt.links; b=n['Principled BSDF']; g=n.new('ShaderNodeNewGeometry'); a=n.new('ShaderNodeTexNoise'); a.inputs['Scale'].default_value=scale; a.inputs['Detail'].default_value=6; f=n.new('ShaderNodeTexNoise'); f.inputs['Scale'].default_value=1.6; f.inputs['Detail'].default_value=6
    [l.new(g.outputs['Position'],x.inputs['Vector']) for x in (a,f)]; r=n.new('ShaderNodeValToRGB'); r.color_ramp.elements[0].position=.36; r.color_ramp.elements[1].position=.62; r.color_ramp.elements[0].color=(*lin(c1),1); r.color_ramp.elements[1].color=(*lin(c2),1); l.new(a.outputs[0],r.inputs[0])
    x=n.new('ShaderNodeMix'); x.data_type='RGBA'; x.inputs[7].default_value=(*lin(c3),1); y=n.new('ShaderNodeMapRange'); y.inputs['From Min'].default_value=.45; y.inputs['From Max'].default_value=.75; y.inputs['To Max'].default_value=.7; l.new(f.outputs[0],y.inputs[0]); l.new(y.outputs[0],x.inputs[0]); l.new(r.outputs[0],x.inputs[6]); l.new(x.outputs[2],b.inputs['Base Color'])
    b.inputs['Roughness'].default_value=.95; b.inputs['Specular IOR Level'].default_value=.15; bp=n.new('ShaderNodeBump'); bp.inputs['Strength'].default_value=bump; bp.inputs['Distance'].default_value=.3; l.new(f.outputs[0],bp.inputs['Height']); l.new(bp.outputs[0],b.inputs['Normal']); fogwrap(nt,b.outputs[0],n['Material Output']); MAT[name]=m; return m
def leafmat(name,col,tr=.35,var=.25):
    m=bpy.data.materials.new(name); m.use_nodes=True; nt=m.node_tree; n=nt.nodes; l=nt.links; b=n['Principled BSDF']; a=n.new('ShaderNodeAttribute'); a.attribute_name='c'; l.new(a.outputs['Color'],b.inputs['Base Color']); b.inputs['Roughness'].default_value=.55; t=n.new('ShaderNodeBsdfTranslucent'); l.new(a.outputs['Color'],t.inputs[0]); x=n.new('ShaderNodeMixShader'); x.inputs[0].default_value=tr; l.new(b.outputs[0],x.inputs[1]); l.new(t.outputs[0],x.inputs[2]); fogwrap(nt,x.outputs[0],n['Material Output']); MAT[name]=m; return m
# ---------- ของในฉาก ----------
def rawmesh(name,V,F,col=None,mat=None,link=True):   # V เป็นพิกัด Blender
    m=bpy.data.meshes.new(name); F=np.asarray(F); m.vertices.add(len(V)); m.loops.add(F.size); m.polygons.add(len(F)); m.vertices.foreach_set('co',np.asarray(V,'f4').ravel()); m.loops.foreach_set('vertex_index',F.ravel().astype('i4')); m.polygons.foreach_set('loop_start',(np.arange(len(F))*F.shape[1]).astype('i4')); m.update(calc_edges=True)
    if col is not None: a=m.color_attributes.new('c','FLOAT_COLOR','POINT'); a.data.foreach_set('color',np.c_[col,np.zeros(len(col))].astype('f4').ravel())
    if mat: m.materials.append(mat)
    o=bpy.data.objects.new(name,m)
    if link: bpy.context.scene.collection.objects.link(o)
    return o
def ground(mat,size=1600,y=0,cx=0,cz=0): return rawmesh('ground',[(cx-size,-cz-size,y),(cx+size,-cz-size,y),(cx+size,-cz+size,y),(cx-size,-cz+size,y)],[[0,1,2,3]],mat=mat)
def grass(n,box,h=(.5,1.3),cols=(0x5E8A2E,0x8FB040,0xB7B24E),skip=None,seed=1,y=0,w=.09):   # box x0 x1 z0 z1
    r=np.random.default_rng(seed); x=r.uniform(box[0],box[1],n); z=r.uniform(box[2],box[3],n)
    if skip is not None: k=~skip(x,z); x,z=x[k],z[k]; n=len(x)
    a=r.uniform(0,6.28,n); H=r.uniform(*h,n); b=r.normal(0,.35,(n,2))*H[:,None]; dx,dy=np.cos(a)*w,np.sin(a)*w; X=np.c_[x,-z]; V=np.zeros((n,5,3)); V[:,0,:2]=X-np.c_[dx,dy]; V[:,1,:2]=X+np.c_[dx,dy]; V[:,2,:2]=X+np.c_[dx,dy]*.7+b*.35; V[:,3,:2]=X-np.c_[dx,dy]*.7+b*.35; V[:,2,2]=V[:,3,2]=H*.55; V[:,4,:2]=X+b; V[:,4,2]=H; V[:,:,2]+=y
    B=np.arange(n)[:,None]*5; F=np.r_[B+[0,1,2],B+[0,2,3],B+[3,2,4]]; cs=np.array([lin(c) for c in cols]); c=cs[r.integers(0,len(cs),n)]*r.uniform(.7,1.2,(n,1)); c=np.repeat(c[:,None],5,1); c[:,:2]*=.45; c[:,4]*=1.3
    return rawmesh('grass',V.reshape(-1,3),F,c.reshape(-1,3),MAT['leaf'])
TREE={}
def tree(seed,kind='round'):
    if (seed,kind) in TREE: return TREE[seed,kind]
    r=np.random.default_rng(seed); V=[];F=[];Cc=[]; bk=lin(0x5A3E28)
    def tube(p,w,col,n=8):
        b=sum(len(v) for v in V); p=np.array(p,float); q=[]
        for i,(a,ww) in enumerate(zip(p,w)): q+=[(a[0]+ww*math.cos(t),a[1]+ww*math.sin(t),a[2]) for t in np.arange(n)*2*math.pi/n]
        V.append(np.array(q)); Cc.append(np.repeat([col],len(q),0)*r.uniform(.75,1.15,(len(q),1)))
        for i in range(len(p)-1):
            for j in range(n): F.append([b+i*n+j,b+i*n+(j+1)%n,b+(i+1)*n+(j+1)%n,b+(i+1)*n+j])
    def leaves(c,rad,n,size,cols):
        d=r.normal(size=(n,3)); d/=np.linalg.norm(d,axis=1)[:,None]; q=c+d*rad*r.uniform(.72,1.05,(n,1)); u=np.cross(d,r.normal(size=(n,3))); u/=np.linalg.norm(u,axis=1)[:,None]; v=np.cross(d,u)*.6+d*r.uniform(-.7,.7,(n,1)); s=size*r.uniform(.6,1.3,(n,1)); b=sum(len(x) for x in V)
        V.append(np.stack([q-u*s,q+v*s*.6,q+u*s,q-v*s*.6],1).reshape(-1,3)); F.extend((np.arange(n)[:,None]*4+[0,1,2,3]+b).tolist()); k=np.array([lin(x) for x in cols])[r.integers(0,len(cols),n)]*r.uniform(.7,1.2,(n,1))*(.62+.5*(d[:,2:]*.5+.5)); Cc.append(np.repeat(k,4,0))
    if kind=='round':
        H=r.uniform(7,10); tube([(0,0,-.3),(.2,0,H*.4),(0,.3,H*.8)],[1.1,.75,.5],bk)
        for i in range(9): a=i*2.4; c=np.array([math.cos(a)*r.uniform(1.5,4.4),math.sin(a)*r.uniform(1.5,4.4),H+r.uniform(-.6,3.6)]); tube([(0,0,H*.62),tuple(c*.6+np.array([0,0,H*.3]))],[.4,.2],bk,5); leaves(c,np.array([3.0,3.0,2.2]),560,.42,(0x4E7F2A,0x6E9C34,0x3E6A28,0x88A83C))
    else:   # ตาล มะพร้าว
        H=r.uniform(17,23); bx,by=r.uniform(-2,2,2); pts=[(bx*(t**2),by*(t**2),H*t) for t in np.linspace(0,1,9)]; tube(pts,[.8-.32*t for t in np.linspace(0,1,9)],lin(0x6E5A44)); top=np.array(pts[-1])
        for i in range(17):
            a=i*2.4; el=r.uniform(-.15,1.0); L=r.uniform(6,8); q=[]; 
            for t in np.linspace(0,1,9): q.append(top+np.array([math.cos(a)*L*t*math.cos(el*.6),math.sin(a)*L*t*math.cos(el*.6),L*(t*math.sin(el)-.75*t*t)]))
            q=np.array(q); sd=np.array([-math.sin(a),math.cos(a),0]); b=sum(len(x) for x in V); vv=[];ff=[]
            for j in range(8):
                for s in (-1,1):
                    for m in range(3):
                        p0=q[j]+(q[j+1]-q[j])*m/3; p1=q[j]+(q[j+1]-q[j])*(m+.8)/3; w=1.5*math.sin(math.pi*min(1,(j+m/3+1)/9.5))**.6; o=sd*s*w+(q[j+1]-q[j])*.5-np.array([0,0,.4*w]); k=b+len(vv); vv+=[p0,p1,p1+o,p0+o*.98]; ff.append([k,k+1,k+2,k+3])
            V.append(np.array(vv)); F.extend(ff); Cc.append(np.repeat([lin((0x5F8F34,0x7FA63E,0x4C7A30)[i%3])],len(vv),0)*r.uniform(.8,1.15,(len(vv),1)))
    o=rawmesh('tree',np.concatenate(V),F,np.concatenate(Cc),MAT['leaf'],link=False); TREE[seed,kind]=o.data; return o.data
def plant(kind,pts,seed=0,k=(.8,1.3)):
    r=random.Random(seed)
    for i,(x,z) in enumerate(pts): o=bpy.data.objects.new('t',tree(i%4+1,kind)); s=r.uniform(*k); o.location=(x,-z,0); o.rotation_euler[2]=r.uniform(0,6.28); o.scale=(s,s,s*r.uniform(.9,1.15)); bpy.context.scene.collection.objects.link(o)
def scatter(n,seed,x,z,skip=lambda x,z:False):
    r=random.Random(seed); o=[]
    while len(o)<n:
        p=(r.uniform(*x),r.uniform(*z))
        if not skip(*p): o.append(p)
    return o
def hills(seed=3,rad=(520,900),n=22,col=0x6E7F8E,h=(60,170)):
    r=np.random.default_rng(seed); V=[];F=[];K=[]
    for i in range(n):
        a=i/n*6.283+r.uniform(-.1,.1); d=r.uniform(*rad); c=np.array([math.cos(a)*d,math.sin(a)*d]); w=r.uniform(110,200); H=r.uniform(*h); b=len(V); m=14
        for j in range(m):
            for q in range(6): t=q/5; ww=w*(1-t)**.8*(1+.25*math.sin(j*2.1+i)*(1-t)); V.append((c[0]+ww*math.cos(j/m*6.283),c[1]+ww*math.sin(j/m*6.283),H*t**.8+r.uniform(-4,4)*(0<q<5))); K.append(lin(col)*r.uniform(.8,1.1))
        for j in range(m):
            for q in range(5): F.append([b+j*6+q,b+(j+1)%m*6+q,b+(j+1)%m*6+q+1,b+j*6+q+1])
    return rawmesh('hills',V,F,np.array(K),MAT['leaf'])
# ---------- แสง ฟ้า กล้อง ----------
def sky(top,hor,sun_dir,sun_col,sun=4.,amb=1.,cloud=.5,ccol=0xFFF1DC,glow=1.2,stars=False,ang=2.2):
    w=bpy.data.worlds.new('w'); bpy.context.scene.world=w; w.use_nodes=True; nt=w.node_tree; n=nt.nodes; l=nt.links; bg=n['Background']; g=n.new('ShaderNodeTexCoord'); sx=n.new('ShaderNodeSeparateXYZ'); l.new(g.outputs['Generated'],sx.inputs[0]); r=n.new('ShaderNodeValToRGB'); e=r.color_ramp.elements; e[0].position=.0; e[0].color=(*lin(hor),1); e[1].position=.55; e[1].color=(*lin(top),1); l.new(sx.outputs[2],r.inputs[0])
    mp=n.new('ShaderNodeVectorMath'); mp.operation='DIVIDE'; ad=n.new('ShaderNodeMath'); ad.operation='ADD'; ad.inputs[1].default_value=.14; l.new(sx.outputs[2],ad.inputs[0]); cb=n.new('ShaderNodeCombineXYZ'); [l.new(ad.outputs[0],cb.inputs[i]) for i in range(3)]; l.new(g.outputs['Generated'],mp.inputs[0]); l.new(cb.outputs[0],mp.inputs[1])
    nz=n.new('ShaderNodeTexNoise'); nz.name='cl'; nz.noise_dimensions='4D'; nz.inputs['Scale'].default_value=1.1; nz.inputs['Detail'].default_value=8; nz.inputs['Roughness'].default_value=.58; l.new(mp.outputs[0],nz.inputs['Vector']); c=n.new('ShaderNodeMapRange'); c.inputs['From Min'].default_value=.68-.3*cloud; c.inputs['From Max'].default_value=.86-.3*cloud; l.new(nz.outputs[0],c.inputs[0]); fd=n.new('ShaderNodeMapRange'); fd.inputs['From Min'].default_value=.02; fd.inputs['From Max'].default_value=.22; l.new(sx.outputs[2],fd.inputs[0]); mu=n.new('ShaderNodeMath'); mu.operation='MULTIPLY'; l.new(c.outputs[0],mu.inputs[0]); l.new(fd.outputs[0],mu.inputs[1])
    x=n.new('ShaderNodeMix'); x.data_type='RGBA'; l.new(mu.outputs[0],x.inputs[0]); l.new(r.outputs[0],x.inputs[6]); x.inputs[7].default_value=(*lin(ccol),1)
    d=C@np.array(sun_dir,float); d/=np.linalg.norm(d); dt=n.new('ShaderNodeVectorMath'); dt.operation='DOT_PRODUCT'; dt.inputs[1].default_value=tuple(d); l.new(g.outputs['Generated'],dt.inputs[0]); p1=n.new('ShaderNodeMath'); p1.operation='POWER'; p1.inputs[1].default_value=26; mx=n.new('ShaderNodeMath'); mx.operation='MAXIMUM'; mx.inputs[1].default_value=0; l.new(dt.outputs['Value'],mx.inputs[0]); l.new(mx.outputs[0],p1.inputs[0]); p2=n.new('ShaderNodeMath'); p2.operation='POWER'; p2.inputs[1].default_value=1400; l.new(mx.outputs[0],p2.inputs[0]); q=n.new('ShaderNodeMath'); q.operation='MULTIPLY_ADD'; q.inputs[1].default_value=14*glow; l.new(p2.outputs[0],q.inputs[0]); q2=n.new('ShaderNodeMath'); q2.operation='MULTIPLY'; q2.inputs[1].default_value=.7*glow; l.new(p1.outputs[0],q2.inputs[0]); l.new(q2.outputs[0],q.inputs[2])
    sc=n.new('ShaderNodeVectorMath'); sc.operation='SCALE'; sc.inputs[0].default_value=tuple(lin(sun_col)); l.new(q.outputs[0],sc.inputs['Scale']); a2=n.new('ShaderNodeVectorMath'); a2.operation='ADD'; l.new(x.outputs[2],a2.inputs[0]); l.new(sc.outputs[0],a2.inputs[1]); last=a2.outputs[0]
    if stars: v=n.new('ShaderNodeTexVoronoi'); v.inputs['Scale'].default_value=120; l.new(g.outputs['Generated'],v.inputs['Vector']); s=n.new('ShaderNodeMapRange'); s.inputs['From Min'].default_value=.0; s.inputs['From Max'].default_value=.07; s.inputs['To Min'].default_value=1.6; s.inputs['To Max'].default_value=0; l.new(v.outputs['Distance'],s.inputs[0]); a3=n.new('ShaderNodeVectorMath'); a3.operation='ADD'; l.new(last,a3.inputs[0]); l.new(s.outputs[0],a3.inputs[1]); last=a3.outputs[0]
    l.new(last,bg.inputs[0]); lp=n.new('ShaderNodeLightPath'); m2=n.new('ShaderNodeMix'); m2.data_type='FLOAT'; m2.inputs[2].default_value=amb; m2.inputs[3].default_value=1.; l.new(lp.outputs['Is Camera Ray'],m2.inputs[0]); l.new(m2.outputs[0],bg.inputs[1]); w.cycles.sampling_method='MANUAL'; w.cycles.sample_map_resolution=256
    L=bpy.data.lights.new('sun','SUN'); L.energy=sun; L.color=tuple(lin(sun_col)/lin(sun_col).max()); L.angle=math.radians(ang); o=bpy.data.objects.new('sun',L); o.rotation_euler=Vector(d).to_track_quat('Z','Y').to_euler(); bpy.context.scene.collection.objects.link(o); return o
def lamp(p,col,e,r=.6,kind='POINT'):
    L=bpy.data.lights.new('l',kind); L.energy=e; L.color=tuple(lin(col)/lin(col).max()); L.shadow_soft_size=r; o=bpy.data.objects.new('l',L); o.location=tuple(C@np.array(p,float)); bpy.context.scene.collection.objects.link(o); return o
def cam(e,t,fov,roll=0,focus=None,fstop=2.):   # fov = แนวตั้งของจอ
    c=bpy.context.scene.camera; e,t=C@np.array(e,float),C@np.array(t,float); f=Vector(t-e); q=f.to_track_quat('-Z','Y').to_matrix().to_4x4()@Matrix.Rotation(math.radians(roll),4,'Z'); q.translation=Vector(e); c.matrix_world=q; c.data.sensor_fit='VERTICAL'; c.data.sensor_height=24; c.data.lens=12/math.tan(math.radians(fov)/2)
    c.data.dof.use_dof=focus is not None; c.data.dof.focus_distance=focus or 10; c.data.dof.aperture_fstop=fstop/50; c.data.clip_end=4000; c.data.clip_start=.05
def shake(t,k,s=0): return np.array([math.sin(t*23+s)*.5+math.sin(t*37+s*2)*.5,math.sin(t*29+1+s)*.5+math.sin(t*41+s)*.5,math.sin(t*19+2+s)])*k
def init(W=720,H=1280,spp=16):
    bpy.ops.wm.open_mainfile(filepath=os.environ.get("HERO","/root/.claude/uploads/d8c4fa4c-fe9a-508e-b038-9b3210942fd3/9791bd4d-VerseModel.blend"),use_scripts=False); sc=bpy.context.scene
    for o in list(bpy.data.objects):
        if o.type=='LIGHT' or o.name=='Floor': bpy.data.objects.remove(o)
    mkfog(); partmat('part'); partmat('set',.8,.35,1.2,.28); leafmat('leaf',0); hm=set(m for o in bpy.data.objects if o.type=='MESH' for m in o.data.materials if m)
    sc.render.engine='CYCLES'; cy=sc.cycles; cy.device='CPU'; cy.samples=spp; cy.use_adaptive_sampling=True; cy.adaptive_threshold=.06; cy.use_denoising=True; cy.denoiser='OPENIMAGEDENOISE'; cy.denoising_input_passes='RGB_ALBEDO_NORMAL'; cy.denoising_prefilter='FAST'; cy.max_bounces=4; cy.diffuse_bounces=2; cy.glossy_bounces=2; cy.transmission_bounces=2; cy.transparent_max_bounces=24; cy.caustics_reflective=cy.caustics_refractive=False; cy.sample_clamp_indirect=4; cy.sample_clamp_direct=12; cy.use_light_tree=True
    sc.render.resolution_x=W; sc.render.resolution_y=H; sc.render.resolution_percentage=100; sc.render.use_persistent_data=False; sc.view_settings.view_transform='AgX'; sc.view_settings.look='AgX - Medium High Contrast'; sc.view_settings.exposure=0; sc.view_settings.gamma=1; sc.render.image_settings.file_format='PNG'; sc.render.image_settings.color_depth='8'; sc.render.film_transparent=False; sc.render.use_compositing=False; sc.render.use_sequencer=False; sc.render.threads_mode='AUTO'
    return Hero()
def render(path): bpy.context.scene.render.filepath=path; bpy.ops.render.render(write_still=True)
