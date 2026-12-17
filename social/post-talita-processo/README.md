# Post · Talita no front (processo)

Primeiro post da linha "Talita no front", para humanizar o perfil da NEXA. Releitura de layout editorial de retrato (retrato em tela cheia com o texto sobre a gola alta), com foco em fábrica de soluções.

- Foto: `img/talita.jpg`, retrato real da Talita, só recortado e passado para preto e branco no próprio HTML (`out/post.jpg`), com uma versão neutra em cinza quente (`out/neutro.jpg`). Texto em branco no topo e sobre a gola alta, com uma sombra leve na base para leitura.
- Opções alternativas com fotos geradas: `../post-talita-opcoes` (estúdio, preto e branco, fluxograma).
- Tipografia NEXA: Inter Tight 300 + 800 em branco, marca-texto lima em "entenderia?", assinatura NEXA · Fábrica de soluções.
- Render: `node render.cjs [escala]` gera `out/post.jpg` e `out/neutro.jpg` (1080×1350, 2x por padrão).
- Legenda: `legenda.md`.
