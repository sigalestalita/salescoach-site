# Talita no front · novas cenas

Posts em primeira pessoa com fotos em P&B, expressão séria, parede clara e uma frase só. Continuação de `../post-talita-escuro`.

| Tela | Foto | Frase |
| --- | --- | --- |
| `out/banco.jpg` | Gerada, no banco, parede clara | Eu começo pela planilha que só uma pessoa entende |

- O corpo e a cena são gerados por IA (Nano Banana 3) a partir de uma foto de referência. **O rosto não é o gerado**: `rosto.py` traz o rosto da foto original (sardas, óculos, olhos, boca), só com escala, giro e acerto de tom, sem mudar proporções. O gerador afina o rosto e apaga sardas, então repetir isso em toda cena de frente.
- Para o encaixe funcionar, a cena precisa ter o rosto em ângulo parecido com o de uma foto real.
- **Tatuagens.** Mão direita: folhas, flor e um escrito fino na lateral do mindinho. Mão esquerda: rosto de mulher com brinco, cabelo cacheado, gola escura e flor no punho; números 1951 no mínimo, 1954 no anelar, 1983 no médio e 1987 no indicador. Conferir cada mão, porque o gerador inventa traços; editar só o recorte da mão, com a foto real virada na mesma direção.
- No `banco`, o 1954 ficou acima da articulação do meio (na mão real fica abaixo) e o indicador está escondido atrás da outra mão.
- As fotos originais não ficam no repositório.
- Render: `node render.cjs [escala] [ids...]`. Legendas em `legenda.md`.
