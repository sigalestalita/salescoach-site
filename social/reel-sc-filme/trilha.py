"""Trilha do filme do Sales Coach: ambiente eletrônico mínimo a 90 bpm, cliques suaves nas interações da
interface e um sopro leve entre as cenas. Os tempos espelham o index.html. Gera trilha.wav (48 kHz, estéreo)."""
import numpy as np
from scipy.signal import butter, sosfilt, fftconvolve
from scipy.io import wavfile

DUR = 60.0
CENAS = [0, 8, 17, 26, 35, 44, 52, 57.2]
CLIQUES = [28.4, 30.0, 31.6, 40.0, 41.1, 42.2]                       # dicas do coach e eventos da atividade
TOQUES = [8.6 + i * .22 for i in range(6)] + [38.6, 38.95, 39.3]        # cartões e sinais entrando
TOQUES += [45.1 + i * 1.75 + .55 + k * .26 for i in range(3) for k in range(4)]   # campos do CRM se preenchendo
PINGS = [21.6, 22.2, 22.8, 45.1, 46.85, 48.6]                         # reuniões analisadas e negócios no CRM
CHAVE = 55.0

SR = 48000; N = int(SR * DUR); rng = np.random.default_rng(11)
L = np.zeros(N); R = np.zeros(N)
def tt(d): return np.arange(int(d * SR)) / SR
def lp(x, f): return sosfilt(butter(2, f, 'low', fs=SR, output='sos'), x)
def hp(x, f): return sosfilt(butter(2, f, 'high', fs=SR, output='sos'), x)
def bp(x, a, b): return sosfilt(butter(2, [a, b], 'band', fs=SR, output='sos'), x)
def nota(m): return 440 * 2 ** ((m - 69) / 12)
def add(sig, t, g=1.0, pan=0.0):
    i = int(t * SR); n = min(len(sig), N - i)
    if n <= 0 or i < 0: return
    L[i:i+n] += sig[:n] * g * np.sqrt((1 - pan) / 2) * 1.414; R[i:i+n] += sig[:n] * g * np.sqrt((1 + pan) / 2) * 1.414

BEAT = 60 / 90; COMPASSO = 4 * BEAT
ACORDES = [[48, 55, 64, 67, 71], [45, 52, 60, 64, 67], [41, 48, 57, 60, 64], [43, 50, 59, 62, 69]]   # Cmaj7 Am7 Fmaj7 G6/9
def pad(m, d):
    t = tt(d); s = sum(np.sin(2 * np.pi * nota(m + dt) * t + rng.random() * 6) for dt in (-.07, 0, .07))
    return lp(s * np.minimum(1, t / 1.2) * np.minimum(1, (d - t) / 1.2), 1500) * .05
def kick(): t = tt(.45); f = 44 + 70 * np.exp(-t * 26); return np.sin(2 * np.pi * np.cumsum(f) / SR) * np.exp(-t * 8) * .3
def hat(): t = tt(.05); return hp(rng.standard_normal(len(t)), 9000) * np.exp(-t * 90) * .035
def pluck(m, g=1):
    t = tt(1.6); s = sum(np.sin(2 * np.pi * nota(m) * h * t) * a for h, a in [(1, 1), (2, .3), (3, .08)])
    return s * np.exp(-t * 3) * np.minimum(1, t / .006) * .05 * g
t0 = 0.0; k = 0
while t0 < DUR:
    ac = ACORDES[k % 4]
    for m in ac: add(pad(m, COMPASSO + 1.2), t0, pan=rng.uniform(-.6, .6))
    add(np.sin(2 * np.pi * nota(ac[0] - 12) * tt(COMPASSO)) * np.exp(-tt(COMPASSO) * .7) * .12, t0)
    for b in range(4):
        tb = t0 + b * BEAT
        if 8 <= tb < 57:                                   # batida entra na 2ª cena e sai no fecho
            if b in (0, 2): add(kick(), tb)
            add(hat(), tb + BEAT / 2, pan=-.3)
        if 2.5 < tb < DUR - 3 and (b + k) % 2 == 0:        # arpejo esparso
            add(pluck(ac[[2, 4, 3, 4][b]] + 12, .9), tb, pan=(-.35, .35)[b % 2])
            add(pluck(ac[[3, 2, 4, 3][b]] + 12, .55), tb + BEAT * 1.5, pan=(.35, -.35)[b % 2])
    t0 += COMPASSO; k += 1

def clique():
    t = tt(.05); return (hp(rng.standard_normal(len(t)), 2800) * np.exp(-t * 200) + np.sin(2 * np.pi * 1500 * t) * np.exp(-t * 130) * .5) * .26
def toque(): t = tt(.1); return np.sin(2 * np.pi * (640 + 260 * np.exp(-t * 45)) * t) * np.exp(-t * 42) * .12
def ping(f): t = tt(1.1); return (np.sin(2 * np.pi * f * t) + .4 * np.sin(2 * np.pi * f * 1.5 * t)) * np.exp(-t * 5) * .085
def sopro(d=.8): t = tt(d); return hp(lp(rng.standard_normal(len(t)), 3200), 500) * np.sin(np.pi * t / d) ** 2 * .055
def nevoa(d=3.4): t = tt(d); return lp(hp(rng.standard_normal(len(t)), 250), 1400) * np.sin(np.pi * t / d) ** 2 * .05
def liga():
    t = tt(.5); return (np.sin(2 * np.pi * 880 * t) * np.exp(-t * 14) + np.sin(2 * np.pi * 1320 * t) * np.exp(-np.maximum(0, t - .09) * 12) * (t > .09)) * .16
for c in CLIQUES: add(clique(), c, pan=.15)
for c in TOQUES: add(toque(), c, pan=rng.uniform(-.3, .3))
for i, c in enumerate(PINGS): add(ping([1047, 1319, 1568][i % 3]), c, pan=(-.2, 0, .2)[i % 3])
for c in CENAS[1:]: add(sopro(), c - .5, pan=rng.uniform(-.4, .4))
add(nevoa(), 4.2); add(clique(), CHAVE, 1.3); add(liga(), CHAVE + .05)
for m, g in [(72, 1), (76, .8), (79, .7), (84, .5)]: add(pluck(m, g * 1.6), 57.4)

ir = rng.standard_normal(int(2.6 * SR)) * np.exp(-tt(2.6) * 2.6) * .02
Lw = L + fftconvolve(L, ir)[:N] * .55; Rw = R + fftconvolve(R, ir[::-1])[:N] * .55
env = np.ones(N); a = int(.8 * SR); env[:a] = np.linspace(0, 1, a); b = int(2.2 * SR); env[-b:] = np.linspace(1, 0, b) ** 1.4
mix = np.stack([Lw, Rw], 1) * env[:, None]; mix = np.tanh(mix / np.abs(mix).max() * 1.2) * .86
wavfile.write('trilha.wav', SR, (mix * 32767).astype(np.int16))
