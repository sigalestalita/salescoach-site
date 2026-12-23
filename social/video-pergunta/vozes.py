"""python3 vozes.py MATERIAL -> MATERIAL/vozes.wav: ar da sala + cada fala nivelada, no segundo exato do filme (plano.json)"""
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
subprocess.run(['ffmpeg', '-v', 'error', '-y', '-f', 'f32le', '-ar', str(R), '-ac', '1', '-i', '-', '-ac', '2', '-c:a', 'pcm_s16le', f'{M}/vozes.wav'], input=np.clip(o[:int(T * R)], -.98, .98).tobytes(), check=True)
