# Fundo contínuo (a luz atravessa os 8 cards ao deslizar) + cartão de vidro com refração calculada.
# python fundo-vidro.py natal  ->  midia/natal-a-1.jpg (escuro) e natal-b-1.jpg (claro)...; o tamanho do cartão vem de midia/<id>-caixas.json (premium.cjs medir)
import json
import sys
import numpy as np
from multiprocessing import Pool
from scipy.ndimage import map_coordinates as mc, gaussian_filter, zoom
from PIL import Image

S = 2
W, H = 1080 * S, 1350 * S
R = 56
ID = sys.argv[1] if len(sys.argv) > 1 else 'natal'
CAIXAS = json.load(open(f'midia/{ID}-caixas.json'))
# (centro x, centro y, raio, queda, força) na panorâmica de 8640 px
ARCOS = [(1500, 1900, 1180, 330, .42), (1750, 2050, 860, 260, .62), (3300, -760, 1250, 330, .40),
         (3650, -820, 900, 250, .60), (5300, 1980, 1240, 340, .42), (5620, 2080, 880, 250, .62),
         (7350, -700, 1230, 330, .40), (7700, -760, 900, 250, .60), (9050, 1900, 1150, 320, .45)]


def lin(c):
    return (np.array(c) / 255.) ** 2.2


def ss(a, b, v):
    t = np.clip((v - a) / (b - a), 0, 1)
    return t * t * (3 - 2 * t)


def gf(a, s):  # desfoque grande em 1/4 do tamanho: mesmo resultado, bem mais rápido
    q = a.reshape(H // 4, 4, W // 4, 4).mean((1, 3))
    return zoom(gaussian_filter(q, s / 4, mode='nearest'), 4, order=1, grid_mode=True, mode='nearest')


def sdf(X, Y, b, r):
    x0, y0, w, h = b
    qx = np.abs(X - x0 - w / 2) - w / 2 + r
    qy = np.abs(Y - y0 - h / 2) - h / 2 + r
    return np.hypot(np.maximum(qx, 0), np.maximum(qy, 0)) + np.minimum(np.maximum(qx, qy), 0) - r


def um(arg):
    v, n = arg
    claro, BOX = v == 'b', CAIXAS[n]
    y, x = np.mgrid[0:H, 0:W].astype(np.float32)
    X, Y = x / S, y / S
    P = X + n * 1080
    luz = np.zeros((H, W), np.float32)
    for cx, cy, r, q, f in ARCOS:
        d = r - np.hypot(P - cx, Y - cy)
        e = ss(-1.2, 1.2, d)
        ang = .45 + .55 * np.sin(np.arctan2(Y - cy, P - cx) * 2 + cx * .01) ** 2
        luz = luz * (1 - e * .55) + e * np.exp(-np.clip(d, 0, None) / q * 2.1) * f * ang
    img = lin([16, 18, 14]) + luz[..., None] * lin([243, 244, 238])
    if claro:
        img = lin([243, 244, 238]) * (1 - np.clip(luz * 1.05, 0, .62))[..., None]
    d = sdf(X, Y, BOX, R)
    m = ss(.6, -.6, d)[..., None]
    sombra = gf(ss(.6, -.6, sdf(X, Y - 26, BOX, R)), 30 * S)[..., None]
    img = img * (1 - sombra * (1 - m) * (.16 if claro else .6))
    gy, gx = np.gradient(d, 1 / S)
    inc = np.clip(1 + d / 40, 0, 1) ** 2.6
    fosco = np.stack([gf(img[..., k], 30 * S) for k in range(3)], -1)
    f = fosco * (1 - inc[..., None]) + img * inc[..., None]
    o = np.zeros_like(img)
    for k, c in enumerate((.94, 1., 1.07)):
        a = inc * 80 * c * S
        o[..., k] = mc(f[..., k], [y - gy * a, x - gx * a], order=1, mode='nearest')
    if claro:
        k = (.74 * (1 - inc * .6))[..., None]
        o = o * (1 - k) + k
    else:
        o = o * (1 - .5 * (1 - inc * .75))[..., None] + .011
    nn = -(gx * .55 + gy * .83)
    fio = np.exp(-((d + 1.4) / 1.1) ** 2)
    brilho = fio * (np.clip(nn, 0, 1) ** 1.6 * .8 + np.clip(-nn, 0, 1) ** 2.4 * .45 + .06)
    o += (brilho + inc ** 2 * np.clip(nn, 0, 1) ** 2 * .07)[..., None]
    if claro:  # fio de sombra por fora do aro branco
        img = img * (1 - .16 * np.exp(-((d - 1) / 1.3) ** 2))[..., None]
    img = img * (1 - m) + o * m
    o = np.clip(img, 0, 1) ** (1 / 2.2) * 255 + np.random.default_rng(n).normal(0, 1.5, (H, W, 1))
    Image.fromarray(np.clip(o, 0, 255).astype('uint8')).save(f'midia/{ID}-{v}-{n + 1}.jpg', quality=93, subsampling=0)


if __name__ == '__main__':
    with Pool(3) as p:
        p.map(um, [(v, n) for v in 'ab' for n in range(len(CAIXAS))])
