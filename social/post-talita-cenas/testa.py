# Iguala a luz da pele da testa, suaviza a passagem da testa para o cabelo e abre o preto chapado do cabelo. O rosto (sobrancelhas para baixo) fica igual.
# Entra img/cena-concreto.jpg e img/cabelo-concreto.png; sai img/cena-testa.jpg e img/cabelo-testa.png. Uso: python testa.py [força 0 a 1]
import sys, cv2, numpy as np
F = float(sys.argv[1]) if len(sys.argv) > 1 else .8
G = lambda a, s: cv2.GaussianBlur(a, (0, 0), s)
c = cv2.imread('img/cena-concreto.jpg').astype(np.float32); g = c.mean(2)
H, W = g.shape
# pele da testa: mancha clara ligada ao meio da testa, acima das sobrancelhas
sob = np.zeros((H, W), np.uint8); cv2.fillPoly(sob, [np.int32([[880, 1130], [925, 1118], [1040, 1100], [1110, 1085], [1220, 1062], [1300, 1085], [1300, 860], [880, 860]])], 1)
p = ((G(g, 3) > 78) & (sob > 0)).astype(np.uint8)
_, rot = cv2.connectedComponents(p); testa = (rot == rot[1010, 1080]).astype(np.uint8)
testa = cv2.morphologyEx(testa, cv2.MORPH_CLOSE, cv2.getStructuringElement(2, (25, 25)))
d = cv2.distanceTransform(1 - testa, 2, 5) - cv2.distanceTransform(testa, 2, 5)  # <0 dentro da testa, >0 no cabelo
# luz da pele igual: tira o resto da sombra de persiana da foto original (faixa em diagonal e têmpora cinza), sem mexer na textura
yy, xx = np.mgrid[:H, :W].astype(np.float32); m = cv2.erode(testa, np.ones((9, 9))).astype(np.float32)
luz = G(g * m, 8) / np.maximum(G(m, 8), 1e-3)
u, v = (xx - 1090) / 200, (yy - 1010) / 120; B = np.stack([np.ones_like(u), u, v, u * u, v * v, u * v], -1); q = m > 0
A, y = B[q][::7], luz[q][::7]; w = np.ones_like(y)
for _ in range(25):  # superfície lisa que segue as partes claras
    k = np.linalg.lstsq(A * w[:, None], y * w, rcond=None)[0]; w = np.where(y > A @ k, 1, .32)
alvo = np.clip(B @ k, 0, np.percentile(y, 97))
peso = G(np.clip((-d - 1) / 9, 0, 1).astype(np.float32), 3) * np.clip((1118 - yy + (xx - 1090) * -.16) / 34, 0, 1)
ganho = 1 + (np.clip(alvo / np.maximum(luz, 30), .97, 1.5) - 1) * peso; c0 = c; c = c * ganho[..., None]
print('ganho na pele', ganho[q].min(), ganho[q].max())
alt = np.clip((1125 - np.mgrid[:H, :W][0]) / 60, 0, 1)  # some antes das sobrancelhas
faixa = np.exp(-(np.clip(d - 6, 0, None) / 17) ** 2) * np.exp(-(np.clip(-d, 0, None) / 12) ** 2) * alt
faixa[(sob == 0) & (np.mgrid[:H, :W][0] > 1062)] = 0
faixa = (G(faixa.astype(np.float32), 7) * F)[..., None]
detalhe = c - G(c, 9); macio = G(c, 15) + detalhe   # a sombra vira degradê, os fios continuam nítidos
n = c * (1 - faixa) + macio * faixa
# cabelo: levanta só as sombras, com mais fio aparecendo
cab = np.clip((d + 4) / 14, 0, 1) * np.clip((260 - d) / 90, 0, 1); cab[np.mgrid[:H, :W][0] > 1700] = 0
esc = np.clip((88 - G(g, 5)) / 60, 0, 1) * cab; esc = (G(esc.astype(np.float32), 8) * F)[..., None]
n = n + esc * (5 + .5 * np.clip(c - G(c, 14), 0, None))
n = np.clip(n, 0, 255)
cv2.imwrite('img/cena-testa.jpg', n.astype(np.uint8), [1, 95])
cb = cv2.imread('img/cabelo-concreto.png', -1); print('camada', cb.shape, 'dif da cena onde opaca', np.abs(cb[..., :3].astype(np.float32) - c0)[cb[..., 3] > 250].mean())
cb[..., :3] = np.where(cb[..., 3:] > 0, np.clip(cb[..., :3] + (n - c0), 0, 255), cb[..., :3]).astype(np.uint8); cv2.imwrite('img/cabelo-testa.png', cb)
if len(sys.argv) > 2: cv2.imwrite(sys.argv[2], np.clip(c * .5 + np.dstack([esc * 90, faixa * 160, (testa[..., None] * 60.)]), 0, 255).astype(np.uint8)[740:1360, 740:1500])
