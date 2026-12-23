"""python3 monta.py MATERIAL saida.mp4 [video_pronto.mp4]   (com video_pronto, refaz só o som; 1080x1920, 24 fps; cortes, falas e trechos da trilha em plano.json)
Rode antes textos.cjs e vozes.py."""
import sys, json, os, subprocess
M, SAI = sys.argv[1:3]; J = json.load(open(os.path.join(os.path.dirname(os.path.abspath(__file__)), 'plano.json')))
a, f, t, leg = [], [], 0, []
def ent(*x): a.extend(x); ent.n += 1; return ent.n - 1
ent.n = 0
for i, c in enumerate(J['cortes']):
    d = c['d']
    if 'v' in c:
        s = c.get('s', 1); k = ent('-ss', str(c['e']), '-t', f'{d * s + .1:.3f}', '-i', f"{M}/{c['v']}.mp4")
        f.append(f"[{k}:v]setpts=(PTS-STARTPTS)/{s},fps=24,scale=1080:1920,setsar=1,format=yuv420p,tpad=stop_mode=clone:stop_duration=1,trim=duration={d}[v{i}]")
        if 'r' in c: leg.append((c['r'][0], t + c['r'][1], t + d - .02))
    else:
        p = ent('-loop', '1', '-r', '24', '-t', str(d), '-i', f"{M}/tx/{c['c']}.png")
        s = '' if c.get('fim') else f",fade=out:st={d-.2}:d=0.2:alpha=1"
        f.append(f"[{p}:v]format=rgba,fade=in:d=0.35:alpha=1{s}[p{i}];color=0xf3f4ee:s=1080x1920:r=24:d={d}[b{i}];[b{i}][p{i}]overlay,setsar=1,format=yuv420p[v{i}]")
    t += d
TF = sum(c['d'] for c in J['cortes'] if 'v' in c); n = len(J['cortes']); f.append(''.join(f'[v{i}]' for i in range(n)) + f'concat=n={n}[x0]')
for j, (q, i, o) in enumerate(leg):
    k = ent('-loop', '1', '-r', '24', '-t', f'{o-i:.3f}', '-i', f'{M}/tx/{q}.png')
    f.append(f"[{k}:v]format=rgba,fade=in:d=0.3:alpha=1,setpts=PTS+{i:.3f}/TB[l{j}];[x{j}][l{j}]overlay=eof_action=pass[x{j+1}]")
k = ent('-f', 'concat', '-safe', '0', '-i', f'{M}/tx/falas.txt')
f.append(f'[{k}:v]fps=24,format=rgba[fl];[x{len(leg)}][fl]overlay=eof_action=pass[xf];[xf]noise=alls=3:allf=t,scale=out_color_matrix=bt709:out_range=tv,format=yuv420p[v]')
P = sys.argv[3] if len(sys.argv) > 3 else None
if P: a.clear(); f.clear(); ent.n = 0; ent('-i', P)
v = ent('-i', f'{M}/som.wav'); f.append(f'[{v}:a]loudnorm=I=-15:TP=-1.5:LRA=12,aresample=48000[a]')
print('duração', round(t, 2))
sys.exit(subprocess.run(['ffmpeg', '-v', 'error', '-y', *a, '-filter_complex', ';'.join(f), *(['-map', '0:v', '-c:v', 'copy'] if P else ['-map', '[v]', '-c:v', 'libx264', '-preset', 'medium', '-crf', '18', '-maxrate', '10M', '-bufsize', '20M', '-color_primaries', 'bt709', '-color_trc', 'bt709', '-colorspace', 'bt709']), '-map', '[a]', '-t', str(t), '-c:a', 'aac', '-b:a', '256k', '-movflags', '+faststart', SAI]).returncode)
