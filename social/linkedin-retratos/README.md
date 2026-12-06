# LinkedIn pessoal · dois cards com retrato

Dois cards 4:5 (1080×1350) para o LinkedIn da Talita, no estilo de duas referências de "card de prompt",
com a foto dela.

- **`card-azul.html`**: fundo azul em degradê, luz laranja de contorno, dupla exposição e riscos verticais,
  título "/processo" e a frase numa caixa de vidro (texto do card que ela mesma enviou).
- **`card-pb.html`**: retrato em preto e branco com feixes de luz, título fino em três linhas e texto
  embaixo. O texto vem da home da NEXA e é uma sugestão.
- **`retratos/azul.jpg` e `retratos/pb.jpg`**: os retratos sem texto (2160×2700).
- **Os retratos usam a foto real, não um rosto gerado.** As primeiras versões foram geradas por IA a partir
  da foto e não ficavam parecidas, por mais que o pedido insistisse; foram descartadas. Agora o fundo é
  recortado (remoção de fundo da Higgsfield) e `compor.py` aplica cor, luz, fantasmas, riscos e grão por
  cima dos pixels da foto. Nada no rosto é redesenhado.

```bash
python3 compor.py foto.jpg matte.png retratos/   # foto original e recorte (branco = pessoa); não ficam no repositório
node render.cjs                                   # out/card-azul.jpg e out/card-pb.jpg (2160×2700)
```

- **Legendas**: `legenda.md`, uma sugestão por card.
- Não entra no acervo da NEXA: é conteúdo do perfil pessoal.
