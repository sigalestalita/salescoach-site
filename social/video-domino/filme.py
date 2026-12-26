"""Filme "A peça" (28 s, 24 q/s). python filme.py ESC AMOSTRAS PASTA q1 q2 ... | python filme.py ESC AMOSTRAS PASTA todos parte total"""
import sys, os, numpy as np
from fisica import *
FIM = 672; seg = lambda t, a, b: float(np.clip((t - a) / (b - a), 0, 1)); io = lambda u: u * u * (3 - 2 * u); oE = lambda u: 1 - (1 - u) ** 3; mix = lambda a, b, u: np.array(a, float) * (1 - u) + np.array(b, float) * u
N = 60; H, D, SS = fila(N, 1., 1.042); D[-1] += T_ * H[-1]; FIMP = np.arcsin(.5) - .004
RETA, RAIO = 11., 17.
def caminho(s):
    if s < RETA: return s, 0., 0.
    a = (s - RETA) / RAIO
    if a < np.pi: return RETA + RAIO * np.sin(a), RAIO - RAIO * np.cos(a), a
    return RETA - (s - RETA - np.pi * RAIO), 2 * RAIO, np.pi
POS = [caminho(s) for s in SS]
# tempo em que cada peça começa a cair: demora na primeira, acelera, e as gigantes caem pesadas
T0, T1 = 11.0, 17.0
_d = np.r_[1.25, .055 * H[1:] ** .28]; _d[1:] *= (T1 - T0 - 1.25 - .55) / _d[1:-1].sum(); _d[-1] = .55; TQ = T0 + np.r_[0, np.cumsum(_d)]
def frente(t): return float(np.interp(t, TQ, np.arange(N + 1)))
# logo em planta
LOGO = [[(8, 139), (8, 12), (175, 139), (175, 12)], [(366, 12), (200, 12), (200, 139), (366, 139)], [(207, 75), (366, 75)], [(390, 12), (558, 139)], [(558, 12), (390, 139)], [(580, 139), (685, 12), (792, 139)], [(618, 95), (755, 95)]]
LI = [22.55, 22.95, 23.35, 23.5, 23.75, 23.95, 24.45]; LV = 560.   # início e velocidade (unidades do logo por s)
def trechos():
    o = []
    for C, t0 in zip(LOGO, LI):
        for a, b in zip(C, C[1:]): L = np.hypot(b[0] - a[0], b[1] - a[1]); o.append((a, b, L, t0)); t0 += L / LV
    return o
def cena(t, c, me, dt=1 / 96):
    """Monta as peças do instante t."""
    if t < 22:
        def th(x):
            if x < T0: a = cadeia(H, D, 0); a[0] = np.radians(2.6) * np.sin(x * 7.5) * np.exp(-((x % 3.5) * .55)) * (x < 3) + (np.radians(1.2) * abs(np.sin(x * 11)) if 6.5 <= x < 11 else 0); return a
            if x < 19.6: return cadeia(H, D, frente(min(x, 17.0)), FIMP)
            u = io(seg(x, 19.6, 21.7)); return cadeia(H, D, N * (1 - u), FIMP)
        A = [th(t + k * dt) for k in (-1, 0, 1)]
        for i in range(N): x, y, g = POS[i]; c.peca(me['b'], [c.pose(x, y, g, a[i], H[i]) for a in A])
        # a peça lima entra no lugar exato, um instante antes
        x, y, g = caminho(SS[-1] + D[-1]); cai = lambda x_: 0. if x_ > 16.62 else 14 * (16.62 - x_) ** 1.0 * 6
        if t > 16.0:
            def lp(x_):
                bal = np.radians(3.2) * np.exp(-(x_ - 17) * 5) * np.sin((x_ - 17) * 16) if x_ > 17 else 0
                return c.pose(x, y, g, max(0, bal), H[-1] * 1.0, max(0., cai(x_)))
            c.peca(me['l'], [lp(t + k * dt) for k in (-1, 0, 1)])
        return
    P = 11.6; h = 14.6
    for a, b, L, t0 in trechos():
        n = max(2, int(round((L - 9) / P)) + 1); hh = np.full(n, h); pas = (L - 9) / (n - 1); DD = np.full(n, pas); g = np.arctan2(-(b[1] - a[1]), b[0] - a[0]); ux, uy = (b[0] - a[0]) / L, (b[1] - a[1]) / L; esp = pas * .98
        for j in range(n):
            s = -2 + j * pas; q = a[0] + ux * s - 400, -(a[1] + uy * s - 75); M = []
            for k in (-1, 0, 1):
                u = seg(t + k * dt, t0 + (s + 2) / LV, t0 + (s + 2) / LV + .16); M.append(c.pose(q[0], q[1], g, np.pi / 2 * u ** 1.6 * .985, h, .0 + (n - j) * .012))
            c.peca(me['g'], M)
def chave(f):
    """Planos parados usam uma imagem só (o avanço lento da câmera entra na montagem)."""
    if f < 72: return f // 2 * 2
    for a, b, k in ((156, 192, 174), (192, 228, 210), (228, 264, 246), (432, 470, 432), (612, 672, 612)):
        if a <= f < b: return k
    return f
def cam(t):
    """(posição, alvo), lente, abertura, foco, cima"""
    zz = (0, 0, 1)
    if t < 3.0: u = .5; return (mix((3.5, -4.0, 1.25), (2.9, -3.3, 1.1), u), mix((.12, .0, .72), (.1, 0, .68), u)), 60, 1.8, None, zz
    if t < 6.5: u = io(seg(t, 3.0, 6.3)); return (mix((2.2, -5.2, 1.5), (3, -74, 36), u), mix((.6, 0, .8), (4.5, 19, 4), u)), mix(50, 46, u), None, None, zz
    if t < 8: u = (t - 6.5) / 1.5; i = 6; x = POS[i][0]; return (mix((x + 4.2, -4.9, 2.5), (x + 3.4, -5.2, 2.5), u), (x, 0, .75)), 60, 2., None, zz
    if t < 9.5: u = (t - 8) / 1.5; x, y, g = POS[34]; return (mix((x + 13, y - 16.5, 1.5), (x + 13.6, y - 15.5, 1.9), u), (x, y, 2.5)), 46, 4., None, zz
    if t < 11: u = (t - 9.5) / 1.5; x, y, g = POS[50]; return (mix((x - 13, y - 21, 2.), (x - 11.5, y - 21.5, 2.4), u), (x - 2, y, 5.6)), 40, None, None, zz
    if t < 12.3: u = .5; return (mix((3.6, -4.2, 1.5), (3.4, -3.9, 1.45), u), (.5, 0, .7)), 58, 2., None, zz
    if t < 16.35:
        k_ = np.mean([frente(t + d) for d in (-.12, -.06, 0, .06, .12)]) - 1.2; s = np.interp(k_, np.arange(N), SS); x, y, g = caminho(s); h = np.interp(k_, np.arange(N), H); e = io(seg(t, 12.3, 15.6))
        d = np.array([.5, -1., 0]) if g < .01 else None; al = np.radians(np.interp(g, [0, np.pi], [-70, -64])); q_ = min(h, 3.6) + .3 * max(0, h - 3.6); r = 5.6 * q_ + 1.6; return ((x + r * np.cos(al), y + r * np.sin(al), 2.5 * q_ * (1 - .45 * io(seg(h, 3.6, 9))) + .5), (x, y, .45 * h)), 46, None, None, zz
    if t < 22:
        x, y, g = caminho(SS[-1] + D[-1]); h = H[-1]; u = oE(seg(t, 16.35, 17.9)); v = io(seg(t, 19.5, 21.9)); p0, a0 = (x + 3.2 * h, y - 5.4 * h, 1.35 * h), (x + 1.0 * h, y, .55 * h); p1, a1 = (x + 2.7 * h, y - 4.9 * h, 1.3 * h), (x + .72 * h, y, .55 * h); p2, a2 = (x + 3.6 * h, y - 8.6 * h, 3.2 * h), (x + 1.6 * h, y + .2 * h, .5 * h)
        return (mix(mix(p0, p1, u), p2, v), mix(mix(a0, a1, u), a2, v)), 44, None, None, zz
    e = oE(seg(t, 22, 25.4)); return (mix((-40, -1150, 2650), (0, -14, 3440), e), mix((-20, 0, 0), (0, -14, 0), e)), 70, None, None, (0, 1, 0)
def quadro(f, esc, am, arq):
    import cena as c
    t = f / 24; c.limpa(*(((9000, 18000), '#eef0ea') if t >= 22 else ((14, 60),) if t < 3 or 6.5 <= t < 8 or 11 <= t < 12.3 else ((60, 260),))); k = c.mat('branco', '#f4f5ef', .4, .35); p = c.mat('preto', c.TINTA, .34, .45); l = c.mat('lima', c.LIMA, .36, .4); q = c.mat('some', '#eef0e8', .7, .1)
    me = {'b': c.molde('b', k, p), 'l': c.molde('l', l, l), 'g': c.molde('g', p, p)}
    if t >= 22: me['g'] = c.molde('g', q, p, .84); 
    cena(t, c, me); C = [cam(t + d / 96)[0] if cam(t + d / 96)[1] is not None and abs(np.array(cam(t + d / 96)[0][0]) - np.array(cam(t)[0][0])).max() < 60 and int(t * 24) == int((t) * 24) else cam(t)[0] for d in (-.99, 0, .99)]
    _, le, fs, fo, up = cam(t); le = float(le); fo = float(np.linalg.norm(np.array(C[1][0]) - np.array(C[1][1])))
    # corte seco não borra
    for i in (0, 2):
        if np.abs(np.array(C[i][0]) - np.array(C[1][0])).max() > .35 * fo: C[i] = C[1]
    c.sol(*(((-.75, .55, -1.05), 2.55, 6) if t < 22 else ((-.6, -.6, -1.), 2.5, 9))); c.camera(C, le, fo if fs else None, fs or 8, up, 0. if t >= 22 else .13 if 3 <= t < 6.5 or 12.3 <= t else .2); c.render(arq, esc, am)
if __name__ == '__main__':
    esc, am, D_ = int(sys.argv[1]), int(sys.argv[2]), sys.argv[3]; os.makedirs(D_, exist_ok=True)
    fs = sorted({chave(f) for f in range(FIM)})[int(sys.argv[5])::int(sys.argv[6])] if sys.argv[4] == 'todos' else map(int, sys.argv[4:])
    for f in fs:
        a = f'{D_}/{f:04d}.png'
        if not os.path.exists(a) or sys.argv[4] != 'todos': quadro(f, esc, am, a); print('ok', f, flush=True)
