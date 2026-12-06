# NEXA · "Quem nós somos" e "O que fazemos?" (posts fixados)

Dois posts 4:5 (1080×1350) para fixar no topo da grade do Instagram da NEXA, a partir de duas referências
enviadas pela Talita. Versão light da marca: fundo osso `#f3f4ee`, tinta `#10120e` e lima `#d4f969`.
Tipografia: Inter Tight e o pincel (Rock Salt) do "VENDE" do carrossel dos 40%.

- **`quem-somos.html`**: "QUEM [N][Ó][S] SOMOS". Pincel, setas à mão (SVG com um filtro de lápis) e três
  teclas em lima. A tecla é uma foto gerada só uma vez e repetida, com a letra aplicada por cima em HTML.
  No alto, "fábrica de soluções com IA"; embaixo, o logo.
- **`o-que-fazemos.html`**: "O QUE FAZEMOS" em contorno, com um ponto de interrogação 3D em lima por cima.
  A interrogação cobre só a metade de baixo das letras, para a palavra continuar legível. No rodapé, a
  resposta curta: software sob medida, automação e agentes de IA.
- **Objetos 3D** (`img/tecla.webp`, `img/interrogacao.webp`): gerados na ElevenLabs (gpt-image-2.5) sobre
  fundo branco, recortados pela saturação do verde, com a sombra convertida em preto translúcido (para
  assentar em qualquer fundo) e a cor levada ao lima da marca.
- **Legendas**: `legenda.md`, uma por post, com o texto tirado da home do site da NEXA.

```bash
node render.cjs   # out/quem-somos.jpg e out/o-que-fazemos.jpg (2160×2700)
```
