# NEXA · Fileira cinza (três posts sobre IA para empresas)

Três posts 3:4 (1080×1440) em fundo cinza, que fazem a passagem do grid claro para o escuro, depois
do post da planilha (`../post-planilha-sistema`). Sem Sales Coach. No grid ficam, da esquerda para a direita:
3, 2, 1 (o 1 é publicado primeiro).

- **`01-retorno-3-7x.html`**: "3,7× de RETORNO para cada real investido em IA generativa." Número e título em
  grotesca pesada, palavra no pincel sobre marca-texto lima e uma curva de crescimento em SVG que
  passa por 1 (investido), 3,7× (retorno médio) e 10,3× (empresas líderes), na escala real, com área em lima,
  malha de pontos, anéis em volta do ponto mais alto e uma seta tracejada de projeção. Dado da IDC, "2024 Business Opportunity of AI" (nov/2024, mais de 4 mil líderes, estudo
  encomendado pela Microsoft), conferido no blog oficial da Microsoft; o original é por dólar investido.
  Histórico: as versões anteriores usavam o dado do MIT (95% dos pilotos de IA travam), que a Talita achou
  ruim para uma fábrica de software, e um robô de lata gerado, que ela achou infantil para falar com
  empresa séria; o gráfico de colunas seguinte ela achou chapado. Dados da PwC foram cogitados e descartados por não ter sido possível conferir a fonte.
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
node render.cjs   # out/01-retorno-3-7x.jpg, 02-ctrl-c-ctrl-v.jpg e 03-cliente-23h.jpg (2160×2880)
```
