"""Encaixa a tela do sistema (img/tela.png) na tela do notebook de uma foto com a tela em verde de recorte.

  python3 montar.py foto.png img/tela.png img/cena.jpg

1. acha a região verde e ajusta uma reta a cada lado dela (os cantos da tela são o cruzamento das retas,
   o que ignora o arredondamento dos cantos);
2. leva a tela para esse quadrilátero por perspectiva (ImageMagick, com filtro de reamostragem);
3. passa a foto para P&B, clareia o fundo até o branco e cola a tela por cima, sem sobra de verde."""
import subprocess, sys, numpy as np
from scipy.ndimage import binary_dilation, binary_erosion, label, gaussian_filter
foto, tela, saida = sys.argv[1:4]
w, h = map(int, subprocess.run(['identify', '-format', '%w %h', foto], capture_output=True, text=True).stdout.split())
raw = subprocess.run(['convert', foto, '-depth', '8', 'rgb:-'], capture_output=True, check=True).stdout
S = np.frombuffer(raw, np.uint8).astype(np.float32).reshape(h, w, 3)
R, G, B = S[..., 0], S[..., 1], S[..., 2]
verde = (G > 120) & (G > R * 1.5) & (G > B * 1.5)
rot, n = label(verde)
verde = rot == (np.bincount(rot.ravel())[1:].argmax() + 1)          # maior mancha verde = a tela
ys, xs = np.where(verde & ~binary_erosion(verde))                    # contorno
P = np.stack([xs, ys], 1).astype(np.float64)
ext = [P[(P[:, 0] + P[:, 1]).argmin()], P[(P[:, 0] - P[:, 1]).argmax()], P[(P[:, 0] + P[:, 1]).argmax()], P[(P[:, 0] - P[:, 1]).argmin()]]  # TL TR BR BL
def reta(a, b):
    d = b - a; L = np.linalg.norm(d); d /= L
    t = (P - a) @ d; dist = np.abs((P - a) @ np.array([-d[1], d[0]]))
    pts = P[(t > L * .15) & (t < L * .85) & (dist < L * .03)]
    c = pts.mean(0); _, _, vt = np.linalg.svd(pts - c)
    return c, vt[0]
def cruza(r1, r2):
    (c1, d1), (c2, d2) = r1, r2
    s = np.linalg.solve(np.array([d1, -d2]).T, c2 - c1)
    return c1 + d1 * s[0]
lados = [reta(ext[i], ext[(i + 1) % 4]) for i in range(4)]            # topo, direita, base, esquerda
Q = [cruza(lados[3], lados[0]), cruza(lados[0], lados[1]), cruza(lados[1], lados[2]), cruza(lados[2], lados[3])]
print('cantos da tela (TL TR BR BL):', [tuple(np.round(q, 1)) for q in Q])
tw, th = map(int, subprocess.run(['identify', '-format', '%w %h', tela], capture_output=True, text=True).stdout.split())
pares = ' '.join(f'{sx},{sy} {q[0]:.2f},{q[1]:.2f}' for (sx, sy), q in zip([(0, 0), (tw, 0), (tw, th), (0, th)], Q))
ov = subprocess.run(['convert', tela, '-alpha', 'set', '-virtual-pixel', 'transparent', '-background', 'none',
                     '-define', f'distort:viewport={w}x{h}+0+0', '-distort', 'Perspective', pares, '-depth', '8', 'rgba:-'],
                    capture_output=True, check=True).stdout
U = np.frombuffer(ov, np.uint8).astype(np.float32).reshape(h, w, 4)
# foto em P&B, fundo até o branco
g = S @ np.array([.30, .59, .11], np.float32)
g = np.clip((g - 8) / (243 - 8), 0, 1) * 255
base = np.repeat(g[..., None], 3, 2)
zona = binary_dilation(verde, iterations=max(2, w // 500))           # tela + filete em volta: vira borda escura
base[zona] = np.array([12, 13, 11], np.float32)
a = U[..., 3:4] / 255
# brilho discreto de vidro, na diagonal
yy, xx = np.mgrid[0:h, 0:w].astype(np.float32)
u = ((xx - Q[0][0]) / (Q[1][0] - Q[0][0]) + (yy - Q[0][1]) / (Q[3][1] - Q[0][1]))
brilho = np.clip(1 - u / .75, 0, 1)[..., None] * 14
out = base * (1 - a) + np.clip(U[..., :3] + brilho, 0, 255) * a
open('/tmp/_m.rgb', 'wb').write(out.clip(0, 255).astype(np.uint8).tobytes())
subprocess.run(['convert', '-size', f'{w}x{h}', '-depth', '8', 'rgb:/tmp/_m.rgb', '-quality', '93', saida], check=True)
