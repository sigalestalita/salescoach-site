"""Capa como objeto real: painel com cinco chaves, luz de janela. python capa-objeto.py PASTA saida.png ESC AMOSTRAS"""
import sys, bpy, bmesh, numpy as np
from mathutils import Vector, Matrix
D, sai, esc, am = sys.argv[1], sys.argv[2], int(sys.argv[3]), int(sys.argv[4])
lin = lambda h: tuple(((int(h[i:i + 2], 16) / 255 + .055) / 1.055) ** 2.4 for i in (1, 3, 5)) + (1,)
bpy.ops.wm.read_factory_settings(use_empty=True); S = bpy.context.scene; X = lambda px: (px - 540) / 100; Y = lambda px: (720 - px) / 100
def mat(n, cor, rug, esp=.4, coat=0, relevo=0):
    m = bpy.data.materials.new(n); m.use_nodes = True; nt = m.node_tree; b = nt.nodes['Principled BSDF']; b.inputs['Base Color'].default_value = lin(cor); b.inputs['Roughness'].default_value = rug; b.inputs['Specular IOR Level'].default_value = esp; b.inputs['Coat Weight'].default_value = coat; b.inputs['Coat Roughness'].default_value = .12
    if relevo:
        t = nt.nodes.new('ShaderNodeTexNoise'); t.inputs['Scale'].default_value = 2.2; t.inputs['Detail'].default_value = 9; t.inputs['Roughness'].default_value = .62; g = nt.nodes.new('ShaderNodeBump'); g.inputs['Strength'].default_value = relevo; g.inputs['Distance'].default_value = .12; o = nt.nodes.new('ShaderNodeTexCoord'); nt.links.new(o.outputs['Object'], t.inputs[0]); nt.links.new(t.outputs[0], g.inputs['Height']); nt.links.new(g.outputs[0], b.inputs['Normal'])
    return m
def obj(me, m, loc=(0, 0, 0)):
    o = bpy.data.objects.new('o', me); o.location = loc; S.collection.objects.link(o); me.materials.append(m); return o
def placa(w, h, r, z0, z1, x, y, m, bis=.04, seg=5):
    """Retângulo de cantos redondos extrudado, com chanfro suave."""
    k = 24; pt = [(sx * (w / 2 - r) + r * np.cos(a), sy * (h / 2 - r) + r * np.sin(a)) for sx, sy, a0 in ((1, 1, 0), (-1, 1, 90), (-1, -1, 180), (1, -1, 270)) for a in np.radians(np.linspace(a0, a0 + 90, k))]
    bm = bmesh.new(); f = bm.faces.new([bm.verts.new((*p, z0)) for p in pt]); e = bmesh.ops.extrude_face_region(bm, geom=[f]); topo = [v for v in e['geom'] if isinstance(v, bmesh.types.BMVert)]; bmesh.ops.translate(bm, verts=topo, vec=(0, 0, z1 - z0)); bm.normal_update()
    ar = [q for q in bm.edges if all(v in topo for v in q.verts)]; bmesh.ops.bevel(bm, geom=ar, offset=bis, segments=seg, affect='EDGES', profile=.5); bmesh.ops.recalc_face_normals(bm, faces=bm.faces); me = bpy.data.meshes.new('p'); bm.to_mesh(me); bm.free()
    for p in me.polygons: p.use_smooth = p.area < .2
    return obj(me, m, (x, y, 0))
def decalque(arq, z):
    me = bpy.data.meshes.new('d'); me.from_pydata([(-5.4, -7.2, z), (5.4, -7.2, z), (5.4, 7.2, z), (-5.4, 7.2, z)], [], [(0, 1, 2, 3)]); uv = me.uv_layers.new(); [setattr(uv.data[i], 'uv', q) for i, q in enumerate(((0, 0), (1, 0), (1, 1), (0, 1)))]
    m = mat(arq, '#10120e', .8, .1); nt = m.node_tree; t = nt.nodes.new('ShaderNodeTexImage'); t.image = bpy.data.images.load(f'{D}/{arq}.png'); nt.links.new(t.outputs['Alpha'], nt.nodes['Principled BSDF'].inputs['Alpha']); obj(me, m)
parede = mat('parede', '#e2e3da', .92, .12, 0, .2); osso = mat('osso', '#eceee6', .38, .4); lima = mat('lima', '#d0f75c', .32, .4, .4); botao = mat('botao', '#fdfdfa', .16, .5, .6); fundo = mat('vao', '#c9ccc2', .7)
me = bpy.data.meshes.new('w'); me.from_pydata([(-40, -40, 0), (40, -40, 0), (40, 40, 0), (-40, 40, 0)], [], [(0, 1, 2, 3)]); obj(me, parede)
px0, px1, py0, py1 = 196, 884, 470, 1250; cx, cy = X((px0 + px1) / 2), Y((py0 + py1) / 2); placa((px1 - px0) / 100, (py1 - py0) / 100, .62, 0, .42, cx, cy, osso, .10, 8); zt = .42
for i in range(5):
    y = Y(580 + i * 140); x = X(764)
    placa(1.40, .74, .37, zt - .02, zt + .006, x, y, fundo, .004, 1); placa(1.32, .66, .33, zt - .02, zt + .012, x, y, lima, .006, 2)
    bpy.ops.mesh.primitive_cylinder_add(vertices=96, radius=.40, depth=.36, location=(x + .31, y, zt + .18)); o = bpy.context.object; bm = bmesh.new(); bm.from_mesh(o.data); bmesh.ops.bevel(bm, geom=[e for e in bm.edges if e.verts[0].co.z > 0 and e.verts[1].co.z > 0], offset=.09, segments=8, affect='EDGES', profile=.5); bm.to_mesh(o.data); bm.free(); o.data.materials.append(botao); [setattr(p, 'use_smooth', len(p.vertices) < 20) for p in o.data.polygons]
    if i < 4: placa(5.7, .012, .005, zt - .01, zt + .003, cx, Y(650 + i * 140), fundo, .001, 1)
decalque('parede', .012); decalque('painel', zt + .004)
# janela e folhas entre o sol e a parede: a luz desenha a cena
d = Vector((.62, -.50, -.72)).normalized(); preto = mat('preto', '#000000', 1, 0); H = 13.
proj = lambda x, y: Vector((x, y, 0)) - d * (H / -d.z)
R = bpy.data.collections.new('r'); S.collection.children.link(R)
def sombra(pts):
    me = bpy.data.meshes.new('s'); me.from_pydata([proj(*p) for p in pts], [], [tuple(range(len(pts)))]); o = obj(me, preto); o.visible_camera = False; o.visible_diffuse = False; o.visible_glossy = False
ro = lambda p, a, c: (c[0] + (p[0] - c[0]) * np.cos(a) - (p[1] - c[1]) * np.sin(a), c[1] + (p[0] - c[0]) * np.sin(a) + (p[1] - c[1]) * np.cos(a)); A = np.radians(-14); C0 = (.6, .3); q = lambda x0, x1, y0, y1: sombra([ro(p, A, C0) for p in ((x0, y0), (x1, y0), (x1, y1), (x0, y1))])
q(-40, -4.7, -40, 40); q(5.9, 40, -40, 40); q(-40, 40, 7.4, 40); q(-40, 40, -40, -6.6); q(.42, .70, -40, 40); q(-40, 40, 2.35, 2.60)
rn = np.random.default_rng(5)
def ramo(x, y, a, n=11, L=3.2):
    for i in range(n):
        s = i / (n - 1); bx, by = x + np.cos(a + .35 * s) * s * 4.6, y + np.sin(a + .35 * s) * s * 4.6
        for lado in (-1, 1):
            b = a + .35 * s + lado * (.95 - .35 * s); l = L * (.45 + .55 * np.sin(np.pi * min(1, s * .8 + .2))) * .55 * rn.uniform(.85, 1.1); w = .21; t = np.linspace(0, 1, 9); up = [(bx + np.cos(b) * u * l - np.sin(b) * w * np.sin(np.pi * u ** .8), by + np.sin(b) * u * l + np.cos(b) * w * np.sin(np.pi * u ** .8)) for u in t]; dn = [(bx + np.cos(b) * u * l + np.sin(b) * w * np.sin(np.pi * u ** .8), by + np.sin(b) * u * l - np.cos(b) * w * np.sin(np.pi * u ** .8)) for u in t[::-1][1:-1]]; sombra(up + dn)
ramo(5.6, -8.6, np.radians(104), 10, 4.2); ramo(7.6, -5.6, np.radians(146), 9, 3.8)
l = bpy.data.lights.new('sol', 'SUN'); l.energy = 3.2; l.angle = np.radians(1.25); l.color = (1, .965, .895); o = bpy.data.objects.new('sol', l); o.rotation_euler = d.to_track_quat('-Z', 'Y').to_euler(); S.collection.objects.link(o)
w = bpy.data.worlds.new('w'); S.world = w; w.use_nodes = True; w.node_tree.nodes['Background'].inputs[0].default_value = lin('#e6ebee'); w.node_tree.nodes['Background'].inputs[1].default_value = .45
c = bpy.data.cameras.new('c'); c.type = 'PERSP'; c.sensor_fit = 'VERTICAL'; c.sensor_height = 36; c.lens = 36 * 40 / 14.4; o = bpy.data.objects.new('c', c); o.location = (0, 0, 40); S.collection.objects.link(o); S.camera = o
r = S.render; r.engine = 'CYCLES'; y = S.cycles; y.device = 'CPU'; y.samples = am; y.use_denoising = True; y.max_bounces = 5; y.transparent_max_bounces = 8; r.threads_mode = 'FIXED'; r.threads = 4; r.resolution_x, r.resolution_y, r.resolution_percentage = 1080, 1440, esc; S.view_settings.view_transform = 'Standard'; r.filepath = sai; bpy.ops.render.render(write_still=True)
