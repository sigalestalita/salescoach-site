# Série segurança + IA: posts únicos

Três posts 4:5 na estética do "Sem IA. Invadido mesmo assim." (`../post-seguranca-ia`):
fundo lima com registro de incidentes reais em fade, título em Anton com uma pessoa (ou mão)
recortada entrelaçada na palavra grande, dado de mercado com fonte e a NEXA como quem cuida.

- `modelo.html` + `gerar.py`: o modelo e o conteúdo de cada post. `python3 gerar.py` gera
  `01-rosto.html`, `02-controle.html`, `03-protege.html`.
- `node render.cjs 2 01-rosto.jpg 01-rosto.html` gera `out/01-rosto.jpg` (2160×2700).
- Fotos geradas (gpt-image-2, ElevenLabs) em `img/*-original.png`.
  `./recortar.sh original.png img/x.png` recorta o fundo branco ligado às bordas (camisa
  branca fica) e aplica o duotone; `FUZZ` e `EXTRA` (sementes extras, como o miolo da argola
  da chave) ajustam o recorte. `./esmaecer.sh img/x.png 62 88 img/x-fade.png` some a parte de
  baixo no próprio PNG (o mask-image do Chromium deixava um retângulo claro).
- Legendas e fontes dos dados em `legendas.md`.
