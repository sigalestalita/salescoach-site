// node render.cjs [escala]  →  out/card-prompt-azul.jpg, card-prompt-pb.jpg e as versões -sem-oculos (2160×2700 em 2x)
const { chromium } = require('playwright');
const path = require('path');
(async () => {
  const b = await chromium.launch();
  const p = await b.newPage({ viewport: { width: 1080, height: 1350 }, deviceScaleFactor: +(process.argv[2] || 2) });
  const pecas = process.argv[3] ? [[process.argv[3], process.argv[4] || 'out/teste.jpg']] : [['card-prompt-azul.html', 'out/card-prompt-azul.jpg'], ['card-prompt-pb.html', 'out/card-prompt-pb.jpg'], ['card-prompt-azul.html?v=sem', 'out/card-prompt-azul-sem-oculos.jpg'], ['card-prompt-pb.html?v=sem', 'out/card-prompt-pb-sem-oculos.jpg']];
  for (const [arq, saida] of pecas) {
    await p.goto('file://' + path.join(__dirname, arq));
    await p.waitForLoadState('networkidle');
    await p.waitForFunction(() => document.body.dataset.ok);
    await p.waitForTimeout(400);
    await (await p.$('.slide')).screenshot({ path: path.join(__dirname, saida), type: 'jpeg', quality: 95 });
  }
  await b.close();
})();
