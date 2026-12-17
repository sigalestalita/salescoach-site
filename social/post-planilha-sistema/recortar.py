"""Gera img/cena-recorte.webp: a cena (img/cena.jpg) com fundo transparente, para usar sobre fundo escuro.

  python3 recortar.py recorte.png      (recorte.png = a foto com o fundo removido; só o alfa é usado)

O recorte automático pega o notebook mas perde a pilha de papel (branco sobre branco). Por isso a silhueta é
a união de duas coisas: o alfa do recorte e uma silhueta própria, feita com tudo o que tem traço na foto
(bordas de folha, números, clipe), fechado e com os buracos preenchidos. As sombras de contato, que ficam
de fora, entram como preto translúcido: somem no escuro e continuam no claro."""
import subprocess, sys, numpy as np
from scipy.ndimage import gaussian_filter, minimum_filter
W, H = 2560, 1440
def ler(arq, fmt, n):
    raw = subprocess.run(['convert', arq] + (['-alpha', 'extract'] if fmt == 'gray' else []) + ['-resize', f'{W}x{H}!', '-depth', '8', fmt + ':-'],
                         capture_output=True, check=True).stdout
    a = np.frombuffer(raw, np.uint8).astype(np.float32) / 255
    return a.reshape(H, W, n) if n > 1 else a.reshape(H, W)
C = ler('img/cena.jpg', 'rgb', 3)
from scipy.ndimage import binary_closing, binary_fill_holes, binary_opening, binary_erosion, label
g = C.mean(2)
traco = g < .915                                                   # bordas, números, clipe, notebook
sil = binary_fill_holes(binary_closing(np.pad(traco, 60), iterations=22))[60:-60, 60:-60]
sil = binary_opening(sil, iterations=3)
rot, n = label(sil); tam = np.bincount(rot.ravel()); tam[0] = 0
sil = np.isin(rot, np.where(tam > 20000)[0])                       # tira ciscos soltos
sil = binary_erosion(sil, iterations=2)
yy, xx = np.mgrid[0:H, 0:W]
sil &= (xx < 1115) | ((xx < 1250) & (yy < 345))                    # só a pilha: o notebook fica com o recorte automático
M = np.maximum(ler(sys.argv[1], 'gray', 1), sil.astype(np.float32))
M = gaussian_filter(minimum_filter(M, size=3), .8)
M = np.clip((M - .08) / .84, 0, 1)
sombra = gaussian_filter(np.clip((1 - C.mean(2)) - .02, 0, 1) * (1 - M), 1.2) * .9
A = M + (1 - M) * sombra
rgb = np.where(A[..., None] > 1e-4, C * M[..., None] / np.maximum(A[..., None], 1e-4), 0)
rgba = (np.dstack([rgb, A]).clip(0, 1) * 255 + .5).astype(np.uint8)
open('/tmp/_c.rgba', 'wb').write(rgba.tobytes())
subprocess.run(['convert', '-size', f'{W}x{H}', '-depth', '8', 'rgba:/tmp/_c.rgba', '-define', 'webp:alpha-quality=95', '-quality', '90', 'img/cena-recorte.webp'], check=True)
