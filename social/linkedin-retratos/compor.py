"""Monta os dois retratos dos cards a partir da FOTO REAL (sem gerar o rosto).

  python3 compor.py foto.jpg matte.png retratos/

foto.jpg  = retrato original (3:4)        matte.png = recorte do fundo (branco = pessoa)
Saídas: retratos/azul.jpg (fundo azul, luz laranja, fantasmas e riscos verticais)
        retratos/pb.jpg   (preto e branco, feixes de luz, grão)
Só o fundo, a cor e a luz mudam: os traços do rosto são os pixels da foto.
"""
import subprocess, sys, numpy as np
from scipy.ndimage import gaussian_filter, gaussian_filter1d

FOTO, MATTE, OUT = sys.argv[1], sys.argv[2], sys.argv[3].rstrip('/') + '/'
W, H = 2160, 2700
rng = np.random.default_rng(7)
FASE = float(sys.argv[4]) if len(sys.argv) > 4 else 3.7

def ler(arq, crop, canais):
    x, y, w, h = crop
    fmt = 'rgb:-' if canais == 3 else 'gray:-'
    raw = subprocess.run(['convert', arq, '-crop', f'{w}x{h}+{x}+{y}', '+repage', '-filter', 'Lanczos',
                          '-resize', f'{W}x{H}!', '-depth', '8', fmt], capture_output=True, check=True).stdout
    a = np.frombuffer(raw, np.uint8).astype(np.float32) / 255
    return a.reshape(H, W, 3) if canais == 3 else a.reshape(H, W)

def gravar(img, nome):
    open('/tmp/_c.rgb', 'wb').write((img.clip(0, 1) * 255 + .5).astype(np.uint8).tobytes())
    subprocess.run(['convert', '-size', f'{W}x{H}', '-depth', '8', 'rgb:/tmp/_c.rgb', '-quality', '94', OUT + nome], check=True)

def desloca(a, dx):                       # dx > 0 move para a direita
    o = np.zeros_like(a)
    if dx > 0: o[:, dx:] = a[:, :-dx]
    elif dx < 0: o[:, :dx] = a[:, -dx:]
    else: o = a.copy()
    return o

def ruido(sigma):
    n = gaussian_filter(rng.standard_normal((H // 4, W // 4)).astype(np.float32), sigma / 4)
    n = (n - n.min()) / (n.max() - n.min())
    return np.kron(n, np.ones((4, 4), np.float32))[:H, :W]

def passo(a, b, x): 
    t = np.clip((x - a) / (b - a), 0, 1); return t * t * (3 - 2 * t)

yy, xx = np.mgrid[0:H, 0:W].astype(np.float32)

# ------------------------------------------------------------------ azul
def azul():
    crop = (0, 0, 1500, 1875)
    S, A = ler(FOTO, crop, 3), ler(MATTE, crop, 1)
    lum = S @ np.array([.30, .59, .11], np.float32)
    # fundo: azul profundo no alto, ciano na base
    t = passo(0, 1, yy / H)[..., None]
    fundo = (1 - t) * np.array([0, 51, 160], np.float32) / 255 + t * np.array([102, 204, 255], np.float32) / 255
    fundo *= (1 - .18 * ((xx / W - .5) ** 2 * 4))[..., None] * .96 + .04
    # banho azul na pessoa: três tons pela luminância, misturado com a cor real
    c0, c1, c2 = (np.array(c, np.float32) / 255 for c in ([6, 20, 78], [52, 118, 196], [206, 232, 255]))
    l = np.clip(lum * 1.12, 0, 1)[..., None]
    tom = np.where(l < .5, c0 + (c1 - c0) * (l / .5), c1 + (c2 - c1) * ((l - .5) / .5))
    G = np.clip(S * 1.10, 0, 1) * .50 + tom * .50
    # luz laranja vinda da esquerda: faixa por dentro da borda esquerda da silhueta + calor suave
    Ab = gaussian_filter(A, 5)
    f1 = gaussian_filter(A * (1 - desloca(Ab, 60)), 22)
    f2 = gaussian_filter(A * (1 - desloca(Ab, 300)), 90)
    calor = A * passo(.62, .05, xx / W) * np.clip(lum * 1.5, 0, 1) ** 1.4
    textura = (.30 + 1.9 * np.clip(lum, 0, 1) ** .8)
    faixa = np.clip((f1 * 1.25 + f2 * .46) * textura + calor * .62, 0, 1)[..., None]
    laranja = np.array([1.0, .52, .14], np.float32)
    G = 1 - (1 - G) * (1 - laranja * faixa)
    # halo laranja por fora, do lado esquerdo
    halo = np.clip(gaussian_filter(desloca(A, -18), 26) - A, 0, 1) * passo(.75, .15, xx / W)
    C = fundo * (1 - halo[..., None] * .6) + laranja * halo[..., None] * .6
    # fantasmas da dupla exposição, atrás da pessoa
    for dx, op, sig in ((-400, .26, 70), (-210, .46, 34), (250, .40, 40), (430, .20, 80)):
        ga = gaussian_filter1d(desloca(A, dx), sig, axis=1) * op
        gc = gaussian_filter1d(desloca(G, dx), sig, axis=1)
        C = C * (1 - ga[..., None]) + gc * ga[..., None]
    C = C * (1 - A[..., None]) + G * A[..., None]
    # riscos verticais: a cor de um ponto escorre para baixo (só abaixo do queixo)
    for i in range(190):
        x0 = int((rng.uniform(.30, .66) if i % 3 == 0 else rng.uniform(.06, .95)) * W)
        larg = int(rng.choice([2, 2, 3, 4, 6, 9, 14, 22, 34]))
        y0 = int((rng.uniform(.585, .70) if i % 3 == 0 else rng.uniform(.585, .86)) * H); comp = int(rng.uniform(260, 1250))
        if A[y0, min(x0, W - 1)] < .5: continue
        y1 = min(H, y0 + comp); n = y1 - y0
        a = (.82 * (1 - np.arange(n, dtype=np.float32) / comp) ** 1.25)[:, None, None]
        cor = C[y0:y0 + 1, x0:x0 + larg]
        C[y0:y1, x0:x0 + larg] = C[y0:y1, x0:x0 + larg] * (1 - a) + cor * a
    C += rng.standard_normal((H, W, 1)).astype(np.float32) * .016
    gravar(C, 'azul.jpg')

# ------------------------------------------------------------------ preto e branco
def pb():
    crop = (150, 0, 1200, 1500)
    S, A = ler(FOTO, crop, 3), ler(MATTE, crop, 1)
    bw = S @ np.array([.46, .44, .10], np.float32)
    bw = np.clip((bw - .05) * 1.22, 0, 1)
    bw = bw * .45 + passo(0, 1, bw) * .55                      # contraste
    # feixes de luz: faixas diagonais onduladas e quebradas, como sol atravessando água
    th = np.deg2rad(38)
    u = -xx * np.sin(th) + yy * np.cos(th)
    u = u + 330 * (ruido(420) - .5) + 90 * (ruido(120) - .5)
    f1 = passo(.90, .985, np.sin(2 * np.pi * u / 700 + FASE))
    f2 = passo(.93, .995, np.sin(2 * np.pi * u / 290 + 4.0 + 2.6 * ruido(300))) * .6
    quebra = passo(.34, .58, ruido(260))
    L = gaussian_filter(np.clip(f1 * (.35 + .65 * quebra) + f2 * passo(.45, .7, ruido(200)), 0, 1), 5)
    sombra = .80
    rosto = np.clip(bw * sombra + L * (bw ** .6) * .52, 0, 1)
    # contorno suave para o cabelo não sumir no preto
    Ab = gaussian_filter(A, 4)
    contorno = gaussian_filter(A * (1 - desloca(Ab, -46)), 16) * .16
    rosto = np.clip(rosto + contorno, 0, 1)
    fundo = .018 + gaussian_filter(L, 46) * .075
    C = fundo * (1 - A) + rosto * A
    vinh = 1 - .55 * np.clip(((xx / W - .5) ** 2 + (yy / H - .46) ** 2) * 1.9, 0, 1)
    C = C * vinh
    C += gaussian_filter(rng.standard_normal((H, W)).astype(np.float32), .7) * .045
    gravar(np.repeat(C[..., None], 3, 2), 'pb.jpg')

if 'so-pb' not in sys.argv: azul()
pb()
