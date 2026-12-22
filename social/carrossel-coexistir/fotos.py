# python fotos.py PASTA_DAS_FONTES [NN-lado ...] -> midia/NN-dor.jpg e NN-claro.jpg (metade do card, 540x1440 em 2x)
# Cada foto: largura W em px do card e o ponto (u,v) da foto que cai em (x,y) da metade.
import sys, numpy as np
from PIL import Image, ImageOps
from scipy.ndimage import map_coordinates, gaussian_filter
R = {'01-dor':(2160,.24,.5,270,720),'01-claro':(1300,.5,1,270,1440),'02-dor':(960,.5,.5,270,720),'02-claro':(1000,.3,.5,270,1165),
'03-dor':(1003,.5,.5,270,720),'03-claro':(1700,.4,.22,280,250),'04-dor':(2400,.37,0,300,0),'04-claro':(820,.67,.63,270,1130),
'05-dor':(1500,.57,.6,290,1150),'05-claro':(2165,.24,.5,270,720),'06-dor':(965,.5,.5,270,720),'06-claro':(2165,.35,.5,270,720),
'07-dor':(1000,.67,.65,270,1165),'07-claro':(2175,.5,.5,270,720),'08-dor':(1300,.5,.62,270,1120),'08-claro':(1900,.45,1,270,1440),
'09-dor':(960,.5,.5,270,720),'09-claro':(2005,.5,.5,270,720),'10-dor':(1300,.47,.7,270,1150),'10-claro':(1250,.5,.47,270,720)}
GIRA = {'06-dor'}
GAMA = {'08-claro': .22}
CHAO = {'03-claro': (1000, 1130)}   # entre esses y o chão some no fundo claro
# (preto, branco) de saída: dor fica no escuro da tinta, claro sobe pro osso
for n, (W, u, v, x, y) in R.items():
    if len(sys.argv) > 2 and n not in sys.argv[2:]: continue
    im = ImageOps.exif_transpose(Image.open(f'{sys.argv[1]}/{n}.jpg')).convert('L')
    if n in GIRA: im = im.rotate(90, expand=True)
    a = np.asarray(im, float); h, w = a.shape; e = w / W
    p, q = np.percentile(a, [1, 99]); a = np.clip((a - p) / (q - p), 0, 1)
    X = (np.arange(1080) / 2 - x) * e + u * w; Y = (np.arange(2880) / 2 - y) * e + v * h
    s = max(0, e / 2 - .5) * .6
    g = gaussian_filter(a, s) if s else a
    o = map_coordinates(g, np.meshgrid(Y, X, indexing='ij'), order=1, mode='nearest')
    if Y[0] < 0 or Y[-1] > h - 1:   # onde a foto acaba, o fundo continua macio
        k = gaussian_filter(o, (0, 60), mode='nearest')
        for fora in (np.clip((-Y) / (60 * e), 0, 1), np.clip((Y - h + 1) / (60 * e), 0, 1)): o = o * (1 - fora[:, None]) + k * fora[:, None]
    dor = n.endswith('dor')
    lo, hi = (np.array([12, 14, 10]), np.array([196, 198, 190])) if dor else (np.array([58, 60, 55]), np.array([247, 248, 243]))
    o = o ** GAMA.get(n, 1.35 if dor else .62)
    if n in CHAO:
        i, f = CHAO[n]; t = np.clip((np.arange(2880) / 2 - i) / (f - i), 0, 1)[:, None]; t = t * t * (3 - 2 * t); o = o * (1 - t) + .97 * t
    o = np.clip(o + np.random.default_rng(1).normal(0, .012, o.shape), 0, 1)
    Image.fromarray((lo + (hi - lo) * o[..., None]).astype('uint8')).save(f'midia/{n}.jpg', quality=88)
