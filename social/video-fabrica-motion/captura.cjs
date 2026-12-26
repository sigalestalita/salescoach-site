// node captura.cjs folha <v 0|1> <saida.png> t1 t2 ...   -> folha de contato
// node captura.cjs trecho <v 0|1> <saida.mp4> <f0> <f1>  -> quadros finais q0..q1 (30 qps) com borrão de movimento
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
    // cada quadro final (30 qps) é a média de 12 instantes dentro de meio intervalo; em trecho parado, 2 instantes repetidos
    const RAP = [[.1, .9], [1.4, 2.7], [4.1, 5.2], [6.4, 7.35], [8.3, 10.6], [11.2, 11.95], [12.7, 13.4], [13.85, 14.35], [14.6, 15.1], [15.35, 16], [16.35, 16.95], [17.6, 18.8], [20, 20.65], [22.9, 23.5], [23.7, 25.8]], N = 12;
    const f = spawn('ffmpeg', ['-v', 'error', '-y', '-f', 'image2pipe', '-c:v', 'mjpeg', '-framerate', '360', '-i', '-', '-vf', `tmix=frames=${N},select='eq(mod(n\\,${N})\\,${N - 1})',setpts=N/30/TB,scale=in_color_matrix=bt601:in_range=pc:out_color_matrix=bt709:out_range=pc`, '-r', '30', '-c:v', 'libx264', '-preset', 'ultrafast', '-qp', '4', '-pix_fmt', 'yuvj444p', saida], { stdio: ['pipe', 'inherit', 'inherit'] });
    for (let q = +r[0]; q < +r[1]; q++) {
      const t = q / 30, u = RAP.some(([a, b]) => t >= a - .04 && t < b) ? N : 2;
      for (let j = 0; j < u; j++) { const x = await foto(t + (j / u) * .5 / 30); for (let z = 0; z < N / u; z++) if (!f.stdin.write(x)) await new Promise((k) => f.stdin.once('drain', k)); }
    }
    f.stdin.end(); await new Promise((k) => f.on('close', k));
  }
  await b.close();
})();
