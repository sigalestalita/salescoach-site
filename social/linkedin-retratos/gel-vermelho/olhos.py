"""Troca só a cor das íris (castanho → verde-acinzentado) numa imagem, direto nos pixels.

  python3 olhos.py entrada.png saida.jpg "cx,cy,r|x,y x,y ..." "cx,cy,r|x,y x,y ..."

Cada olho: centro e raio da íris, e a linha da pálpebra de cima (da esquerda para a direita). A cor só
entra dentro do círculo da íris E abaixo dessa linha, para não vazar para a pálpebra e os cílios.
A pupila e os brilhos ficam como estão."""
import subprocess, sys, numpy as np
from scipy.ndimage import gaussian_filter
ent, sai = sys.argv[1:3]
w, h = map(int, subprocess.run(['identify', '-format', '%w %h', ent], capture_output=True, text=True).stdout.split())
raw = subprocess.run(['convert', ent, '-depth', '8', 'rgb:-'], capture_output=True, check=True).stdout
S = np.frombuffer(raw, np.uint8).astype(np.float32).reshape(h, w, 3) / 255
yy, xx = np.mgrid[0:h, 0:w].astype(np.float32)
lum = S @ np.array([.30, .59, .11], np.float32)
Y = np.array([.30, .59, .11], np.float32)
def tom(rgb):
    t = np.array(rgb, np.float32); return t / (t @ Y)
MEIO, ANEL, CENTRO = tom([102, 118, 82]), tom([60, 76, 58]), tom([138, 130, 82])   # verde-acinzentado, borda, perto da pupila
ALVO = .245                                    # luminância média da íris (um pouco mais escura que a da foto de referência)
O = S.copy()
for arg in sys.argv[3:]:
    c, linha = arg.split('|')
    cx, cy, r = map(float, c.split(','))
    pts = [tuple(map(float, p.split(','))) for p in linha.split()]
    pol = ' '.join(f'{x},{y}' for x, y in pts) + f' {pts[-1][0] + 6},{cy + r + 8} {pts[0][0] - 6},{cy + r + 8}'
    m = subprocess.run(['convert', '-size', f'{w}x{h}', 'xc:black', '-fill', 'white', '-draw', 'polygon ' + pol, '-depth', '8', 'gray:-'],
                       capture_output=True, check=True).stdout
    abaixo = gaussian_filter(np.frombuffer(m, np.uint8).astype(np.float32).reshape(h, w) / 255, .8)
    d = np.sqrt((xx - cx) ** 2 + (yy - cy) ** 2)
    disco = np.clip((r - 1 - d) / 2.0, 0, 1)
    pupila = np.clip((lum - .055) / .05, 0, 1)                 # 0 na pupila
    brilho = 1 - np.clip((lum - .34) / .08, 0, 1)              # 0 nos reflexos
    M = gaussian_filter(disco * abaixo * pupila * brilho, .7)
    base = lum[M > .6].mean()
    L = np.clip(lum * (ALVO / base), 0, ALVO * 1.55)
    k = d / r
    a = np.clip((k - .70) / .30, 0, 1)[..., None]              # borda da íris mais escura
    b = np.clip(1 - abs(k - .42) / .18, 0, 1)[..., None] * .55 # anel mais quente em volta da pupila
    t = MEIO * (1 - a) + ANEL * a
    t = t * (1 - b) + CENTRO * b
    verde = np.clip(L[..., None] * (1 - .22 * a) * t, 0, 1)
    M3 = (M * .94)[..., None]
    O = O * (1 - M3) + verde * M3
open('/tmp/_o.rgb', 'wb').write((O.clip(0, 1) * 255 + .5).astype(np.uint8).tobytes())
subprocess.run(['convert', '-size', f'{w}x{h}', '-depth', '8', 'rgb:/tmp/_o.rgb', '-quality', '94', sai], check=True)
