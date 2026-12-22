# python fotos.py PASTA_DAS_FONTES [NN-lado ...] -> midia/NN-esq.jpg e NN-dir.jpg (metade do card, 540x1440 em 2x)
# Cada foto: largura W em px do card e o ponto (u,v) da foto que cai em (x,y) da metade.
import sys, numpy as np
from PIL import Image, ImageOps
from scipy.ndimage import map_coordinates, gaussian_filter, grey_closing
R = {'01-esq':(1300,.5,1,270,1440),'01-dir':(2165,.24,.5,270,720),
'02-esq':(965,.5,.5,270,720),'02-dir':(2700,.42,.25,300,330),'03-esq':(1100,.6,.55,270,850),'03-dir':(1100,.58,.28,290,360),
'04-esq':(2160,.33,.45,270,560),'04-dir':(1800,.6,.27,290,310),'05-esq':(2165,.24,.5,270,720),'05-dir':(850,.52,1,270,1440),
'06-esq':(2300,.47,.36,270,330),'06-dir':(1090,.5,.5,270,720),'07-esq':(2500,.5,.5,270,720),'07-dir':(1000,.5,.6,270,1165),
'08-esq':(2300,.42,.5,270,720),'08-dir':(1400,.55,.65,270,1140),'09-esq':(2400,.25,.42,270,330),'09-dir':(2160,.49,.3,270,300),
'10-esq':(2160,.44,.3,270,330),'10-dir':(2900,.5,.3,270,330)}
GIRA = set()
LIMPA = {'08-esq': (.404, .645, .460, .686)}   # tira a palavra de dentro da caixinha
GAMA = {'02-esq': .9, '06-esq': .8, '07-esq': .55, '08-esq': .5, '10-dir': .85}
CHAO = {}
TETO = {'07-dir': (830, 960)}   # escurece o fundo desfocado acima do telefone
BORRA = {'02-esq': (.5, .74, .95, .88)}   # valor na maquininha
for n, (W, u, v, x, y) in R.items():
    if len(sys.argv) > 2 and n not in sys.argv[2:]: continue
    im = ImageOps.exif_transpose(Image.open(f'{sys.argv[1]}/{n}.jpg')).convert('L')
    if n in GIRA: im = im.rotate(90, expand=True)
    a = np.asarray(im, float); h, w = a.shape; e = w / W
    if n in LIMPA:
        l, t, r, d = (int(c * z) for c, z in zip(LIMPA[n], (w, h, w, h))); a = a.copy(); a[t:d, l:r] = grey_closing(a[t:d, l:r], (25, 25))
    if n in BORRA:
        l, t, r, d = (int(c * z) for c, z in zip(BORRA[n], (w, h, w, h))); a = a.copy(); a[t:d, l:r] = gaussian_filter(a[t:d, l:r], w / 22)
    p, q = np.percentile(a, [1, 99]); a = np.clip((a - p) / (q - p), 0, 1)
    X = (np.arange(1080) / 2 - x) * e + u * w; Y = (np.arange(2880) / 2 - y) * e + v * h
    s = max(0, e / 2 - .5) * .6
    g = gaussian_filter(a, s) if s else a
    o = map_coordinates(g, np.meshgrid(Y, X, indexing='ij'), order=1, mode='nearest')
    if Y[0] < 0 or Y[-1] > h - 1:   # onde a foto acaba, o fundo continua macio
        k = gaussian_filter(o, (0, 60), mode='nearest')
        for fora in (np.clip((-Y) / (60 * e), 0, 1), np.clip((Y - h + 1) / (60 * e), 0, 1)): o = o * (1 - fora[:, None]) + k * fora[:, None]
    dor = n.endswith('dir') != n.startswith('10')   # no card 10 o problema está à esquerda
    lo, hi = (np.array([12, 14, 10]), np.array([196, 198, 190])) if dor else (np.array([58, 60, 55]), np.array([247, 248, 243]))
    o = o ** GAMA.get(n, 1.35 if dor else .62)
    if n in TETO:
        i, f = TETO[n]; o = o * np.clip((np.arange(2880) / 2 - i) / (f - i), 0, 1)[:, None]
    if n in CHAO:
        i, f = CHAO[n]; t = np.clip((np.arange(2880) / 2 - i) / (f - i), 0, 1)[:, None]; t = t * t * (3 - 2 * t); o = o * (1 - t) + .97 * t
    o = np.clip(o + np.random.default_rng(1).normal(0, .012, o.shape), 0, 1)
    Image.fromarray((lo + (hi - lo) * o[..., None]).astype('uint8')).save(f'midia/{n}.jpg', quality=88)
