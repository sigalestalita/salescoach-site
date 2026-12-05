// node render.cjs  →  out/post.jpg (2160×2700)
const { chromium } = require('playwright');
const path = require('path');
(async () => {
  const b = await chromium.launch();
  const p = await b.newPage({ viewport: { width: 1080, height: 1350 }, deviceScaleFactor: +(process.argv[2] || 2) });
  await p.goto('file://' + path.join(__dirname, 'post.html'));
  await p.waitForLoadState('networkidle');
  await p.evaluate(() => document.fonts.ready);
  await p.waitForTimeout(400);
  await (await p.$('.slide')).screenshot({ path: path.join(__dirname, 'out', 'post.jpg'), type: 'jpeg', quality: 95 });
  await b.close();
})();
