"""Troca só a cor das íris (castanho → verde) numa imagem, direto nos pixels.
   python3 olhos.py entrada.png saida.jpg "x,y,r" "x,y,r"      (centro e raio de cada íris)"""
import subprocess, sys, numpy as np
from scipy.ndimage import gaussian_filter
ent, sai = sys.argv[1:3]
w, h = map(int, subprocess.run(['identify', '-format', '%w %h', ent], capture_output=True, text=True).stdout.split())
raw = subprocess.run(['convert', ent, '-depth', '8', 'rgb:-'], capture_output=True, check=True).stdout
S = np.frombuffer(raw, np.uint8).astype(np.float32).reshape(h, w, 3) / 255
yy, xx = np.mgrid[0:h, 0:w].astype(np.float32)
lum = S @ np.array([.30, .59, .11], np.float32)
R, G, B = S[..., 0], S[..., 1], S[..., 2]
M = np.zeros((h, w), np.float32); anel = np.zeros((h, w), np.float32)
for arg in sys.argv[3:]:
    cx, cy, r = map(float, arg.split(','))
    d = np.sqrt((xx - cx) ** 2 + (yy - cy) ** 2)
    disco = np.clip((r - d) / 2.5, 0, 1)
    anel = np.maximum(anel, np.clip((d - r * .72) / (r * .28), 0, 1) * disco)
    # só a íris: castanha (R > G > B), nem pupila ou cílio (muito escuros), nem pele ou brilho (claros)
    iris = (R > G * 1.08) & (G > B * .95) & (lum > .085) & (lum < .40)
    M = np.maximum(M, disco * iris)
M = gaussian_filter(M, 1.0)
L = np.clip(lum * 1.30 + .02, 0, 1) * (1 - .30 * anel)
tom = np.array([.84, 1.0, .74], np.float32); tom /= tom @ np.array([.30, .59, .11], np.float32)
verde = np.clip(L[..., None] * tom, 0, 1)
# anel mais escuro na borda da íris e centro mais claro, como numa íris de verdade
M = M * .92
O = S * (1 - M[..., None]) + verde * M[..., None]
open('/tmp/_o.rgb', 'wb').write((O.clip(0, 1) * 255 + .5).astype(np.uint8).tobytes())
subprocess.run(['convert', '-size', f'{w}x{h}', '-depth', '8', 'rgb:/tmp/_o.rgb', '-quality', '94', sai], check=True)
