# Suaviza a passagem da testa para o cabelo e abre o preto chapado do cabelo. O rosto (sobrancelhas para baixo) fica igual.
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
alt = np.clip((1125 - np.mgrid[:H, :W][0]) / 60, 0, 1)  # some antes das sobrancelhas
faixa = np.exp(-(np.clip(d - 6, 0, None) / 34) ** 2) * np.exp(-(np.clip(-d - 2, 0, None) / 22) ** 2) * alt
faixa[(sob == 0) & (np.mgrid[:H, :W][0] > 1062)] = 0
faixa = (G(faixa.astype(np.float32), 7) * F)[..., None]
detalhe = c - G(c, 9); macio = G(c, 24) + detalhe * .95   # a sombra vira degradê, os fios continuam nítidos
n = c * (1 - faixa) + macio * faixa
# cabelo: levanta só as sombras, com mais fio aparecendo
cab = np.clip((d + 4) / 14, 0, 1) * np.clip((260 - d) / 90, 0, 1); cab[np.mgrid[:H, :W][0] > 1700] = 0
esc = np.clip((88 - G(g, 5)) / 60, 0, 1) * cab; esc = (G(esc.astype(np.float32), 8) * F)[..., None]
n = n + esc * (13 + .45 * np.clip(c - G(c, 14), 0, None))
n = np.clip(n, 0, 255)
cv2.imwrite('img/cena-testa.jpg', n.astype(np.uint8), [1, 95])
k = cv2.imread('img/cabelo-concreto.png', -1); print('camada', k.shape, 'dif da cena onde opaca', np.abs(k[..., :3].astype(np.float32) - c)[k[..., 3] > 250].mean())
k[..., :3] = np.where(k[..., 3:] > 0, np.clip(k[..., :3] + (n - c), 0, 255), k[..., :3]).astype(np.uint8); cv2.imwrite('img/cabelo-testa.png', k)
if len(sys.argv) > 2: cv2.imwrite(sys.argv[2], np.clip(c * .5 + np.dstack([esc * 90, faixa * 160, (testa[..., None] * 60.)]), 0, 255).astype(np.uint8)[740:1360, 740:1500])
