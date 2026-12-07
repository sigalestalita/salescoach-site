# NEXA · Fileira cinza (três posts sobre IA para empresas)

Três posts 3:4 (1080×1440) em fundo cinza `#c6c7c0`, que fazem a passagem do grid claro para o escuro, depois
do post da planilha (`../post-planilha-sistema`). Sem Sales Coach. No grid ficam, da esquerda para a direita:
3, 2, 1 (o 1 é publicado primeiro).

- **`01-95-por-cento.html`**: "95% das empresas ainda não viram RETORNO da IA generativa." Estética do post da
  planilha: número e título em grotesca pesada, palavra no pincel sobre marca-texto lima e foto em P&B (robô
  de lata caído, gerado na ElevenLabs, gpt-image-2.5; entra em `multiply` sobre o cinza). O dado é o do MIT
  NANDA (The GenAI Divide, 2025), o mesmo citado na home do site; a fonte vai escrita no post.
- **`02-ctrl-c-ctrl-v.html`**: "Seu time ainda vive de [Ctrl][C] [Ctrl][V]?" Estética dos posts fixados
  (`../nexa-quem-somos`): papel granulado, letra de giz, setas a lápis e as teclas em lima (a mesma foto,
  `img/tecla.webp`, com as letras por cima).
- **`03-cliente-23h.html`**: "Seu cliente chamou às 23h. Quem RESPONDEU?" Último da fileira e primeiro passo
  para a sequência escura: o preto entra pela esquerda e se desfaz até o cinza por volta de 44% da largura;
  a metade direita é cinza puro, para encostar no post 2. À esquerda, um celular desenhado em CSS com a
  conversa (tela em HTML dentro da moldura); à direita, título, subtítulo e três etiquetas. Empresa, cliente
  e pedido da conversa são fictícios.
- `base.css` tem o que é comum (cores, título, pincel com marca-texto, grão de papel).
- Legendas em `legendas.md`.

```bash
node render.cjs   # out/01-95-por-cento.jpg, 02-ctrl-c-ctrl-v.jpg e 03-cliente-23h.jpg (2160×2880)
```
