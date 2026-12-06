# LinkedIn pessoal · dois cards de prompt com retrato

Dois cards 4:5 (1080×1350) para o LinkedIn da Talita, recriando duas referências de "card de prompt" com
a foto dela no lugar do modelo.

- **`card-prompt-azul.html`**: retrato com fundo azul e rastro de movimento, título "/prompt" e o prompt numa
  caixa de vidro em monoespaçada.
- **`card-prompt-pb.html`**: retrato em preto e branco com feixes de luz, título "Nano Banana Prompt" em três
  linhas e o prompt em corpo pequeno embaixo.
- **`retratos/`**: os retratos sem texto (1856×2304), duas variações de cada estilo. Os cards usam
  `azul-1.jpg` e `pb-1.jpg`.
- **Geração**: Nano Banana 2.1 pela Higgsfield, com a foto enviada (recortada só nela) como referência e os
  prompts das próprias referências. O do P&B foi adaptado para partir de uma foto, mantendo óculos e blazer.
  A foto original não fica no repositório.
- **Legendas**: `legenda.md`, uma por card, com o prompt completo. O texto do prompt nos cards é pequeno,
  como nas referências, por isso os cards avisam "prompt completo na legenda".
- Não entra no acervo da NEXA: é conteúdo do perfil pessoal.

```bash
node render.cjs   # out/card-prompt-azul.jpg e out/card-prompt-pb.jpg (2160×2700)
```
