"""Troca só a cor das íris (castanho → verde natural) numa imagem, direto nos pixels.

  python3 olhos.py entrada.png saida.jpg "cx,cy,r|x,y x,y ...|x0,x1,y0,y1 ..." (um argumento por olho)

Cada olho: centro e raio da íris; a linha da pálpebra de cima (da esquerda para a direita); e uma ou mais
caixas no branco do olho. A cor só entra dentro do círculo da íris e abaixo da linha da pálpebra.

Para não ficar com cara de lente colorida, a cor não é um verde fixo: é a cor do olho de verdade (um
cinza-oliva pouco saturado, medido na foto real) iluminada pela luz daquele olho na cena, lida no branco do
olho. A textura e as sombras da íris original ficam; a pupila e os brilhos não são tocados."""
import subprocess, sys, numpy as np
from scipy.ndimage import gaussian_filter
ent, sai = sys.argv[1:3]
w, h = map(int, subprocess.run(['identify', '-format', '%w %h', ent], capture_output=True, text=True).stdout.split())
raw = subprocess.run(['convert', ent, '-depth', '8', 'rgb:-'], capture_output=True, check=True).stdout
S = np.frombuffer(raw, np.uint8).astype(np.float32).reshape(h, w, 3) / 255
yy, xx = np.mgrid[0:h, 0:w].astype(np.float32)
Y = np.array([.30, .59, .11], np.float32)
lum = S @ Y
ALBEDO = np.array([.48, .58, .44], np.float32)   # íris em relação ao branco do olho: cinza-oliva, pouco saturado
NEUTRO = .70                                     # quanto a luz colorida da cena é neutralizada (1 = luz branca)
GANHO = 1.22
O = S.copy()
for arg in sys.argv[3:]:
    c, linha, caixas = arg.split('|')
    cx, cy, r = map(float, c.split(','))
    pts = [tuple(map(float, p.split(','))) for p in linha.split()]
    pol = ' '.join(f'{x},{y}' for x, y in pts) + f' {pts[-1][0] + 6},{cy + r + 8} {pts[0][0] - 6},{cy + r + 8}'
    m = subprocess.run(['convert', '-size', f'{w}x{h}', 'xc:black', '-fill', 'white', '-draw', 'polygon ' + pol, '-depth', '8', 'gray:-'],
                       capture_output=True, check=True).stdout
    abaixo = gaussian_filter(np.frombuffer(m, np.uint8).astype(np.float32).reshape(h, w) / 255, .8)
    # luz do olho: mediana dos pixels mais claros do branco do olho
    px = np.concatenate([S[y0:y1, x0:x1].reshape(-1, 3) for x0, x1, y0, y1 in (map(int, b.split(',')) for b in caixas.split())])
    l = px @ Y; luz = np.median(px[l >= np.quantile(l, .4)], 0)
    luz = luz * (1 - NEUTRO) + (luz @ Y) * NEUTRO
    cor = ALBEDO * luz * GANHO
    d = np.sqrt((xx - cx) ** 2 + (yy - cy) ** 2)
    disco = np.clip((r - 1 - d) / 2.0, 0, 1)
    pupila = np.clip((lum - .055) / .05, 0, 1)                 # 0 na pupila
    brilho = 1 - np.clip((lum - .34) / .08, 0, 1)              # 0 nos reflexos
    M = gaussian_filter(disco * abaixo * pupila * brilho, .7)
    base = lum[M > .6].mean()
    tex = np.clip(lum / base, .35, 1.6)                        # textura e sombras da íris original
    k = d / r
    anel = 1 - .22 * np.clip((k - .72) / .28, 0, 1)            # borda um pouco mais escura
    nova = np.clip(cor[None, None, :] * (tex * anel)[..., None], 0, 1)
    M3 = (M * .90)[..., None]
    O = O * (1 - M3) + nova * M3
    print('luz', (luz * 255).round(), '→ íris', (cor * 255).round())
open('/tmp/_o.rgb', 'wb').write((O.clip(0, 1) * 255 + .5).astype(np.uint8).tobytes())
subprocess.run(['convert', '-size', f'{w}x{h}', '-depth', '8', 'rgb:/tmp/_o.rgb', '-quality', '94', sai], check=True)
