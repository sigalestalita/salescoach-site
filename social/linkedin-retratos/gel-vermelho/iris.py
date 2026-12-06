"""Transplanta as íris de um retrato (FONTE) para outro (ALVO), direto nos pixels: cor, fibras, borda e
pupila vêm da fonte; a luz vem do alvo.

  python3 iris.py alvo.png fonte.png saida.jpg OLHO OLHO
  OLHO = "cx,cy,r | linha da pálpebra de cima (x,y x,y ...) | caixas no branco do olho (x0,x1,y0,y1 ...)
          | fx,fy,fr | caixas no branco do olho da fonte"

A íris da fonte é normalizada pela própria cor média e levada ao verde-acinzentado da referência, com a
claridade proporcional ao branco do olho do alvo e um pouco da luz da cena (NEUTRO: 1 = luz branca;
GANHO: claridade da íris em relação ao branco do olho). A íris só
entra dentro do círculo e abaixo da linha da pálpebra do alvo."""
import subprocess, sys, numpy as np
from scipy.ndimage import gaussian_filter, map_coordinates
alvo, fonte, sai = sys.argv[1:4]
NEUTRO, GANHO = float(sys.argv[-2]), float(sys.argv[-1])
def ler(p):
    w, h = map(int, subprocess.run(['identify', '-format', '%w %h', p], capture_output=True, text=True).stdout.split())
    raw = subprocess.run(['convert', p, '-depth', '8', 'rgb:-'], capture_output=True, check=True).stdout
    return np.frombuffer(raw, np.uint8).astype(np.float32).reshape(h, w, 3) / 255
Y = np.array([.30, .59, .11], np.float32)
VERDE = np.array([104, 114, 84], np.float32) / 255      # tom médio das íris na referência
def branco(img, caixas):
    px = np.concatenate([img[y0:y1, x0:x1].reshape(-1, 3) for x0, x1, y0, y1 in (map(int, b.split(',')) for b in caixas.split())])
    l = px @ Y; return np.median(px[l >= np.quantile(l, .4)], 0)
S, F = ler(alvo), ler(fonte)
h, w = S.shape[:2]
yy, xx = np.mgrid[0:h, 0:w].astype(np.float32)
O = S.copy()
for arg in sys.argv[4:-2]:
    c, linha, cx_alvo, cf, cx_fonte = [p.strip() for p in arg.split('|')]
    cx, cy, r = map(float, c.split(',')); fx, fy, fr = map(float, cf.split(','))
    pts = [tuple(map(float, p.split(','))) for p in linha.split()]
    pol = ' '.join(f'{x},{y}' for x, y in pts) + f' {pts[-1][0] + 6},{cy + r + 8} {pts[0][0] - 6},{cy + r + 8}'
    m = subprocess.run(['convert', '-size', f'{w}x{h}', 'xc:black', '-fill', 'white', '-draw', 'polygon ' + pol, '-depth', '8', 'gray:-'],
                       capture_output=True, check=True).stdout
    abaixo = gaussian_filter(np.frombuffer(m, np.uint8).astype(np.float32).reshape(h, w) / 255, .8)
    luz = branco(S, cx_alvo); luz = luz * (1 - NEUTRO) + (luz @ Y) * NEUTRO
    bf = branco(F, cx_fonte)
    # janela em volta do olho no alvo, amostrando a fonte com a escala fr/r
    y0, y1, x0, x1 = int(cy - r - 4), int(cy + r + 5), int(cx - r - 4), int(cx + r + 5)
    gy, gx = yy[y0:y1, x0:x1], xx[y0:y1, x0:x1]
    sy, sx = fy + (gy - cy) * fr / r, fx + (gx - cx) * fr / r
    Fs = gaussian_filter(F, (fr / r * .45, fr / r * .45, 0))               # evita serrilhado ao reduzir
    amostra = np.dstack([map_coordinates(Fs[..., k], [sy, sx], order=1) for k in range(3)])
    d = np.sqrt((gx - cx) ** 2 + (gy - cy) ** 2)
    # cor média da íris da fonte (sem pupila nem reflexos) → levada à cor-alvo: o verde-acinzentado da
    # referência, com a claridade proporcional ao branco do olho do alvo e um pouco da luz da cena
    la = amostra @ Y
    anel = (d > r * .30) & (d < r * .92) & (gy > cy - r * .30) & (la > np.quantile(la, .15)) & (la < np.quantile(la, .93))
    media = amostra[anel].mean(0)
    cor = VERDE / (VERDE @ Y) * (branco(S, cx_alvo) @ Y) * GANHO * (luz / (luz @ Y))
    nova = np.clip(amostra / media * cor, 0, 1)
    M = np.clip((r - .5 - d) / 2.0, 0, 1) * abaixo[y0:y1, x0:x1]
    # sombra da pálpebra do alvo: escurece o topo da íris como na imagem original
    topo = 1 - .38 * np.clip(1 - (gy - (cy - r * .46)) / (r * .30), 0, 1)
    nova *= topo[..., None]
    O[y0:y1, x0:x1] = O[y0:y1, x0:x1] * (1 - M[..., None]) + nova * M[..., None]
    print('branco fonte', (bf * 255).round(), 'luz alvo', (luz * 255).round())
open('/tmp/_i.rgb', 'wb').write((O.clip(0, 1) * 255 + .5).astype(np.uint8).tobytes())
subprocess.run(['convert', '-size', f'{w}x{h}', '-depth', '8', 'rgb:/tmp/_i.rgb', '-quality', '94', sai], check=True)
