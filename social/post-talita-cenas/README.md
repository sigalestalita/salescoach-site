# Talita no front · novas cenas

Posts em primeira pessoa com foto em P&B, expressão séria e uma frase só. Continuação de `../post-talita-escuro`.

| Tela | Foto | Frase |
| --- | --- | --- |
| `out/mesa.jpg` | Foto de referência inteira, com mesa, papéis e parede criados em volta | Eu começo pela planilha que só uma pessoa entende |

## Regra: a pessoa não se mexe

- A referência é sempre `ref/rosto.jpg` (pedido da Talita). A foto entra **inteira e intacta**: rosto, cabelo, ombros, mão e tatuagens. Só o que está fora dela é criado (mesa, objetos, sala, luz).
- Como fazer: colocar a foto numa tela maior com o resto em cinza liso, pedir ao gerador para estender (outpainting), depois devolver os pixels originais da foto por cima, com borda suave.
- **Reprovado:** rosto redesenhado pelo gerador (afina, suaviza, muda o formato) e cabeça da foto encaixada em corpo gerado (três tentativas, sempre parece deslocada).
- Pose nova só com foto nova dela.
- Tatuagens: `ref/mao-direita.jpg` e `ref/mao-esquerda.jpg` (números 1951 no mínimo, 1954 no anelar, 1983 no médio, 1987 no indicador).
- Render: `node render.cjs [escala] [ids...]`. Legendas em `legenda.md`.
