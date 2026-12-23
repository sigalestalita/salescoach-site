// node ponte.cjs MATERIAL [t1,t2 (amostras)] -> MATERIAL/ponte.mp4 (9,3 s, 24 fps)
const { chromium } = require('playwright'), path = require('path'), { spawn } = require('child_process'), M = process.argv[2], A = process.argv[3];
(async () => {
  const b = await chromium.launch(), N = 224, T = 3, buf = [];
  const pg = await Promise.all([...Array(T)].map(async () => { const p = await b.newPage({ viewport: { width: 1080, height: 1920 } }); await p.goto('file://' + path.join(__dirname, 'ponte.html')); await p.evaluate(() => document.fonts.ready); return p; }));
  const tira = async (p, t, o) => { await p.evaluate((t) => seek(t), t); return p.screenshot(o); };
  if (A) { for (const t of A.split(',')) await tira(pg[0], +t, { path: `${M}/p${t}.png` }); return b.close(); }
  await Promise.all(pg.map(async (p, k) => { for (let i = k; i < N; i += T) buf[i] = await tira(p, i / 24, { type: 'jpeg', quality: 97 }); }));
  const f = spawn('ffmpeg', ['-v', 'error', '-y', '-f', 'image2pipe', '-r', '24', '-i', '-', '-f', 'lavfi', '-i', 'anullsrc=r=48000:cl=stereo', '-shortest', '-vf', 'scale=in_color_matrix=bt601:in_range=full:out_color_matrix=bt709:out_range=tv,format=yuv420p', '-color_primaries', 'bt709', '-color_trc', 'bt709', '-colorspace', 'bt709', '-c:v', 'libx264', '-crf', '12', '-preset', 'fast', '-c:a', 'aac', M + '/ponte.mp4'], { stdio: ['pipe', 2, 2] });
  for (const x of buf) f.stdin.write(x); f.stdin.end(); await new Promise((r) => f.on('close', r)); await b.close();
})();
