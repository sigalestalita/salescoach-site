# Filme "A pergunta" (NEXA, Reel 9:16, 35 s)

O dono pergunta quanto a empresa vendeu no mês e recebe três respostas. Na virada, a mesma pergunta tem uma resposta só. Pessoas geradas por IA e números fictícios: marcar o rótulo de IA no Instagram.

- Quadros: Higgsfield (Seedream 5.5). Cenas com fala: Kling 3.0 Pro pela ElevenLabs, fluxo `qNubFB7DJsSL8y2J8ePB`. Trilha: fluxo `6tRi4rlWaXPEC89OuilB`
- `c3b.mp4`: cena do financeiro com a fala refeita (a gerada dizia o número errado)
- "Conta o que ainda não foi entregue?" toca sobre o rosto do dono, porque na cena da operação a boca não acompanha essa frase

1. `node textos.cjs MATERIAL/tx` (rótulos, fecho e legendas palavra por palavra) e `node ponte.cjs MATERIAL` (trecho em que a NEXA conecta os três controles)
2. `python3 monta.py MATERIAL out/nexa-a-pergunta-2.mp4` (cortes, legendas e trechos da trilha em `plano.json`)
3. `node capa.cjs QUADRO out/capa-a-pergunta.jpg`

Legenda do post em `legenda.md`; vídeo em `out/` (fora do git).
