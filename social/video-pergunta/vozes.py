"""python3 vozes.py MATERIAL -> MATERIAL/som.wav: ar da sala, cada fala nivelada no segundo exato e a trilha, que recua sob as vozes e cresce no fecho (plano.json)"""
import sys, json, os, subprocess, numpy as np
M = sys.argv[1]; J = json.load(open(os.path.join(os.path.dirname(os.path.abspath(__file__)), 'plano.json'))); R = 48000
le = lambda f, af='anull': np.frombuffer(subprocess.run(['ffmpeg', '-v', 'error', '-i', f, '-af', af, '-ac', '1', '-ar', str(R), '-f', 'f32le', '-'], capture_output=True, check=True).stdout, 'f').copy()
T = sum(c['d'] for c in J['cortes']); TF = sum(c['d'] for c in J['cortes'] if 'v' in c); o = np.zeros(int(T * R) + R, 'f')
s = le(f'{M}/c1.mp4', 'highpass=f=80')[int(.1 * R):int(1.9 * R)]; s = np.concatenate([s, s[::-1]]); s = np.tile(s, int(TF * R / len(s)) + 1)[:int(TF * R)] * 2.2  # ar da sala
s[:4800] *= np.linspace(0, 1, 4800); s[-9600:] *= np.linspace(1, 0, 9600); o[:len(s)] += s
for v in J['vozes']:
    a = le(f"{M}/v/{v['a']}.mp3", f"atempo={v['t']},highpass=f=95,lowpass=f={8500 if v.get('sala') else 13000}")
    a *= 10 ** (-20 / 20) / np.sqrt((a[abs(a) > .05 * abs(a).max()] ** 2).mean())
    a = np.tanh(a * 1.4) / 1.4
    if v.get('sala'):  # primeiras reflexões curtas: a voz fica dentro da sala
        b = np.zeros(len(a) + R // 4, 'f'); b[:len(a)] += a; r = np.random.default_rng(5)
        for d, g in [(.011, .16), (.019, .12), (.029, .1), (.041, .07), (.058, .05), (.079, .035), (.105, .02)]: k = int(d * R); b[k:k + len(a)] += a * g * (1 if r.random() > .4 else -1)
        a = b * .93
    i = int(v['em'] * R); o[i:i + len(a)] += a
    print(v['a'], round(v['em'], 2), round(v['em'] + len(a) / R, 2))
N = int(T * R); o = o[:N]; X = J['musica']
m = np.frombuffer(subprocess.run(['ffmpeg', '-v', 'error', '-i', f'{M}/musica.mp3', '-ac', '2', '-ar', str(R), '-f', 'f32le', '-'], capture_output=True, check=True).stdout, 'f').reshape(-1, 2)
tr = np.zeros((N + 9 * R, 2), 'f'); q = 0; F = int(.08 * R)
for j, (x, y) in enumerate(X['trechos']):  # emendas de 80 ms
    a = m[int(x * R):int(y * R) + F].copy()
    if j: a[:F] *= np.linspace(0, 1, F)[:, None]
    a[-F:] *= np.linspace(1, 0, F)[:, None]; k = int(q * R); tr[k:k + len(a)] += a; q += y - x
tr = tr[:N]; t = np.arange(N) / R; fala = np.zeros(N)
for v in J['vozes']: fala[(t > v['em'] - .1) & (t < v['em'] + v['p'][-1][0] / v['t'] - .1)] = 1
k = int(.35 * R); fala = np.convolve(np.pad(fala, k // 2, mode='edge')[::48], np.hanning(k // 48) / np.hanning(k // 48).sum(), 'same'); fala = np.interp(np.arange(N) / 48, np.arange(len(fala)) - k / 96, fala)
db = X['cena'] + (X['sob_voz'] - X['cena']) * fala + (X['fecho'] - X['cena']) * np.clip((t - TF + .6) / 1.2, 0, 1)
final = o[:, None] + tr * (10 ** (db / 20))[:, None]; final[-int(.6 * R):] *= np.linspace(1, 0, int(.6 * R))[:, None]
final *= .89 / max(.89, abs(final).max())
subprocess.run(['ffmpeg', '-v', 'error', '-y', '-f', 'f32le', '-ar', str(R), '-ac', '2', '-i', '-', '-c:a', 'pcm_s16le', f'{M}/som.wav'], input=final.astype('f').tobytes(), check=True)
g = lambda a: round(20 * np.log10(np.sqrt((a ** 2).mean()) + 1e-7), 1)
for v in J['vozes']: a, b = int(v['em'] * R), int((v['em'] + v['p'][-1][0] / v['t'] - .2) * R); print(v['a'], 'voz', g(o[a:b]), 'trilha', g((tr * (10 ** (db / 20))[:, None])[a:b]))
print('silêncio do dono', g(final[int(11.9 * R):int(13.2 * R)]), 'fecho', g(final[int(30 * R):int(35 * R)]))
