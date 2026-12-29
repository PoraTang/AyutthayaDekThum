"""blender -b -P make.py -- <โฟลเดอร์ออก> : ปั้นทุกตัว ลดหน้า เก็บเป็น npz และเรนเดอร์ดูใกล้"""
import bpy, sys, os, numpy as np, time
H = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, H)
import shapes as S; from kit3d import *
O = sys.argv[sys.argv.index('--')+1]; only = sys.argv[sys.argv.index('--')+2:] or S.ALL; os.makedirs(O, exist_ok=True)
def deci(V, F, n):
    me = bpy.data.meshes.new('t'); me.from_pydata(V.tolist(), [], F.tolist()); o = bpy.data.objects.new('t', me); bpy.context.scene.collection.objects.link(o); m = o.modifiers.new('d', 'DECIMATE'); m.ratio = min(1, n/len(F)); m.use_collapse_triangulate = True
    e = o.evaluated_get(bpy.context.evaluated_depsgraph_get()).to_mesh(); e.calc_loop_triangles(); v = np.array([x.co for x in e.vertices]); f = np.array([t.vertices for t in e.loop_triangles]); bpy.data.objects.remove(o); return v, f
BIG = dict.fromkeys('tiger_body buff_body naga_head croc_up croc_body wing_garuda wing_hong club prai'.split(), 512) | dict(tiger_body=768, buff_body=768, naga_head=768, croc_up=768)
def unwrap(n, V, F):   # คลี่ผิวเป็นแผ่น แล้วอบเงาตามซอกด้วย Cycles
    sc = bpy.context.scene; [bpy.data.objects.remove(o) for o in list(bpy.data.objects)]; me = bpy.data.meshes.new(n); me.from_pydata(V.tolist(), [], F.tolist()); me.shade_smooth(); o = bpy.data.objects.new(n, me); sc.collection.objects.link(o); bpy.context.view_layer.objects.active = o; o.select_set(True); N = BIG.get(n, 256)
    bpy.ops.object.mode_set(mode='EDIT'); bpy.ops.mesh.select_all(action='SELECT'); n != 'petal' and bpy.ops.mesh.normals_make_consistent(inside=False); bpy.ops.uv.smart_project(angle_limit=1.25, island_margin=1.5/N, area_weight=.2, scale_to_bounds=False); bpy.ops.uv.select_all(action='SELECT'); bpy.ops.uv.pack_islands(margin=1.5/N, rotate=True); bpy.ops.object.mode_set(mode='OBJECT')
    uv = np.zeros(len(me.loops)*2); me.uv_layers.active.data.foreach_get('uv', uv); lv = np.zeros(len(me.loops), int); me.loops.foreach_get('vertex_index', lv); uv = uv.reshape(-1, 3, 2); F2 = lv.reshape(-1, 3); assert (np.sort(F2, 1) == np.sort(F, 1)).all(), n
    sc.render.engine = 'CYCLES'; sc.cycles.samples = 24; sc.cycles.use_denoising = False; w = sc.world or bpy.data.worlds.new('w'); sc.world = w; w.light_settings.distance = float(np.ptp(V, 0).max())*.14; im = bpy.data.images.new('ao', N, N, float_buffer=True); m = bpy.data.materials.new('ao'); m.use_nodes = True; t = m.node_tree.nodes.new('ShaderNodeTexImage'); t.image = im; m.node_tree.nodes.active = t; me.materials.append(m)
    bpy.ops.object.bake(type='AO', margin=2); p = np.zeros(N*N*4, np.float32); im.pixels.foreach_get(p); bpy.data.images.remove(im); bpy.data.materials.remove(m); bpy.data.objects.remove(o); return F2, uv, p.reshape(N, N, 4)[::-1, :, 0]
def bake(n):
    q = getattr(S, n)(); G = Geo()
    if q['b']:
        V, F = q['b'].mesh(*q['box'], q['h']); F = orient(V, F); V = q['b'].snap(V, 0, 2); V, F = deci(V, F, q['tris']); C = q['b'].eval(V, 1)[1]; C = q['paint'](V, C) if q['paint'] else C; G.add(V, F, C)
    nb = G.n
    if q['d']: G.add(*q['d'].get())
    a = list(G.get()); a[1], uv, ao = unwrap(n, a[0], a[1]); b = q['g'].get() if q['g'] and q['g'].V else None; np.savez(os.path.join(O, n+'.npz'), V=a[0], F=a[1], C=a[2], UV=uv, AO=ao, nb=nb, **(dict(gV=b[0], gF=b[1], gC=b[2]) if b else {})); print('MODEL', n, len(a[0]), len(a[1]), len(b[1]) if b else 0, flush=True); return a, b
save = only == ['save']; only = S.ALL if save else only
if not save: [bake(n) for n in only]
if save:   # เก็บไฟล์ Blender ไว้แก้ต่อ
    [bpy.data.objects.remove(o) for o in list(bpy.data.objects)]; x = 0
    for n in only:
        z = np.load(f'{O}/{n}.npz'); w = np.ptp(z['V'][:, 0])
        for p in ('', 'g'):
            if p+'V' not in z: continue
            V = z[p+'V']; me = bpy.data.meshes.new(n+('_glow' if p else '')); me.from_pydata(np.c_[V[:, 0]+x+w/2, -V[:, 2], V[:, 1]].tolist(), [], z[p+'F'].tolist()); l = me.color_attributes.new('Color', 'FLOAT_COLOR', 'POINT'); l.data.foreach_set('color', np.c_[z[p+'C']**2.2, np.ones(len(V))].ravel()); me.shade_smooth()
            m = bpy.data.materials.get('g' if p else 'b') or bpy.data.materials.new('g' if p else 'b'); m.use_nodes = True; t = m.node_tree
            if not any(q.type == 'VERTEX_COLOR' for q in t.nodes): v = t.nodes.new('ShaderNodeVertexColor'); v.layer_name = 'Color'; b = t.nodes['Principled BSDF']; t.links.new(v.outputs[0], b.inputs['Base Color']); p and (t.links.new(v.outputs[0], b.inputs['Emission Color']), setattr(b.inputs['Emission Strength'], 'default_value', 1.6))
            sk = f'{O}/{n}.skin.png'
            if not p and os.path.exists(sk): uv = me.uv_layers.new(name='UV'); uv.data.foreach_set('uv', z['UV'].ravel()); m = bpy.data.materials.new(n); m.use_nodes = True; tx = m.node_tree.nodes.new('ShaderNodeTexImage'); tx.image = bpy.data.images.load(os.path.abspath(sk)); tx.image.pack(); m.node_tree.links.new(tx.outputs[0], m.node_tree.nodes['Principled BSDF'].inputs['Base Color'])
            me.materials.append(m); o = bpy.data.objects.new(me.name, me); bpy.context.scene.collection.objects.link(o)
        x += w+2
    bpy.ops.wm.save_as_mainfile(filepath=os.path.join(H, 'yantra_models.blend'))
