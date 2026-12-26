// node render.cjs [01 02 ...] → out/NN.jpg (padrão: todos)
const { chromium } = require('playwright'); const path = require('path');
(async () => { const b = await chromium.launch(); const p = await b.newPage({ viewport: { width: 1200, height: 1500 } });
  await p.goto('file://' + path.join(__dirname, process.env.PAGINA || 'cards.html')); await p.waitForFunction(() => document.body.dataset.ok); await p.waitForTimeout(300);
  const ids = process.argv.slice(2).length ? process.argv.slice(2) : ['01','02','03','04','05','06','07'];
  for (const id of ids) await (await p.$('#c' + id)).screenshot({ path: path.join(__dirname, process.env.SAIDA || 'out', id + '.jpg'), type: 'jpeg', quality: 94 });
  await b.close(); })();
