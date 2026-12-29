# Sales Coach · Quantas reuniões do seu time você ouviu esta semana? (carrossel, 8 telas, 1080×1350)

Carrossel do Sales Coach na estética escura da linha Service-as-a-Software (`../carrossel-service-as-software`),
com "Sales Coach · um produto NEXA" no topo. As cores do produto aparecem só dentro das telas.

- Telas reais: `img/tela-extensao.png` é o painel da extensão capturado da própria extensão (CSS e
  marcação dela, com uma dica e uma fala de exemplo); `img/tela-reuniao.png` e `img/tela-gestor.png`
  são o visual novo do app (vidro azul-marinho), com dados de exemplo.
- Fotos da série editorial do Sales Coach (`../serie-nowdays/fotos`), feitas para a persona.

1. Capa: quantas reuniões do seu time você ouviu esta semana? O Sales Coach ouve todas.
2. A dor: a venda se ganha ou se perde na reunião, e ninguém ouve a reunião.
3. O que costuma ter: gravação, CRM de memória, treinamento anual.
4. Durante: coach ao vivo (painel real da extensão).
5. Depois: nota, temperatura, critérios da metodologia (tela real da reunião).
6. Pro gestor: o time numa tela e o assistente de vendas (tela real).
7. Por que é Service-as-a-Software; a partir de R$ 89,90 por usuário/mês.
8. Chamada: qual foi a última reunião que você ouviu de verdade? nexatech.ia.br/sales-coach

```bash
node render.cjs          # out/sc-01.jpg … sc-08.jpg
python3 linkedin-pdf.py  # out/sales-coach-linkedin.pdf
```
