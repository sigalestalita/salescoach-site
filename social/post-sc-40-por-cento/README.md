# Carrossel · seu time só vende 40% do tempo

Carrossel 4:5 de 3 telas (1080×1350, exportado em 2x) da NEXA sobre o Sales Coach. Gancho: só 40% do tempo do vendedor é
venda; os outros 60% vão para tarefas operacionais que não batem a meta no fim do mês (dado da Salesforce, fonte na legenda).

- Foto enviada pela Talita (homem sob a pedra, diante de um monitor antigo). O fundo cinza foi clareado
  para branco e a tela do monitor foi limpa; no lugar entra "ATUALIZAR CRM" em perspectiva, por CSS
  (`matrix3d` calculada para os quatro cantos da tela). A imagem tratada está em `img/escritorio.jpg`.
- Título na linha da referência enviada: grotesca pesada (Inter Tight 800) com uma palavra em pincel seco
  (Rock Salt) e subtítulo fino. Sem serifa, sem numeração e sem etiquetas: só as marcas NEXA e Sales Coach.
- A tela do monitor usa Barlow Condensed 700 itálico, como o letreiro original da foto.

- **Tela 2** (`post-2.html`): explica o dado, no visual da segunda referência enviada: fundo escuro com
  degradê verde e grão, curva luminosa em lima com uma esfera, tipografia fina (Inter Tight 200 e 300),
  rótulo com seta, número gigante, título, parágrafo e a fonte em texto pequeno; marcas no topo, como na tela 1. Os primeiros
  40% da curva brilham; o resto segue apagado. O contraste com a tela 1 (branca) é intencional.
- Fatos conferidos na página da Salesforce (State of Sales 2026, publicada em 03/02/2026): o vendedor médio
  passa 40% do tempo vendendo; pesquisa com 4.050 profissionais de vendas em 22 países, Brasil incluído; os
  gargalos administrativos são o principal freio de produtividade. Os "60%" são o complemento dos 40% (a
  página não escreve esse número) e a página não informa o número da edição do relatório.

- **Tela 3** (`post-3.html`): chamada para o Sales Coach, clara como a tela 1. "Saia da era da pedra e volte
  a VENDER!" (a palavra em pincel fecha com o "VENDE" da tela 1), subtítulo dizendo que gravação, análise,
  próximos passos e CRM são automáticos, notebook sobre uma pedra e duas pílulas nas cores do Sales Coach.
  Sem link na arte. A foto do notebook foi gerada na ElevenLabs (Seedream 5 Pro) com a tela em verde de
  recorte e convertida para P&B (`img/notebook.jpg`).
- **Tela do notebook** (`img/tela-reuniao.webp`): captura real do produto no visual novo, na análise de uma
  reunião (score, temperatura e BANT, com dados de demonstração), enviada pela Talita. O painel da extensão
  que aparece na captura ("Fale agora", gravando) foi recortado à parte (`img/extensao.webp`) e entra por cima
  da tela, ampliado 1,5× e saindo pela direita do notebook, para dar leitura ao coach ao vivo. O rótulo
  "Extensão, durante a reunião" da captura saiu: a pílula "Coach ao vivo durante a call" faz esse papel.

- **Marca**: as telas 1 e 2 levam só o logo da NEXA no topo, ao centro (escuro no branco, claro no verde).
  A tela 3, que é a chamada do produto, leva a assinatura "Sales Coach · um produto NEXA" (quadrado branco de
  58 px com o símbolo, nome em Poppins e o logo da NEXA), pequena e alta para não disputar com o título.
- **Pílulas da tela 3**: "Coach ao vivo durante a call", "Análise de cada reunião" e "CRM atualizado sozinho",
  em vidro marinho translúcido (desfoque do fundo, borda de luz e ponto lima), como os menus do produto.
- **Palavra em pincel** ("VENDE" na tela 1 e "VENDER!" na tela 3): no lima da NEXA (`#d4f969`), o mesmo da
  curva da tela 2, com o traço engrossado para ganhar leitura sobre o branco.

```bash
node render.cjs   # out/post-01.jpg, post-02.jpg e post-03.jpg (2160×2700)
```

Legenda em `legenda.md`.
