"""python3 monta.py MATERIAL saida.mp4 [segundo_da_cadeira]  (1080x1920, 25 fps)
Os cortes caem nos ataques do piano da trilha: 4,3 / 7,7 / 11,1 / 14,6 e o fecho em 24,8 s."""
import sys, subprocess
M, SAI = sys.argv[1:3]; CAD = float(sys.argv[3]) if len(sys.argv) > 3 else 20.9
# arquivo, entrada, duração. c3 entra em 1,75 s: antes disso o gerador desenhou uma mão a mais.
P = [('cena1-teste', .84, 4.32), ('c2', .2, 3.4), ('c3', 1.76, 3.4), ('c4', .3, 3.48), ('c5', .04, 5.12), ('c6b', .0, 5.08)]
FIM, C = sum(p[2] for p in P), [(1, 2.0), (2, 1.8), (3, 2.6)]
TOT = FIM + sum(c[1] for c in C)
a, f, n = [], [], 0
for i, (q, e, d) in enumerate(P):
    a += ['-ss', str(e), '-t', str(d), '-i', f'{M}/{q}.mp4']
    f.append(f'[{i}:v]fps=25,scale=1080:1920,setsar=1,setpts=PTS-STARTPTS,tpad=stop_mode=clone:stop_duration=1,trim=duration={d}[v{i}]')
k = len(P)
f.append(''.join(f'[v{i}]' for i in range(k)) + f'concat=n={k}[cenas]')
f.append(f'color=0xf3f4ee:s=1080x1920:r=25:d={TOT},format=rgba,fade=in:st={FIM-.32}:d=0.4:alpha=1[papel]')
f.append(f'[cenas]tpad=stop_mode=clone:stop_duration={TOT-FIM}[base];[base][papel]overlay[t0]')
t = FIM
for j, (c, d) in enumerate(C):
    a += ['-loop', '1', '-r', '25', '-t', str(TOT), '-i', f'{M}/fecho/{c}.png']
    sai = '' if j == 2 else f',fade=out:st={t+d-.24}:d=0.24:alpha=1'
    f.append(f'[{k+j}:v]format=rgba,fade=in:st={t+.12}:d=0.4:alpha=1{sai}[c{j}];[t{j}][c{j}]overlay[t{j+1}]'); t += d
f.append('[t3]noise=alls=3:allf=t,scale=out_color_matrix=bt709:out_range=tv,format=yuv420p[v]')
s = k + 3
# som, entrada, duração, início no filme, ganho dB
S = [('musica', 0, TOT, 0, 0), ('s_casa', 4.7, 7.9, 0, 6), ('s_escritorio', 3, 7.0, 7.6, 12), ('s_laptop', 0, 2, 14.6 + 2.75 - 1.2, 2), ('s_cadeira', 0, 4, CAD - 1.6, 14)]
for j, (q, e, d, ini, g) in enumerate(S):
    a += ['-ss', str(e), '-t', str(d), '-i', f'{M}/{q}.mp3']
    f.append(f'[{s+j}:a]aformat=sample_rates=48000:channel_layouts=stereo,afade=in:d=0.15,afade=out:st={max(d-.5,0)}:d=0.5,volume={g}dB,adelay={int(ini*1000)}:all=1[a{j}]')
f.append(''.join(f'[a{j}]' for j in range(len(S))) + f'amix={len(S)}:normalize=0,apad,atrim=0:{TOT},loudnorm=I=-15:TP=-1.5:LRA=14,aresample=48000[a]')
sys.exit(subprocess.run(['ffmpeg', '-v', 'error', '-y', *a, '-filter_complex', ';'.join(f), '-map', '[v]', '-map', '[a]', '-t', str(TOT), '-c:v', 'libx264', '-preset', 'medium', '-crf', '19', '-maxrate', '10M', '-bufsize', '20M', '-color_primaries', 'bt709', '-color_trc', 'bt709', '-colorspace', 'bt709', '-c:a', 'aac', '-b:a', '256k', '-movflags', '+faststart', SAI]).returncode)
