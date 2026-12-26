// node premium.cjs [id] medir  ->  midia/<id>-caixas.json; depois fundo-vidro.py <id>; depois:
// node premium.cjs [id] [a|b|c]  ->  out-premium/<id>-a-1.jpg (vidro) e <id>-b-1.jpg (claro) e <id>-c-1.jpg (papel preto), 2160x2700
const { chromium } = require('playwright');
const path = require('path');
const id = process.argv[2] || 'natal';
(async () => {
  const b = await chromium.launch();
  const p = await b.newPage({ viewport: { width: 1080, height: 1350 }, deviceScaleFactor: 2 });
  await p.goto('file://' + path.join(__dirname, 'premium.html') + '?id=' + id, { waitUntil: 'networkidle' });
  await p.evaluate(() => document.fonts.ready);
  await p.waitForTimeout(400);
  if (process.argv[3] === 'medir') {
    const c = await p.$$eval('.a .caixa', (e) => e.map((x) => { const h = Math.ceil(x.offsetHeight); return [70, (1350 - h) / 2, 940, h]; }));
    require('fs').writeFileSync(path.join(__dirname, 'midia', id + '-caixas.json'), JSON.stringify(c)); console.log(c.map((x) => x[3]).join(' ')); return b.close();
  }
  for (const s of await p.$$(process.argv[3] ? '.' + process.argv[3] : '.s')) {
    const n = await s.getAttribute('id');
    await s.screenshot({ path: path.join(__dirname, 'out-premium', id + '-' + n[0] + '-' + n.slice(1) + '.jpg'), type: 'jpeg', quality: 93 });
  }
  await b.close();
})();
