# NEXA · Fileira cinza (três posts sobre IA para empresas)

Três posts 3:4 (1080×1440) em fundo cinza, que fazem a passagem do grid claro para o escuro, depois
do post da planilha (`../post-planilha-sistema`). Sem Sales Coach. No grid ficam, da esquerda para a direita:
3, 2, 1 (o 1 é publicado primeiro).

- **`01-95-por-cento.html`**: "95% dos pilotos de IA travam. Quem acerta não faz SOZINHO." Estética do post da
  planilha: número e título em grotesca pesada, palavra no pincel sobre marca-texto lima e foto em P&B (robô
  de lata caído, gerado na ElevenLabs, gpt-image-2.5; entra em `multiply` sobre o cinza). Dados do MIT NANDA
  (The GenAI Divide, 2025), conferidos na reportagem da Fortune de 18/08/2025: 95% dos pilotos de IA
  generativa travam sem impacto mensurável; com fornecedor especializado ou parceria, dá certo em cerca de
  67% dos casos, e feito em casa, um terço disso. A primeira versão parava nos 95% ("não viram retorno da
  IA") e a Talita apontou que o dado jogava contra uma fábrica de software; esta usa a outra metade do
  estudo. A fonte primária (o relatório em si) não foi lida, só a reportagem.
- **`02-ctrl-c-ctrl-v.html`**: "Seu time ainda vive de [Ctrl][C] [Ctrl][V]?" Estética dos posts fixados
  (`../nexa-quem-somos`): papel granulado, letra de giz, setas a lápis e as teclas em lima (a mesma foto,
  `img/tecla.webp`, com as letras por cima).
- **`03-cliente-23h.html`**: "Seu cliente chamou às 23h. Quem RESPONDEU?" Último da fileira e primeiro passo
  para a sequência escura: o preto entra pela esquerda e se desfaz até o cinza por volta de 45% da largura;
  a metade direita é o cinza da borda do post 2, para encostar nele. À esquerda, um celular desenhado em CSS com a
  conversa (tela em HTML dentro da moldura); à direita, título, subtítulo e três etiquetas. Empresa, cliente
  e pedido da conversa são fictícios.
- **Fundo encadeado**: cada post novo entra no grid à esquerda do anterior, então a borda direita de cada um
  tem o tom da borda esquerda do anterior, e o cinza escurece um passo por post: planilha `#d0d1ca` → post 1
  `#bfc0b9` → post 2 `#adaea7` → post 3 preto.
- `base.css` tem o que é comum (cores, título, pincel com marca-texto, grão de papel).
- Legendas em `legendas.md`.

```bash
node render.cjs   # out/01-95-por-cento.jpg, 02-ctrl-c-ctrl-v.jpg e 03-cliente-23h.jpg (2160×2880)
```
