# Carrosséis de histórias (estilo post de texto)

Carrosséis em formato de post de texto: avatar da Talita em P&B, "Talita Sigales • Sócia-fundadora" e "NEXA: Fábrica de Soluções com IA", e uma história contada slide a slide, para conectar pelo emocional.

- `fabrica-1..8`: a Carla e a planilha de segunda-feira (NEXA · Fábrica de soluções)
- `sistemas-1..8`: o Marcelo e a planilha na unha, CRM e ERP que não conversam (NEXA · Fábrica de soluções)
- `natal-1..8`: versão da história do Marcelo para 24/12, com o fechamento do ano
- `salescoach-1..8`: o Rafael e a venda que escapou (Sales Coach)

**As histórias são ilustrativas, com personagens fictícios.** Não usar como case real. Para trocar por casos reais de clientes, edite `historias.js` (cada slide é uma lista de linhas) e rode `node render.cjs`.

**Versão premium:** tweet em cartão de vidro. `node premium.cjs natal medir`, `python fundo-vidro.py natal`, `node premium.cjs natal` → `out-premium/` (`a` escuro, `b` claro). **Escolhida: `c`**, só o tweet branco sobre papel preto, sem cartão (`python textura-preta.py`, `node premium.cjs natal c`).

Render: `node render.cjs [escala] [ids...]`, gera `out/<carrossel>-<n>.jpg` (1080×1350).
