# Filme "Desata" (NEXA, Reel 9:16, 28 s)

Conceito: solução vem do latim *solvere*, desatar. O nó da empresa é uma corda; a NEXA desata; o fio solto desenha o resultado e vira o logo.
Foco em resolver problemas com tecnologia e IA. Sem gerador de vídeo: física e render próprios.

1. `g++ -O3 -march=native -ffast-math -fno-finite-math-only -o /tmp/claude-0/corda corda.cpp` (física da corda)
2. `node textos.cjs $D/tx` (textos de `textos.json`, impressos no papel) e `python filme.py sim` (nós)
3. `python filme.py render 80 10 1` (quadros no Cycles, `pip install bpy==4.2.0 pillow scipy`, Python 3.11)
4. `python trilha.py a|b musica.wav trilha.wav` (música thriller + sons da corda; `som.py` é a trilha antiga e guarda os sons) e `python monta.py 80 saida.mp4 trilha.wav`

`D` é a pasta de trabalho (padrão `/tmp/claude-0/desata`). Textos e logo ficam dentro do recorte 4:5 do feed.

Trilhas: A (thriller de cinema) e B (thriller eletrônico), músicas geradas na ElevenLabs em `out/`. Legenda em `legenda.md`.
