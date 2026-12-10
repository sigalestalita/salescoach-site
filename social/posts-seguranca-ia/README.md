# Série segurança + IA: posts únicos

Cinco posts 4:5, cada um com layout e fundo próprios dentro da paleta NEXA (tinta, osso,
lima, oliva), todos com uma figura recortada entrelaçada no título:

| Post | Fundo | Figura | Dado |
|---|---|---|---|
| 01 O risco tem rosto. | dark (tinta) | homem ao telefone, P&B | 62% das violações envolvem pessoas (Verizon DBIR 2026) |
| 02 IA sem controle. | light (osso, ficha técnica) | mão com chave | 97% sem controle de acesso à IA (IBM 2025) |
| 03 A IA também protege. | oliva, interface de monitoramento | analista em duotone lima | US$ 1,9 mi a menos por vazamento (IBM 2026) |
| 04 Seu time já usa IA. | lima | mãos digitando no celular, com a conversa desenhada na tela | 78% levam a própria IA (Microsoft e LinkedIn 2024) |
| 05 Sua empresa roda em planilha? | dark com grade | planilha amassada atrás de PLANILHA? | 9 em 10 planilhas auditadas com erro (Panko) |

- `base.css` e `base.js`: fontes, logo + "Fábrica de soluções" na largura do logo.
- `node render.cjs 2 01-rosto.jpg 01-rosto.html` gera `out/01-rosto.jpg` (2160×2700).
- Fotos geradas no gpt-image-2 (ElevenLabs), originais em `img/*-original.png`.
  - Fundo branco simples: `C1=#tinta C2=#claro ./recortar.sh original.png img/x.png`
    (remove só o branco ligado às bordas; `FUZZ` e `EXTRA` ajustam).
  - Branco encostando no fundo (camisa branca, papel): recorte por IA (birefnet, ElevenLabs)
    e depois `./duotone.sh semfundo.png img/x.png`.
  - `./esmaecer.sh img/x.png 60 90 img/x-fade.png` some a parte de baixo no próprio PNG.
- Legendas e fontes em `legendas.md`.

## Com e sem pincel

Cada post tem duas versões: `NN-nome.html` (sem pincel) e `NN-nome-pincel.html`, com uma
palavra em Rock Salt (o pincel do post da pedra) e o texto de apoio em Inter Tight 300.
O pincel é sempre a virada da frase, nunca repete o título:
e crachá · é porta aberta · se bem usada · Só não te contou · ainda?
