# Talita no front · novas cenas

Posts em primeira pessoa com fotos em P&B, expressão séria, parede clara e uma frase só. Continuação de `../post-talita-escuro`.

| Tela | Foto | Frase |
| --- | --- | --- |
| `out/banco.jpg` | Gerada, no banco, parede clara | Eu começo pela planilha que só uma pessoa entende |

- As fotos são geradas por IA (Nano Banana 3) a partir de fotos de referência, não são retrato real.
- **Rosto: a referência é sempre `ref/rosto.jpg`** (pedido da Talita). O gerador afina o rosto, suaviza a pele e muda o formato, então o rosto nunca fica por conta dele. Passo a passo aprovado para teste:
  1. gerar corpo e cena, com a cabeça no mesmo ângulo da referência;
  2. colocar por cima a **cabeça inteira** da referência, com cabelo e pescoço, só com escala e posição. Medir pela gola: queixo e canto da gola da referência têm que cair no queixo e na gola da cena. A referência foi tirada de perto, então a cabeça entra uns 7% menor que o encaixe pelos olhos; apagar antes o cabelo gerado e igualar contraste e direção da luz (colar apenas o miolo do rosto numa cabeça gerada fica deslocado: reprovado);
  3. pedir ao gerador só as emendas, com a referência como segunda imagem: contorno do cabelo, canto do maxilar que a mão cobria, pescoço e gola;
  4. devolver os pixels originais do rosto (sobrancelhas ao queixo) por cima e recolocar na cena.
  - Vale para cenas de frente nesse ângulo. Perfil, costas ou olhar para outro lado precisam de outra foto dela ou de o rosto não aparecer.
- **Tatuagens.** Mão direita: folhas, flor e um escrito fino na lateral do mindinho. Mão esquerda: rosto de mulher com brinco, cabelo cacheado, gola escura e flor no punho; números 1951 no mínimo, 1954 no anelar, 1983 no médio e 1987 no indicador. Conferir cada mão, porque o gerador inventa traços; editar só o recorte da mão, com a foto real virada na mesma direção.
- No `banco`, o 1954 ficou acima da articulação do meio (na mão real fica abaixo) e o indicador está escondido atrás da outra mão.
- `ref/mao-direita.jpg` e `ref/mao-esquerda.jpg`: referências das tatuagens.
- Render: `node render.cjs [escala] [ids...]`. Legendas em `legenda.md`.
