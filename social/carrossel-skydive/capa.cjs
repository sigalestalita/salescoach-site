// node capa.cjs → só out/01.jpg (sem refazer os vídeos)
const { chromium } = require('playwright'); const path = require('path');
(async () => { const b = await chromium.launch(); const p = await b.newPage({ viewport: { width: 1200, height: 1500 } });
  await p.goto('file://' + path.join(__dirname, 'cards.html?modo=fundo')); await p.waitForFunction(() => document.body.dataset.ok);
  await p.waitForTimeout(300); await (await p.$('#c01')).screenshot({ path: path.join(__dirname, 'out', '01.jpg'), type: 'jpeg', quality: 94 }); await b.close(); })();
