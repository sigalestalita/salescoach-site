"""Trilha: música a 120 BPM remontada para a virada cair em 13,0 s (verbos no vidro) e o acorde final em 23,0 s (logo), mais efeitos sintetizados.
python som.py musica.wav saida.wav"""
import sys
import numpy as np
from scipy.io import wavfile
from scipy.signal import butter, sosfilt, fftconvolve
SR, DUR = 48000, 26.0
r = np.random.default_rng(7)
sr, M = wavfile.read(sys.argv[1]); assert sr == SR
M = M / 32768.; N = int(DUR * SR); mus = np.zeros((N + 5 * SR, 2)); fx = np.zeros((N + 5 * SR, 2))
def cola(m0, m1, f0, ent=.006, sai=.012):
    x = M[int(m0 * SR):int((m1 + sai) * SR)].copy(); a, b = int(ent * SR), int(sai * SR)
    x[:a] *= np.linspace(0, 1, a)[:, None]; x[-b:] *= np.linspace(1, 0, b)[:, None]; i = int(f0 * SR); mus[i:i + len(x)] += x
cola(3, 16, 0, .25); cola(16, 24, 13); cola(20, 22, 21); cola(24, 27, 23, .004, 1.2)
def filt(x, lo=None, hi=None, o=2):
    if lo: x = sosfilt(butter(o, lo, 'high', fs=SR, output='sos'), x)
    if hi: x = sosfilt(butter(o, hi, 'low', fs=SR, output='sos'), x)
    return x
def poe(x, t, g=1., pan=0.):
    i = int(max(0, t) * SR); x = x[:len(fx) - i]; fx[i:i + len(x)] += np.c_[x * (1 - max(0, pan)), x * (1 + min(0, pan))] * g
def eixo(d): return np.arange(int(d * SR)) / SR
def sopro(d, f0, f1, pico=.6):   # ar que passa: ruído com filtro andando
    t = eixo(d); x = r.normal(0, 1, len(t)); X = np.zeros(len(t)); n = 24; j = len(t) // n
    fr = np.geomspace(f0, f1, n)
    for k in range(n):
        a, b = max(0, (k - 1) * j), min(len(t), (k + 2) * j); w = np.hanning(b - a); X[a:b] += filt(x[a:b], fr[k] * .6, min(fr[k] * 1.7, 20000)) * w
    e = np.where(t < d * pico, (t / (d * pico)) ** 2.2, np.clip((d - t) / (d * (1 - pico)), 0, 1) ** 1.8); X *= e; return X / np.abs(X).max()
def toc(f=1900, d=.05): t = eixo(d); return (np.sin(2 * np.pi * f * t) * .6 + filt(r.normal(0, 1, len(t)), 2500) * .5) * np.exp(-t * 120)
def bolha(f=520, d=.16): t = eixo(d); return np.sin(2 * np.pi * np.cumsum(f * (1 + 1.1 * (1 - np.exp(-t * 28)))) / SR) * np.exp(-t * 30) * np.clip(t * 700, 0, 1)
def grave(f=95, d=.9): t = eixo(d); return np.sin(2 * np.pi * np.cumsum(f * (.45 + .55 * np.exp(-t * 16))) / SR) * np.exp(-t * 6)
def brilho(d=1.8, b=1174.7): t = eixo(d); return sum(np.sin(2 * np.pi * b * k * t + i) * np.exp(-t * (2.4 + i * .7)) / (i + 1.3) for i, k in enumerate((1, 1.5, 2, 3, 4.01))) * np.clip(t * 60, 0, 1) * .4
for i in range(4): poe(bolha(400 + i * 70, .2), .14 + i * .11, .13, -.3 + i * .2)
poe(brilho(1.6, 987.8), .6, .10); poe(sopro(.8, 400, 3200), 1.4, .28); poe(sopro(.8, 2200, 400, .4), 2.05, .22); poe(bolha(520), 2.5, .24, .3)
for t in np.linspace(2.72, 3.5, 13): poe(toc(2100 + r.uniform(-300, 300), .035), t, .10, r.uniform(-.2, .2))
poe(bolha(440), 3.42, .18, .2); poe(sopro(.95, 250, 5200, .82), 4.05, .42); poe(toc(1300, .06) * 1.4, 4.93, .5); poe(grave(120), 5.0, .75); poe(brilho(1.8), 5.0, .22); poe(sopro(.6, 6000, 900, .05), 5.0, .2)
poe(sopro(.8, 500, 2600), 6.45, .24, .2); poe(sopro(1.0, 250, 1800, .45), 8.2, .34); poe(grave(80, 1.2), 8.55, .45)
for t, q in ((8.75, -.3), (9.3, .3), (9.75, 0)): poe(sopro(.55, 500, 1700, .5), t - .2, .2, q); poe(brilho(.9, 1480), t, .06, q)
poe(sopro(.6, 700, 4200, .7), 9.95, .3); poe(bolha(430), 10.32, .24); poe(sopro(.6, 700, 3200), 11.2, .24, .2)
for i in range(8): poe(toc(1700 + i * 120, .03), 11.74 + i * .03, .12, -.4 + i * .11)
poe(sopro(.95, 250, 4200, .85), 12.1, .34); poe(grave(105), 13.0, .7); poe(brilho(1.4, 987.8), 13.0, .13)
for t in (14.08, 14.83): poe(toc(1500, .06), t, .3); poe(sopro(.4, 900, 2200, .5), t - .2, .16)
poe(sopro(.5, 900, 3600, .7), 15.25, .2); poe(grave(130, .7), 15.65, .5); poe(brilho(1.8), 15.66, .22); poe(bolha(620), 15.65, .28)
poe(sopro(.6, 2600, 350, .5), 16.35, .3); poe(sopro(.9, 300, 2800, .6), 17.8, .32); poe(grave(90, 1.), 18.35, .4); poe(brilho(1.2, 1318.5), 18.4, .10); poe(sopro(.6, 3000, 300, .5), 19.95, .3)
for t in (20.5, 21.25, 22.0): poe(grave(110, .6), t, .62); poe(toc(1200, .06), t, .25)
poe(sopro(.8, 300, 5000, .9), 22.2, .32); poe(grave(90, 1.4), 23.0, .75); poe(brilho(2.6), 23.02, .22); poe(sopro(.7, 600, 2600), 23.75, .2); poe(sopro(1.3, 1500, 5200, .5), 24.4, .13); poe(brilho(1.4, 1760), 25.0, .08)
t = eixo(1.5); h = r.normal(0, 1, (len(t), 2)) * np.exp(-t * 5)[:, None]; h = np.c_[filt(h[:, 0], 300, 6500), filt(h[:, 1], 300, 6500)]; h /= np.sqrt((h ** 2).sum(0))
fx = fx + np.c_[fftconvolve(fx[:, 0], h[:, 0]), fftconvolve(fx[:, 1], h[:, 1])][:len(fx)] * .22
g = np.ones(len(mus)); T = np.arange(len(mus)) / SR
for c, p in ((5.0, .45), (13.0, .3), (23.0, .25)): g *= 1 - p * np.exp(-np.clip(T - c, 0, None) * 7) * (T > c - .02)
g *= np.where((T > 4.55) & (T < 5.0), 1 - (T - 4.55) / .45 * .65, 1)   # a música segura o fôlego antes do clique
y = (mus * g[:, None] * .95 + fx * .62)[:N]; f = int(.7 * SR); y[-f:] *= np.linspace(1, 0, f)[:, None] ** 1.3
y = np.tanh(y / np.percentile(np.abs(y), 99.95) * .95) * .93; wavfile.write(sys.argv[2], SR, (y * 32767).astype('<i2'))
