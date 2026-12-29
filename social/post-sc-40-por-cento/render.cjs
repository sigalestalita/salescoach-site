// node render.cjs [escala]  →  out/post-01.jpg, post-02.jpg e post-03.jpg (2160×2700 em 2x)
// node render.cjs 1 post-2.html out/teste.jpg  →  um arquivo só, para conferir
const { chromium } = require('playwright');
const path = require('path');
(async () => {
  const b = await chromium.launch();
  const p = await b.newPage({ viewport: { width: 1080, height: 1350 }, deviceScaleFactor: +(process.argv[2] || 2) });
  const pecas = process.argv[3] ? [[process.argv[3], process.argv[4] || 'out/teste.jpg']] : [['post.html', 'out/post-01.jpg'], ['post-2.html', 'out/post-02.jpg'], ['post-3.html', 'out/post-03.jpg']];
  for (const [arq, saida] of pecas) {
    await p.goto('file://' + path.join(__dirname, arq));
    await p.waitForLoadState('networkidle');
    await p.waitForFunction(() => document.body.dataset.ok);
    await p.waitForTimeout(400);
    await (await p.$('.slide')).screenshot({ path: path.join(__dirname, saida), type: 'jpeg', quality: 95 });
  }
  await b.close();
})();
