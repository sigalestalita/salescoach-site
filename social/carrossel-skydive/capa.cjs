// node capa.cjs [01 11 ...] → só os cards estáticos pedidos (padrão: 01), sem refazer os vídeos
const { chromium } = require('playwright'); const path = require('path');
(async () => { const b = await chromium.launch(); const p = await b.newPage({ viewport: { width: 1200, height: 1500 } });
  await p.goto('file://' + path.join(__dirname, 'cards.html?modo=fundo')); await p.waitForFunction(() => document.body.dataset.ok);
  await p.waitForTimeout(300); for (const id of (process.argv.slice(2).length ? process.argv.slice(2) : ['01'])) await (await p.$('#c' + id)).screenshot({ path: path.join(__dirname, 'out', id + '.jpg'), type: 'jpeg', quality: 94 }); await b.close(); })();
