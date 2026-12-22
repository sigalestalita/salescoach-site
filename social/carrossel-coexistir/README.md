# Carrossel "Sim, tudo isso pode existir na sua empresa ao mesmo tempo" (NEXA)

Releitura de uma trend de contrastes: duas metades opostas com o miolo invertido. 10 cards em 1080×1440.
Cada foto fica do mesmo lado da frase que ela mostra, com cena literal (sem metáfora): lado claro a parte boa, lado escuro a dor. No card 10 inverte, porque o problema vem primeiro. Tudo em preto e branco.
Capa: lista de chaves todas ligadas, em vidro com refração calculada (`vidro.py` → `midia/01-vidro.jpg`), "ao mesmo tempo" na manuscrita (Rock Salt). Fica em `capas.html` (`#c`; `#a` e `#b` são versões anteriores). No máximo uma pessoa por card (fora a multidão do 7); as telas de conversa dos cards 3, 4 e 9 são desenhadas em `cards.html`. Logo pequeno, em uma cor só.

- `fotos.txt`: lado do card, apelido, id e autor de cada foto (Unsplash, licença livre). Baixar de `https://images.unsplash.com/photo-ID?w=2200&q=88&fm=jpg` como `NN-lado.jpg`.
- `fotos.py PASTA`: recorta e trata as fotos em `midia/`.
- `cards.html` + `node render.cjs` → `out/02.jpg` a `10.jpg`; `node capas.cjs` → `out/01.jpg`. Legenda em `legenda.md`.
