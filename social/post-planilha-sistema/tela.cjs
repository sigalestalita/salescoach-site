// node tela.cjs  →  img/tela.png (tela do sistema, 3840×2400)
const { chromium } = require('playwright'); const path = require('path');
(async () => {
  const b = await chromium.launch();
  const p = await b.newPage({ viewport: { width: 960, height: 600 }, deviceScaleFactor: 4 });
  await p.goto('file://' + path.join(__dirname, 'tela.html'));
  await p.waitForFunction(() => document.body.dataset.ok);
  await p.waitForTimeout(300);
  await (await p.$('#tela')).screenshot({ path: path.join(__dirname, 'img/tela.png') });
  await b.close();
})();
