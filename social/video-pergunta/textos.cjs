// node textos.cjs PASTA -> PNGs transparentes 1080x1920: l1..l6 (legenda das falas), f0 (frase depois do silêncio), f1/f2 (fecho), f3 (assinatura)
const { chromium } = require('playwright'), path = require('path'), fs = require('fs');
const D = path.resolve(process.argv[2]), F = path.join(__dirname, '../serie-referencias-fabrica/fonts/'), L = 460;
const logo = `<svg width="${L}" viewBox="2 6 797 139" fill="none" stroke="#10120e" stroke-width="12" stroke-linecap="round" stroke-linejoin="round"><path d="M8 139V12L175 139V12M200 12H366M200 12V139H366M200 75H366M390 12L558 139M558 12L390 139M580 139L685 12L792 139M618 95H755"/></svg>`;
const T = {
  f1: 'Sua empresa não precisa<br>de mais um sistema.', f2: 'Precisa de um<br>feito pra ela.', f3: `<div>${logo}<span>FÁBRICA DE SOLUÇÕES</span></div>`,
  r2: ['Comercial', 'CRM', 84, '#10120e'], r3: ['Financeiro', 'Planilha própria', 425, '#10120e'], r4: ['Operação', 'Grupo no<br>WhatsApp', 84, '#fff'],
  r5: ['', logo.replace('width="460"', 'width="330"'), 84, '#10120e'], r6: ['Comercial, financeiro e operação', 'Um sistema só', 250, '#10120e'], r7: ['Pedido do WhatsApp', 'A IA lança sozinha', 84, '#10120e'], r8: ['Mês seguinte', 'Mesma pergunta', 425, '#fff'],
};
// falas: um PNG por palavra dita, com a frase inteira já diagramada (as próximas palavras ficam invisíveis)
const J = require('./plano.json'); const linha = []; let z = 0; const t0 = J.cortes.reduce((s, c) => s + c.d, 0);
for (const v of J.vozes) {
  let fr = []; const ts = (x) => v.em + x / v.t;
  for (const w of v.p) { if (w[1]) fr.push(w); else { fr.forEach((_, n) => linha.push([ts(fr[n][0]), `w${z}`, T[`w${z++}`] = { p: fr.map((x) => x[1]), n }])); linha.push([ts(w[0]), 'nada']); fr = []; } }
}
T.nada = { p: [], n: 0 }; fs.mkdirSync(path.resolve(process.argv[2]), { recursive: true });
let l = "ffconcat version 1.0\nfile nada.png\nduration " + linha[0][0].toFixed(3) + "\n";
linha.forEach((x, i) => { l += `file ${x[1]}.png\nduration ${((linha[i + 1] || [t0])[0] - x[0]).toFixed(3)}\n`; });
fs.writeFileSync(path.resolve(process.argv[2]) + '/falas.txt', l + 'file nada.png\n');
(async () => {
  fs.mkdirSync(D, { recursive: true });
  const b = await chromium.launch(), p = await b.newPage({ viewport: { width: 1080, height: 1920 } });
  for (const [k, s] of Object.entries(T)) {
    const h = Array.isArray(s) ? `<aside style="left:${s[2]}px;color:${s[3]}"><small>${s[0]}</small>${s[1]}</aside>` : s.p ? `<h3 style="${s.cor ? 'color:#10120e;top:1460px' : 'color:#fff;text-shadow:0 0 26px #000c,0 0 12px #000a,0 1px 4px #000c'}">${s.p.map((x, i) => `<u style="opacity:${i <= s.n ? 1 : 0}">${x}</u>`).join(' ')}</h3>` : `<section>${k == 'f3' ? s : `<p>${s}</p>`}</section>`;
    fs.writeFileSync(D + '/t.html', `<meta charset=utf8><style>@font-face{font-family:IT;font-weight:600;src:url(file://${F}inter-tight-600-latin.woff2)}@font-face{font-family:IT;font-weight:400;src:url(file://${F}inter-tight-400-latin.woff2)}*{margin:0}body{width:1080px;height:1920px;font:600 80px/1.08 IT;letter-spacing:-.03em;color:#10120e;text-align:center}
section{height:100%;display:grid;place-items:center}h3{position:absolute;left:130px;right:130px;top:1370px;font:600 54px/1.2 IT;letter-spacing:-.015em;text-wrap:balance}u{text-decoration:none}
aside{position:absolute;top:290px;text-align:left;font-size:78px;line-height:1.04}small{display:block;font-weight:400;font-size:44px;letter-spacing:-.01em;margin-bottom:10px}
div{width:${L}px}svg{display:block}span{display:inline-block;white-space:nowrap;font-size:22px;letter-spacing:0;margin-top:26px}</style>${h}`);
    await p.goto('file://' + D + '/t.html'); await p.evaluate(() => document.fonts.ready);
    if (k == 'f3') console.log(await p.evaluate((L) => { const s = document.querySelector('span'), n = s.textContent.length, e = (L - s.getBoundingClientRect().width) / (n - 1); s.style.letterSpacing = e + 'px'; s.style.marginRight = -e + 'px'; return [L, s.getBoundingClientRect().width - e]; }, L));
    await p.screenshot({ path: `${D}/${k}.png`, omitBackground: true });
  }
  await b.close();
})();
