# Papel preto: relevo de fibras e grão com luz rasante, tudo gerado aqui.
# python textura-preta.py  ->  midia/preto-1.jpg ... preto-8.jpg (2160x2700)
import numpy as np
from scipy.ndimage import gaussian_filter as gf, map_coordinates as mc
from PIL import Image

W, H = 2160, 2700
rng = np.random.default_rng(24)


def n(a):
    return (a - a.mean()) / a.std()


# uma folha maior que o card; cada card usa um pedaço dela
A, L = H + 800, W + 1400
grao = n(gf(rng.normal(size=(A, L)), 1.3))
polpa = n(gf(rng.normal(size=(A, L)), 5))
fibra = np.zeros((A, L))
y, x = np.mgrid[0:A, 0:L].astype(np.float32)
for ang in (.35, 1.4, 2.5):  # fios em direções diferentes, levemente curvos
    base = n(gf(rng.normal(size=(A, L)), (1.2, 26)))
    onda = 60 * np.sin(x / 700 + ang) + 40 * np.sin(y / 500 + 2 * ang)
    c, s = np.cos(ang), np.sin(ang)
    fibra += mc(base, [(-s * x + c * y + onda) % (A - 1), (c * x + s * y) % (L - 1)], order=1)
relevo = grao * .55 + polpa * .9 + n(fibra) * .3
gy, gx = np.gradient(gf(relevo, .8))
luz = n(-(gx * .6 + gy * .8))
manchas = n(gf(rng.normal(size=(A // 20, L // 20)), 9)).repeat(20, 0).repeat(20, 1)
manchas = n(gf(manchas, 40))

for i in range(8):
    oy, ox = rng.integers(0, A - H - 20), rng.integers(0, L - W - 20)
    r = np.s_[oy:oy + H, ox:ox + W]
    m = manchas[:H, :W] if manchas[r].shape != (H, W) else manchas[r]
    v = 1 + luz[r] * .24 + m * .05
    img = np.array([13, 13.5, 12.5]) * np.clip(v, .2, 2.6)[..., None]
    Image.fromarray(np.clip(img, 0, 255).astype('uint8')).save(f'midia/preto-{i + 1}.jpg', quality=93, subsampling=0)
