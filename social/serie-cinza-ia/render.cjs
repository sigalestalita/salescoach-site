// node render.cjs [escala] [arquivo.html saida.jpg]  →  out/01-95-por-cento.jpg, 02-ctrl-c-ctrl-v.jpg e 03-cliente-23h.jpg (2160×2880 em 2x)
const { chromium } = require('playwright');
const path = require('path');
(async () => {
  const b = await chromium.launch();
  const p = await b.newPage({ viewport: { width: 1080, height: 1440 }, deviceScaleFactor: +(process.argv[2] || 2) });
  const pecas = process.argv[3] ? [[process.argv[3], process.argv[4] || 'out/teste.jpg']] : ['01-95-por-cento', '02-ctrl-c-ctrl-v', '03-cliente-23h'].map(n => [n + '.html', 'out/' + n + '.jpg']);
  for (const [arq, saida] of pecas) {
    await p.goto('file://' + path.join(__dirname, arq));
    await p.waitForFunction(() => document.body.dataset.ok);
    await p.waitForTimeout(400);
    await (await p.$('.slide')).screenshot({ path: path.join(__dirname, saida), type: 'jpeg', quality: 95 });
  }
  await b.close();
})();
