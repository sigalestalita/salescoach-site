# Carrossel "Sim, tudo isso coexiste na mesma empresa" (NEXA)

Releitura de uma trend de contrastes: duas metades opostas com o miolo invertido. 10 cards em 1080×1440.
Em cada card, o lado escuro traz uma foto da dor e o claro a foto da parte que parece ir bem, tudo em preto e branco.
Título da capa em osso com "empresa" na manuscrita (Rock Salt) em lima; logo pequeno, em uma cor só.

- `fotos.txt`: lado do card, apelido, id e autor de cada foto (Unsplash, licença livre). Baixar de `https://images.unsplash.com/photo-ID?w=2200&q=88&fm=jpg` como `NN-lado.jpg`.
- `fotos.py PASTA`: recorta e trata as fotos em `midia/`.
- `cards.html` + `node render.cjs` → `out/01.jpg` a `10.jpg`. Legenda em `legenda.md`.
