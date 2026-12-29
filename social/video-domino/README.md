# Filme "E se a Ana sair de férias?" (NEXA, Reel 9:16, 27 s)

O texto é o próprio dominó: letras 3D de pé que tombam umas sobre as outras. PLANILHA derruba PEDIDO, ENTREGA, CLIENTE e CAIXA; a peça lima (a solução da NEXA) segura antes de SUA EMPRESA. No fim, dominós caem de propósito e escrevem o logo.
"Ana" e as situações são ilustrativas. Sem gerador de vídeo: contato exato entre as letras, render e sons próprios.

1. `python tipo.py ESC AMOSTRAS QUADROS todos PARTE TOTAL` (Blender por código: `pip install bpy==4.2.0`, Python 3.11). `letras.py` faz a malha e o tombo, `cena.py` é o estúdio; o logo vem de `filme.py` + `fisica.py`
2. `node textos.cjs TEXTOS` (só a assinatura)
3. `python trilha.py tensao.wav alivio.wav trilha.wav` (duas músicas da ElevenLabs a 120 BPM + batidas no instante de cada contato)
4. `python monta.py QUADROS TEXTOS trilha.wav saida.mp4`

`InterTight-*.ttf`: instâncias fixas da Inter Tight (licença OFL) sem contornos sobrepostos. Legenda em `legenda.md`; vídeo em `out/` (fora do git).
