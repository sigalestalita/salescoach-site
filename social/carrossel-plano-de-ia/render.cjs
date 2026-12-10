// node render.cjs [escala]  →  out/card-01.jpg … (2160×2700 em 2x)
const { chromium } = require('playwright');
const path = require('path');
(async () => {
  const b = await chromium.launch();
  const p = await b.newPage({ viewport: { width: 1080, height: 1350 }, deviceScaleFactor: +(process.argv[2] || 2) });
  p.on('pageerror', (e) => console.log('erro', e.message));
  const pagina = process.argv[3] || 'carrossel.html', pasta = process.argv[4] || 'out';
  await p.goto('file://' + path.join(__dirname, pagina));
  await p.waitForFunction(() => document.body.dataset.ok);
  await p.waitForTimeout(300);
  const n = await p.$$eval('.card', (c) => c.length);
  for (let s = 1; s <= n; s++) await (await p.$('#s' + s)).screenshot({ path: path.join(__dirname, pasta, `card-0${s}.jpg`), type: 'jpeg', quality: 93 });
  await b.close();
})();
