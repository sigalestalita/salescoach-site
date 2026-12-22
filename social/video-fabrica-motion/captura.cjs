// node captura.cjs folha <v 0|1> <saida.png> t1 t2 ...   -> folha de contato
// node captura.cjs trecho <v 0|1> <saida.mp4> <f0> <f1>  -> quadros f0..f1 a 120 qps (o borrão de movimento sai da média)
const { chromium } = require('playwright'), path = require('path'), { spawn } = require('child_process');
const [modo, v, saida, ...r] = process.argv.slice(2), W = v === '1' ? 1080 : 1920, H = v === '1' ? 1920 : 1080;
(async () => {
  const b = await chromium.launch(), p = await b.newPage({ viewport: { width: W, height: H } });
  p.on('pageerror', (e) => console.log('ERRO', e.message));
  await p.goto('file://' + path.join(__dirname, 'filme.html') + '?cap=1&v=' + v);
  await p.waitForFunction(() => document.body.dataset.ok, null, { timeout: 15000 });
  const foto = async (t) => { await p.evaluate((x) => window.render(x), t); return p.screenshot({ type: 'jpeg', quality: 94 }); };
  if (modo === 'folha') {
    const fs = require('fs'), os = require('os'), d = fs.mkdtempSync(path.join(os.tmpdir(), 'folha-'));
    let i = 0; for (const t of r) fs.writeFileSync(path.join(d, String(i++).padStart(3, '0') + '.jpg'), await foto(+t));
    const col = v === '1' ? 8 : 4, f = spawn('ffmpeg', ['-v', 'error', '-y', '-i', d + '/%03d.jpg', '-vf', `scale=${v === '1' ? 240 : 480}:-1,tile=${col}x${Math.ceil(r.length / col)}:padding=6:color=gray`, '-frames:v', '1', saida], { stdio: 'inherit' });
    await new Promise((k) => f.on('close', k));
  } else {
    const f = spawn('ffmpeg', ['-v', 'error', '-y', '-f', 'image2pipe', '-c:v', 'mjpeg', '-framerate', '120', '-i', '-', '-c:v', 'libx264', '-preset', 'ultrafast', '-crf', '6', '-pix_fmt', 'yuv444p', saida], { stdio: ['pipe', 'inherit', 'inherit'] });
    for (let i = +r[0]; i < +r[1]; i++) { const x = await foto(i / 120); if (!f.stdin.write(x)) await new Promise((k) => f.stdin.once('drain', k)); }
    f.stdin.end(); await new Promise((k) => f.on('close', k));
  }
  await b.close();
})();
