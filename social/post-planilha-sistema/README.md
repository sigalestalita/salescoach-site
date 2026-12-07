# NEXA · Da planilha ao seu sistema (post, releitura)

Releitura de um post que a Talita trouxe pronto, em 3:4 (1080×1440). O que mudou e por quê:

- **Sem o degradê preto** da direita, que engolia o notebook; o post volta para a linha clara da marca
  (fundo branco, tinta, lima).
- **Título inteiro no topo**, em duas linhas, em vez de "Da planilha" em cima e "ao seu sistema." embaixo da
  foto. "SEU SISTEMA." fica no pincel (Rock Salt, o do "VENDE") sobre um traço de marca-texto lima, no lugar
  do pincel verde em tarja preta.
- **Notebook desenhado em CSS, de frente**, no lugar do notebook fotografado em perspectiva, em que o texto
  não se lia. A tela é HTML dentro da tampa, recortada pelo raio do vidro, então o encaixe é exato: fluxo
  CRM → ERP → WhatsApp e quatro pedidos com status, tudo com 21 px ou mais. (A primeira releitura usava só
  uma janela solta, sem o aparelho; a Talita pediu o notebook de volta.)
- **Foto**: só a pilha de planilhas, em P&B sobre branco (`img/pilha.jpg`, gerada na ElevenLabs,
  gpt-image-2.5), atrás do notebook, com uma seta a lápis ligando a pilha ao sistema.

```bash
node render.cjs   # out/post.jpg (2160×2880)
```
