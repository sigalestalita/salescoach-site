# Home NEXA no layout Norte (teste)

Fonte da página publicada em https://nexatech.ia.br/teste-home/ (noindex, fora do sitemap).
Base: template Norte (Profitize, comprado pela Talita), Vite + Three.js + Lenis.

- Editar: `src/sections/*.html` (uma seção por arquivo), cores em `src/styles/tokens.css`,
  o que é só da NEXA em `src/sections/nexa.css`.
- Gerar: `npm ci && npm run build`, depois copiar `dist/` para `teste-home/` no repositório nexa-site.
- O formulário usa `/assets/lead.js` do site (mesmo envio da home pro CRM).

Ainda é da demo: as duas fotos (banco de imagens), a fonte Archivo (a NEXA usa Space Grotesk e DM Sans)
e os pontos do globo (decorativos, não são cidades de clientes).
