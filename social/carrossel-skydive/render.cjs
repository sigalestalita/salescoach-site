// node render.cjs  →  out/NN.jpg (cards estáticos, 1080×1440) e out/NN.mp4 (cards com vídeo)
const { chromium } = require('playwright');
const { execFileSync } = require('child_process');
const path = require('path');
const FF = 'ffmpeg';
(async () => {
  const b = await chromium.launch();
  const p = await b.newPage({ viewport: { width: 1200, height: 1500 } });
  await p.goto('file://' + path.join(__dirname, 'cards.html?modo=fundo'));
  await p.waitForFunction(() => document.body.dataset.ok, null, { timeout: 30000 });
  await p.waitForTimeout(300);
  const cards = await p.evaluate(() => CARDS);
  for (const c of cards) {
    const el = await p.$('#c' + c.id);
    if (c.tipo !== 'video') { await el.screenshot({ path: path.join(__dirname, 'out', c.id + '.jpg'), type: 'jpeg', quality: 94 }); continue; }
    const fundo = path.join(__dirname, 'out', c.id + '-fundo.png');
    await el.screenshot({ path: fundo });
    // vídeo recortado entra na moldura (20,128 · 1040×828) com cantos arredondados de 40px
    const filtro = "[1]scale=1040:828,format=rgba,geq=r='r(X,Y)':g='g(X,Y)':b='b(X,Y)':a='if(gt(abs(X-519.5),479.5)*gt(abs(Y-413.5),373.5),if(lte(hypot(abs(X-519.5)-479.5,abs(Y-413.5)-373.5),40),255,0),255)'[v];[0][v]overlay=20:128:shortest=1,format=yuv420p";
    execFileSync(FF, ['-loglevel', 'error', '-y', '-loop', '1', '-i', fundo, '-i', path.join(__dirname, 'midia', 'v' + c.id + '.mp4'), '-filter_complex', filtro, '-c:v', 'libx264', '-crf', '18', '-r', '30', '-movflags', '+faststart', path.join(__dirname, 'out', c.id + '.mp4')]);
    require('fs').unlinkSync(fundo);
  }
  await b.close();
})();
