# NEXA · Service-as-a-Software (carrossel + 2 estáticos, 1080×1350)

Primeira peça do posicionamento da NEXA como fábrica de soluções na onda do Service-as-a-Software:
o software deixa de ser ferramenta que o time opera e passa a entregar o trabalho feito.

Identidade NEXA light (`../DIRETRIZES.md`): osso `#f3f4ee`, tinta `#10120e`, oliva `#587406`, lima `#d4f969`;
Space Grotesk 300 nos títulos, DM Sans no texto, JetBrains Mono nos rótulos, logo oficial em `img/`.

| Peça | Arquivo | Estética |
|---|---|---|
| Carrossel (6) | `carrossel.html` | escuro (tinta com grão), fotos P&B, caixa alta Inter Tight 800 e destaque só em lima, dado com fonte na arte |
| Estático | `estatico-fluxo.html` | fluxograma em traço de mão (rough.js), quadro final em lima |
| Estático com foto, versão A | `estatico-foto.html` | pegada @nowdays: foto P&B, caixa alta Inter Tight 800, logo pequeno embaixo |
| Estático com foto, versão B | `estatico-foto-b.html` | a mesma foto, título que afirma a solução ("A NEXA constrói") e uma linha explicando Service-as-a-Software |

1. Capa: você não precisa de mais um software, precisa do problema resolvido.
2. 20 anos comprando ferramenta; o trabalho continuou com o time.
3. Gartner: 33% dos softwares corporativos com IA agêntica até 2028 (<1% em 2024).
4. SaaS × Service-as-a-Software.
5. Fábrica de soluções: visão de negócio, construção com IA, critério humano, evolução contínua.
6. Qual processo ainda depende de planilha, retrabalho e boa vontade? Direct.

```bash
node render.cjs   # out/carrossel-01.jpg … 06, out/estatico-fluxo.jpg, out/estatico-foto.jpg
```
Legendas em `legenda.md`.

PDF para o LinkedIn (capa = estático B, depois os cards 2 a 6): `python3 linkedin-pdf.py` → `out/nexa-service-as-software-linkedin.pdf`.
