"""Filme "E se a Ana sair de férias?" (27 s). Mesma linha de comando do filme.py. O logo final vem do filme.py (quadros 528+)."""
import sys, os, numpy as np
import filme as F
from filme import seg, io, oE, mix
FIM = 648; LOGO0 = 504
ESC = [  # (início, fim, linhas)
    (0.0, 3.0, ['E SE A', 'ANA SAIR', 'DE FÉRIAS?']), (3.0, 5.5, ['A PLANILHA', 'SÓ ELA', 'ENTENDE']), (5.5, 8.0, ['O SISTEMA', 'SÓ ELA', 'SABE MEXER']), (8.0, 10.0, ['AÍ ELA', 'SAI']), (18.5, 21.0, ['A NEXA', 'FABRICA', 'ESSA PEÇA'])]
FILA = [('PLANILHA', 1.), ('PEDIDO', 1.12), ('ENTREGA', 1.28), ('CLIENTE', 1.46), ('CAIXA', 1.7)]; ALVO = 1.7
T0, T1, TP = 10.15, 16.0, 15.62; LW = 10.
def tempos(n):
    d = np.r_[.62, np.linspace(.20, .125, n - 2), .30]; return T0 + np.r_[0, np.cumsum(d) * (T1 - T0) / d.sum()]
def chave(f):
    t = f / 24
    if t >= 21: return 1000 + F.chave(min(671, f + 24))
    for a, b, _ in ESC:
        if a <= t < b:
            if a == 0: return f if f < 58 else 58     # a primeira letra balança
            if a == 8: return f if f < 206 else 206 if t < 9.25 else f
            return min(f, int(a * 24) + 15)
    if 17.75 <= t < 18.5: return 426
    return f
def quadro(f, esc, am, arq):
    if f >= 1000: return F.quadro(f - 1000, esc, am, arq)
    import cena as c, letras as l, bpy
    t = f / 24; c.limpa((55, 170), '#ebece4'); l._g.clear(); face = c.mat('preto', c.TINTA, .36, .42); lado = c.mat('branco', '#f4f5ef', .42, .35); lim = c.mat('lima', c.LIMA, .38, .4)
    l.prepara('ABCDEFGHIJLMNOPRSTUVXÉÍÇÓ?', face, lado); dts = (-1 / 96, 0, 1 / 96)
    def caixa(x0, x1, y0, y1, z0, z1, m, M=None):
        import bmesh
        bm = bmesh.new(); bmesh.ops.create_cube(bm, size=1.); [setattr(v, 'co', c.Vector((v.co.x * (x1 - x0), v.co.y * (y1 - y0), v.co.z * (z1 - z0)))) for v in bm.verts]; bmesh.ops.bevel(bm, geom=list(bm.edges), offset=.018, segments=3, affect='EDGES', profile=.5); me = bpy.data.meshes.new('c'); bm.to_mesh(me); bm.free(); me.materials.append(m); [setattr(p, 'use_smooth', True) for p in me.polygons]
        T = lambda d=0: c.Matrix.Translation(((x0 + x1) / 2, (y0 + y1) / 2, (z0 + z1) / 2 + d)); return c.peca(me, [T(d) for d in M] if M else T())
    for a, b, tx in ESC:
        if not a <= t < b: continue
        linhas = []
        for s in tx: L = l.Linha([(s, 1.)], .10, .30); linhas.append((s, LW / (max(q[1] + l.LARG(q[0]) for q in L.L))))
        linhas = [(s, min(h, 3.9)) for s, h in linhas]; z = 1.15 if a == 18.5 else .42; deg = []
        for s, h in linhas[::-1]: deg.append((s, h, z)); z += h * 1.17
        degrau = c.mat('degrau', '#e9ebe4', .8, .15); n = 0
        for k, (s, h, z0) in enumerate(deg):
            y = k * 1.15 * 1.5; prox = deg[k][2]
            caixa(-60, 70, y - .34 * h * .5 + .07, y + 30, prox - 4.5, prox, degrau)
            L = l.Linha([(s, h)], .10, .30); L.mede(face, lado)
            for i, q in enumerate(L.L):
                j = (len(deg) - 1 - k) * 3 + i; M = []
                for d in dts:
                    T = t + d; p = oE(seg(T, a + .02 + j * .02, a + .30 + j * .02)) if a > 0 else 1.; ang = -(1 - p) * np.pi / 2 * .96
                    # entra deitada para trás e se levanta
                    M.append(l.matriz(q, 0, y, prox) @ c.Matrix.Rotation(-ang * -1, 4, 'X')) if a > 0 else M.append(l.matriz(q, max(0, np.radians(3.6) * abs(np.sin(T * 7)) * np.exp(-max(0, T - .2) * .5)) if (k, i) == (1, 0) else 0, y, prox))
                    if a == 8.0 and k == 0 and T > 9.2: M[-1] = l.matriz(q, L.angulos(3 * seg(T, 9.25, 10.05) ** 1.5)[i], y, prox)
                me = q[3]
                if s == 'FABRICA' and q[0] == 'I': me = l.letra('I', lim, lim)[0]
                c.peca(me, M)
        if a == 18.5:   # pintado no chão, na frente do pódio
            cu = bpy.data.curves.new('p', 'FONT'); cu.font = bpy.data.fonts.load(os.path.join(os.path.dirname(os.path.abspath(__file__)), 'InterTight-650.ttf')); cu.body = 'sistemas, agentes de IA e integrações'; cu.align_x = 'CENTER'; cu.size = .535; cu.materials.append(c.mat('tinta-chao', c.TINTA, .8, .1)); o = bpy.data.objects.new('p', cu); o.rotation_euler = (np.pi / 2, 0, 0); o.location = (LW / 2 - .1, -.34 * deg[0][1] * .5 + .07 - .004, .20); c.bpy.context.scene.collection.objects.link(o)
        m = (LW / 2, 0, z * .5 - .15); u = 0.
        # enquadra o bloco inteiro: 10 de largura em ~84% do quadro
        dist = LW / .90 * (1920 / 1080) * 58 / 36; C = ((m[0] + dist * .20, -dist * .955, m[2] + dist * .20), (m[0] + .12, .8, m[2])); c.sol((-.62, .62, -1.05), 2.55, 6); c.camera([C] * 3, 58, None, 8, (0, 0, 1), .0); c.render(arq, esc, am); return
    L = l.Linha(FILA, .17, .36); L.mede(face, lado); n = len(L.L); TQ = tempos(n); muro = L.fim - .02; esp = .62; S = l.Linha([('SUA', ALVO), ('EMPRESA', ALVO)], .10, .30, muro + esp + .55); S.mede(face, lado)
    K = lambda T: float(np.interp(T, TQ, np.arange(n + 1))); A = [L.angulos(K(t + d), muro) for d in dts]
    for i, q in enumerate(L.L): c.peca(q[3], [l.matriz(q, a[i]) for a in A])
    for q in S.L: c.peca(q[3], l.matriz(q, 0))
    if t > TP - .5: caixa(muro, muro + esp, -.42, .42, 0, 2.25, lim, [max(0., (TP - (t + d)) * 30) for d in dts])
    ks = np.mean([K(t + d) for d in np.linspace(-.2, .2, 7)]) ; xs = np.array([q[1] + q[2] * .4 for q in L.L] + [muro + .3]); x = float(np.interp(ks - .1, np.arange(n + 1), xs)); h = float(np.interp(ks, np.arange(n + 1), [q[2] for q in L.L] + [ALVO])); u = io(seg(t, 15.2, 16.0)); v = io(seg(t, 16.35, 17.75)); x = x * (1 - u) + (muro - .2) * u
    w = 4.5 * h; xa = x; w2 = (S.fim - muro) + .35; x2 = (S.fim + muro) / 2 - .12; w = w * (1 - v) + w2 * v; xa = xa * (1 - v) + x2 * v; f_ = 40
    # no caos o mundo tomba; quando a peça segura, volta ao nível com o tranco
    tomba = io(seg(t, 10.0, 11.1)) * (1 - (0 if t < 15.72 else min(1.06, 1 - np.exp(-(t - 15.72) * 6) * np.cos((t - 15.72) * 7)))); rol = -np.radians(46) * tomba; dist = w / .95 * (1920 / 1080) * f_ / 36
    def C_(xx): return ((xx + dist * mix(-.34, .13, v), -dist * mix(.90, .96, v), dist * mix(.22, .20, v) + .35 * h), (xx, 0, .48 * h))
    ax = np.array(C_(xa)[0]) - np.array(C_(xa)[1]); ax /= np.linalg.norm(ax); dr = np.cross((0, 0, 1), ax); dr /= np.linalg.norm(dr); ci = np.cross(ax, dr); cima = ci * np.cos(rol) + dr * np.sin(rol)
    vel = (np.mean([K(t + .0104 + d) for d in np.linspace(-.2, .2, 7)]) - ks) * (1 - u) * (xs[min(n, int(ks) + 1)] - xs[int(min(ks, n - 1))]); c.sol((-.55, .7, -1.05), 2.55, 6); c.camera([C_(xa - vel), C_(xa), C_(xa + vel)], f_, None, 8, tuple(cima), 0.); c.render(arq, esc, am)
if __name__ == '__main__':
    esc, am, D_ = int(sys.argv[1]), int(sys.argv[2]), sys.argv[3]; os.makedirs(D_, exist_ok=True)
    fs = sorted({chave(f) for f in range(FIM)})[int(sys.argv[5])::int(sys.argv[6])] if sys.argv[4] == 'todos' else map(int, sys.argv[4:])
    for f in fs:
        a = f'{D_}/{f:04d}.png'
        if not os.path.exists(a) or sys.argv[4] != 'todos': quadro(f, esc, am, a); print('ok', f, flush=True)
