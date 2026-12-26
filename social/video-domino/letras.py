"""Letras como dominós: malha 3D de cada letra e tombo com contato exato entre as silhuetas (fecho convexo)."""
import os, bpy, numpy as np
from mathutils import Matrix, Vector
FONTE = os.path.join(os.path.dirname(os.path.abspath(__file__)), 'InterTight-800.ttf'); _g = {}
def fecho(p):
    p = sorted(set(map(tuple, np.round(p, 4)))); c = lambda o, a, b: (a[0] - o[0]) * (b[1] - o[1]) - (a[1] - o[1]) * (b[0] - o[0]); r = []
    for q in (p, p[::-1]):
        m = []
        for x in q:
            while len(m) > 1 and c(m[-2], m[-1], x) <= 0: m.pop()
            m.append(x)
        r += m[:-1]
    return np.array(r)
def letra(ch, face, lado, prof=.34):
    """-> (malha, fecho, largura). Altura de maiúscula = 1, base em z = 0, x de 0 à largura, frente em -y."""
    k = (ch, face.name, prof)
    if k in _g: return _g[k]
    cu = bpy.data.curves.new('t', 'FONT'); cu.font = bpy.data.fonts.load(FONTE, check_existing=True); cu.body = ch; cu.resolution_u = 6; H = .727; cu.extrude = prof * H / 2; cu.bevel_depth = .011; cu.bevel_resolution = 2
    o = bpy.data.objects.new('t', cu); bpy.context.scene.collection.objects.link(o); bpy.context.view_layer.update(); me = bpy.data.meshes.new_from_object(o.evaluated_get(bpy.context.evaluated_depsgraph_get())); bpy.data.objects.remove(o)
    me.transform(Matrix.Rotation(np.pi / 2, 4, 'X')); v = np.array([x.co for x in me.vertices]); me.transform(Matrix.Scale(1 / H, 4) @ Matrix.Translation((-v[:, 0].min(), 0, 0))); v = np.array([x.co for x in me.vertices])
    me.materials.clear(); me.materials.append(lado); me.materials.append(face)
    for p in me.polygons: p.material_index = 1 if abs(p.normal.y) > .98 else 0; p.use_smooth = False
    _g[k] = (me, fecho(np.c_[v[:, 0], np.maximum(v[:, 2], 0)]), v[:, 0].max()); return _g[k]
def gira(P, h, a):
    """Tomba o fecho para a direita: gira no apoio mais à direita e assenta no chão."""
    P = P * h; q = P[P[:, 1] < .03 * h]; piv = np.array([q[:, 0].max(), 0.]); c, s = np.cos(a), np.sin(a); d = P - piv; R = np.c_[c * d[:, 0] + s * d[:, 1], -s * d[:, 0] + c * d[:, 1]]; sobe = -R[:, 1].min(); return R + piv + [0, sobe], piv, sobe
def cruza(A, B):
    if A[:, 0].max() <= B[:, 0].min(): return False
    for P in (A, B):
        e = np.roll(P, -1, 0) - P; n = np.c_[e[:, 1], -e[:, 0]]; a, b = A @ n.T, B @ n.T
        if ((a.min(0) >= b.max(0) - 1e-6) | (b.min(0) >= a.max(0) - 1e-6)).any(): return False
    return True
class Linha:
    """Palavras em fila. itens: [(texto, altura)]; vao e entre em alturas."""
    def __init__(s, itens, vao=.15, entre=.42, x0=0., larg=None):
        s.L = []; x = x0
        for tx, h in itens:
            for ch in tx:
                if ch == ' ': x += (entre - vao) * h; continue
                s.L.append([ch, x, h, None, None]); x += h * (LARG(ch) + vao)
            x += (entre - vao) * h
        s.fim = x
    def mede(s, face, lado):
        for l in s.L: l[3], l[4], _ = letra(l[0], face, lado)
    def angulos(s, K, muro=None, n0=0):
        """K: frente da onda (letra + fração). muro: x da peça que segura."""
        n = len(s.L); th = np.zeros(n)
        if K <= 0: return th
        pol = lambda i, a: gira(s.L[i][4], s.L[i][2], a)[0] + [s.L[i][1], 0]
        def encosta(i, viz, teto=np.pi / 2):
            a, b = 0., teto
            if not cruza(pol(i, b), viz): return b
            for _ in range(15):
                m = (a + b) / 2
                if cruza(pol(i, m), viz): b = m
                else: a = m
            return a
        M = np.array([[muro, 0], [muro + 2, 0], [muro + 2, 9], [muro, 9]]) if muro else None
        k = min(int(K), n - 1); u = min(K - k, 1.)
        lim = encosta(k, pol(k + 1, 0) if k < n - 1 else M) if k < n - 1 or M is not None else np.pi / 2; th[k] = lim * u ** (2.1 if k == 0 else 1.6)
        for i in range(k - 1, max(-1, k - 16), -1): th[i] = encosta(i, pol(i + 1, th[i + 1]), max(th[i + 1] + .7, .3) if th[i + 1] < 1.2 else np.pi / 2)
        for i in range(0, max(0, k - 15)): th[i] = np.pi / 2 * .97
        return th
_l = {}
def LARG(ch):
    if ch not in _l: raise KeyError(ch)
    return _l[ch]
def prepara(txt, face, lado):
    for ch in set(txt) - {' '}: _l[ch] = letra(ch, face, lado)[2]
def matriz(l, a, y=0, z=0, dz=0):
    _, piv, sobe = gira(l[4], l[2], a); h = l[2]
    return Matrix.Translation((l[1] + piv[0], y, z + sobe + dz)) @ Matrix.Rotation(a, 4, 'Y') @ Matrix.Translation((-piv[0], 0, 0)) @ Matrix.Scale(h, 4)
