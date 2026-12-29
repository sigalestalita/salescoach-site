# Carrossel "Sim, tudo isso pode existir na sua empresa ao mesmo tempo" (NEXA)

Releitura de uma trend de contrastes: duas metades opostas com o miolo invertido. 10 cards em 1080×1440.
Cada foto fica do mesmo lado da frase que ela mostra, com cena literal (sem metáfora): lado claro a parte boa, lado escuro a dor. No card 10 inverte, porque o problema vem primeiro. Tudo em preto e branco.
Capa: painel físico com cinco chaves ligadas, luz de janela na parede (`capa-objeto.py`, Blender por código; textos em `capa-objeto.cjs`). Versões anteriores em `capas.html`. No máximo uma pessoa por card (fora a multidão do 7); as telas de conversa dos cards 3, 4 e 9 são desenhadas em `cards.html`. Logo pequeno, em uma cor só.

- `fotos.txt`: lado do card, apelido, id e autor de cada foto (Unsplash, licença livre). Baixar de `https://images.unsplash.com/photo-ID?w=2200&q=88&fm=jpg` como `NN-lado.jpg`.
- `fotos.py PASTA`: recorta e trata as fotos em `midia/`.
- `cards.html` + `node render.cjs` → `out/02.jpg` a `10.jpg`; `node capa-objeto.cjs midia && python capa-objeto.py midia capa.png 150 40`, reduzida para 1080×1440 → `out/01.jpg`. Legenda em `legenda.md`.
