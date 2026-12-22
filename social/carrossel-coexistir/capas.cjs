const { chromium } = require('playwright'), path = require('path');
(async () => { const b = await chromium.launch(), p = await b.newPage({ viewport: { width: 1080, height: 1440 } });
  await p.goto('file://' + path.join(__dirname, 'capas.html'), { waitUntil: 'networkidle' }); await p.waitForTimeout(500);
  for (const i of ['a', 'b', 'c']) await (await p.$('#' + i)).screenshot({ path: path.join(__dirname, 'out-capas', `capa-${i}.jpg`), type: 'jpeg', quality: 95 }); 
  await (await p.$('#c')).screenshot({ path: path.join(__dirname, 'out', '01.jpg'), type: 'jpeg', quality: 95 }); await b.close(); })();
