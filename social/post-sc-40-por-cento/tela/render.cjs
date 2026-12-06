// node tela/render.cjs  →  img/tela.png (3000×1920), a tela do produto que entra no notebook do card 3
const { chromium } = require('playwright');
const path = require('path');
(async () => {
  const b = await chromium.launch();
  const p = await b.newPage({ viewport: { width: 1000, height: 640 }, deviceScaleFactor: 3 });
  await p.goto('file://' + path.join(__dirname, 'tela.html'));
  await p.waitForFunction(() => document.body.dataset.ok);
  await p.waitForTimeout(300);
  await p.screenshot({ path: path.join(__dirname, '..', 'img', 'tela.png') });
  await b.close();
})();
