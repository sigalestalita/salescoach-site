# NEXA · A planilha da sua empresa já virou pilha? (post, releitura de "Da planilha ao seu sistema")

Releitura de um post que a Talita trouxe pronto, em 3:4 (1080×1440). O que mudou e por quê:

- **Sem o degradê preto** da direita, que engolia o notebook; o post volta para a linha clara da marca
  (fundo branco, tinta, lima).
- **Título novo, inteiro no topo**: "A planilha da sua empresa já virou PILHA?", em três linhas, escolhido
  pela Talita como gancho mais forte que o "Da planilha ao seu sistema." do original (que vinha partido em
  cima e embaixo da foto). "PILHA?" fica no pincel (Rock Salt, o do "VENDE") sobre um traço de marca-texto
  lima, no lugar do pincel verde em tarja preta. A pilha da foto ilustra a pergunta.
- **Notebook em ângulo, com teclado, e a tela encaixada.** A foto (`img/cena.jpg`) é uma só, com a pilha de
  planilhas e o notebook, gerada na ElevenLabs (gpt-image-2.5) com a tela em verde de recorte e ampliada 2×
  (Topaz). `montar.py` acha o verde, ajusta uma reta a cada lado da tela e leva `img/tela.png` para esse
  quadrilátero por perspectiva; depois passa a foto para P&B e clareia o fundo até o branco.
- **A tela é um dashboard com cara de sistema de verdade** (`tela.html`, 960×600): menu lateral com módulos e
  integrações, barra com busca e "Novo pedido", quatro indicadores, gráfico de faturamento de 6 meses e
  pedidos recentes com valor e status. A primeira tela, com quatro linhas e letras grandes, lia bem mas
  parecia mockup genérico; a Talita pediu algo mais realista. Aqui a densidade é a de um produto real: no
  post leem-se os números grandes e a estrutura, não o texto miúdo. `img/tela.png` (3840×2400) serve também
  como mockup solto. Empresa, pessoas e números são fictícios.
- Versões anteriores desta releitura: uma janela solta, sem aparelho, e um notebook de frente desenhado em
  CSS. A Talita pediu o notebook em ângulo, com teclado.
- Uma seta a lápis liga a pilha à tela.

- **Variações para a transição do grid do claro para o escuro**, com a mesma cena recortada do fundo branco
  (`img/cena-recorte.webp`, por `recortar.py`) e título, logo e seta em claro:
  - `post-degrade.html` → `out/post-degrade.jpg`: **o post de transição**. Continua claro, como os dois
    vizinhos da fileira (fica à esquerda do post dos 40%, que fica à esquerda do Muse), com o mesmo layout do `post.html` e o título em tinta. A
    metade direita é branca pura, igual à do vizinho, e a transição começa só pela esquerda: um cinza suave
    que se desfaz até o branco por volta de 60% da largura. Atrás do título fica a grade de planilha (linhas
    de células, valores apagados e uma célula ativa em lima com `#REF!`), que some ao chegar na cena.
    Usa a cena recortada, para o fundo branco da foto não marcar uma linha sobre a grade.
    Tentativas descartadas pela Talita: escuro até a metade do card ("escuro demais") e uma faixa preta só no
    topo ("muito marcado"). O que ela aprovou desde o início foi a grade de planilha.
  - `post-escuro.html` → `out/post-escuro.jpg`: fundo tinta chapado, com uma luz suave atrás da cena.
  - Uma primeira tentativa com o degradê na horizontal foi descartada pela Talita ("parece uma mancha"): a
    faixa de meio-tom atravessava o notebook.
  - Na versão toda escura, o marca-texto do "PILHA?" é mais alto, para a letra não sumir no escuro.
  - **Grafismo** (na versão toda escura): uma grade de planilha bem sutil atrás do título (células de 124×58 px), que se
    desfaz ao chegar na cena. À direita do título, valores apagados em monoespaçada e uma célula ativa em lima
    com `#REF!`, o erro clássico de planilha. Na versão escura, a luz atrás do notebook é lima.

```bash
node tela.cjs                                        # img/tela.png (dashboard, 3840×2400)
python3 montar.py foto.png img/tela.png img/cena.jpg # encaixa a interface na foto (a foto crua não fica no repositório)
node render.cjs                                      # out/post.jpg (2160×2880)
python3 recortar.py recorte.png                      # img/cena-recorte.webp (cena sem fundo; recorte.png não fica no repositório)
node render.cjs 2 post-degrade.html out/post-degrade.jpg
node render.cjs 2 post-escuro.html out/post-escuro.jpg
```
