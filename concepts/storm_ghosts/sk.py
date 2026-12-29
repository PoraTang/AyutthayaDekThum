"""ฉากพายุ + ชิ้นส่วนผี ใช้กับ bk.py"""
import bpy, math, random, os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from bk import *
import bk
R = random.Random(5)
MATS.update(char=(0x1A1716,0,.7,.3,None), pale=(0x8FB3AE,0,.35,.12,'hide'), grey=(0x76806A,0,.5,.2,'hide'), fur=(0x2A211B,0,.9,.3,None), fur2=(0x3C3026,0,.9,.3,None), wethair=(0x07090B,0,.18,.05,None), bone=(0xD8CDB0,0,.55,.12,None), tooth=(0xE9DFC0,0,.35,.05,None), claw=(0x17120F,0,.25,.1,None), gum=(0x5A0F12,0,.25,.2,None), rag=(0x3A342C,0,.9,.25,'cloth'), ragr=(0x5B1714,0,.85,.25,'cloth'), ragt=(0x1F4A46,0,.6,.2,'cloth'), rust=(0x6A4632,.7,.6,.35,None), green=(0x1F5A3C,0,.45,.15,'hide'), dead=(0x8C8573,0,.55,.15,'hide'), rock=(0x33363A,0,.5,.3,None), moss=(0x3E5528,0,.9,.3,None), cloudm=(0x2B313C,0,1,.25,None), arrow=(0x5A4028,0,.7,.2,'wood'), feather=(0xC9C2B0,0,.8,.1,None))
def tube(P, r, m, n=12, sub=4, cap=True, up=None, p=2):
    if up is None: # เลือกแกนอ้างอิงที่ไม่ขนานกับท่อ กันผิวบิด
        T=[(V(b)-V(a)).normalized() for a,b in zip(P,P[1:]) if (V(b)-V(a)).length>1e-6]; up=min(((0,0,1),(0,1,0),(1,0,0)),key=lambda u:max([abs(t.dot(V(u))) for t in T] or [0]))
    return bk.tube(P,r,m,n,sub,cap,up,p)
def glow(n, c, s):
    if n in bpy.data.materials: return n
    m = bpy.data.materials.new(n); m.use_nodes = True; b = m.node_tree.nodes['Principled BSDF']; b.inputs['Base Color'].default_value = (*lin(c),1); b.inputs['Emission Color'].default_value = (*lin(c),1); b.inputs['Emission Strength'].default_value = s; return n
def crack(n, base, c, s, scale=1.6, w=.035):
    """ผิวไหม้แตกลายเรืองแสง"""
    m = bpy.data.materials.new(n); m.use_nodes = True; T=m.node_tree; N,L=T.nodes,T.links; b=N['Principled BSDF']; b.inputs['Base Color'].default_value=(*lin(base),1); b.inputs['Roughness'].default_value=.6
    g=N.new('ShaderNodeNewGeometry'); no=N.new('ShaderNodeTexNoise'); no.inputs['Scale'].default_value=1.3; mx=N.new('ShaderNodeVectorMath'); mx.operation='MULTIPLY_ADD'; L.new(g.outputs['Position'],no.inputs['Vector']); L.new(no.outputs['Color'],mx.inputs[0]); mx.inputs[1].default_value=(.6,.6,.6); L.new(g.outputs['Position'],mx.inputs[2])
    v=N.new('ShaderNodeTexVoronoi'); v.feature='DISTANCE_TO_EDGE'; v.inputs['Scale'].default_value=scale; L.new(mx.outputs[0],v.inputs['Vector']); r=N.new('ShaderNodeValToRGB'); r.color_ramp.elements[0].color=(1,1,1,1); r.color_ramp.elements[1].color=(0,0,0,1); r.color_ramp.elements[0].position=w*.3; r.color_ramp.elements[1].position=w; L.new(v.outputs['Distance'],r.inputs[0])
    mu=N.new('ShaderNodeMath'); mu.operation='MULTIPLY'; mu.inputs[1].default_value=s; L.new(r.outputs[0],mu.inputs[0]); L.new(mu.outputs[0],b.inputs['Emission Strength']); b.inputs['Emission Color'].default_value=(*lin(c),1); return n
def bolt(a, b, r, m, jag=.16, br=3, depth=0):
    P=[V(a),V(b)]
    for k in range(5):
        Q=[P[0]]
        for u,v in zip(P,P[1:]): d=(v-u).length*jag; Q+=[(u+v)/2+V([R.uniform(-d,d) for _ in range(3)]),v]
        P=Q
    tube(P,[r*(1-.65*i/(len(P)-1)) for i in range(len(P))],m,5,1)
    if depth<2:
        for _ in range(br):
            i=R.randrange(4,len(P)-6); L=(V(b)-V(a)).length*R.uniform(.16,.34); d=(V(b)-V(a)).normalized()+V([R.uniform(-.9,.9) for _ in range(3)]); bolt(P[i],P[i]+d.normalized()*L,r*.45,m,jag,1,depth+1)
def cone(a, b, r, m, n=8): tube([a,(V(a)*.45+V(b)*.55),b],[r,r*.62,.004],m,n,2)
def hand(p, d, up, s, m, nail='claw', spread=.5, curl=.35, L=1., side=1):
    """มือกรงเล็บ  p=ข้อมือ d=ทิศนิ้ว up=หลังมือ"""
    p,d,up=V(p),V(d).normalized(),V(up).normalized(); x=d.cross(up).normalized(); up=x.cross(d); ball(p+d*s*.35,s*.5,m,(1,1,.8))
    for i in range(4):
        t=(i-1.5)/1.5; q=p+d*s*.55+x*t*s*.36; e=(d+x*t*spread).normalized(); k=L*(1-.14*abs(t)); a=q+e*s*.6*k+up*s*.12; b_=a+(e-up*curl).normalized()*s*.55*k; c=b_+(e*.6-up*(curl+.4)).normalized()*s*.35*k
        tube([q,a,b_],[s*.15,s*.13,s*.1],m,8,3); ball(a,s*.14,m,n=10); cone(b_-(c-b_)*.1,c+(c-b_)*.9,s*.1,nail)
    q=p+d*s*.25+x*side*s*.4; a=q+(d*.4+x*side).normalized()*s*.5; tube([q,a],[s*.16,s*.12],m,8,3); cone(a,a+(d+x*side*.4-up*curl).normalized()*s*.55,s*.11,nail)
def strand(P, r, m): tube(P,[r*(1-.75*i/(len(P)-1)) for i in range(len(P))],m,6,3)
def rags(cx, cy, z, rx, ry, L, m, n=14, a0=0, a1=360, flare=1.25):
    """ชายผ้าขาดเป็นริ้ว"""
    for i in range(n):
        a=math.radians(a0+(a1-a0)*(i+.5)/n); w=(rx+ry)/2*math.radians(a1-a0)/n*1.25; l=L*R.uniform(.55,1.1); o=(math.cos(a),math.sin(a)); P=[(cx+o[0]*rx*(1+(flare-1)*t)+R.uniform(-.05,.05)*t,cy+o[1]*ry*(1+(flare-1)*t),z-l*t) for t in (0,.35,.7,1)]
        ribbon(P[:],m,w,.06,out=lambda p,o=o:(o[0],o[1],.05))
def teeth(c, w, h, n, m='tooth', up=1, curve=.3, y0=0, r=.07):
    for i in range(n): t=(i+.5)/n*2-1; p=V(c)+V((t*w,curve*t*t,0)); k=h*R.uniform(.75,1.15); cone(p,p+V((0,-.04,-k*up)),r,m,6)
LIGHTS=[]
def lamp(p, c, e, s=.3): LIGHTS.append((p,c,e,s))
def scene(path, target, dist, yaw=-22, pitch=6, lens=55, size=(1000,1250), samples=110, rim=0x6FB4FF, key=0xA9C4E6, rain=420, water=False, boltbg=True, bgs=3):
    S=bpy.context.scene; S.render.engine='CYCLES'; p=bpy.context.preferences.addons['cycles'].preferences; p.compute_device_type='OPTIX'; p.get_devices(); [setattr(d,'use',d.type=='OPTIX') for d in p.devices]; S.cycles.device='GPU'
    S.cycles.samples=samples; S.cycles.use_denoising=True; S.render.resolution_x,S.render.resolution_y=size; S.view_settings.view_transform='AgX'; S.view_settings.look='AgX - Medium High Contrast'; S.view_settings.exposure=.55
    t=V(target); a,b=math.radians(yaw),math.radians(pitch); f=V((math.sin(a)*math.cos(b),-math.cos(a)*math.cos(b),math.sin(b))); pos=t+f*dist; side=V((math.cos(a),math.sin(a),0)); back=V((-f.x,-f.y,0)).normalized()
    # ฟ้าผ่าไกลๆ
    if boltbg:
        glow('bg',0x9CC8FF,5)
        for i in range(bgs): q=t+back*dist*R.uniform(1.4,2)+side*dist*(-.62+.62*i*2/(max(1,bgs-1)) if bgs>1 else .5)+V((0,0,dist*.95)); bolt(q,q+V((R.uniform(-2,2),0,-dist*1.05)),dist*.006,'bg',.17,4)
    # พื้นโคลนเปียก
    gm=bpy.data.materials.new('mud'); gm.use_nodes=True; T=gm.node_tree; N,L=T.nodes,T.links; bs=N['Principled BSDF']; no=N.new('ShaderNodeTexNoise'); no.inputs['Scale'].default_value=.55; no.inputs['Detail'].default_value=8; g=N.new('ShaderNodeNewGeometry'); L.new(g.outputs['Position'],no.inputs['Vector'])
    r=N.new('ShaderNodeValToRGB'); r.color_ramp.elements[0].position=.46; r.color_ramp.elements[1].position=.56; r.color_ramp.elements[0].color=(.03,.03,.03,1); r.color_ramp.elements[1].color=(.55,.55,.55,1); L.new(no.outputs['Fac'],r.inputs[0]); L.new(r.outputs[0],bs.inputs['Roughness'])
    c=N.new('ShaderNodeValToRGB'); c.color_ramp.elements[0].position=.45; c.color_ramp.elements[1].position=.62; c.color_ramp.elements[0].color=(.012,.016,.02,1); c.color_ramp.elements[1].color=(.05,.045,.035,1); L.new(no.outputs['Fac'],c.inputs[0]); L.new(c.outputs[0],bs.inputs['Base Color'])
    bu=N.new('ShaderNodeBump'); bu.inputs['Strength'].default_value=.5; bu.inputs['Distance'].default_value=.12; n2=N.new('ShaderNodeTexNoise'); n2.inputs['Scale'].default_value=2.5; n2.inputs['Detail'].default_value=6; L.new(g.outputs['Position'],n2.inputs['Vector']); L.new(n2.outputs['Fac'],bu.inputs['Height']); L.new(bu.outputs[0],bs.inputs['Normal'])
    if water: bs.inputs['Roughness'].default_value=.04; [L.remove(l) for l in list(bs.inputs['Roughness'].links)]; bu.inputs['Strength'].default_value=.22; c.color_ramp.elements[1].color=(.012,.03,.034,1)
    s_=dist*8; me=bpy.data.meshes.new('gr'); me.from_pydata([(-s_,-s_,0),(s_,-s_,0),(s_,s_,0),(-s_,s_,0)],[],[(0,1,2,3)]); o=bpy.data.objects.new('gr',me); S.collection.objects.link(o); me.materials.append(gm); o['g']='stage'
    for _ in range(16):
        q=t+side*R.uniform(-.7,.7)*dist+back*R.uniform(-.1,.9)*dist; q.z=0
        if (V((q.x,q.y,0))-V((t.x,t.y,0))).length<dist*.2 or water: continue
        ball(q,R.uniform(.02,.055)*dist,'rock',(1.3,1,.7),8,(0,0,R.uniform(0,90)))
    for _ in range(46):
        q=t+side*R.uniform(-.6,.6)*dist+back*R.uniform(-.2,.7)*dist; q.z=0
        if (V((q.x,q.y,0))-V((t.x,t.y,0))).length<dist*.13: continue
        for _ in range(6): e=V((R.uniform(-.5,.5),R.uniform(-.5,.5),R.uniform(.6,1.2)))*dist*.035; strand([q,q+e*.6,q+e+V((R.uniform(-.2,.2),0,-.1))*dist*.02],dist*.0016,'moss')
    MATS['sil']=(0x0B1016,0,1,.1,None)
    for i in range(34):
        q=t+back*dist*R.uniform(1.25,1.6)+side*dist*(-1.1+2.2*i/33); q.z=0; h=dist*R.uniform(.10,.24); ball(q+V((0,0,h*.35)),h,'sil',(1.1,.6,.9),10)
        if i%4==0: strand([q,q+V((R.uniform(-1,1),0,h*1.6)),q+V((R.uniform(-2,2),0,h*2.7))],h*.09,'sil'); [strand([q+V((0,0,h*k)),q+V((sd*h*.5,0,h*(k+.35))),q+V((sd*h*.8,0,h*(k+.8)))],h*.045,'sil') for k,sd in ((1.3,1),(1.7,-1),(2,1))]
    T_=finish()
    # เม็ดฝน
    rm=glow('rain',0x9FC0E8,.55); vs=[];fs=[]
    for _ in range(rain):
        k=R.uniform(.35,1.5); q=pos-f*dist*k+side*R.uniform(-.45,.45)*dist*k+V((0,0,R.uniform(-.5,.55)*dist*k)); l=dist*R.uniform(.03,.075); w=dist*.00042*max(.6,k); d=V((.13,0,-1)).normalized()*l; i=len(vs); vs+=[q-side*w,q+side*w,q+d]; fs.append((i,i+1,i+2))
    me=bpy.data.meshes.new('rain'); me.from_pydata([tuple(v) for v in vs],[],fs); me.materials.append(bpy.data.materials[rm]); o=bpy.data.objects.new('rain',me); S.collection.objects.link(o)
    w=bpy.data.worlds.new('w'); S.world=w; w.use_nodes=True; N,L=w.node_tree.nodes,w.node_tree.links; tc=N.new('ShaderNodeTexCoord'); mp=N.new('ShaderNodeMapping'); mp.inputs['Scale'].default_value=(1.5,1.5,4); no=N.new('ShaderNodeTexNoise'); no.inputs['Scale'].default_value=2.2; no.inputs['Detail'].default_value=9; no.inputs['Roughness'].default_value=.6; L.new(tc.outputs['Generated'],mp.inputs[0]); L.new(mp.outputs[0],no.inputs['Vector']); r=N.new('ShaderNodeValToRGB'); r.color_ramp.elements[0].position=.36; r.color_ramp.elements[1].position=.72; r.color_ramp.elements[0].color=(.006,.010,.02,1); r.color_ramp.elements[1].color=(.10,.15,.25,1); L.new(no.outputs['Fac'],r.inputs[0]); L.new(r.outputs[0],N['Background'].inputs[0]); N['Background'].inputs[1].default_value=1.
    cam=bpy.data.objects.new('cam',bpy.data.cameras.new('cam')); S.collection.objects.link(cam); cam.data.lens=lens; cam.data.clip_end=5000; cam.location=pos; cam.rotation_euler=(t-pos).to_track_quat('-Z','Y').to_euler(); S.camera=cam
    def area(q,e,sz,c): l=bpy.data.objects.new('l',bpy.data.lights.new('l','AREA')); S.collection.objects.link(l); l.data.energy=e*dist*dist; l.data.size=sz*dist; l.data.color=lin(c); l.location=t+q*dist; l.rotation_euler=(t-l.location).to_track_quat('-Z','Y').to_euler(); l.visible_camera=False; l.visible_glossy=False
    area(f*.7-side*.75+V((0,0,.8)),11,.45,key); area(back*.8+side*.75+V((0,0,.65)),30,.35,rim); area(back*.8-side*.8+V((0,0,.55)),20,.35,rim); area(f*.8+side*.6+V((0,0,.1)),2.5,.8,key)
    for q,c,e,s in LIGHTS: l=bpy.data.objects.new('p',bpy.data.lights.new('p','POINT')); S.collection.objects.link(l); l.data.energy=e; l.data.color=lin(c); l.data.shadow_soft_size=s; l.location=q
    S.render.filepath=path; bpy.ops.render.render(write_still=True); print('TRIS',os.path.basename(path),T_)

VU=(0,1,0)
def body(P,m,n=26,**k): return loft(P,m,n,up=VU,**k)
def out(n): return os.path.join(os.path.dirname(os.path.abspath(__file__)),n)
