// node fecho.cjs PASTA -> 1.png, 2.png (frases) e 3.png (assinatura), transparentes, 1080x1920
const { chromium } = require('playwright'), path = require('path'), fs = require('fs');
const D = path.resolve(process.argv[2]), F = path.join(__dirname, '../serie-referencias-fabrica/fonts/');
const L = 460, logo = `<svg width="${L}" viewBox="2 6 797 139" fill="none" stroke="#10120e" stroke-width="12" stroke-linecap="round" stroke-linejoin="round"><path d="M8 139V12L175 139V12M200 12H366M200 12V139H366M200 75H366M390 12L558 139M558 12L390 139M580 139L685 12L792 139M618 95H755"/></svg>`;
const T = ['<p>Tem coisa que<br>só você pode fazer.</p>', '<p>O resto a gente<br>constrói.</p>', `<div>${logo}<span>FÁBRICA DE SOLUÇÕES</span></div>`];
(async () => {
  fs.mkdirSync(D, { recursive: true });
  const b = await chromium.launch(), p = await b.newPage({ viewport: { width: 1080, height: 1920 } });
  for (let i = 0; i < 3; i++) {
    fs.writeFileSync(D + '/t.html', `<meta charset=utf8><style>@font-face{font-family:IT;font-weight:600;src:url(file://${F}inter-tight-600-latin.woff2)}*{margin:0}body{width:1080px;height:1920px;display:grid;place-items:center;font-family:IT;font-weight:600;color:#10120e}p{text-align:center;font-size:88px;line-height:1.08;letter-spacing:-.03em}div{width:${L}px}svg{display:block}span{display:inline-block;white-space:nowrap;font-size:22px;margin-top:26px}</style>${T[i]}`);
    await p.goto('file://' + D + '/t.html'); await p.evaluate(() => document.fonts.ready);
    if (i == 2) console.log(await p.evaluate((L) => { const s = document.querySelector('span'), n = s.textContent.length, w = s.getBoundingClientRect().width, e = (L - w) / (n - 1); s.style.letterSpacing = e + 'px'; s.style.marginRight = -e + 'px'; return [L, s.getBoundingClientRect().width - e]; }, L));
    await p.screenshot({ path: `${D}/${i + 1}.png`, omitBackground: true });
  }
  await b.close();
})();
