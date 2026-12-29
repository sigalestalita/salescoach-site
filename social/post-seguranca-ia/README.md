# Post: Quem invadiu foi a IA?

- `post.html`: a peça (1080×1350). `node render.cjs` gera `out/post.jpg` em 2x.
- Referência visual: post "What's stopping you?" (semáforo atravessando o título).
  Técnica descrita em `social/DIRETRIZES.md`, seção "Profundidade".
- `img/cadeado-original.png`: foto gerada (gpt-image-2, ElevenLabs). `img/cadeado.png`:
  recorte local (ImageMagick, fundo branco removido) com duotone tinta #10120e → lima claro.
- Fonte do título: Anton (Google Fonts, OFL).

## Registro de incidentes no fundo

Linhas em fade (JetBrains Mono) com ataques reais e públicos: só empresa, ano e uma
descrição genérica, sem números (os totais variam entre fontes). Sem logos: marca de
terceiro em peça de propaganda sugere associação. Fontes consultadas em 09/12/2026:

- C&M Software, 2025, desvio via Pix: [InfoMoney](https://www.infomoney.com.br/brasil/hackers-invadem-empresa-ligada-ao-pix-e-desviam-ao-menos-r-400-milhoes/), [Canaltech](https://canaltech.com.br/mercado/como-hackers-conseguiram-desviar-quase-r-1-bi-usando-o-sistema-do-pix/)
- Marks & Spencer, Jaguar Land Rover, Harrods, Qantas, 2025: [Computer Weekly](https://www.computerweekly.com/news/366636226/Top-10-cyber-crime-stories-of-2025), [The National](https://www.thenationalnews.com/news/uk/2025/09/26/uk-cyber-attack-jaguar-land-rover-marks-and-spencer-harrods), [Insurance News](https://www.insurancenews.com.au/analysis/big-breaches-the-top-cyber-incidents-of-2025)
- Ticketmaster, AT&T, Change Healthcare, 2024: [UpGuard](https://www.upguard.com/blog/biggest-data-breaches)
- Carnival, Medtronic, Capcom, Canvas (Instructure), 2026: [eSecurityPlanet](https://www.esecurityplanet.com/threats/news-major-data-breaches-2026/), [Bright Defense](https://www.brightdefense.com/resources/recent-data-breaches/), [Wikipedia: 2026 Canvas data breach](https://en.wikipedia.org/wiki/2026_Canvas_data_breach)

Casos mais conhecidos (bancos e grandes empresas), conferidos em 09/12/2026:

- JPMorgan Chase 2014 (76 mi de famílias), Capital One 2019 (106 mi), Equifax 2017 (147 mi): [Identity Theft Resource Center](https://idtheftcenter.org/?p=6992), [Norton](https://us.norton.com/blog/emerging-threats/2019-data-breaches)
- Banco de Bangladesh 2016 (roubo via SWIFT): [Wikipedia](https://en.wikipedia.org/wiki/Bangladesh_Bank_robbery), [ISACA](https://www.isaca.org/resources/isaca-journal/issues/2023/volume-6/lessons-learned-from-the-bangladesh-bank-heist)
- Banco Inter 2018 (dados de ~20 mil correntistas, acordo de R$ 1,5 mi com o MPDFT): [Tecnoblog](https://tecnoblog.net/noticias/banco-inter-acordo-mpdft/)
- Yahoo 2013, Marriott 2018, Target 2013, Sony PlayStation 2011: [UpGuard](https://www.upguard.com/blog/biggest-data-breaches)
