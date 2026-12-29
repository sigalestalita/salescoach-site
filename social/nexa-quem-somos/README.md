# NEXA · "Quem nós somos" e "O que fazemos?" (posts fixados)

Dois posts 4:5 (1080×1350) para fixar no topo da grade do Instagram da NEXA, a partir de duas referências
enviadas pela Talita. Versão light da marca: fundo osso `#f3f4ee`, tinta `#10120e` e lima `#d4f969`.
Tipografia: Inter Tight e o pincel (Rock Salt) do "VENDE" do carrossel dos 40%.

- **`quem-somos.html`**: "QUEM [N][Ó][S] SOMOS". Pincel, setas à mão (SVG com um filtro de lápis) e três
  teclas em lima. A tecla é uma foto gerada só uma vez e repetida, com a letra aplicada por cima em HTML.
  No alto, "fábrica de soluções com IA"; embaixo, o logo.
- **`o-que-fazemos.html`**: "O QUE FAZEMOS [?]", na mesma linguagem do primeiro: pincel, seta à mão e a
  tecla em lima, que aqui é o ponto de interrogação. A tecla fica maior, inclinada e encostada no fim da
  palavra, com a sombra caindo sobre o "S". No alto, "software, automação e agentes de IA"; embaixo, o logo.
  (A primeira versão, com título em contorno e uma interrogação 3D, foi descartada.)
- **Tecla** (`img/tecla.webp`): gerada na ElevenLabs (gpt-image-2.5) sobre fundo branco, recortada pela
  saturação do verde, com a sombra convertida em preto translúcido (para assentar em qualquer fundo) e a
  cor levada ao lima da marca. As letras e o "?" são HTML por cima.
- **Acabamento** (os dois posts): fundo osso com luz suave e grão de papel (ruído em `multiply`), letra à
  mão menor, estreitada e com textura de giz (filtro SVG `#giz`: ondula o traço e abre furinhos), setas a
  lápis mais finas e as teclas um pouco menos saturadas, como protagonistas, com mais ar em volta.
- **Legendas**: `legenda.md`, uma por post, com o texto tirado da home do site da NEXA.

```bash
node render.cjs   # out/quem-somos.jpg e out/o-que-fazemos.jpg (2160×2700)
```
