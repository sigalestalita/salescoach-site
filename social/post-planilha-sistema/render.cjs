// node render.cjs [escala]  →  out/post.jpg (2160×2880 em 2x). Antes, se a tela mudar: node tela.cjs && python3 montar.py foto.png img/tela.png img/cena.jpg
const { chromium } = require('playwright');
const path = require('path');
(async () => {
  const b = await chromium.launch();
  const p = await b.newPage({ viewport: { width: 1080, height: 1440 }, deviceScaleFactor: +(process.argv[2] || 2) });
  await p.goto('file://' + path.join(__dirname, 'post.html'));
  await p.waitForFunction(() => document.body.dataset.ok);
  await p.waitForTimeout(400);
  await (await p.$('.slide')).screenshot({ path: path.join(__dirname, 'out/post.jpg'), type: 'jpeg', quality: 95 });
  await b.close();
})();
