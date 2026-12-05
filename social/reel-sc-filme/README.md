# Reel Sales Coach · filme de produto (9:16, 60 s)

Filme de produto em 7 cenas, no estilo "UI flutuante": fundo off-white (`#F7F7F5`) com linhas curvas leves,
texto quase preto, azul-marinho do Sales Coach (`#0F2C5C`) como único acento sobre azul bem claro (`#EAF0FA`).
Só Inter Tight, sem serifa: a ênfase dos títulos é a cor. Cartões brancos com sombra suave, barras de
esqueleto e avatares redondos.

| Tempo | Cena | Título |
|---|---|---|
| 0–8 s | Lista de reuniões não assistidas que vira névoa | Toda semana, dezenas de **reuniões** de venda… |
| 8–17 s | Cartões de reunião em volta de uma interrogação | …sem saber o que **realmente** aconteceu nelas. |
| 17–26 s | Áudios e falas entram na marca e saem 3 reuniões com nota, temperatura e próximo passo | Cada reunião vira **nota**, temperatura e próximo passo. |
| 26–35 s | Videochamada e o cartão "Coach ao vivo" com 3 dicas | E o coach te ajuda **durante** a call. |
| 35–44 s | Painel: Metodologia, Sinais e Atividade | Tudo no **seu** jeito de vender. |
| 44–52 s | Coluna "Quente" do CRM, com negócios que se preenchem sozinhos | …direto no seu **CRM**, sem ninguém digitar. |
| 52–60 s | Chave ligando e fecho com a marca | E o time inteiro… **evoluindo** a cada call |

Dados de demonstração (empresas e pessoas fictícias). Fotos dos avatares: Unsplash, créditos em
`img/avatar/CREDITOS.md`. Área segura do Instagram respeitada (nada importante acima de 220 px nem abaixo de 1540 px).

## Gerar

```bash
python3 trilha.py                      # trilha.wav: ambiente a 90 bpm, cliques nas interações, sopro entre cenas
node render.mjs seq 0 1800 frames      # 30 fps; dá para dividir em faixas e rodar em paralelo
ffmpeg -y -framerate 30 -i frames/f_%05d.jpg -i trilha.wav -c:v libx264 -pix_fmt yuv420p -crf 17 -preset slow \
  -c:a aac -b:a 192k -shortest -movflags +faststart out/reel-sales-coach-filme.mp4
```

`node render.mjs still 6.3,24.5 stills` gera quadros soltos para conferir; `index.html?play` toca no navegador.
