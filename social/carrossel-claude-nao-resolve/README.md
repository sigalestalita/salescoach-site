# NEXA · 5 problemas da empresa que o Claude não resolve (carrossel 4:5, 7 telas)

Refeito a partir de uma versão escura com fotos, na estética do post da planilha: fundo cinza claro, foto em
P&B (gerada na ElevenLabs, gpt-image-2.5, em `img/`) entrando em `multiply`, título em duas linhas com a
palavra-chave no pincel sobre lima e uma janela de sessão do Claude.ai recriada em HTML em cada slide (título da
conversa, mensagem com avatar, resposta em serifa Source Serif 4, ações e caixa "Responda ao Claude…"). Texto corrido em duas frases, terminando numa linha da NEXA
com marca-texto lima. Uma primeira versão com ilustrações de interface e linhas em bullet foi descartada
por parecer "IA" e blocada. Sem contadores de card. A capa mostra fios de poste emaranhados ocupando a metade de baixo, com o topo esmaecendo no fundo e o asterisco
laranja do Claude grande atrás do poste, mesclado e esmaecendo nas bordas (os fios passam por cima, em multiply). Nos problemas, a
janela de sessão do Claude.ai (modelo Opus 5.5) fica numa coluna à esquerda e a foto na outra, sem sobrepor, e cada
foto mostra o que o Claude não faz: cabos soltos sem conectar (integração), uma fileira de dominós esperando alguém
empurrar o primeiro (automação), um homem com o rosto coberto de post-its (regra na cabeça), um notebook com o
funil do CRM e um post-it "ATUALIZAR CRM" (resposta que não vira ação) e um arquivo com o cadeado aberto (controle).

Fundo: a capa entra no grid à esquerda do post da planilha, então a borda direita dela tem o tom da borda
esquerda dele (#d0d1ca) e escurece até #bfc0b9. Os slides internos alternam #d0d1ca e #e4e5de nas bordas,
para o arraste parecer contínuo. O Claude aparece só pelo nome e pela janela de conversa, sem o logo da
Anthropic. As conversas são ilustrativas.

```bash
node render.cjs   # out/card-01.jpg … card-07.jpg (2160×2700)
```
