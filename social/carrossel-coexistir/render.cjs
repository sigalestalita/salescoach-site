// node render.cjs -> out/01.jpg ... 10.jpg (1080x1440)
const { chromium } = require('playwright'), path = require('path');
(async () => { const b = await chromium.launch(), p = await b.newPage({ viewport: { width: 1200, height: 1500 } });
  await p.goto('file://' + path.join(__dirname, 'cards.html'), { waitUntil: 'networkidle' }); await p.waitForFunction(() => document.body.dataset.ok); await p.waitForTimeout(400);
  for (let i = 1; i < 11; i++) await (await p.$('#c' + i)).screenshot({ path: path.join(__dirname, 'out', `${String(i).padStart(2, '0')}.jpg`), type: 'jpeg', quality: 95 }); await b.close(); })();
