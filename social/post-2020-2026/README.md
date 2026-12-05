# Post · 2020 e 2026

Post 4:5 (1080×1350, exportado em 2x) na identidade light da NEXA, com referência no formato "2020 x 2026"
das ferramentas: à esquerda, a empresa de 2020 (planilhas, e-mail, WhatsApp pessoal, sistemas soltos,
retrabalho); à direita, a de 2026, com IA em cada área (Atendimento, Vendas, Operação, Financeiro, Gestão).

- Silhuetas geradas na ElevenLabs (gpt-image-2.5) e vetorizadas com potrace (`img/small.svg`, `img/tall.svg`),
  então ficam nítidas em qualquer escala. A figura de 2026 foi alargada para caber o texto no tamanho mínimo.
- Ícones de linha Lucide (licença ISC), inline no HTML.
- Textos no mínimo de 21 px (rótulos) e 22 px (categorias), conforme `../README.md`.

```bash
node render.cjs   # out/post.jpg (2160×2700)
```

Legenda em `legenda.md`.
