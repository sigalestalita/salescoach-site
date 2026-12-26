// node capa.cjs QUADRO.png SAIDA.jpg  (texto dentro da área 3:4 da grade)
const { chromium } = require('playwright'), path = require('path'), fs = require('fs'), F = path.join(__dirname, '../serie-referencias-fabrica/fonts/');
(async () => {
  const b = await chromium.launch(), p = await b.newPage({ viewport: { width: 1080, height: 1920 } }), t = path.join(path.dirname(path.resolve(process.argv[3])), 'capa.html');
  fs.writeFileSync(t, `<meta charset=utf8><style>@font-face{font-family:IT;font-weight:600;src:url(file://${F}inter-tight-600-latin.woff2)}*{margin:0}body{width:1080px;height:1920px;background:linear-gradient(#10120ec4,#10120eb0 32%,#10120e00 52%),url(file://${path.resolve(process.argv[2])}) center/cover}p{position:absolute;left:84px;top:330px;font:600 104px/1.02 IT;letter-spacing:-.035em;color:#f3f4ee}</style><p>Toda noite<br>ele põe a mesa<br>para dois.</p>`);
  await p.goto('file://' + t); await p.evaluate(() => document.fonts.ready); await p.screenshot({ path: process.argv[3], type: 'jpeg', quality: 94 }); fs.unlinkSync(t); await b.close();
})();
