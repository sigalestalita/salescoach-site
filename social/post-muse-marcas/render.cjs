// node render.cjs  →  out/marcas-01.jpg … marcas-08.jpg
const { chromium } = require('playwright');
const path = require('path');
const pecas = [['carrossel.html', 'marcas']];
(async () => {
  const b = await chromium.launch();
  const p = await b.newPage({ viewport: { width: 1080, height: 1350 }, deviceScaleFactor: 2 });
  for (const [arq, nome] of pecas) {
    await p.goto('file://' + path.join(__dirname, arq));
    await p.waitForLoadState('networkidle');
    await p.evaluate(() => document.fonts.ready);
    await p.waitForTimeout(500);
    const els = await p.$$('.slide');
    for (let i = 0; i < els.length; i++) {
      const sufixo = els.length > 1 ? '-' + String(i + 1).padStart(2, '0') : '';
      await els[i].screenshot({ path: path.join(__dirname, 'out', nome + sufixo + '.jpg'), type: 'jpeg', quality: 95 });
    }
  }
  await b.close();
})();
