# Post · 2020 e 2026

Post 4:5 (1080×1350, exportado em 2x) que replica a referência "2020 x 2026" das ferramentas, com menino e
homem no lugar das duas mulheres. Mesmas categorias e ferramentas da referência.

- Silhuetas geradas na ElevenLabs (gpt-image-2.5) e vetorizadas com potrace (`img/menino.svg`,
  `img/homem.svg`), em proporção natural, sem esticar.
- Logos em `img/logos/`: svgl.app, Simple Icons (Make, Zapier, Airtable, Hostinger, Google Ads, Headspace,
  Perplexity, Stripe, com a cor da marca) e o ícone de cada site pelo serviço de favicons do Google (CapCut,
  Kling, Manychat, RD Station, Kiwify, Habitica, VMake, Notion Calendar). Marcas dos respectivos donos.
- Anos em Playfair Display 800 itálico, como na referência. Ícones de linha Lucide nos itens de 2020.
- Para replicar a densidade da referência, os nomes dentro do casaco ficam em 12 px: exceção à regra de
  tamanho mínimo de `../README.md`.

```bash
node render.cjs   # out/post.jpg (2160×2700)
```
