# LinkedIn pessoal · dois cards de prompt com retrato

Dois cards 4:5 (1080×1350) para o LinkedIn da Talita, recriando duas referências de "card de prompt" com
a foto dela no lugar do modelo.

- **`card-prompt-azul.html`**: retrato com fundo azul e rastro de movimento, título "/prompt" e o prompt numa
  caixa de vidro em monoespaçada.
- **`card-prompt-pb.html`**: retrato em preto e branco com feixes de luz, título "Nano Banana Prompt" em três
  linhas e o prompt em corpo pequeno embaixo.
- **`retratos/`**: os retratos sem texto (1856×2304), com e sem óculos em cada estilo
  (`azul-oculos`, `azul-sem-oculos`, `pb-oculos`, `pb-sem-oculos`).
- **Variação sem óculos dos cards**: abrir o HTML com `?v=sem`. O `render.cjs` exporta as quatro saídas.
- **Geração**: Nano Banana 2.1 pela Higgsfield. A referência de rosto é a foto de frente enviada depois
  (recortada em cabeça e pescoço); a foto da reunião entra só para cabelo solto, óculos e blazer. Os prompts
  são os das referências, com um bloco de identidade na frente pedindo o rosto como ele é (sem afinar,
  esculpir a mandíbula ou idealizar) e pose mais frontal. As duas primeiras rodadas afinavam o rosto e foram
  descartadas. As fotos originais não ficam no repositório.
- **Legendas**: `legenda.md`, uma por card, com o prompt completo. O texto do prompt nos cards é pequeno,
  como nas referências, por isso os cards avisam "prompt completo na legenda".
- Não entra no acervo da NEXA: é conteúdo do perfil pessoal.

```bash
node render.cjs   # out/card-prompt-{azul,pb}.jpg e as versões -sem-oculos (2160×2700)
```
