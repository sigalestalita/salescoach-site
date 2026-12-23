"""python monta.py QUADROS TEXTOS trilha.wav saida.mp4  (zoom lento dos planos parados, textos, grão)"""
import sys, json, subprocess, numpy as np
from PIL import Image, ImageFilter
from scipy.ndimage import gaussian_filter
import filme as F
Q, TX, som, sai = sys.argv[1:5]; T = json.load(open('textos.json')); I = [np.asarray(Image.open(f'{TX}/{i}.png').convert('RGBA'), 'f') / 255 for i in range(len(T))]; r = np.random.default_rng(3); G = []
for _ in range(8): x = gaussian_filter(r.normal(0, 1, (1920, 1080)), .7); G.append((x / x.std() * 1.7).astype('f')[..., None])
PL = [(0, 72, 1., 1.07), (156, 192, 1.05, 1.), (192, 228, 1., 1.05), (228, 264, 1.06, 1.), (264, 295, 1., 1.05), (432, 470, 1., 1.0), (612, 672, 1., 1.0)]
p = subprocess.Popen(['ffmpeg', '-v', 'error', '-y', '-f', 'rawvideo', '-pix_fmt', 'rgb24', '-s', '1080x1920', '-r', '24', '-i', '-', '-i', som, '-vf', 'scale=out_color_matrix=bt709:out_range=tv', '-c:v', 'libx264', '-preset', 'slow', '-crf', '17', '-maxrate', '18M', '-bufsize', '24M', '-pix_fmt', 'yuv420p', '-color_primaries', 'bt709', '-color_trc', 'bt709', '-colorspace', 'bt709', '-c:a', 'aac', '-b:a', '256k', '-ar', '48000', '-movflags', '+faststart', '-t', '28', sai], stdin=subprocess.PIPE); c = (None, None)
for f in range(F.FIM):
    k = F.chave(f)
    if c[0] != k: c = (k, Image.open(f'{Q}/{k:04d}.png').convert('RGB'))
    im = c[1]; W, H = im.size; z = 1.; dx = dy = 0
    for a, b, z0, z1 in PL:
        if a <= f < b: z = z0 + (z1 - z0) * (f - a) / (b - a)
    if 408 <= f < 422: u = f - 408; a = np.exp(-u * .42) * W / 1080; dx, dy = 5 * a * np.sin(u * 2.7), 13 * a * np.cos(u * 2.5); z += .025 * np.exp(-u * .42)
    z *= 1.006
    w, h = W / z, H / z; x = min(max((W - w) / 2 + dx, 0), W - w); y = min(max((H - h) * .4 + dy, 0), H - h)
    q = im.resize((1080, 1920), Image.LANCZOS, box=(x, y, x + w, y + h))
    if W < 1080: q = q.filter(ImageFilter.UnsharpMask(1.6, 60, 1))
    q = np.asarray(q, 'f'); t = f / 24
    for l, m in zip(T, I):
        if l['a'] <= t < l['b']:
            u = min(1, (t - l['a']) / .3); e = 1 - (1 - u) ** 3; a = m[..., 3:] * (e if t > .2 or l['a'] > .2 else 1); d = int(round((1 - e) * 34))
            if d: a = np.roll(a, d, 0)
            q = q * (1 - a) + np.array([16, 18, 14], 'f') * a
    p.stdin.write(np.clip(q + G[f % 8] + .5, 0, 255).astype('u1').tobytes())
p.stdin.close(); sys.exit(p.wait())
