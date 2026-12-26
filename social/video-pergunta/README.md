# Filme "A pergunta" (NEXA, Reel 9:16, 37 s)

O dono pergunta quanto a empresa vendeu e recebe três respostas: CRM, planilha própria e pedidos do WhatsApp que ninguém lançou. A NEXA senta com a equipe, constrói um sistema só e a mesma pergunta passa a ter uma resposta. Pessoas geradas por IA e números fictícios: marcar o rótulo de IA no Instagram.

- Quadros: Higgsfield (Seedream 5.5). Cenas: Kling 3.0 Pro pela ElevenLabs, fluxo `qNubFB7DJsSL8y2J8ePB` (c1 a c6, n1 a n3). Trilha: fluxo `6tRi4rlWaXPEC89OuilB`
- Vozes: ElevenLabs v4, vozes brasileiras (dono Diego, comercial Larissa Diniz, financeiro Vinicius, operação Talis, NEXA Nayara, narração Ana Lu), em `MATERIAL/v/`. O som original das cenas não é usado
- `plano.json` tem cortes (`e` entrada, `s` velocidade), falas palavra por palavra e trechos da trilha

1. `node textos.cjs MATERIAL/tx`
2. `python3 vozes.py MATERIAL`
3. `python3 monta.py MATERIAL out/nexa-a-pergunta-3.mp4` (com um vídeo pronto como terceiro argumento, troca só o som)
4. `node capa.cjs QUADRO out/capa-a-pergunta.jpg`

Legenda do post em `legenda.md`; vídeo em `out/` (fora do git).
