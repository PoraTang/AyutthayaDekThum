"""ชุดปั้นโมเดลใน Blender (รันแบบไม่เปิดหน้าต่าง)   1 หน่วย = 1 stud  แกน Z ขึ้น  หน้าหันไป -Y"""
import bpy, bmesh, math, sys, os, random
from mathutils import Vector as V, Matrix, Euler, noise
HERE = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, HERE)
def lin(h):
    f = lambda c: c/12.92 if c <= .04045 else ((c+.055)/1.055)**2.4
    return tuple(f((h >> s & 255)/255) for s in (16, 8, 0))
# ---- วัสดุ: (สี, โลหะ, หยาบ, ความต่างของสี, ลาย) ----
MATS = dict(gold=(0xE0A32E, 1, .28, .06, None), brass=(0xC08A3A, 1, .34, .1, None), bronze=(0x9A6B34, 1, .4, .14, None), iron=(0x4A5058, 1, .45, .1, None), steel=(0xC4CCD2, 1, .25, .04, None), black=(0x1B1716, 0, .5, .05, None),
    red=(0xA3201C, 0, .75, .1, 'cloth'), dred=(0x74140F, 0, .8, .1, 'cloth'), blue=(0x1F4C7E, 0, .75, .1, 'cloth'), teal=(0x1F7F70, 0, .75, .1, 'cloth'), cream=(0xEFE3C6, 0, .8, .06, 'cloth'), white=(0xF3EEE2, 0, .6, .04, None),
    skin=(0xB47A50, 0, .55, .05, None), lip=(0x8E4A3A, 0, .5, .05, None), hair=(0x17110E, 0, .45, .05, None), leather=(0x4B2C1A, 0, .5, .14, None), eye=(0x120D0B, 0, .15, 0, None), eyew=(0xF7F3EA, 0, .25, 0, None),
    wood=(0x70452A, 0, .6, .22, 'wood'), dwood=(0x4E2C18, 0, .6, .22, 'wood'), teak=(0x834E2E, 0, .55, .22, 'wood'), tile=(0x96421F, 0, .7, .24, None), bluep=(0x24598C, 0, .5, .08, 'wood'), stone=(0xA79C8A, 0, .85, .15, None), ball=(0x33363B, .8, .5, .08, None),
    ele=(0xD9C9BE, 0, .8, .1, 'hide'), elep=(0xE3A9A0, 0, .8, .1, 'hide'), ivory=(0xF6ECD2, 0, .35, .05, None), nail=(0xCDB59A, 0, .5, .05, None), clay=(0xA8542F, 0, .7, .12, None), grass=(0x7FA653, 0, .9, .2, None), leaf=(0x4E8038, 0, .7, .25, None), bamboo=(0xC2A25C, 0, .6, .15, 'wood'), base=(0xC9B48C, 0, .9, .05, None), gem=(0xC01824, .2, .08, 0, None))
def mat(n):
    m = bpy.data.materials.get(n)
    if m: return m
    c, me, ro, var, pat = MATS[n]; m = bpy.data.materials.new(n); m.use_nodes = True; T = m.node_tree; N, L = T.nodes, T.links; b = N['Principled BSDF']; col = lin(c)
    b.inputs['Metallic'].default_value, b.inputs['Roughness'].default_value = me, ro; b.inputs['Base Color'].default_value = (*col, 1)
    tc = N.new('ShaderNodeTexCoord'); mp = N.new('ShaderNodeMapping'); L.new(tc.outputs['Object'], mp.inputs[0]); no = N.new('ShaderNodeTexNoise'); L.new(mp.outputs[0], no.inputs['Vector'])
    no.inputs['Scale'].default_value = {'wood': 2.2, 'cloth': 1.6, 'hide': 1.3}.get(pat, 1.5); no.inputs['Detail'].default_value = 6
    if pat == 'wood': mp.inputs['Scale'].default_value = (5, 5, .5)
    r = N.new('ShaderNodeValToRGB'); L.new(no.outputs['Fac'], r.inputs[0]); r.color_ramp.elements[0].position, r.color_ramp.elements[1].position = .3, .7
    r.color_ramp.elements[0].color = (*[x*(1-var*1.6) for x in col], 1); r.color_ramp.elements[1].color = (*[min(1, x*(1+var)) for x in col], 1); L.new(r.outputs[0], b.inputs['Base Color'])
    if pat:
        bu = N.new('ShaderNodeBump'); bu.inputs['Strength'].default_value = {'wood': .25, 'cloth': .12, 'hide': .35}[pat]; bu.inputs['Distance'].default_value = .05; n2 = N.new('ShaderNodeTexNoise'); n2.inputs['Scale'].default_value = {'wood': 6, 'cloth': 40, 'hide': 9}[pat]; L.new(mp.outputs[0], n2.inputs['Vector']); L.new(n2.outputs['Fac'], bu.inputs['Height']); L.new(bu.outputs[0], b.inputs['Normal'])
    if pat == 'hide' or n == 'skin': b.inputs['Subsurface Weight'].default_value = .12; b.inputs['Subsurface Radius'].default_value = (.2, .08, .05)
    return m
# ---- วัตถุ ----
STACK = [Matrix()]
class at:
    """with at((x,y,z), (rx,ry,rz) องศา, ขยาย): วางของในกรอบย่อย"""
    def __init__(s, p=(0, 0, 0), r=(0, 0, 0), k=1): s.m = Matrix.Translation(p) @ Euler([math.radians(a) for a in r]).to_matrix().to_4x4() @ (Matrix.Diagonal((*k, 1)) if isinstance(k, tuple) else Matrix.Scale(k, 4))
    def __enter__(s): STACK.append(STACK[-1] @ s.m)
    def __exit__(s, *a): STACK.pop()
GROUP = [None]
def obj(name, vs, fs, m, smooth=40, mods=()):
    me = bpy.data.meshes.new(name); me.from_pydata([tuple(v) for v in vs], [], fs); o = bpy.data.objects.new(name, me); bpy.context.scene.collection.objects.link(o); me.materials.append(mat(m)); o.matrix_world = STACK[-1]
    bm = bmesh.new(); bm.from_mesh(me); bmesh.ops.remove_doubles(bm, verts=bm.verts, dist=1e-5); bmesh.ops.recalc_face_normals(bm, faces=bm.faces); bm.to_mesh(me); bm.free()
    for kind, kw in mods:
        d = o.modifiers.new(kind, kind)
        for k, v in kw.items(): setattr(d, k, v)
    o['g'] = GROUP[-1] or 'all'; o['smooth'] = smooth; return o
def se(a, rx, ry, p):
    c, s = math.cos(a), math.sin(a); return rx*math.copysign(abs(c)**(2/p), c), ry*math.copysign(abs(s)**(2/p), s)
def cr(P, t):
    """catmull-rom ผ่านรายการเลข"""
    n = len(P)-1; i = min(int(t*n), n-1); f = t*n-i; g = lambda j: P[max(0, min(n, j))]
    return [.5*(2*b+(c-a)*f+(2*a-5*b+4*c-d)*f*f+(3*b-a-3*c+d)*f**3) for a, b, c, d in zip(g(i-1), g(i), g(i+1), g(i+2))]
def loft(R, m, n=20, sub=4, up=(0, 0, 1), cap=True, fold=None, name='loft', smooth=60, mods=(), warp=None):
    """R = [(x,y,z, กว้าง, สูง, เหลี่ยม2-6)]  ผิวผ่านวงรีตามเส้น   fold=(จำนวนจีบ, ลึก)"""
    R = [tuple(r)+(2,)*(6-len(r)) for r in R]; K = (len(R)-1)*sub+1; Q = [cr(R, i/(K-1)) for i in range(K)] if sub > 1 else R; K = len(Q); vs = []; up = V(up)
    for i, q in enumerate(Q):
        c = V(q[:3]); T = (V(Q[min(i+1, K-1)][:3])-V(Q[max(i-1, 0)][:3])).normalized(); X = up.cross(T); X = X.normalized() if X.length > 1e-3 else V((1, 0, 0)); U = T.cross(X)
        for j in range(n):
            a = 2*math.pi*j/n; x, y = se(a, max(q[3], 1e-3), max(q[4], 1e-3), max(q[5], 1.2)); k = 1+(fold[1]*math.sin(a*fold[0]+i*.15)*min(1, i/K*1.6) if fold else 0); p = c+X*x*k+U*y*k; vs.append(warp(p) if warp else p)
    fs = [(i*n+j, i*n+(j+1) % n, (i+1)*n+(j+1) % n, (i+1)*n+j) for i in range(K-1) for j in range(n)]
    if cap: fs += [tuple(range(n))[::-1], tuple(range((K-1)*n, K*n))]
    return obj(name, vs, fs, m, smooth, mods)
def lathe(P, m, n=32, p=(0, 0, 0), r=(0, 0, 0), name='lathe', smooth=35, k=1):
    """P = [(รัศมี, สูง)] หมุนรอบแกน Z"""
    with at(p, r, k): vs = [(q[0]*math.cos(2*math.pi*j/n), q[0]*math.sin(2*math.pi*j/n), q[1]) for q in P for j in range(n)]; K = len(P); return obj(name, vs, [(i*n+j, i*n+(j+1) % n, (i+1)*n+(j+1) % n, (i+1)*n+j) for i in range(K-1) for j in range(n)], m, smooth)
def box(s, p, m, r=(0, 0, 0), b=.05, seg=2, taper=None, name='box'):
    x, y, z = [a/2 for a in s]; t = taper or (1, 1); vs = [(sx*x*(t[0] if sz > 0 else 1), sy*y*(t[1] if sz > 0 else 1), sz*z) for sz in (-1, 1) for sy in (-1, 1) for sx in (-1, 1)]
    with at(p, r): return obj(name, vs, [(0, 1, 3, 2), (4, 5, 7, 6), (0, 1, 5, 4), (2, 3, 7, 6), (0, 2, 6, 4), (1, 3, 7, 5)], m, 40, [('BEVEL', dict(width=min(b, min(x, y, z)*.8), segments=seg, harden_normals=False))] if b else ())
def beam(a, b, w, h, m, bev=.04, up=(0, 0, 1), over=0):
    a, b = V(a), V(b); d = b-a; L = d.length; z = d.normalized(); x = V(up).cross(z); x = x.normalized() if x.length > 1e-3 else V((1, 0, 0)); y = z.cross(x); M_ = Matrix((x, y, z)).transposed().to_4x4(); M_.translation = (a+b)/2
    STACK.append(STACK[-1] @ M_); o = box((w, h, L+over), (0, 0, 0), m, b=bev); STACK.pop(); return o
def tube(P, r, m, n=12, sub=4, cap=True, up=(0, 0, 1), p=2): r = r if isinstance(r, (list, tuple)) else [r]*len(P); return loft([(*q, *( (a, a) if not isinstance(a, tuple) else a), p) for q, a in zip(P, r)], m, n, sub, up, cap)
def ball(p, r, m, k=(1, 1, 1), n=20, rot=(0, 0, 0)):
    with at(p, rot, tuple(r*a for a in k)): return lathe([(max(1e-3, math.sin(math.pi*i/(n//2))), -math.cos(math.pi*i/(n//2))) for i in range(n//2+1)], m, n, smooth=80, name='ball')
def sheet(f, nu, nv, m, t=.05, smooth=50, name='sheet', bev=0):
    vs = [f(i/nu, j/nv) for i in range(nu+1) for j in range(nv+1)]; w = nv+1
    return obj(name, vs, [(i*w+j, i*w+j+1, (i+1)*w+j+1, (i+1)*w+j) for i in range(nu) for j in range(nv)], m, smooth, [('SOLIDIFY', dict(thickness=t, offset=0))]+([('BEVEL', dict(width=bev, segments=1, limit_method='ANGLE'))] if bev else []))
def ribbon(P, m, w=.2, t=.05, out=None, closed=False, bev=0):
    """สายแบนตามเส้น P  out(p)=ทิศออกจากตัว"""
    P = [V(p) for p in P]; n = len(P); vs = []
    for i, p in enumerate(P): T = (P[(i+1) % n if closed else min(i+1, n-1)]-P[(i-1) % n if closed else max(i-1, 0)]).normalized(); O = V(out(p)).normalized(); W = T.cross(O).normalized()*w/2; vs += [p-W, p-W+O*t, p+W+O*t, p+W]
    q = n if closed else n-1; fs = [(i*4+a, i*4+(a+1) % 4, ((i+1) % n)*4+(a+1) % 4, ((i+1) % n)*4+a) for i in range(q) for a in range(4)]+([] if closed else [(0, 1, 2, 3), tuple((n-1)*4+a for a in (3, 2, 1, 0))])
    return obj('ribbon', vs, fs, m, 40)
def lines(P, k=4): return [V(cr([tuple(p) for p in P], i/((len(P)-1)*k))) for i in range((len(P)-1)*k+1)]
def ring(p, R, r, m, rot=(0, 0, 0), n=36, k=8, flat=1.):
    with at(p, rot): vs = [((R+r*math.cos(b))*math.cos(a), (R+r*math.cos(b))*math.sin(a), r*flat*math.sin(b)) for a in [2*math.pi*i/n for i in range(n)] for b in [2*math.pi*j/k for j in range(k)]]; return obj('ring', vs, [(i*k+j, ((i+1) % n)*k+j, ((i+1) % n)*k+(j+1) % k, i*k+(j+1) % k) for i in range(n) for j in range(k)], m, 60)
def bake_mods(o):
    dg = bpy.context.evaluated_depsgraph_get(); me = bpy.data.meshes.new_from_object(o.evaluated_get(dg)); me.transform(o.matrix_world); o.modifiers.clear(); old = o.data; o.data = me; o.matrix_world = Matrix(); return o
def select(os_): bpy.ops.object.select_all(action='DESELECT'); [o.select_set(True) for o in os_]; bpy.context.view_layer.objects.active = os_[0]
def fuse(os_, voxel, tris, smooth=6, m=None, name='skin'):
    """หลอมหลายชิ้นเป็นผิวเดียวเนียน ๆ แล้วลดจำนวนเหลี่ยม"""
    [bake_mods(o) for o in os_]; select(os_); bpy.ops.object.join() if len(os_) > 1 else None; o = bpy.context.view_layer.objects.active; o.name = name
    for kind, kw in (('REMESH', dict(mode='VOXEL', voxel_size=voxel)), ('SMOOTH', dict(factor=.5, iterations=smooth))): d = o.modifiers.new(kind, kind); [setattr(d, k, v) for k, v in kw.items()]
    bake_mods(o); t = sum(len(p.vertices)-2 for p in o.data.polygons)
    if t > tris: d = o.modifiers.new('DECIMATE', 'DECIMATE'); d.ratio = tris/t; bake_mods(o)
    o.data.materials.clear(); o.data.materials.append(mat(m)) if m else None; o['g'] = GROUP[-1] or 'all'; o['smooth'] = 180; return o
def finish():
    """รวมตัวดัดแปลง แล้วนับสามเหลี่ยม"""
    T = 0
    for o in list(bpy.context.scene.objects):
        if o.type != 'MESH': continue
        bake_mods(o); select([o]); bpy.ops.object.shade_smooth_by_angle(angle=math.radians(o.get('smooth', 40)))
        if o.get('g') != 'stage': T += sum(len(p.vertices)-2 for p in o.data.polygons)
    return T
def reset(): bpy.ops.wm.read_factory_settings(use_empty=True); bpy.ops.preferences.addon_enable(module='cycles'); STACK[:] = [Matrix()]
def shot(path, target, dist, yaw=28, pitch=14, lens=60, size=(1100, 1100), samples=96, floor=True, R=None):
    S = bpy.context.scene; S.render.engine = 'CYCLES'; p = bpy.context.preferences.addons['cycles'].preferences; p.compute_device_type = 'OPTIX'; p.get_devices(); [setattr(d, 'use', d.type == 'OPTIX') for d in p.devices]; S.cycles.device = 'GPU'
    S.cycles.samples = samples; S.cycles.use_denoising = True; S.render.resolution_x, S.render.resolution_y = size; S.view_settings.view_transform = 'AgX'; S.view_settings.look = 'AgX - Medium High Contrast'; S.view_settings.exposure = .35
    w = bpy.data.worlds.new('w'); S.world = w; w.use_nodes = True; w.node_tree.nodes['Background'].inputs[0].default_value = (*lin(0xF2E4C8), 1); w.node_tree.nodes['Background'].inputs[1].default_value = .75
    if floor:
        GROUP.append('stage'); R = R or dist*.18; lathe([(.001, -.42*R/3.3), (R*1.04, -.42*R/3.3), (R*1.04, -.22*R/3.3), (R, -.2*R/3.3), (R, 0), (.001, 0)], 'base', 72, smooth=30); GROUP.pop(); z = -.42*R/3.3
        me = bpy.data.meshes.new('f'); s = dist*60; me.from_pydata([(-s, -s, z), (s, -s, z), (s, s, z), (-s, s, z)], [], [(0, 1, 2, 3)]); f = bpy.data.objects.new('floor', me); S.collection.objects.link(f); fm = bpy.data.materials.new('floor'); fm.use_nodes = True; fm.node_tree.nodes['Principled BSDF'].inputs['Base Color'].default_value = (*lin(0xE6D3AC), 1); fm.node_tree.nodes['Principled BSDF'].inputs['Roughness'].default_value = 1; me.materials.append(fm); f['g'] = 'stage'; f['smooth'] = 0; f.is_shadow_catcher = True; S.render.film_transparent = True
    T = finish(); t = V(target); a, b = math.radians(yaw), math.radians(pitch); pos = t+V((math.sin(a)*math.cos(b), -math.cos(a)*math.cos(b), math.sin(b)))*dist
    cam = bpy.data.objects.new('cam', bpy.data.cameras.new('cam')); S.collection.objects.link(cam); cam.data.lens = lens; cam.data.clip_end = 5000; cam.location = pos; cam.rotation_euler = (t-pos).to_track_quat('-Z', 'Y').to_euler(); S.camera = cam
    for q, e, sz, c in (((-.7, -.8, 1.1), 26, .7, 0xFFF0D8), ((1.1, -.3, .5), 7, .9, 0xD8E6FF), ((.3, 1.1, .9), 16, .6, 0xFFE2B0)):
        l = bpy.data.objects.new('l', bpy.data.lights.new('l', 'AREA')); S.collection.objects.link(l); l.data.energy = e*dist*dist; l.data.size = sz*dist; l.data.color = lin(c); l.location = t+V(q)*dist; l.rotation_euler = (t-l.location).to_track_quat('-Z', 'Y').to_euler()
    S.render.filepath = path; bpy.ops.render.render(write_still=True); print('TRIS', os.path.basename(path), T); return T

def game(name, budget, tex=1024, out=None):
    """รุ่นลงเกม: รวมเป็นชิ้นตามกลุ่ม ลดเหลี่ยม อบสี+เงาซอก+โลหะ+ความหยาบเป็นภาพ แล้วส่งออก .glb"""
    import numpy as np
    S = bpy.context.scene; finish(); G = {}
    for o in list(S.objects):
        if o.type == 'MESH' and o.get('g') != 'stage': G.setdefault(o['g'], []).append(o)
    objs = []; total = sum(sum(len(p.vertices)-2 for p in o.data.polygons) for L in G.values() for o in L)
    for g, L in G.items():
        for o in L:             # ลดเหลี่ยมทีละชิ้น ชิ้นเล็กมากไม่แตะ
            t = sum(len(p.vertices)-2 for p in o.data.polygons)
            if budget < total and t > 60: d = o.modifiers.new('DECIMATE', 'DECIMATE'); d.ratio = max(.12, budget/total); bake_mods(o)
        select(L); bpy.ops.object.join() if len(L) > 1 else None; o = bpy.context.view_layer.objects.active; o.name = o.data.name = name if g == 'all' else g; objs.append(o)
    select(objs); bpy.ops.object.mode_set(mode='EDIT'); bpy.ops.mesh.select_all(action='SELECT'); bpy.ops.uv.smart_project(angle_limit=math.radians(66), island_margin=.003); bpy.ops.uv.select_all(action='SELECT'); bpy.ops.uv.pack_islands(margin=.003); bpy.ops.object.mode_set(mode='OBJECT')
    S.render.engine = 'CYCLES'; p = bpy.context.preferences.addons['cycles'].preferences; p.compute_device_type = 'OPTIX'; p.get_devices(); [setattr(d, 'use', d.type == 'OPTIX') for d in p.devices]; S.cycles.device = 'GPU'; S.render.bake.margin = 6; S.render.bake.use_clear = True
    ms = {m for o in objs for m in o.data.materials}; IM = {}
    def bake(kind, tag, prep, samples, cs='sRGB'):
        im = bpy.data.images.new(tag, tex, tex); im.colorspace_settings.name = cs
        undo = []
        for m in ms:
            N, K = m.node_tree.nodes, m.node_tree.links; n = N.get('BAKE') or N.new('ShaderNodeTexImage'); n.name = 'BAKE'; n.image = im; N.active = n; b = N['Principled BSDF']; prep and prep(N, K, b)
        S.cycles.samples = samples; select(objs); bpy.ops.object.bake(type=kind); a = np.empty(tex*tex*4, np.float32); im.pixels.foreach_get(a); IM[tag] = a.reshape(tex, tex, 4); return im
    def emit(sock):
        def f(N, K, b):
            e = N.get('EM') or N.new('ShaderNodeEmission'); e.name = 'EM'; i = b.inputs[sock]
            if i.links: K.new(i.links[0].from_socket, e.inputs[0])
            else: [K.remove(l) for l in list(e.inputs[0].links)]; v = i.default_value; e.inputs[0].default_value = tuple(v) if hasattr(v, '__len__') else (v, v, v, 1)
            K.new(e.outputs[0], N['Material Output'].inputs[0])
        return f
    w = bpy.data.worlds.new('ao'); S.world = w; w.light_settings.distance = .9
    bake('AO', 'ao', None, 48, 'Non-Color'); bake('EMIT', 'col', emit('Base Color'), 4); bake('EMIT', 'met', emit('Metallic'), 1, 'Non-Color'); bake('EMIT', 'rou', emit('Roughness'), 1, 'Non-Color')
    d = out or os.path.join(HERE, 'game'); os.makedirs(d, exist_ok=True); ao = np.clip(IM['ao'][..., :1], 0, 1)**.6; col = IM['col'].copy(); col[..., :3] *= .5+.5*ao; col[..., 3] = 1
    mr = np.ones_like(col); mr[..., 1], mr[..., 2] = IM['rou'][..., 0], IM['met'][..., 0]
    def save(a, tag, cs): im = bpy.data.images.new(name+tag, tex, tex); im.colorspace_settings.name = cs; im.pixels.foreach_set(a.ravel()); im.filepath_raw = os.path.join(d, name+tag+'.png'); im.file_format = 'PNG'; im.save(); return im
    ci, mi = save(col, '_color', 'sRGB'), save(mr, '_mr', 'Non-Color'); m = bpy.data.materials.new(name); m.use_nodes = True; N, K = m.node_tree.nodes, m.node_tree.links; b = N['Principled BSDF']
    a = N.new('ShaderNodeTexImage'); a.image = ci; K.new(a.outputs[0], b.inputs['Base Color']); q = N.new('ShaderNodeTexImage'); q.image = mi; s = N.new('ShaderNodeSeparateColor'); K.new(q.outputs[0], s.inputs[0]); K.new(s.outputs[1], b.inputs['Roughness']); K.new(s.outputs[2], b.inputs['Metallic'])
    for o in objs: o.data.materials.clear(); o.data.materials.append(m); o['smooth'] = 45; [setattr(p, 'material_index', 0) for p in o.data.polygons]
    select(objs); bpy.ops.export_scene.gltf(filepath=os.path.join(d, name+'.glb'), use_selection=True, export_format='GLB', export_apply=True)
    for o in objs: print('TRIS part', o.name, sum(len(p.vertices)-2 for p in o.data.polygons), [round(x, 2) for x in o.dimensions])
    print('TRIS file', name, os.path.getsize(os.path.join(d, name+'.glb'))//1024, 'KB from', total)
