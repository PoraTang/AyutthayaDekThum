"""ลองปั้นผมด้วย Blender (pip: bpy): ช่อจาก lock.py > ทำผิวโค้งละเอียด > ตัดผิวที่มองไม่เห็น > ลดให้พอดี Roblox > อบเงาซอกผมและร่องเส้นผม
python blend.py <เลขทรง> <โฟลเดอร์ผล>   ได้ <เลข>.json (โมเดล) + <เลข>_c.png (ลาย ทับสีผม) + <เลข>_n.png (ร่องเส้นผม)"""
import sys, os, math
import numpy as np, bpy, bmesh
from mathutils import Vector
from mathutils.bvhtree import BVHTree
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__))); import lock as LK
I = int(sys.argv[1]); OUT = sys.argv[2]; os.makedirs(OUT, exist_ok=True); RES, MAX = 1024, 18500
info = LK.build(I); h = LK.L(I*7+3); h.fade = None; LK.REC[I](h)
# ---- โมเดลสี่เหลี่ยมล้วน + แผ่นลายแยกช่อ
V, F, UV0, UV1, WG, TN = [], [], [], [], [], []; S = []; base = 0; rj = np.random.default_rng(I)
for P, U in zip(h.P, h.U):
    m = 40 if len(P) == 600 else 6; n = len(P)//m; G = P.reshape(n, m, 3); L = np.linalg.norm(np.diff(G[:, 0], axis=0), axis=1).sum(); W = np.linalg.norm(np.diff(G, axis=1, append=G[:, :1]), axis=2).sum(1).max(); S.append((P, U, m, n, L, W))
def pack(k):      # วางแถบแนวตั้งเรียงเป็นชั้น
    O = sorted(range(len(S)), key=lambda i: -S[i][4]); x = y = row = 0; R = {}; g = 6/RES
    for i in O:
        w, l = S[i][5]*k+g, S[i][4]*k+g
        if x+w > 1: x = 0; y += row; row = 0
        if w > 1 or y+l > 1: return None
        R[i] = (x+g/2, y+g/2, w-g, l-g); x += w; row = max(row, l)
    return R
a, b = .001, 2.
for _ in range(40):
    c = (a+b)/2
    if pack(c): a = c
    else: b = c
R = pack(a)
for i, (P, U, m, n, L, W) in enumerate(S):
    x, y, w, l = R[i]; V += P.tolist(); u = U.reshape(n, m, 2); d = np.r_[0, np.cumsum(np.linalg.norm(np.diff(P.reshape(n, m, 3)[:, 0], axis=0), axis=1))]; d /= d[-1]
    g_ = P.reshape(n, m, 3); wd = np.linalg.norm(g_-g_.mean(1)[:, None], axis=2).max(1); wd = wd/wd.max() if m == 6 else np.full(n, .3); WG += np.repeat(np.clip(wd*1.5-.25, 0, 1), m).tolist(); jt = float(rj.normal(1, .075)) if m == 6 else .9; TN += [min(1.16, max(.82, jt))]*(n*m)
    for r in range(n-1):
        for j in range(m):
            q = (j+1) % m; F.append((base+r*m+j, base+r*m+q, base+(r+1)*m+q, base+(r+1)*m+j)); 
            for rr, jj, jx in ((r, j, j), (r, q, j+1), (r+1, q, j+1), (r+1, j, j)): UV0.append(u[rr, jj]); UV1.append((x+w*jx/m, y+l*d[rr]))
    base += len(P)
for o in list(bpy.data.objects): bpy.data.objects.remove(o)
me = bpy.data.meshes.new('hair'); me.from_pydata(V, [], F); a0 = me.uv_layers.new(name='silk'); a1 = me.uv_layers.new(name='atlas'); a0.data.foreach_set('uv', np.array(UV0, 'f').ravel()); a1.data.foreach_set('uv', np.array(UV1, 'f').ravel())
tn = me.attributes.new('tn', 'FLOAT', 'POINT'); tn.data.foreach_set('value', np.array(TN, 'f')); ob = bpy.data.objects.new('hair', me); vg = ob.vertex_groups.new(name='w'); [vg.add([i], float(w), 'REPLACE') for i, w in enumerate(WG)]; sc = bpy.context.scene; sc.collection.objects.link(ob); bpy.context.view_layer.objects.active = ob; ob.select_set(True)
def mod(t, **k):
    m = ob.modifiers.new('m', t); [setattr(m, a, v) for a, v in k.items()]; bpy.ops.object.modifier_apply(modifier=m.name)
mod('SUBSURF', levels=1, render_levels=1, uv_smooth='PRESERVE_BOUNDARIES'); mod('DISPLACE', strength=.013, mid_level=0, vertex_group='w')   # ชดเชยที่หดตอนทำโค้ง
# ---- ตัดผิวที่ไม่มีทางมองเห็น (อยู่ใต้ช่ออื่นหรือติดหัว)
bm = bmesh.new(); bm.from_mesh(ob.data); head = bmesh.ops.create_cone(bm, cap_ends=True, segments=40, radius1=.62, radius2=.62, depth=1.2); hv = set(head['verts'])
for v in hv: v.co = Vector((v.co.x, v.co.z-.02, v.co.y))
bm.normal_update(); T = BVHTree.FromBMesh(bm); g = np.arange(72)+.5; ph = np.arccos(1-2*g/72); th = pi2 = math.pi*(1+5**.5)*g; D = [Vector((math.cos(t)*math.sin(p), math.cos(p), math.sin(t)*math.sin(p))) for p, t in zip(ph, th)]
kill, keep = [], set()
for f in bm.faces:
    if f.verts[0] in hv: kill.append(f); continue
    c = f.calc_center_median(); N_ = f.normal
    if any(T.ray_cast(q+N_*.004, d, 4)[0] is None for q in [c]+[c.lerp(v.co, .8) for v in f.verts] for d in D if d.dot(N_) > .05): keep.add(f)
ring = {g for f in keep for v in f.verts for g in v.link_faces}; kill += [f for f in bm.faces if f not in keep and f not in ring and f.verts[0] not in hv]   # เก็บขอบไว้อีกวง กันรู
nf = len(bm.faces); bmesh.ops.delete(bm, geom=kill, context='FACES'); bmesh.ops.delete(bm, geom=[v for v in bm.verts if not v.link_faces], context='VERTS'); bm.to_mesh(ob.data); bm.free()
tri = sum(len(p.vertices)-2 for p in ob.data.polygons); print('faces', nf, 'kept tris', tri)
if tri > MAX: mod('DECIMATE', ratio=MAX/tri, use_collapse_triangulate=True)
else: mod('TRIANGULATE')
me = ob.data; [setattr(p, 'use_smooth', True) for p in me.polygons]; print('tris', len(me.polygons))
# ---- อบลาย
bpy.ops.mesh.primitive_cylinder_add(vertices=48, radius=.62, depth=1.2, rotation=(math.pi/2, 0, 0), location=(0, -.02, 0)); bpy.ops.object.select_all(action='DESELECT'); ob.select_set(True); bpy.context.view_layer.objects.active = ob; me.uv_layers.active = me.uv_layers['atlas']; me.uv_layers['atlas'].active_render = True
LK.texture(os.path.join(OUT, 'silk_%d.png' % I)); silk = bpy.data.images.load(os.path.abspath(os.path.join(OUT, 'silk_%d.png' % I)))
r = np.random.default_rng(3); H = np.zeros(1024)
for m_, k in ((34, .8), (90, .55), (190, .45), (380, .25)): H += k*np.interp(np.linspace(0, m_, 1024), np.arange(m_+1), r.uniform(-1, 1, m_+1))
H = (H-H.min())/(H.max()-H.min()); hi = bpy.data.images.new('height', 1024, 4, float_buffer=True); hi.colorspace_settings.name = 'Non-Color'; hi.pixels.foreach_set(np.tile(np.repeat(H[:, None], 4, 1), (4, 1, 1)).astype('f').ravel())
mt = bpy.data.materials.new('m'); mt.use_nodes = True; N = mt.node_tree; N.nodes.clear(); A = N.nodes.new; lk = N.links.new; me.materials.append(mt)
uv = A('ShaderNodeUVMap'); uv.uv_map = 'silk'; flip = A('ShaderNodeMapping'); flip.inputs['Scale'].default_value = (1, -1, 1); flip.inputs['Location'].default_value = (0, 1, 0); lk(uv.outputs[0], flip.inputs[0]); ts = A('ShaderNodeTexImage'); ts.image = silk; silk.colorspace_settings.name = 'Non-Color'; silk.alpha_mode = 'CHANNEL_PACKED'; lk(flip.outputs[0], ts.inputs[0]); th_ = A('ShaderNodeTexImage'); th_.image = hi; lk(uv.outputs[0], th_.inputs[0])
em = A('ShaderNodeEmission'); co = A('ShaderNodeCombineColor'); se = A('ShaderNodeSeparateColor'); lk(ts.outputs[0], se.inputs[0]); lk(se.outputs[0], co.inputs[0]); lk(ts.outputs[1], co.inputs[1]); lk(th_.outputs[0], co.inputs[2]); lk(co.outputs[0], em.inputs[0]); bs = A('ShaderNodeBsdfDiffuse'); bu = A('ShaderNodeBump'); bu.inputs['Distance'].default_value = .008; bu.inputs['Strength'].default_value = .85; lk(th_.outputs[0], bu.inputs['Height']); lk(bu.outputs[0], bs.inputs['Normal']); out = A('ShaderNodeOutputMaterial'); tg = A('ShaderNodeTexImage'); N.nodes.active = tg
sc.render.engine = 'CYCLES'; sc.cycles.device = 'CPU'; sc.render.bake.margin = 6; sc.world = bpy.data.worlds.new('w'); sc.world.light_settings.distance = .30
at = A('ShaderNodeAttribute'); at.attribute_name = 'tn'; e2 = A('ShaderNodeEmission'); lk(at.outputs['Fac'], e2.inputs[0])
def bake(kind, sh, n):
    im = bpy.data.images.new(kind, RES, RES, float_buffer=True); im.colorspace_settings.name = 'Non-Color'; tg.image = im; lk(sh.outputs[0], out.inputs[0]); sc.cycles.samples = n; bpy.ops.object.bake(type=kind); a = np.empty(RES*RES*4, 'f'); im.pixels.foreach_get(a); return a.reshape(RES, RES, 4)[::-1]
TJ = bake('EMIT', e2, 1)[..., 0]; E, AO, NM = bake('EMIT', em, 4), bake('AO', bs, 48), bake('NORMAL', bs, 4)
from PIL import Image, ImageFilter
ao = np.asarray(Image.fromarray((np.clip(AO[..., 0], 0, 1)*255).astype('uint8')).filter(ImageFilter.GaussianBlur(1.2)))/255.; ao = np.clip(ao*1.45, 0, 1); shade = .55+.45*ao**.9
C, Al = E[..., 0], np.clip(E[..., 1], 0, 1)      # ทับสี: ผล = สี*(1-Al)+C*Al  แล้วคูณเงา
hh = E[..., 2]; shade = shade*np.clip(.80+.42*hh, 0, 1.06)*np.clip(TJ, .8, 1.18); lift = np.clip(shade-1, 0, .2); shade = np.minimum(shade, 1); g_ = lift+.10*np.clip(hh-.55, 0, 1)*np.clip(ao, 0, 1); C, Al = np.where(Al+g_*(1-Al) > 1e-4, (C*Al*(1-g_)+g_)/np.maximum(Al+g_*(1-Al), 1e-4), 0), Al+g_*(1-Al)
Al2 = 1-(1-Al)*shade; C2 = np.where(Al2 > 1e-4, C*Al*shade/np.maximum(Al2, 1e-4), 0); Image.fromarray((np.clip(np.dstack([C2, C2, C2, Al2]), 0, 1)*255).astype('uint8'), 'RGBA').save(f'{OUT}/{I}_c.png'); Image.fromarray((np.clip(NM[..., :3], 0, 1)*255).astype('uint8')).save(f'{OUT}/{I}_n.png')
# ---- ส่งออก  ผิวไล่แสงนุ่มตามทรงหัว
import json
X = np.array([v.co for v in me.vertices]); VN = np.array([v.normal for v in me.vertices]); R_ = LK.unit(np.c_[X[:, 0], np.clip(X[:, 1]-.05, 0, 1)*1.05, X[:, 2]]); hang = X[:, 1] > -.6; VN = LK.unit(VN*.62+R_*np.where((VN*R_).sum(1) > -.2, .38, 0)[:, None]); uvd = me.uv_layers['atlas'].data; K = {}; p, nn, tt, ff = [], [], [], []
for f in me.polygons:
    for li in f.loop_indices:
        v = me.loops[li].vertex_index; u = tuple(round(c, 5) for c in uvd[li].uv); k = (v, u)
        if k not in K: K[k] = len(K); p += [round(float(c), 4) for c in X[v]]; nn += [round(float(c), 3) for c in VN[v]]; tt += [u[0], round(1-u[1], 5)]
        ff.append(K[k])
json.dump(dict(p=p, n=nn, uv=tt, f=ff, col=info['col'], name=info['name'], acc=info['acc'], fade=info['fade'], map='%d_c.png' % I, nmap='%d_n.png' % I), open(f'{OUT}/{I}.json', 'w')); print('done', I, len(ff)//3)
