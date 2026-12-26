# Reel Sales Coach · a call de R$ 184 mil (9:16, 60 s)

Uma call só, contada duas vezes. Sem o Sales Coach, a objeção de preço vira silêncio, desconto e negócio
perdido. A cena rebobina e a mesma call acontece com o coach ligado, até o "Fechado". Depois, quatro provas
rápidas e o fecho. Tudo a 100 bpm: 25 compassos de 2,4 s, com todo corte na batida.

Visual claro (`#F7F7F5`), só Inter Tight (sem serifa), azul-marinho do Sales Coach (`#0F2C5C`) como único
acento; a virada e o clímax invertem para marinho cheio.

| Tempo | Momento | O que acontece |
|---|---|---|
| 0–1,8 s | Gancho | "Esta call vale R$ 184.000" |
| 1,8–6 s | A call | Marina gosta da solução… "Então… sinceramente?" |
| 6–7,2 s | Corte | "Achei caro." em tela cheia; a música para |
| 7,2–10,2 s | Silêncio | Contagem de 1s a 5s com batimento; a temperatura cai de Quente para Frio |
| 10,2–13,2 s | Desconto | "Consigo… 15% de desconto." / "Vou pensar e te retorno." |
| 13,2–16,8 s | Queda | Dia 1 a 21, mensagens sem resposta, carimbo "Perdido", "Você já viu esse filme." |
| 16,8–18 s | Rebobina | A própria cena tocada ao contrário |
| 18–19,2 s | Virada | "A mesma call. Agora com Sales Coach." e a chave liga |
| 19,2–28,8 s | Com o coach | Dica na hora, dor quantificada, critérios e nota subindo de 58 a 91 |
| 28,8–33,6 s | Clímax | "Fechado. Manda o contrato." R$ 184.000, sem desconto |
| 33,6–38,4 s | Prova 1 | Análise pronta: nota 91 e os momentos que decidiram a venda |
| 38,4–43,2 s | Prova 2 | CRM atualizado sozinho, tarefa criada |
| 43,2–48 s | Prova 3 | Gestor vê a nota do time ir de 68 a 86 |
| 48–52,8 s | Prova 4 | Doze calls ao mesmo tempo, cada uma com a dica do coach |
| 52,8–60 s | Fecho | "Toda venda tem um momento que decide tudo." e a marca |

História ilustrativa: empresa, pessoas e números são de demonstração (dito na última tela e na legenda).
Fotos: Unsplash, créditos em `img/avatar/CREDITOS.md`. Área segura do Instagram respeitada.

## Gerar

```bash
python3 trilha.py                      # trilha.wav, com a mesma estrutura do vídeo
node render.mjs seq 0 1800 frames      # 30 fps; dá para dividir em faixas e rodar em paralelo
ffmpeg -y -framerate 30 -i frames/f_%05d.jpg -i trilha.wav -c:v libx264 -pix_fmt yuv420p -crf 17 -preset slow \
  -c:a aac -b:a 192k -shortest -movflags +faststart out/reel-sales-coach-filme.mp4
```

`node render.mjs still 6.3,28.95 stills` gera quadros soltos para conferir; `index.html?play` toca no navegador.
