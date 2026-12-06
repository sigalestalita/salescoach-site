// node render.cjs  →  out/muse-celular.png e out/muse-celular-inclinado.png (PNG transparente, 3x, aparado)
const { chromium } = require('playwright');
const path = require('path');
const { execFileSync } = require('child_process');
(async () => {
  const b = await chromium.launch();
  const p = await b.newPage({ viewport: { width: 520, height: 980 }, deviceScaleFactor: 3 });
  const reto = path.join(__dirname, 'out/muse-celular.png'), incl = path.join(__dirname, 'out/muse-celular-inclinado.png');
  await p.goto('file://' + path.join(__dirname, 'celular.html'));
  await p.waitForFunction(() => document.body.dataset.ok);
  await p.waitForTimeout(300);
  await (await p.$('#palco')).screenshot({ path: reto, omitBackground: true });
  execFileSync('convert', [reto, '-trim', '+repage', '-bordercolor', 'none', '-border', '12', reto]);   // apara a sobra transparente
  // versão inclinada: perspectiva aplicada na imagem já renderizada em 3x (no navegador o 3D sai borrado)
  const [w, h] = execFileSync('identify', ['-format', '%w %h', reto]).toString().split(' ').map(Number);
  const pts = `0,0 ${w * .075},${h * .034}  ${w},0 ${w * .955},0  ${w},${h} ${w * .972},${h}  0,${h} ${w * .098},${h * .962}`;
  execFileSync('convert', [reto, '-background', 'none', '-virtual-pixel', 'transparent', '-filter', 'Lanczos', '-distort', 'Perspective', pts,
    '-trim', '+repage', '-bordercolor', 'none', '-border', '12', incl]);
  await b.close();
})();
