# Carrossel · seu time só vende 40% do tempo

Carrossel 4:5 de 2 telas (1080×1350, exportado em 2x) da NEXA sobre o Sales Coach. Gancho: só 40% do tempo do vendedor é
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

```bash
node render.cjs   # out/post-01.jpg e out/post-02.jpg (2160×2700)
```

Legenda em `legenda.md`.
