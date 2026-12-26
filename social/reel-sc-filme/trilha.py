"""Trilha do reel "a call de R$ 184 mil", a 100 bpm (compasso de 2,4 s), com a mesma estrutura do vídeo:
tensão em lá menor, corte seco no "Achei caro", batimento no silêncio, queda, rebobinada, subida com o coach,
virada em dó maior no "Fechado" e batida cheia nas provas. Cliques, toques e sopros espelham o index.html.
Gera trilha.wav (48 kHz, estéreo). Só numpy + scipy."""
import numpy as np
from scipy.signal import butter, sosfilt, fftconvolve
from scipy.io import wavfile

DUR = 60.0; SR = 48000; N = int(SR * DUR); rng = np.random.default_rng(23)
BT = .6; BAR = 2.4
L = np.zeros(N); R = np.zeros(N)          # música
FL = np.zeros(N); FR = np.zeros(N)        # efeitos (não passam pelo corte de silêncio)
def tt(d): return np.arange(int(d * SR)) / SR
def lp(x, f): return sosfilt(butter(2, f, 'low', fs=SR, output='sos'), x)
def hp(x, f): return sosfilt(butter(2, f, 'high', fs=SR, output='sos'), x)
def bp(x, a, b): return sosfilt(butter(2, [a, b], 'band', fs=SR, output='sos'), x)
def nota(m): return 440 * 2 ** ((m - 69) / 12)
def add(sig, t, g=1.0, pan=0.0, fx=False):
    i = int(t * SR); n = min(len(sig), N - i)
    if n <= 0 or i < 0: return
    a, b = (FL, FR) if fx else (L, R)
    a[i:i+n] += sig[:n] * g * np.sqrt((1 - pan) / 2) * 1.414; b[i:i+n] += sig[:n] * g * np.sqrt((1 + pan) / 2) * 1.414

# ── instrumentos ──
def pad(notas, d, cor=1600, g=.045):
    t = tt(d); s = sum(np.sin(2 * np.pi * nota(m + dt) * t + rng.random() * 6) + .3 * np.sign(np.sin(2 * np.pi * nota(m + dt) * t)) for m in notas for dt in (-.08, 0, .08))
    return lp(s * np.minimum(1, t / .5) * np.minimum(1, (d - t) / .6), cor) * g
def baixo(m, d=.28, g=.3):
    t = tt(d); s = np.sin(2 * np.pi * nota(m) * t) + .35 * np.sin(4 * np.pi * nota(m) * t) + .2 * np.sign(np.sin(2 * np.pi * nota(m) * t))
    return lp(s, 500) * np.exp(-t * 7) * np.minimum(1, t / .005) * g
def kick(g=.75): t = tt(.42); f = 46 + 110 * np.exp(-t * 34); return np.sin(2 * np.pi * np.cumsum(f) / SR) * np.exp(-t * 9) * g
def clap(): t = tt(.2); return bp(rng.standard_normal(len(t)), 900, 5000) * (np.exp(-t * 26) + .6 * np.exp(-np.abs(t - .012) * 300)) * .22
def hat(g=.05, d=.045): t = tt(d); return hp(rng.standard_normal(len(t)), 8500) * np.exp(-t / d * 5) * g
def caixa(g=.2): t = tt(.16); return (bp(rng.standard_normal(len(t)), 1200, 7000) * np.exp(-t * 30) + np.sin(2 * np.pi * 190 * t) * np.exp(-t * 40) * .5) * g
def pluck(m, g=1, br=1.0):
    t = tt(1.1); s = sum(np.sin(2 * np.pi * nota(m) * h * t) * a for h, a in [(1, 1), (2, .4 * br), (3, .18 * br), (4, .08 * br)])
    return s * np.exp(-t * 5) * np.minimum(1, t / .004) * .055 * g
def sino(m, g=1): t = tt(2.6); return (np.sin(2 * np.pi * nota(m) * t) + .5 * np.sin(2 * np.pi * nota(m) * 2.01 * t) + .25 * np.sin(2 * np.pi * nota(m) * 3.02 * t)) * np.exp(-t * 2.2) * .06 * g
# ── efeitos ──
def impacto(g=.9, d=2.2): t = tt(d); f = 38 + 60 * np.exp(-t * 14); return (np.sin(2 * np.pi * np.cumsum(f) / SR) * np.exp(-t * 2.6) + lp(rng.standard_normal(len(t)), 900) * np.exp(-t * 9) * .5) * g
def batida(g=.5): t = tt(.25); return (np.sin(2 * np.pi * 110 * t) * np.exp(-t * 26) + bp(rng.standard_normal(len(t)), 300, 2500) * np.exp(-t * 50) * .6) * g
def prato(g=.2): t = tt(2.4); return hp(rng.standard_normal(len(t)), 5000) * np.exp(-t * 2.2) * g
def clique(g=.26): t = tt(.05); return (hp(rng.standard_normal(len(t)), 2800) * np.exp(-t * 200) + np.sin(2 * np.pi * 1500 * t) * np.exp(-t * 130) * .5) * g
def tecla(g=.05): t = tt(.025); return hp(rng.standard_normal(len(t)), 3200) * np.exp(-t * 260) * g
def toque(f=640, g=.14): t = tt(.11); return np.sin(2 * np.pi * (f + 260 * np.exp(-t * 45)) * t) * np.exp(-t * 40) * g
def ping(m, g=.1): t = tt(1.0); f = nota(m); return (np.sin(2 * np.pi * f * t) + .4 * np.sin(2 * np.pi * f * 2 * t)) * np.exp(-t * 6) * g
def sopro(d=.55, g=.09): t = tt(d); return hp(lp(rng.standard_normal(len(t)), 5000), 500) * (t / d) ** 2 * np.exp(-np.maximum(0, t - d * .92) * 80) * g
def subida(d, g=.16):
    t = tt(d); x = t / d; ruido = rng.standard_normal(len(t)); y = np.zeros(len(t)); step = 2048
    for i in range(0, len(t), step): y[i:i+step] = bp(ruido[i:i+step + 256], 300 + 5000 * x[i] ** 2, 900 + 9000 * x[i] ** 2)[:len(y[i:i+step])]
    tom = np.sin(2 * np.pi * np.cumsum(220 * 2 ** (x * 2)) / SR) * .25
    return (y + tom) * x ** 1.6 * g
def queda(g=.8): t = tt(2.4); f = 30 + 70 * np.exp(-t * 3); return np.sin(2 * np.pi * np.cumsum(f) / SR) * np.exp(-t * 1.6) * np.minimum(1, t / .01) * g
def coracao(g=.5):
    def tum(f, k): t = tt(.22); return np.sin(2 * np.pi * np.cumsum(f + 40 * np.exp(-t * 40)) / SR) * np.exp(-t * k)
    s = np.zeros(int(.5 * SR)); a = tum(52, 20); b = tum(46, 24) * .7; s[:len(a)] += a; i = int(.16 * SR); s[i:i+len(b)] += b; return s * g
def rebobina(d=1.2, g=.2):
    t = tt(d); x = t / d; f = 400 * 2 ** (x * 3.2); tom = np.sign(np.sin(2 * np.pi * np.cumsum(f) / SR)) * .12 + np.sin(2 * np.pi * np.cumsum(f * 1.5) / SR) * .2
    ch = hp(rng.standard_normal(len(t)), 1500) * .5; trem = .55 + .45 * np.sign(np.sin(2 * np.pi * (14 + 30 * x) * t))
    return lp(tom + ch, 7000) * trem * np.sin(np.pi * np.minimum(1, x * 1.02)) ** .5 * g
def rolo(d, g=.05, a=18, b=60):
    out = np.zeros(int(d * SR)); t = 0.0
    while t < d: k = tecla(1) * (g / .05) * .05 / .05; i = int(t * SR); n = min(len(k), len(out) - i); out[i:i+n] += k[:n] * g * 20; t += 1 / (a + (b - a) * t / d)
    return out

# ── 0–1,8 gancho ──
add(impacto(.8, 1.6), .03, fx=True); add(batida(.5), .33, fx=True); add(impacto(1.0, 1.8), .63, fx=True); add(rolo(.75, .012, 30, 70), .63, fx=True); add(toque(880, .1), 1.15, fx=True)
# ── 1,8–6 tensão em lá menor ──
add(sopro(), 1.8 - .5, fx=True)
add(pad([45, 52, 57, 60], 4.6, 1100, .05), 1.6)
for i in range(14):
    t = 1.8 + i * .3; add(baixo(33 if i % 8 < 6 else 31, .22, .22), t); add(hat(.03 if i % 2 else .018), t, pan=.3)
    if i % 4 == 0: add(pluck(69, .5, .5), t, pan=-.3)
# ── 6 corte: o "Achei caro" ──
add(queda(.9), 6.0, fx=True); add(batida(.8), 6.0, fx=True)
for k in range(5): add(coracao(.55 + .07 * k), 7.2 + k * .6, fx=True); add(hat(.03, .03), 7.2 + k * .6, pan=.4, fx=True)
# ── 10,2–16,8 a queda ──
add(pad([38, 45, 50, 53], 3.4, 800, .05), 10.0); add(pad([36, 43, 48, 52], 4.2, 700, .05), 12.9)
add(toque(300, .16), 11.4, fx=True)
for d in range(1, 21):
    t = 13.2 + 1.7 * ((d - .5) / 20) ** .625; add(clique(.07), t, pan=rng.uniform(-.3, .3), fx=True)
    if d % 3 == 0: add(pluck(72 - d // 3 * 2, .7, .4), t, pan=.2)
for t in (13.6, 14.15, 14.6): add(toque(520, .13), t, pan=.3, fx=True)
add(sopro(), 13.2 - .5, fx=True); add(impacto(.9, 1.6), 15.0, fx=True); add(batida(.9), 15.0, fx=True)
add(batida(.28), 15.6, fx=True); add(batida(.34), 15.9, fx=True)
# ── 16,8–19,2 rebobina e vira ──
add(rebobina(), 16.8, fx=True)
add(impacto(.8, 1.4), 18.02, fx=True); add(pad([45, 52, 57, 64], 1.3, 2400, .07), 18.0); add(batida(.5), 18.5, fx=True); add(clique(.4), 18.6, fx=True); add(ping(81, .14), 18.62, fx=True); add(ping(88, .1), 18.74, fx=True)
# ── 19,2–28,8 com o coach: a subida (Am F C G) ──
ACB = [([45, 52, 57, 60, 64], 33), ([41, 48, 53, 57, 60], 29), ([48, 55, 60, 64, 67], 36), ([43, 50, 55, 59, 62], 31)]
for b, (ac, raiz) in enumerate(ACB):
    t0 = 19.2 + b * BAR; add(pad(ac, BAR + .5, 1500 + 500 * b, .05), t0)
    for q in range(4):
        tb = t0 + q * BT; add(kick(.55 + .05 * b), tb)
        for h in range(2): add(baixo(raiz + (12 if h and q % 2 else 0), .24, .26), tb + h * .3)
        if b >= 1: add(hat(.05), tb + .3, pan=.3); add(hat(.025), tb + .15, pan=-.3); add(hat(.025), tb + .45, pan=-.3)
        if b >= 2:
            for s in range(4): add(pluck(ac[1 + (q + s) % 4] + 12, .8, 1.2), tb + s * .15, pan=(-.4, .4)[s % 2])
        if b == 3 and q >= 1:
            for s in range(2 ** q): add(caixa(.08 + .04 * q + .01 * s), tb + s * BT / 2 ** q)
add(subida(2.2), 26.4, fx=True)
for t, m in ((19.5, 81), (24.0, 84), (27.0, 88)): add(ping(m, .13), t, fx=True)
for t in (20.4, 24.0, 27.0): add(sopro(.3, .07), t - .28, fx=True); add(batida(.45), t, fx=True)
for t in (19.6, 24.0, 26.4, 28.2): add(clique(.22), t, pan=-.2, fx=True)
# ── 28,8 clímax e 33,6–52,8 provas (C G Am F) ──
ACC = [([48, 55, 60, 64, 67], 36), ([43, 50, 59, 62, 67], 31), ([45, 52, 57, 60, 64], 33), ([41, 48, 57, 60, 65], 29)]
add(impacto(1.25, 3.2), 28.8, fx=True); add(prato(.26), 28.8, fx=True); add(batida(1.0), 28.8, fx=True)
for m, g in ((60, 1), (64, .9), (67, .9), (72, .8), (76, .6)): add(sino(m, 1.5 * g), 28.82, pan=rng.uniform(-.4, .4))
add(batida(.5), 30.0, fx=True); add(rolo(.9, .014, 26, 80), 31.2, fx=True); add(impacto(.6, 1.2), 31.2, fx=True); add(ping(84, .12), 32.4, fx=True); add(ping(88, .12), 32.7, fx=True)
MEL = [0, 2, 4, 2, 3, 4, 2, 1, 0, 2, 4, 3, 4, 2, 3, 1]
for b in range(10):
    ac, raiz = ACC[b % 4]; t0 = 28.8 + b * BAR; cheio = b >= 2
    add(pad(ac, BAR + .5, 2600, .055), t0); add(pad([m + 12 for m in ac[1:4]], BAR + .5, 3200, .022), t0)
    for q in range(4):
        tb = t0 + q * BT
        if cheio or q in (0, 2): add(kick(.8), tb)
        if cheio and q in (1, 3): add(clap(), tb, pan=.1)
        for h in range(2): add(baixo(raiz + (12 if h else 0), .25, .3 if cheio else .2), tb + h * .3)
        if cheio:
            add(hat(.07), tb + .3, pan=.3)
            for s in (.15, .45): add(hat(.03), tb + s, pan=-.3)
        for s in range(4):
            if cheio or s % 2 == 0: add(pluck(ac[MEL[(q * 4 + s) % 16]] + 12, .95 if cheio else .7, 1.4), tb + s * .15, pan=(-.45, .45)[s % 2])
    if b >= 2 and b % 2 == 0: add(sopro(), t0 - .5, fx=True); add(prato(.1), t0, fx=True)
for t in (34.8, 35.4, 36.0, 36.6): add(clique(.24), t, pan=-.2, fx=True)
add(ping(79, .1), 35.2, fx=True)
add(sopro(.5, .07), 39.2, fx=True); add(ping(84, .13), 39.9, fx=True); add(rolo(1.4, .01, 30, 44), 39.9, fx=True); add(ping(88, .12), 41.7, fx=True)
for i, t in enumerate((44.4, 44.7, 45.0, 45.3)): add(toque(560 + 70 * i, .13), t, fx=True)
add(ping(86, .12), 45.5, fx=True); add(ping(88, .12), 46.2, fx=True)
PENTA = [72, 74, 76, 79, 81, 84, 81, 79, 84, 86, 88, 91]
for k in range(12): add(ping(PENTA[k], .11), 48.6 + k * .3, pan=(-.4, 0, .4)[k % 3], fx=True); add(toque(700 + 30 * k, .07), 48.6 + k * .3, fx=True)
# ── 52,8–60 fecho ──
add(sopro(), 52.8 - .5, fx=True); add(pad([48, 55, 60, 64, 67, 74], 4.6, 1800, .05), 52.7)
for t, m in ((52.85, 72), (53.1, 76), (53.4, 79), (53.7, 76), (54.0, 79)): add(pluck(m, 1.3, 1), t)
add(batida(.4), 54.6, fx=True)
for m in (72, 79, 84): add(sino(m, .9), 54.6)
add(pluck(84, 1, 1), 55.5)
add(sopro(.4, .06), 56.62, fx=True); add(impacto(.9, 2.6), 57.02, fx=True); add(pad([36, 48, 55, 60, 64, 67, 74], 3.2, 2600, .07), 56.95)
for m, g in ((60, 1), (67, .9), (72, .9), (76, .8), (79, .7), (86, .5)): add(sino(m, 1.6 * g), 57.03, pan=rng.uniform(-.4, .4))
for t in (57.1, 57.3, 57.6): add(toque(700, .07), t, fx=True)

# cortes secos da música: no "Achei caro" e no respiro antes do clímax
env = np.ones(N)
def corta(a, b, fa=.02, fb=.02):
    i, j = int(a * SR), int(b * SR); env[i:j] = 0; n = int(fa * SR); env[i-n:i] *= np.linspace(1, 0, n); n = int(fb * SR); env[j:j+n] *= np.linspace(0, 1, n)
corta(6.0, 10.0, .02, .3); corta(16.8, 18.0); corta(28.62, 28.8, .03, .005)
L *= env; R *= env
# bombeio suave da música nas batidas da parte cheia
bomba = np.ones(N)
for b in range(2, 10):
    for q in range(4):
        i = int((28.8 + b * BAR + q * BT) * SR); n = int(.3 * SR); bomba[i:i+n] = np.minimum(bomba[i:i+n], .55 + .45 * np.linspace(0, 1, n) ** .6)
Mk = np.zeros(N)
L2 = L * bomba; R2 = R * bomba
ir = rng.standard_normal(int(2.2 * SR)) * np.exp(-tt(2.2) * 3.2) * .018
Lw = L2 + FL + fftconvolve(L2 + FL, ir)[:N] * .5; Rw = R2 + FR + fftconvolve(R2 + FR, ir[::-1])[:N] * .5
fim = np.ones(N); b = int(1.6 * SR); fim[-b:] = np.linspace(1, 0, b) ** 1.5
mix = np.stack([Lw, Rw], 1) * fim[:, None]; mix = np.tanh(mix / np.percentile(np.abs(mix), 99.9) * 1.1) * .9
wavfile.write('trilha.wav', SR, (mix * 32767).astype(np.int16))
