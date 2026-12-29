"""blender -b -P view.py -- <npz> <ออก.png> : ประกอบร่างแล้วเรนเดอร์"""
import bpy, os, sys, numpy as np, math
from mathutils import Matrix, Vector
a = sys.argv[sys.argv.index('--')+1:]; D, OUT = a[0], a[1]; only = a[2:]
T = lambda x=0, y=0, z=0: Matrix.Translation((x, y, z))
R = lambda ax, d: Matrix.Rotation(math.radians(d), 4, ax.upper())
S = lambda x, y=None, z=None: Matrix.Diagonal((x, y or x, z or x, 1)); MX = Matrix.Diagonal((-1, 1, 1, 1)); I = Matrix()
legs = lambda n, x, y, zf, zb, a: [(n if s > 0 else n.replace('leg', 'hind'), T(q*x, y, z)@R('x', s*a*(1 if q > 0 else .6))) for q in (1, -1) for z, s in ((zf, 1), (zb, -1))]
def worm(h, s, t, n, gap, w, sw, y):
    o = []
    for i in range(n):
        u = max(0, 1-i*gap/8) if h == 'naga_head' else 0; p = lambda q: Vector((math.sin(q*.35)*sw, y+math.sin(q*.5)*.4+4*(max(0, 1-q/8) if h == 'naga_head' else 0)**1.5, q)); z = i*gap; f = (p(z)-p(z+.6)).normalized(); zz = -f; xx = Vector((0, 1, 0)).cross(zz).normalized(); yy = zz.cross(xx); zz = Vector((0, 0, 1)) if i == 0 else zz; xx = Vector((1, 0, 0)) if i == 0 else xx; yy = zz.cross(xx); (o.append(('naga_collar', T(*p(z))@Matrix((xx, yy, zz)).transposed().to_4x4())) if h == 'naga_head' and i == 4 else None); m = T(*p(z))@Matrix((xx, yy, zz)).transposed().to_4x4(); k = w(i/n); o.append((h if i == 0 else t if i == n-1 else s, m@S(k)))
        if s == 'cent_seg' and 0 < i < n-1: o += [('cent_leg', m@T(.95, 0, 0)@R('y', 22*math.sin(i*1.1))), ('cent_leg', m@MX@T(.95, 0, 0)@R('y', 22*math.sin(i*1.1+2)))]
    return o
SC = {'tigerhead': [('tiger_body', I)], 'buffhead': [('buff_body', I)], 'nagahead': [('naga_head', I)], 'crochead': [('croc_up', T(0, .4, -1)@R('x', 24)), ('croc_low', T(0, -.2, -1)@R('x', -12)), ('croc_body', I)], 'centhead': [('cent_head', I)], 'crowhead': [('crow_body', I)], 'salihead': [('sali_body', I)], 'praihead': [('prai', I)], 'tiger': [('tiger_body', I)]+legs('tiger_leg', .62, 2.65, -1.45, 1.95, 25), 'buffalo': [('buff_body', I)]+legs('buff_leg', 1.15, 4.2, -2.1, 3.0, 22),
 'naga': worm('naga_head', 'naga_seg', 'naga_tail', 14, 1.7, lambda t: 1-t*t*.65, 2.6, 2), 'centipede': worm('cent_head', 'cent_seg', 'cent_tail', 13, 1.15, lambda t: 1-t*.25, 2.4, 1),
 'croc': [('croc_up', T(0, .4, -1)@R('x', 24)), ('croc_low', T(0, -.2, -1)@R('x', -12)), ('croc_body', I), ('croc_tail', T(0, .1, 7.6)@R('y', 18))]+[('croc_leg', M@T(1.5, -.3, z)) for M in (I, MX) for z in (.9, 6.2)], 'crow': [('crow_body', I), ('crow_wing', T(.2, .15, 0)@R('z', 20)), ('crow_wing', MX@T(.2, .15, 0)@R('z', 20))], 'sali': [('sali_body', I), ('sali_wing', T(.2, .15, 0)@R('z', 25)), ('sali_wing', MX@T(.2, .15, 0)@R('z', 25))],
 'garuda': [('wing_garuda', T(.6, 0, 0)), ('wing_garuda', MX@T(.6, 0, 0))], 'hong': [('wing_hong', T(.6, 0, 0)), ('wing_hong', MX@T(.6, 0, 0))], 'club': [('club', I)], 'prai': [('prai', I)], 'post': [('post', I)],
 'lotus': [('petal', R('y', i*360/n+l*13)@T(0, .3*l, -r)@R('x', t)@S(w, s, s)) for l, (n, r, s, t, w) in enumerate(((14, 3.2, 5, 12, 2.6), (10, 1.8, 4.2, 34, 2.4), (7, .8, 3.2, 58, 1.8))) for i in range(n)]}
HD = {'tigerhead': ((0, 3.3, -3.4), 1.75), 'buffhead': ((0, 4.9, -5.6), 3.1), 'nagahead': ((0, 1.2, -.8), 3.6), 'crochead': ((0, 1, -4.5), 4.2)}
VW = {k: [(22, 5), (62, 8)] for k in ('tigerhead', 'buffhead', 'nagahead', 'crochead', 'centhead', 'crowhead', 'salihead', 'praihead')}; VW |= {'club': [(35, 8)], 'garuda': [(8, 8)], 'hong': [(8, 8)], 'lotus': [(20, 38)], 'post': [(25, 10)]}
sc = bpy.context.scene; [bpy.data.objects.remove(o) for o in list(bpy.data.objects)]
sc.render.engine = 'BLENDER_EEVEE' if 'BLENDER_EEVEE' in [e.identifier for e in type(sc.render).bl_rna.properties['engine'].enum_items] else 'BLENDER_EEVEE_NEXT'
def mat(n, glow):
    m = bpy.data.materials.new(n); m.use_nodes = True; b = m.node_tree.nodes['Principled BSDF']; v = m.node_tree.nodes.new('ShaderNodeVertexColor'); v.layer_name = 'c'; m.node_tree.links.new(v.outputs[0], b.inputs['Base Color']); b.inputs['Roughness'].default_value = .55
    if glow: m.node_tree.links.new(v.outputs[0], b.inputs['Emission Color']); b.inputs['Emission Strength'].default_value = 1.6
    return m
MB, MG = mat('b', 0), mat('g', 1); C0 = Matrix(((1, 0, 0, 0), (0, 0, -1, 0), (0, 1, 0, 0), (0, 0, 0, 1))); cache = {}
def me(n):
    if n not in cache:
        z = np.load(f'{D}/{n}.npz'); o = []
        for p, m in (('', MB), ('g', MG)):
            if p+'V' not in z: continue
            q = bpy.data.meshes.new(n+p); q.from_pydata(z[p+'V'].tolist(), [], z[p+'F'].tolist()); l = q.color_attributes.new('c', 'FLOAT_COLOR', 'POINT'); c = np.c_[z[p+'C']**2.2, np.ones(len(z[p+'C']))]; l.data.foreach_set('color', c.ravel()); q.shade_smooth(); sk = f'{D}/{n}.skin.png'
            if not p and os.path.exists(sk): uv = q.uv_layers.new(name='u'); uv.data.foreach_set('uv', z['UV'].ravel()); m = bpy.data.materials.new(n); m.use_nodes = True; bs = m.node_tree.nodes['Principled BSDF']; tx = m.node_tree.nodes.new('ShaderNodeTexImage'); tx.image = bpy.data.images.load(os.path.abspath(sk)); m.node_tree.links.new(tx.outputs[0], bs.inputs['Base Color']); bs.inputs['Roughness'].default_value = .5
            q.materials.append(m); o.append(q)
        cache[n] = o
    return cache[n]
sun = bpy.data.objects.new('s', bpy.data.lights.new('s', 'SUN')); sun.data.energy = 3.2; sun.rotation_euler = (.8, .2, .6); sc.collection.objects.link(sun); w = bpy.data.worlds.new('w'); sc.world = w; w.use_nodes = True; w.node_tree.nodes['Background'].inputs[0].default_value = (.32, .4, .5, 1); w.node_tree.nodes['Background'].inputs[1].default_value = .8
cam = bpy.data.objects.new('c', bpy.data.cameras.new('c')); sc.collection.objects.link(cam); sc.camera = cam; sc.render.resolution_x, sc.render.resolution_y = 640, 520; sc.view_settings.view_transform = 'Standard'; ims = []
for n, parts in SC.items():
    if only and n not in only: continue
    obs = []; P = []
    for m, M in parts:
        for q in me(m): o = bpy.data.objects.new(m, q); o.matrix_world = C0@M; sc.collection.objects.link(o); obs.append(o); P += [o.matrix_world@v.co for v in list(q.vertices)[::7]]
    lo, hi = Vector([min(p[i] for p in P) for i in range(3)]), Vector([max(p[i] for p in P) for i in range(3)]); c = (lo+hi)/2; r = (hi-lo).length/2; (c, r) = (Vector((HD[n][0][0], -HD[n][0][2], HD[n][0][1])), HD[n][1]) if n in HD else (c, r)
    for az, el in VW.get(n, [(35, 18), (95, 10)]):
        d = Vector((math.sin(math.radians(az))*math.cos(math.radians(el)), math.cos(math.radians(az))*math.cos(math.radians(el)), math.sin(math.radians(el)))); cam.location = c+d*r*2.9; cam.rotation_euler = (-d).to_track_quat('-Z', 'Y').to_euler(); f = f'{OUT}_{n}_{az}.png'; sc.render.filepath = f; bpy.ops.render.render(write_still=True); ims.append(f)
    for o in obs: bpy.data.objects.remove(o)
import json; json.dump(ims, open(OUT+'.json', 'w'))
