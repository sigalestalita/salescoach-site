"""Quadros do ensaio feitos direto das fotos reais: só recorte, P&B, contraste, fundo e grão."""
import subprocess, sys, numpy as np
from scipy.ndimage import gaussian_filter
W, H = 2160, 2700
rng = np.random.default_rng(3)
def ler(arq, crop, n):
    x, y, w, h = crop
    raw = subprocess.run(['convert', arq, '-crop', f'{w}x{h}+{x}+{y}', '+repage', '-filter', 'Lanczos', '-resize', f'{W}x{H}!', '-depth', '8',
                          ('rgb' if n == 3 else 'gray') + ':-'], capture_output=True, check=True).stdout
    a = np.frombuffer(raw, np.uint8).astype(np.float32) / 255
    return a.reshape(H, W, 3) if n == 3 else a.reshape(H, W)
def curva(x, c):                                   # contraste em S
    t = np.clip(x, 0, 1); s = t * t * (3 - 2 * t)
    return t * (1 - c) + s * c
def gravar(g, nome, grao=.035):
    g = g + gaussian_filter(rng.standard_normal((H, W)).astype(np.float32), .7) * grao
    open('/tmp/_r.gray', 'wb').write((g.clip(0, 1) * 255 + .5).astype(np.uint8).tobytes())
    subprocess.run(['convert', '-size', f'{W}x{H}', '-depth', '8', 'gray:/tmp/_r.gray', '-quality', '94', nome], check=True)
yy, xx = np.mgrid[0:H, 0:W].astype(np.float32)
vinh = lambda f, cy=.45: 1 - f * np.clip(((xx / W - .5) ** 2 + (yy / H - cy) ** 2) * 1.9, 0, 1)
blazer, matte, am_o, am_s = sys.argv[1:5]
# 1 · retrato clássico, fundo escuro (foto do blazer, corpo)
c = (0, 0, 1500, 1875); S, A = ler(blazer, c, 3), ler(matte, c, 1)
bw = curva(np.clip((S @ np.array([.42, .46, .12], np.float32) - .03) * 1.32, 0, 1), .55)
fundo = .05 + .10 * np.exp(-(((xx / W - .30) / .5) ** 2 + ((yy / H - .40) / .6) ** 2))
gravar((fundo * (1 - A) + bw * A) * vinh(.35), 'reais/01-classico.jpg')
# 2 · close do rosto, mesma foto
c = (300, 150, 900, 1125); S, A = ler(blazer, c, 3), ler(matte, c, 1)
bw = curva(np.clip((S @ np.array([.42, .46, .12], np.float32) - .04) * 1.42, 0, 1), .65)
gravar((.03 * (1 - A) + bw * A) * vinh(.4), 'reais/02-close.jpg', .04)
# 3 · de óculos, fundo claro (foto amarela: usa mais o canal vermelho, que ignora a luz verde)
c = (130, 150, 1240, 1550); S = ler(am_o, c, 3)
bw = curva(np.clip((S @ np.array([.70, .25, .05], np.float32) - .02) * 1.12, 0, 1), .55)
gravar(bw * vinh(.22), 'reais/03-oculos-claro.jpg', .03)
# 4 · sem óculos, fundo claro
c = (150, 130, 1200, 1500); S = ler(am_s, c, 3)
bw = curva(np.clip((S @ np.array([.70, .25, .05], np.float32) - .02) * 1.12, 0, 1), .55)
gravar(bw * vinh(.22), 'reais/04-sem-oculos-claro.jpg', .03)
# 5 · sem óculos, dramático (mesma foto, exposição baixa e contraste alto)
c = (250, 230, 1040, 1300); S = ler(am_s, c, 3)
bw = curva(np.clip((S @ np.array([.55, .40, .05], np.float32) - .22) * 1.55, 0, 1), .8)
gravar(bw * vinh(.75, .42), 'reais/05-sem-oculos-dramatico.jpg', .05)
# 6 · cinema: a foto do blazer menor, à direita, com respiro escuro em volta
from scipy.ndimage import zoom
c = (0, 0, 1500, 1875); S, A = ler(blazer, c, 3), ler(matte, c, 1)
bw = curva(np.clip((S @ np.array([.42, .46, .12], np.float32) - .03) * 1.30, 0, 1), .6)
k = .74; h, w = int(H * k), int(W * k)
bs, as_ = zoom(bw, k, order=1)[:h, :w], zoom(A, k, order=1)[:h, :w]
tela = .035 + .07 * np.exp(-(((xx / W - .62) / .45) ** 2 + ((yy / H - .5) / .6) ** 2))
y0, x0 = H - h, W - w - 40
tela[y0:y0 + h, x0:x0 + w] = tela[y0:y0 + h, x0:x0 + w] * (1 - as_) + bs * as_
gravar(tela * vinh(.3, .55), 'reais/06-cinema.jpg')
# 7 · olhar: recorte fechado dos óculos ao queixo
c = (330, 430, 880, 1100); S = ler(am_o, c, 3)
bw = curva(np.clip((S @ np.array([.68, .27, .05], np.float32) - .05) * 1.2, 0, 1), .7)
gravar(bw * vinh(.3), 'reais/07-olhar.jpg', .04)
# 8 · persiana: sem óculos, com faixas de luz e sombra aplicadas sobre a foto
def ruido(sigma):
    n = gaussian_filter(rng.standard_normal((H // 4, W // 4)).astype(np.float32), sigma / 4)
    n = (n - n.min()) / (n.max() - n.min())
    return np.kron(n, np.ones((4, 4), np.float32))[:H, :W]
def passo(a, b, x):
    t = np.clip((x - a) / (b - a), 0, 1); return t * t * (3 - 2 * t)
c = (150, 130, 1200, 1500); S = ler(am_s, c, 3)
bw = curva(np.clip((S @ np.array([.70, .25, .05], np.float32) - .03) * 1.1, 0, 1), .5)
th = np.deg2rad(24); u = -xx * np.sin(th) + yy * np.cos(th) + 60 * (ruido(500) - .5)
L = gaussian_filter(passo(-.15, .35, np.sin(2 * np.pi * u / 330 + 1.9)), 7)
gravar(np.clip(bw * (.52 + .62 * L), 0, 1) * vinh(.35), 'reais/08-persiana.jpg', .04)
