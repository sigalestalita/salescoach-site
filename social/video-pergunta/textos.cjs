// node textos.cjs PASTA -> PNGs transparentes 1080x1920: l1..l6 (legenda das falas), f0 (frase depois do silêncio), f1/f2 (fecho), f3 (assinatura)
const { chromium } = require('playwright'), path = require('path'), fs = require('fs');
const D = path.resolve(process.argv[2]), F = path.join(__dirname, '../serie-referencias-fabrica/fonts/'), L = 460;
const logo = `<svg width="${L}" viewBox="2 6 797 139" fill="none" stroke="#10120e" stroke-width="12" stroke-linecap="round" stroke-linejoin="round"><path d="M8 139V12L175 139V12M200 12H366M200 12V139H366M200 75H366M390 12L558 139M558 12L390 139M580 139L685 12L792 139M618 95H755"/></svg>`;
const T = {
  l1: 'Quanto a gente vendeu esse mês?', l2: 'Quatrocentos e doze mil.', l3: 'Aqui deu trezentos e oitenta.',
  l4: 'Depende. Conta o que<br>ainda não foi entregue?', l5: 'E esse mês?', l6: 'Quatrocentos e trinta mil.',
  f0: 'Você paga três sistemas<br>e ainda decide no achismo.', f1: 'Sua empresa não precisa<br>de mais um sistema.', f2: 'Precisa que<br>eles conversem.',
  f3: `<div>${logo}<span>FÁBRICA DE SOLUÇÕES</span></div>`,
};
(async () => {
  fs.mkdirSync(D, { recursive: true });
  const b = await chromium.launch(), p = await b.newPage({ viewport: { width: 1080, height: 1920 } });
  for (const [k, s] of Object.entries(T)) {
    fs.writeFileSync(D + '/t.html', `<meta charset=utf8><style>@font-face{font-family:IT;font-weight:600;src:url(file://${F}inter-tight-600-latin.woff2)}*{margin:0}body{width:1080px;height:1920px;font:600 80px/1.08 IT;letter-spacing:-.03em;color:#10120e;text-align:center}
.f{height:100%;display:grid;place-items:center}

div{width:${L}px}svg{display:block}span{display:inline-block;white-space:nowrap;font-size:22px;letter-spacing:0;margin-top:26px}
.l{padding:0}section.l{all:unset;position:absolute;inset:0;background:linear-gradient(#0000 58%,#10120e80 78%,#10120e99)}section.l p{position:absolute;left:90px;right:90px;bottom:470px;font-size:48px;line-height:1.2;letter-spacing:-.01em;color:#fff;text-shadow:0 0 14px #0009,0 1px 4px #0009}</style><section class=${k[0]}>${k == 'f3' ? s : `<p>${s}</p>`}</section>`);
    await p.goto('file://' + D + '/t.html'); await p.evaluate(() => document.fonts.ready);
    if (k == 'f3') console.log(await p.evaluate((L) => { const s = document.querySelector('span'), n = s.textContent.length, e = (L - s.getBoundingClientRect().width) / (n - 1); s.style.letterSpacing = e + 'px'; s.style.marginRight = -e + 'px'; return [L, s.getBoundingClientRect().width - e]; }, L));
    await p.screenshot({ path: `${D}/${k}.png`, omitBackground: true });
  }
  await b.close();
})();
