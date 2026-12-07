# NEXA · Da planilha ao seu sistema (post, releitura)

Releitura de um post que a Talita trouxe pronto, em 3:4 (1080×1440). O que mudou e por quê:

- **Sem o degradê preto** da direita, que engolia o notebook; o post volta para a linha clara da marca
  (fundo branco, tinta, lima).
- **Título inteiro no topo**, em duas linhas, em vez de "Da planilha" em cima e "ao seu sistema." embaixo da
  foto. "SEU SISTEMA." fica no pincel (Rock Salt, o do "VENDE") sobre um traço de marca-texto lima, no lugar
  do pincel verde em tarja preta.
- **Notebook em ângulo, com teclado, e a tela encaixada.** A foto (`img/cena.jpg`) é uma só, com a pilha de
  planilhas e o notebook, gerada na ElevenLabs (gpt-image-2.5) com a tela em verde de recorte e ampliada 2×
  (Topaz). `montar.py` acha o verde, ajusta uma reta a cada lado da tela e leva `img/tela.png` (a interface,
  feita em `tela.html`) para esse quadrilátero por perspectiva; depois passa a foto para P&B e clareia o
  fundo até o branco. No post original o texto da tela não se lia; aqui a interface tem menos itens e letras
  maiores, que chegam ao post com cerca de 21 a 30 px.
- Versões anteriores desta releitura: uma janela solta, sem aparelho, e um notebook de frente desenhado em
  CSS. A Talita pediu o notebook em ângulo, com teclado.
- Uma seta a lápis liga a pilha à tela.

```bash
node tela.cjs                                        # img/tela.png (interface, 3200×2000)
python3 montar.py foto.png img/tela.png img/cena.jpg # encaixa a interface na foto (a foto crua não fica no repositório)
node render.cjs                                      # out/post.jpg (2160×2880)
```
