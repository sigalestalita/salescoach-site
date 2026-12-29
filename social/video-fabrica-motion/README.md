# Filme em motion "O que vamos resolver hoje?" (NEXA, 26 s, 16:9 e 9:16)

Ritmo e linguagem inspirados numa referência enviada pela equipe; tudo aqui é próprio: textos, animação, vidro, música e sons.
Direção: claro, minimalista, tipografia grande e vidro líquido. Sem janelas de sistema, ícones ou cartões genéricos.

- `filme.html`: o filme (abra no navegador para ver; `?v=1` é o vertical). `render(t)` desenha qualquer instante. `vidro()` calcula a refração a partir da forma (cápsula, lente ou o N da marca).
- `som.py`: música (ElevenLabs, 120 BPM) remontada para os cortes, mais efeitos sintetizados.
- `monta.sh`: captura até 12 instantes por quadro e tira a média para o borrão de movimento. Saída em `out/` (30 qps, fora do git).
- `captura.cjs folha`: folha de contato para conferência. Legenda em `legenda.md`.
