"""python trilha.py tensao.wav alivio.wav saida.wav  (música + som de cada batida, no instante exato da física)"""
import sys, numpy as np
from scipy.io import wavfile
from scipy.signal import butter, sosfilt, fftconvolve
import filme as F, tipo as P
SR = 48000; N = 27 * SR; r = np.random.default_rng(11); mus = np.zeros((N + 8 * SR, 2)); seco = np.zeros((N + 8 * SR, 2)); T = lambda d: np.arange(int(d * SR)) / SR
A, B = (wavfile.read(a)[1] / 32768. for a in sys.argv[1:3])
def cola(M, m0, m1, f0, g=1., ent=.01, sai=.02, g0=None):
    x = M[int(m0 * SR):int(m1 * SR)].copy(); a, b = int(ent * SR), int(sai * SR); x[:a] *= np.linspace(0, 1, a)[:, None]; x[-b:] *= np.linspace(1, 0, b)[:, None]
    if g0: x *= np.linspace(g0 / g, 1, len(x))[:, None]
    i = int(f0 * SR); mus[i:i + len(x)] += x * g
def filt(x, lo=None, hi=None):
    if lo: x = sosfilt(butter(2, lo, 'high', fs=SR, output='sos'), x)
    if hi: x = sosfilt(butter(2, hi, 'low', fs=SR, output='sos'), x)
    return x
def poe(x, t, g=1., pan=0.):
    i = int(t * SR); x = x[:len(seco) - i]; seco[i:i + len(x)] += np.c_[x * (1 - max(0, pan)), x * (1 + min(0, pan))] * g
def batida(h, forca=1.):
    """Peça de altura h: modos de um bloco (graves quando cresce) + estalo do contato + corpo."""
    f0 = 1500 / h ** .62; d = .10 * h ** .55 + .05; t = T(min(2.5, d * 5)); x = np.zeros(len(t))
    for k, a in ((1, 1), (2.76, .5), (5.4, .26), (8.9, .12)): x += a * np.sin(2 * np.pi * f0 * k * r.uniform(.985, 1.015) * t + r.uniform(0, 6)) * np.exp(-t * (1 + .5 * k) / d * 1.5)
    c = filt(r.normal(0, 1, len(t)), 900 / h ** .3, 9000 / h ** .25) * np.exp(-t * 260 / h ** .35) * .7
    g = np.sin(2 * np.pi * np.cumsum(62 * (1 + 1.2 * np.exp(-t * 30))) / SR) * np.exp(-t * 7) * max(0, (h - 2.2) / 9) * 2.2
    return (x * .8 + c + g) * np.clip(t * 4000, 0, 1) * forca
def ar(d, a, b, pico=.6):
    t = T(d); x = r.normal(0, 1, len(t)); X = np.zeros(len(t)); n = 20; j = len(t) // n
    for k, f in enumerate(np.geomspace(a, b, n)): p, q = max(0, (k - 1) * j), min(len(t), (k + 2) * j); X[p:q] += filt(x[p:q], f * .6, f * 1.7) * np.hanning(q - p)
    e = np.where(t < d * pico, (t / (d * pico)) ** 2, np.clip((d - t) / (d * (1 - pico)), 0, 1) ** 1.6); X *= e; return X / np.abs(X).max()
# música
cola(A, 0, 10.0, 0, 2.7, .02, .25); cola(A, 23.75, 29.5, 10.25, 1.25, .3, .015, g0=.7); cola(A, 32.2, 36, 15.5, .5, .1, 1.5); cola(B, 0, 9.9, 17.0, 2.3, .03, .8)
# frases: cada letra se levanta e assenta
for a, b, tx in P.ESC:
    nl = len(tx)
    for k, l in enumerate(tx):
        for i, c in enumerate(l.replace(' ', '')):
            if a > 0: poe(batida(1.6 + .5 * (nl - 1 - k), .6), a + .20 + (k * 3 + i) * .02, .13, i / len(l) * .8 - .4)
    if a > 0: poe(ar(.35, 300, 1500, .7), a - .05, .10); poe(batida(6, .7), a + .28, .22)
for t in (.25, .7, 1.15, 1.6, 2.1, 2.6): poe(batida(1.4, .5), t, .30, -.2)
for i in range(3): poe(batida(3 + i, .9), 9.55 + i * .22, .36, -.2 + i * .2)
poe(ar(1., 200, 1400, .85), 9.95, .14)
# a queda, palavra por palavra
L = [h for w, h in P.FILA for _ in w]; TQ = P.tempos(len(L))
for i, h in enumerate(L): poe(batida(h * 2.6 - 1, 1), TQ[i + 1], .34 + .012 * i, .45 * np.sin(i * .8))
poe(ar(.42, 300, 2600, .95), P.TP - .42, .40); poe(batida(15, 1.3), P.TP, 1.05); poe(batida(8, .9), 16.0, .55)
poe(ar(1.3, 250, 1600, .5), 16.4, .14)
for a, b, l_, t0 in F.trechos():
    n = max(2, int(round((l_ - 9) / 11.6)) + 1)
    for j in range(n): poe(batida(.75, .7), t0 - 1 + (j * 11.6) / F.LV + .16, .15, np.clip(((a[0] + (b[0] - a[0]) * j / n) - 400) / 500, -.8, .8))
poe(batida(9, .8), 24.1, .35)
t = T(1.8); h = r.normal(0, 1, (len(t), 2)) * np.exp(-t * 3.6)[:, None]; h = np.c_[filt(h[:, 0], 180, 5200), filt(h[:, 1], 180, 5200)]; h /= np.sqrt((h ** 2).sum(0))
fx = seco + np.c_[fftconvolve(seco[:, 0], h[:, 0]), fftconvolve(seco[:, 1], h[:, 1])][:len(seco)] * .42
y = (mus + fx * .62)[:N]; y = np.c_[filt(y[:, 0], 28), filt(y[:, 1], 28)]; k = int(.8 * SR); y[-k:] *= np.linspace(1, 0, k)[:, None] ** 1.4
# nivelador lento, para o começo sussurrado se ouvir no celular sem matar a dinâmica
e = np.sqrt(sosfilt(butter(1, 1.2, 'low', fs=SR, output='sos'), (y ** 2).mean(1)) + 1e-6); e = np.r_[e[int(.12 * SR):], np.full(int(.12 * SR), e[-1])]; y *= np.clip((.11 / e) ** .5, .45, 2.2)[:, None]; y[-k:] *= np.linspace(1, 0, k)[:, None] ** .4
y = np.tanh(y / np.percentile(np.abs(y), 99.9) * 1.05) * .92; wavfile.write(sys.argv[3], SR, (y * 32767).astype('<i2'))
print([int(1000 * np.sqrt((y[i:i + SR // 2] ** 2).mean())) for i in range(0, N, SR // 2)])
