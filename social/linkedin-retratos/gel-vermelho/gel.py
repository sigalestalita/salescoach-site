"""Retrato "gel vermelho e verde" a partir da FOTO REAL de parede amarela: troca a cor da parede, esquenta a
luz principal, mantém o verde que já existe na foto como luz de preenchimento, escurece a roupa para um
bordô e dá acabamento de filme com borda branca. O rosto não é redesenhado.

  python3 gel.py foto.jpg matte.png "x,y,w,h" "poligono da roupa" saida.jpg   (matte: branco = pessoa)
"""
import subprocess, sys, numpy as np
from scipy.ndimage import gaussian_filter
FOTO, MATTE, CROP, ROUPA, SAIDA = sys.argv[1:6]
x, y, w, h = map(int, CROP.split(','))
B = 46                                   # borda branca
W, H = 2160 - 2 * B, 2700 - 2 * B
rng = np.random.default_rng(5)
def conv(args, n):
    raw = subprocess.run(args, capture_output=True, check=True).stdout
    a = np.frombuffer(raw, np.uint8).astype(np.float32) / 255
    return a.reshape(H, W, 3) if n == 3 else a.reshape(H, W)
rec = ['-crop', f'{w}x{h}+{x}+{y}', '+repage', '-filter', 'Lanczos', '-resize', f'{W}x{H}!', '-depth', '8']
S = conv(['convert', FOTO] + rec + ['rgb:-'], 3)
roupa = conv(['convert', '-size', '1500x2000', 'xc:black', '-fill', 'white', '-draw', 'polygon ' + ROUPA, '-blur', '0x3'] + rec + ['gray:-'], 1)
R, G, Bl = S[..., 0], S[..., 1], S[..., 2]
lum = S @ np.array([.30, .59, .11], np.float32)
yy, xx = np.mgrid[0:H, 0:W].astype(np.float32)
# parede: tudo o que o recorte de fundo não marcou como pessoa
A = conv(['convert', MATTE] + rec + ['gray:-'], 1)
parede = 1 - A
t = np.clip(xx / W, 0, 1)[..., None]
cor = (1 - t) * np.array([.94, .52, .23], np.float32) + t * np.array([.80, .24, .15], np.float32)
sombra = 1 - .30 * np.clip((xx / W - .62) / .38, 0, 1) * np.clip((yy / H - .15) / .5, 0, 1)
fundo = cor * (np.clip(lum / .74, 0, 1.15) ** 1.1)[..., None] * sombra[..., None]
# pessoa: luz principal quente; onde a foto já é verde (G > R) o verde fica, como luz de preenchimento
wv = np.clip((G - R) / .10 + .15, 0, 1)[..., None]
quente = S * np.array([1.40, .86, .92], np.float32)
verde = S * np.array([1.0, .90, .86], np.float32)
P = quente * (1 - wv) + verde * wv
# roupa: bordô escuro, guardando as dobras
dob = np.clip(lum, 0, 1) ** 1.15
bordo = dob[..., None] * np.array([.42, .12, .11], np.float32) + np.array([.035, .012, .012], np.float32)
escuro = np.clip((lum - .14) / .12, 0, 1)[..., None]         # cabelo sobre a roupa continua cabelo
P = P * (1 - roupa[..., None] * escuro) + bordo * roupa[..., None] * escuro
C = P * (1 - parede[..., None]) + fundo * parede[..., None]
# acabamento de filme: pretos levantados e quentes, leve suavidade, halo, grão
C = C * .93 + np.array([.045, .022, .02], np.float32)
halo = gaussian_filter(np.clip(C - .62, 0, 1), (14, 14, 0)) * np.array([1.0, .45, .3], np.float32)
C = gaussian_filter(C, (.9, .9, 0)) + halo * .5
g = gaussian_filter(rng.standard_normal((H, W, 1)).astype(np.float32), (.6, .6, 0)) * .050
gc = gaussian_filter(rng.standard_normal((H, W, 3)).astype(np.float32), (.8, .8, 0)) * .022
C = C + g + gc
C *= (1 - .22 * np.clip(((xx / W - .5) ** 2 + (yy / H - .5) ** 2) * 2.0, 0, 1))[..., None]
tela = np.full((H + 2 * B, W + 2 * B, 3), .965, np.float32); tela[B:B + H, B:B + W] = C.clip(0, 1)
open('/tmp/_g.rgb', 'wb').write((tela.clip(0, 1) * 255 + .5).astype(np.uint8).tobytes())
subprocess.run(['convert', '-size', f'{W + 2 * B}x{H + 2 * B}', '-depth', '8', 'rgb:/tmp/_g.rgb', '-quality', '94', SAIDA], check=True)
