# NEXA · Fileira cinza (três posts sobre IA para empresas)

Três posts 3:4 (1080×1440) em fundo cinza, que fazem a passagem do grid claro para o escuro, depois
do post da planilha (`../post-planilha-sistema`). Sem Sales Coach. No grid ficam, da esquerda para a direita:
3, 2, 1 (o 1 é publicado primeiro).

- **`01-ponte.html`** (post 1 oficial): "IA é a PONTE. Entre a sua empresa e o resultado." Post conceitual a
  partir de uma referência da Talita: dois penhascos (`img/penhascos.jpg`, gerado na ElevenLabs, gpt-image-2.5,
  em P&B e em `multiply` sobre o cinza), "Sua empresa" de um lado e "Resultado" do outro, e a ponte é uma
  barra de prompt de IA desenhada em HTML. Selo com o dado da IDC, "2024 Business Opportunity of AI"
  (nov/2024, mais de 4 mil líderes, estudo encomendado pela Microsoft): 3,7× de retorno médio por dólar
  investido em IA generativa, conferido no blog oficial da Microsoft.
- **`01-ponte-clientes.html`** e **`01-ponte-dinheiro.html`** (variações): a Talita questionou se fazia sentido
  um grupo de pessoas representar "Resultado". Na de clientes, o título fecha em "e o seu cliente" e o grupo
  vira "Seus clientes". Na de bandeira, o grupo foi apagado da foto (`img/penhascos-sem-grupo.jpg`, retoque
  local: céu preenchido e topo da rocha copiado do lado) e entra uma pilha de maços de
  dinheiro (`img/dinheiro.jpg`, gerada na ElevenLabs, em P&B e em `multiply`) em "Resultado". Antes do dinheiro,
  essa variação tinha uma bandeira lima desenhada.
- **`01-retorno-3-7x.html`** (alternativa guardada): o mesmo dado com o 3,7× gigante e uma curva de
  crescimento em SVG. Histórico do post 1: dado do MIT (95% dos pilotos travam, ruim para uma fábrica de
  software), robô de lata (infantil), gráfico de colunas (chapado), curva, e por fim a ponte. Dados da PwC
  foram cogitados e descartados por não ter sido possível conferir a fonte.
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
node render.cjs   # out/01-ponte.jpg, 02-ctrl-c-ctrl-v.jpg e 03-cliente-23h.jpg (2160×2880)
```
