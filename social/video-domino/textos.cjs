// node textos.cjs PASTA -> um PNG transparente por texto
const { chromium } = require('playwright'), path = require('path'), fs = require('fs'), D = process.argv[2], T = require('./textos.json'), F = path.join(__dirname, '../serie-referencias-fabrica/fonts/');
(async () => {
  const b = await chromium.launch(), p = await b.newPage({ viewport: { width: 1080, height: 1920 } }); fs.mkdirSync(D, { recursive: true });
  for (let i = 0; i < T.length; i++) {
    const l = T[i]; fs.writeFileSync(D + '/t.html', `<meta charset=utf8><style>${[600, 800].map((w) => `@font-face{font-family:IT;font-weight:${w};src:url(file://${F}inter-tight-${w}-latin.woff2)}`).join('')}*{margin:0}body{width:1080px;height:1920px;color:#10120e}p{position:absolute;white-space:pre-line;left:${l.cabe ? (1080 - l.cabe) / 2 : 84}px;top:${l.y || 1168}px;font:${l.p || 800} ${l.t}px/.96 IT;letter-spacing:${l.p ? -.03 : -.05}em;word-spacing:.04em}</style><p>${l.s}</p>`);
    await p.goto('file://' + D + '/t.html'); await p.evaluate(() => document.fonts.ready);
    if (l.cabe) await p.evaluate((c) => { const e = document.querySelector('p'); e.style.wordSpacing = e.style.letterSpacing = '0'; e.style.letterSpacing = (c - e.getBoundingClientRect().width) / (e.textContent.length - 1) + 'px'; }, l.cabe);
    await p.waitForTimeout(60); await p.screenshot({ path: `${D}/${i}.png`, omitBackground: true });
  }
  await b.close();
})();
