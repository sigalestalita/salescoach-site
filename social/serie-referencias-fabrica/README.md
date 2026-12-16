# NEXA · Série fábrica de soluções (releituras de referências)

Oito posts avulsos (4:5, 1080×1350), cada um com o layout de uma referência que a Talita trouxe, adaptados para a
NEXA com foco na fábrica de soluções e cobrindo do topo ao fundo do funil. Os textos e a marca são HTML
(`posts.html`): Inter Tight 800 apertada nos títulos, Rock Salt (pincel) com marca-texto lima nos destaques, paleta tinta, osso, lima e branco; as fotos e os objetos 3D foram gerados no
Higgsfield (GPT Image 2.6, 2 créditos cada) e ficam em `img/` (JPEG). As imagens das referências não foram reaproveitadas
(são de outros criadores e traziam o texto deles embutido).

| Post | Referência | Funil | Título |
| --- | --- | --- | --- |
| p1 | pilha de roupas no banquinho | topo | Você mostraria a sua operação pra um cliente? |
| p2 | cabeça no mar / corpo na rua | topo | Sistema pra tudo / Integrado em nada |
| p3 | escanteio de futebol | meio | Explicando IA na empresa como se fosse futebol |
| p4 | panfleto de destacar no poste | fundo | O que a sua empresa está precisando? |
| p5 | cubo de teclas 3×3 | meio | Todo mundo quer IA / Quase ninguém mapeia o processo |
| p6 | macropad de 3 teclas | meio | IA não conserta processo torto / ela só acelera a bagunça |
| p7 | bloco de teclado "eu quero" | fundo | Nós construímos o sistema da sua empresa / Bora construir |
| p8 | homem deitado no móvel | topo | Ele vendia, atendia e ainda copiava pedido pro ERP |

- Ajustes pedidos pela Talita na revisão: sem "nexatech.ia.br", sem "Leia a legenda", sem o verde-oliva (fora da
  paleta), assinatura correta (logo NEXA com "Fábrica de soluções" embaixo, na largura exata do logo), títulos
  começando com maiúscula e sem ponto final (só interrogação), e o p8 refeito com o título grande ocupando o
  espaço vazio. As teclas do p5 foram geradas de novo sem pontuação.
- O lima entra como destaque: marca-texto atrás do pincel, bandeira do escanteio, teclas e "IA na empresa" sobre
  o gramado.
- No p7 a imagem traz cotas técnicas (mm) em volta do teclado, como as linhas de projeto da referência; a ficha
  de especificação embaixo foi cortada.
- Pessoas, empresas e números são fictícios.

`node render.cjs 2` → `out/p1.jpg` … `out/p8.jpg` (2160×2700). `node render.cjs 1 p3` renderiza só um.
