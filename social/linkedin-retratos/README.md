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

## Ensaio em P&B (`ensaio-pb/`)

Doze quadros 4:5 em preto e branco, em dois grupos.

- **`reais/` (9 quadros, 2160×2700)**: feitos direto das fotos reais da Talita por `reais.py`. Só mudam
  recorte, conversão para P&B, contraste, fundo e grão; nos quadros 08 e 09 entram faixas e feixes de luz
  aplicados por cima. Os traços são os pixels das fotos, então são os quadros fiéis.
- **`gerados/` (3 quadros, 1856×2304)**: gerados no Nano Banana 2.1 (Higgsfield) como edição de uma foto
  real, mantendo a pose e trocando luz e fundo, com as outras fotos como referência. Ficam próximos, mas o
  gerador redesenha a pele e altera detalhes; servem de variação, não de retrato fiel.
- `folha-reais.jpg` e `folha-gerados.jpg` são as folhas de contato.
- `python3 reais.py blazer.jpg matte.png amarelo-oculos.jpg amarelo-sem.jpg` refaz os quadros 01 a 08 (as
  fotos originais não ficam no repositório).

## Retrato "gel vermelho e verde" (`gel-vermelho/`)

A partir de uma referência de retrato em filme, com parede laranja-vermelha e luz verde de preenchimento.

- **`real-sem-oculos.jpg` e `real-oculos.jpg` (2160×2700)**: feitos por `gel.py` em cima das fotos reais de
  parede amarela. A parede é trocada usando o recorte de fundo, a luz principal é esquentada, o verde que já
  existe nas fotos fica como luz de preenchimento, a roupa escurece para bordô e entram grão, halo e borda
  branca de filme. O rosto não é redesenhado.
- **`gerado-sem-oculos.jpg` e `gerado-oculos.jpg` (1856×2304)**: variações do Nano Banana 2.1 a partir das
  mesmas fotos. Chegam mais perto da referência (gola alta, cabelo solto, sombra na parede), mas o gerador
  afina o rosto e muda o olhar; não são retrato fiel.
- **`gerado-oculos-frontal.jpg`**: ajuste pedido sobre o `gerado-oculos` (rosto de frente, na altura dos olhos,
  cabelo assentado no topo, olhos verde-acinzentados). `gerado-oculos-frontal-alt.jpg` é a outra variação, que
  perdeu a luz verde e ficou menos parecida.
- **`gerado-oculos-olhos-verdes.jpg`**: o `gerado-oculos` original (mesmo ângulo e cabelo) com as íris trocadas
  por `iris.py`, direto nos pixels, sem gerar de novo. As íris vêm de `retratos/feixes-cor-gerado.jpg`, que a
  Talita apontou como a cor certa: fibras, borda escura, pupila e reflexos são transplantados, levados ao
  verde-acinzentado da referência e à claridade do branco do olho na cena, e ficam presos ao círculo da íris
  abaixo da linha da pálpebra. Pintar a íris com um verde fixo, como nas primeiras tentativas, dava cara de
  lente colorida. `gerado-oculos-olhos-verdes-escuro.jpg` é a mesma troca com a íris mais escura.
- `python3 gel.py foto.jpg matte.png "x,y,w,h" "polígono da roupa" saida.jpg` (as fotos originais e os
  recortes não ficam no repositório).

- **`retratos/feixes-cor-gerado.jpg` (1856×2304)**: o P&B com feixes de luz gerado numa rodada anterior, colorido
  no Nano Banana 2.1 com as cores tiradas da foto real (pele, cabelo, olhos verdes, óculos tartaruga, blazer
  marinho). A colorização não mexeu em forma nem em luz, só acrescentou cor.
