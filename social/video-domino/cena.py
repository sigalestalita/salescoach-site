"""Estúdio claro, peças e câmera (Blender/Cycles por código)."""
import os, bpy, numpy as np
from mathutils import Matrix, Vector
from fisica import T_, W_
lin = lambda h: tuple(((int(h[i:i + 2], 16) / 255 + .055) / 1.055) ** 2.4 if int(h[i:i + 2], 16) > 10 else int(h[i:i + 2], 16) / 255 / 12.92 for i in (1, 3, 5)) + (1,)
TINTA, OSSO, LIMA = '#10120e', '#f3f4ee', '#d4f969'; _m = {}
def mat(nome, cor, rug=.42, esp=.35, forca=1.):
    if nome in _m: return _m[nome]
    m = bpy.data.materials.new(nome); m.use_nodes = True; b = m.node_tree.nodes['Principled BSDF']; c = lin(cor); b.inputs['Base Color'].default_value = tuple(x * forca for x in c[:3]) + (1,); b.inputs['Roughness'].default_value = rug; b.inputs['Specular IOR Level'].default_value = esp; _m[nome] = m; return m
def molde(nome, corpo, costas, larg=W_):
    import bmesh
    bm = bmesh.new(); bmesh.ops.create_cube(bm, size=1.)
    for v in bm.verts: v.co = Vector(((v.co.x - .5) * T_, v.co.y * larg, v.co.z + .5))
    for f in bm.faces: f.material_index = 1 if abs(f.normal.x) > .9 else 0
    bmesh.ops.bevel(bm, geom=list(bm.edges), offset=.016, segments=3, affect='EDGES', profile=.5, material=0)
    me = bpy.data.meshes.new(nome); bm.to_mesh(me); bm.free(); me.materials.append(corpo); me.materials.append(costas)
    for p in me.polygons: p.use_smooth = True
    return me
def limpa(longe=(60, 220), fundo='#eef0ea'):
    """Estúdio infinito: o chão vira fundo com a distância, sem linha de horizonte."""
    bpy.ops.wm.read_factory_settings(use_empty=True); _m.clear(); s = bpy.context.scene
    w = bpy.data.worlds.new('w'); s.world = w; w.use_nodes = True; nt = w.node_tree; bg = nt.nodes['Background']; bg.inputs[0].default_value = lin('#eef1ec'); bg.inputs[1].default_value = .50
    vis = nt.nodes.new('ShaderNodeBackground'); vis.inputs[0].default_value = lin(fundo); lp = nt.nodes.new('ShaderNodeLightPath'); mx = nt.nodes.new('ShaderNodeMixShader'); nt.links.new(lp.outputs['Is Camera Ray'], mx.inputs[0]); nt.links.new(bg.outputs[0], mx.inputs[1]); nt.links.new(vis.outputs[0], mx.inputs[2]); nt.links.new(mx.outputs[0], nt.nodes['World Output'].inputs[0])
    m = mat('chao', OSSO, .85, .15, .90); nt = m.node_tree; b = nt.nodes['Principled BSDF']; cd = nt.nodes.new('ShaderNodeCameraData'); mr = nt.nodes.new('ShaderNodeMapRange'); mr.interpolation_type = 'SMOOTHERSTEP'; mr.inputs[1].default_value, mr.inputs[2].default_value = longe; em = nt.nodes.new('ShaderNodeEmission'); em.inputs[0].default_value = lin(fundo); mx = nt.nodes.new('ShaderNodeMixShader')
    nt.links.new(cd.outputs['View Distance'], mr.inputs[0]); nt.links.new(mr.outputs[0], mx.inputs[0]); nt.links.new(b.outputs[0], mx.inputs[1]); nt.links.new(em.outputs[0], mx.inputs[2]); nt.links.new(mx.outputs[0], nt.nodes['Material Output'].inputs[0])
    me = bpy.data.meshes.new('chao'); R = 9000; me.from_pydata([(-R, -R, 0), (R, -R, 0), (R, R, 0), (-R, R, 0)], [], [(0, 1, 2, 3)]); me.materials.append(m); o = bpy.data.objects.new('chao', me); s.collection.objects.link(o)
def sol(dir=(-.55, .75, -1.), forca=2.6, ang=9):
    l = bpy.data.lights.new('sol', 'SUN'); l.energy = forca; l.angle = np.radians(ang); l.color = (1, .985, .95); o = bpy.data.objects.new('sol', l); o.rotation_euler = Vector(dir).to_track_quat('-Z', 'Y').to_euler(); bpy.context.scene.collection.objects.link(o)
def pose(x, y, ang, th, h, z=0): return Matrix.Translation((x, y, z)) @ Matrix.Rotation(ang, 4, 'Z') @ Matrix.Rotation(th, 4, 'Y') @ Matrix.Scale(h, 4)
def peca(me, M):
    """M: matrizes em -.25, 0, +.25 quadro (borrão de movimento)."""
    o = bpy.data.objects.new('p', me); bpy.context.scene.collection.objects.link(o); o.rotation_mode = 'QUATERNION'
    if not isinstance(M, (list, tuple)): o.matrix_world = M; return o
    if max(np.abs(np.array(a) - np.array(b)).max() for a, b in zip(M, M[1:])) < 1e-4: o.matrix_world = M[1]; return o
    q0 = None
    for f, m in zip((0, 1, 2), M):
        l, q, e = m.decompose()
        if q0 and q0.dot(q) < 0: q.negate()
        q0 = q; o.location, o.rotation_quaternion, o.scale = l, q, e
        for c in ('location', 'rotation_quaternion', 'scale'): o.keyframe_insert(c, frame=f)
    for fc in o.animation_data.action.fcurves:
        for k in fc.keyframe_points: k.interpolation = 'LINEAR'
    return o
def camera(C, lente=50, foco=None, f=2.8, cima=(0, 0, 1), sobe=0.):
    """C: três (posição, alvo)."""
    cd = bpy.data.cameras.new('c'); cd.lens = lente; cd.sensor_fit = 'VERTICAL'; cd.sensor_height = 36; cd.shift_y = -sobe; cd.clip_end = 2e4; cd.clip_start = .01; o = bpy.data.objects.new('c', cd); o.rotation_mode = 'QUATERNION'; s = bpy.context.scene; s.collection.objects.link(o); s.camera = o; q0 = None
    for fr, (p, a) in zip((0, 1, 2), C):
        p, a = Vector(p), Vector(a); z = (p - a).normalized(); x = Vector(cima).cross(z).normalized(); y = z.cross(x); q = Matrix((x, y, z)).transposed().to_quaternion()
        if q0 and q0.dot(q) < 0: q.negate()
        q0 = q; o.location, o.rotation_quaternion = p, q; o.keyframe_insert('location', frame=fr); o.keyframe_insert('rotation_quaternion', frame=fr)
    for fc in o.animation_data.action.fcurves:
        for k in fc.keyframe_points: k.interpolation = 'LINEAR'
    if foco: cd.dof.use_dof = True; cd.dof.focus_distance = foco; cd.dof.aperture_fstop = f
def render(arq, esc=100, am=24, borrao=True):
    s = bpy.context.scene; r = s.render; r.engine = 'CYCLES'; c = s.cycles; c.device = 'CPU'; c.samples = am; c.use_adaptive_sampling = True; c.adaptive_threshold = .04; c.use_denoising = True; c.denoiser = 'OPENIMAGEDENOISE'; c.denoising_quality = os.environ.get('DQ', 'FAST'); c.max_bounces = 3; c.diffuse_bounces = 2; c.caustics_reflective = c.caustics_refractive = False
    r.use_motion_blur = borrao; r.motion_blur_shutter = 1.; c.motion_blur_position = 'CENTER' if hasattr(c, 'motion_blur_position') else None
    r.threads_mode = 'FIXED'; r.threads = int(os.environ.get('TH', '4')); r.resolution_x, r.resolution_y, r.resolution_percentage = 1080, 1920, esc; s.view_settings.view_transform = 'Standard'; r.image_settings.file_format = 'PNG'; r.image_settings.compression = 5; r.filepath = arq; s.frame_set(1); bpy.ops.render.render(write_still=True)
