// node premium.cjs [id]  ->  out-premium/<id>-a-1.jpg (vidro) e <id>-b-1.jpg (claro), 2160x2700
const { chromium } = require('playwright');
const path = require('path');
const id = process.argv[2] || 'natal';
(async () => {
  const b = await chromium.launch();
  const p = await b.newPage({ viewport: { width: 1080, height: 1350 }, deviceScaleFactor: 2 });
  await p.goto('file://' + path.join(__dirname, 'premium.html') + '?id=' + id, { waitUntil: 'networkidle' });
  await p.evaluate(() => document.fonts.ready);
  await p.waitForTimeout(400);
  for (const s of await p.$$('.s')) {
    const n = await s.getAttribute('id');
    await s.screenshot({ path: path.join(__dirname, 'out-premium', id + '-' + n[0] + '-' + n.slice(1) + '.jpg'), type: 'jpeg', quality: 93 });
  }
  await b.close();
})();
