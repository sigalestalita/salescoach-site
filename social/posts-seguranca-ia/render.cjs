// node render.cjs [escala] [arquivo-de-saida] [pagina.html]  →  out/post.jpg (2160×2700 em 2x)
const { chromium } = require('playwright');
const path = require('path');
(async () => {
  const b = await chromium.launch();
  const p = await b.newPage({ viewport: { width: 1080, height: 1350 }, deviceScaleFactor: +(process.argv[2] || 2) });
  p.on('pageerror', (e) => console.log('erro', e.message));
  await p.goto('file://' + path.join(__dirname, process.argv[4] || 'post.html'));
  await p.waitForFunction(() => document.body.dataset.ok);
  await p.waitForTimeout(300);
  await (await p.$('#post')).screenshot({ path: path.join(__dirname, 'out', process.argv[3] || 'post.jpg'), type: 'jpeg', quality: 93 });
  await b.close();
})();
