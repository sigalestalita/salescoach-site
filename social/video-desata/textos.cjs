// Textos impressos no papel, um PNG com alfa por plano (2160x3840 = o retângulo 9x16 da mesa).
const { chromium } = require('playwright'), path = require('path'), D = process.argv[2];
const T = require('./textos.json'), F = path.join(__dirname, '../serie-referencias-fabrica/fonts/');
const face = [300, 400, 600, 800].map(w => ['latin', 'latin-ext'].map(s => `@font-face{font-family:IT;font-weight:${w};src:url(file://${F}inter-tight-${w}-${s}.woff2);${s === 'latin-ext' ? 'unicode-range:U+0100-024F' : ''}}`).join('')).join('');
(async () => { const b = await chromium.launch(), p = await b.newPage({ viewport: { width: 1080, height: 1920 }, deviceScaleFactor: 2 }); const fs = require('fs');
  for (const [k, t] of Object.entries(T)) { fs.writeFileSync(`${D}/t.html`, `<meta charset=utf8><style>${face}*{margin:0}body{width:1080px;height:1920px;position:relative;font-family:IT;color:${t.cor}}p{position:absolute;white-space:pre-line}b{font-weight:800}</style>` +
      t.linhas.map(l => `<p style="left:${l.x ?? 84}px;top:${l.y}px;width:${l.w ?? 912}px;font:${l.p ?? 800} ${l.t}px/${l.e ?? .98} IT;letter-spacing:${l.k ?? -.055}em;text-align:${l.a ?? 'left'};opacity:${l.o ?? 1};word-spacing:.05em"${l.cabe ? ` data-c=${l.cabe}` : ''}>${l.s}</p>`).join(''));
    await p.goto(`file://${D}/t.html`); await p.evaluate(() => document.fonts.ready); await p.evaluate(() => document.querySelectorAll('[data-c]').forEach(e => { e.style.width = 'auto'; e.style.letterSpacing = '0'; const g = (e.dataset.c - e.getBoundingClientRect().width) / (e.textContent.length - 1); e.style.letterSpacing = g + 'px'; })); await p.waitForTimeout(80); await p.screenshot({ path: `${D}/${k}.png`, omitBackground: true }); }
  await b.close(); })();
