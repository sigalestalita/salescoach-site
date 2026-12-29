# Carrossel · 3 vazamentos (NEXA Fábrica)

5 cards em 1080×1440. Um cano só atravessa o carrossel inteiro e emenda de um card para o outro: em cima o remendo de improviso
(o vazamento), embaixo a conexão lima (o conserto da NEXA). Referência de ideia: anúncio de cano com remendo de papel; nada dela foi usado.

- `papeis.html` + `node papeis.cjs` → `tex/`: papéis dos remendos (serviço extra sem cobrar, tabela de preços defasada, clientes que sumiram). Nomes e valores inventados.
- `cano.py` → `img/cano1..5.png`: cena 3D em Blender (`pip install bpy`, Python 3.11). `python cano.py 50 28 1,2` faz prévia.
- `cards.html` + `node render.cjs` → `out/`. Legenda em `legenda.md`.
- Render 3D próprio, sem foto gerada por IA.
