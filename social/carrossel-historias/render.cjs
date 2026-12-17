// node render.cjs [escala] [ids...]  →  out/<id>.jpg (1080×1350, em 2x por padrão)
const { chromium } = require('playwright');
const path = require('path');
(async () => {
  const escala = +(process.argv[2] || 2), ids = process.argv.slice(3);
  const b = await chromium.launch();
  const p = await b.newPage({ viewport: { width: 1200, height: 1500 }, deviceScaleFactor: escala });
  await p.goto('file://' + path.join(__dirname, 'carrossel.html'));
  await p.waitForFunction(() => document.body.dataset.ok, null, { timeout: 30000 });
  await p.waitForTimeout(300);
  for (const s of await p.$$('.slide')) {
    const id = await s.getAttribute('id');
    if (ids.length && !ids.includes(id)) continue;
    await s.screenshot({ path: path.join(__dirname, 'out', id + '.jpg'), type: 'jpeg', quality: 93 });
  }
  await b.close();
})();
