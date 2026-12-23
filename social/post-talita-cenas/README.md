# Talita no front · novas cenas

Posts em primeira pessoa com fotos em P&B, expressão séria, parede clara e uma frase só. Continuação de `../post-talita-escuro`.

| Tela | Foto | Frase |
| --- | --- | --- |
| `out/banco.jpg` | Gerada, no banco, parede clara | Eu começo pela planilha que só uma pessoa entende |

- As fotos são geradas por IA (Nano Banana 3) a partir de fotos de referência, não são retrato real.
- **Rosto.** O gerador afina o rosto e apaga sardas. O que funciona: recortar a cabeça da cena, ampliar e editar só ela com um close da foto original como referência (largura do rosto, sardas, pintas), depois encaixar de volta. Colar os pixels do rosto real na cabeça gerada **não** funciona: o ângulo nunca é igual e o rosto parece deslocado (reprovado).
- **Tatuagens.** Mão direita: folhas, flor e um escrito fino na lateral do mindinho. Mão esquerda: rosto de mulher com brinco, cabelo cacheado, gola escura e flor no punho; números 1951 no mínimo, 1954 no anelar, 1983 no médio e 1987 no indicador. Conferir cada mão, porque o gerador inventa traços; editar só o recorte da mão, com a foto real virada na mesma direção.
- No `banco`, o 1954 ficou acima da articulação do meio (na mão real fica abaixo) e o indicador está escondido atrás da outra mão.
- As fotos originais não ficam no repositório.
- Render: `node render.cjs [escala] [ids...]`. Legendas em `legenda.md`.
