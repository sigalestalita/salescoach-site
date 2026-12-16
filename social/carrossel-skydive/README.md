# Carrossel · OpenAI Skydive (NEXA)

Releitura na identidade da NEXA do carrossel sobre o Skydive, o modo do ChatGPT que usa o computador por você.
11 cards em 1080×1440: capa (cena do crime com teclado e mouse, "será mesmo?"), 9 cards de conteúdo
(6 com vídeo e 3 com número em destaque) e um fechamento com o logo e "IA & tecnologia".
Sem "Salve para depois" e sem CTA de seguir.

- `cards.js`: textos de cada card. `cards.html`: layout (Inter Tight 800, lima, osso e tinta, assinatura NEXA).
- `midia/`: vídeos recortados do material original (`vNN.mp4`) e a foto da capa (gerada no Higgsfield).
- `node render.cjs`: gera tudo em `out/` (JPG para cards estáticos, MP4 para os de vídeo). `node capa.cjs`: só a capa.
- Legenda: `legenda.md`.
