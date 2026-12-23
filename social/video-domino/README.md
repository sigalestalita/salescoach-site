# Filme "Não encosta nessa peça" (NEXA, Reel 9:16, 28 s)

História: a empresa inteira apoiada numa peça só. Ela cai, derruba tudo, e a peça lima (a solução da NEXA) segura. No fim os dominós caem de propósito e escrevem o logo.
Personagem "Ana" e situações são ilustrativos. Sem gerador de vídeo: geometria do contato, render e sons próprios.

1. `python filme.py 75 7 QUADROS todos PARTE TOTAL` (Blender por código: `pip install bpy==4.2.0`, Python 3.11; `fisica.py` calcula a queda, `cena.py` é o estúdio)
2. `node textos.cjs TEXTOS` (frases e tempos em `textos.json`)
3. `python trilha.py tensao.wav alivio.wav trilha.wav` (duas músicas da ElevenLabs a 120 BPM + batidas sincronizadas com a física)
4. `python monta.py QUADROS TEXTOS trilha.wav saida.mp4`

Textos e logo dentro do recorte 4:5. Legenda em `legenda.md`; vídeo em `out/` (fora do git).
