// node render.cjs [escala]  →  out/story.jpg (1080×1920) e out/feed.jpg (1080×1350), em 2x por padrão
const { chromium } = require('playwright');
const path = require('path');
(async () => {
  const escala = +(process.argv[2] || 2);
  const b = await chromium.launch();
  const p = await b.newPage({ viewport: { width: 2400, height: 2100 }, deviceScaleFactor: escala });
  await p.goto('file://' + path.join(__dirname, 'post.html'));
  await p.waitForFunction(() => document.body.dataset.ok, null, { timeout: 30000 });
  await p.waitForTimeout(300);
  for (const s of await p.$$('.slide')) await s.screenshot({ path: path.join(__dirname, 'out', (await s.getAttribute('id')) + '.jpg'), type: 'jpeg', quality: 93 });
  await b.close();
})();
