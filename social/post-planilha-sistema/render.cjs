// node render.cjs [escala]  →  out/post.jpg (2160×2880 em 2x) · node render.cjs 2 post-degrade.html out/post-degrade.jpg  →  a variação escura
const { chromium } = require('playwright');
const path = require('path');
(async () => {
  const b = await chromium.launch();
  const p = await b.newPage({ viewport: { width: 1080, height: 1440 }, deviceScaleFactor: +(process.argv[2] || 2) });
  await p.goto('file://' + path.join(__dirname, process.argv[3] || 'post.html'));
  await p.waitForFunction(() => document.body.dataset.ok);
  await p.waitForTimeout(400);
  await (await p.$('.slide')).screenshot({ path: path.join(__dirname, process.argv[4] || 'out/post.jpg'), type: 'jpeg', quality: 95 });
  await b.close();
})();
