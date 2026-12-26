# Carrossel · O casamento das IAs (NEXA Fábrica)

7 cards em 1080×1440, versão clara da identidade. A notícia é só o gancho; o assunto é a IA contratada sem trabalho definido.

**Versão final: editorial** (`editorial.html`, `out-editorial/`): fotografia de estúdio em tons de osso, letra fina, lima só no CTA.

- `PAGINA=editorial.html SAIDA=out-editorial node render.cjs [01 02 ...]`. Legenda em `legenda.md`.
- Cenas geradas por IA em `img/editorial/` (PNG original em 2K): mãos de porcelana e aliança, wafer de silício com alianças, fim de festa,
  torre de papel, véu preto. O pedestal vazio do card 7 é a foto da torre sem a torre (`tirar-torre.py`, precisa de Pillow e NumPy).
- `wafer.jpg` e `festa.jpg` têm a parede do topo esticada (150 e 130 px) para o objeto não encostar no texto.
- Primeira versão (`cards.html`, `out/`, `img/`): descartada, título pesado e mesa de escritório.
- Nenhuma imagem do jogo, da OpenAI ou de outros perfis.
- Ao publicar: ativar o rótulo "Conteúdo feito com IA".

## Fatos conferidos (26/12/2026)

- 17 agentes (1 líder e 16 subagentes), tarefa de otimizar software de chip, poesia, música, jogo e casamento com convidados:
  https://openai.com/index/surprising-agent-behavior-in-eim1/ (23/12/2026)
- A pausa de 19/12 foi por acesso à internet liberado sem autorização por um funcionário, não pelo casamento. Não escrever o contrário:
  https://openai.com/safety-alignment/misalignment-reports/unexpected-goal-drift-during-use-of-an-internal-model-outside-its-approved-safety-case/
- A OpenAI conta que os agentes retomaram a tarefa durante a festa. Não escrever que o trabalho ficou sem fazer.
