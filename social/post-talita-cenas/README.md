# Talita no front · novas cenas

Posts em primeira pessoa com foto em P&B, expressão séria e uma frase só, com gancho de negócio (dinheiro, retrabalho, pedido perdido). Continuação de `../post-talita-escuro`.

| Tela | Foto | Frase |
| --- | --- | --- |
| `out/mesa.jpg` | Foto de referência inteira, com mesa, papéis e parede criados em volta | Toda empresa tem um nó + "qual é o seu?" |
| `out/bracos.jpg` | Mesma foto de partida, braços cruzados | Me mostra o nó que eu desato + "com tecnologia e IA" |

## Visual

- Identidade NEXA: preto puxado para a tinta (#10120e), texto osso, P&B contrastado, grão, e a palavra-chave em pincel sobre marca-texto lima.
- **A frase é a protagonista** (pedido da Talita): degradê tinta por cima da foto, para a pessoa recuar e surgir do escuro.
- **Storytelling do filme "Desata"** (`../video-desata`, pedido da Talita): toda empresa tem um nó, e a NEXA desata. A corda lima do próprio filme (`img/corda-no.png`, `img/corda-reta.png`) entra com nó na primeira peça e esticada na segunda, na mesma altura, para as pontas se encontrarem no carrossel.
- Próximas peças: um nó concreto por vez (pedido perdido no WhatsApp, planilha que só uma pessoa entende, relatório que leva a semana toda) e o mesmo nó desatado.
- Frases soltas de dor foram reprovadas (sistemas e planilha, copia e cola, melhor vendedor, antes de contratar).

## Regra: o rosto não se mexe

- A referência é sempre `ref/rosto.jpg` (pedido da Talita). A foto entra **inteira e intacta**: rosto, cabelo, ombros, mão e tatuagens. Só o que está fora dela é criado (mesa, objetos, sala, luz).
- Como fazer: colocar a foto numa tela maior com o resto em cinza liso, pedir ao gerador para estender (outpainting), depois devolver os pixels originais da foto por cima, com borda suave.
- **Reprovado:** rosto redesenhado pelo gerador (afina, suaviza, muda o formato) e cabeça da foto encaixada em corpo gerado (três tentativas, sempre parece deslocada).
- **Pose nova (funcionou em `bracos`):** partir sempre da cena da foto já ampliada (`mesa`, antes do texto) e pedir ao gerador para mudar **só os braços**, com cabeça, cabelo, pescoço, gola e parede travados. Assim a cabeça nunca sai do corpo. Depois alinhar o rosto com a referência (aqui bateu com correlação de 0,9) e devolver os pixels originais do rosto.
- Vale para poses com o rosto nesse mesmo ângulo. Perfil, costas ou olhar para o lado pedem foto nova.
- **Unhas sempre pretas** (pedido da Talita). Se o gerador não fizer, pintar na imagem.
- Conferir qual mão aparece antes de escolher a tatuagem (de braços cruzados, a mão visível à esquerda da imagem é a esquerda dela). Os números se leem da base para a ponta do dedo; 1987 e 1954 ficam depois da junta do meio, 1983 e 1951 antes.
- Tatuagens: `ref/mao-direita.jpg` e `ref/mao-esquerda.jpg` (números 1951 no mínimo, 1954 no anelar, 1983 no médio, 1987 no indicador).
- Render: `node render.cjs [escala] [ids...]`. Legendas em `legenda.md`.
