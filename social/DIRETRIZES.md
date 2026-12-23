# Diretrizes de conteúdo social da NEXA

- **A partir de out/2026, os posts usam preferencialmente a versão light da identidade NEXA**:
  fundo osso `#f3f4ee` ou branco, texto tinta `#10120e`, lima `#d4f969` como destaque e
  oliva `#587406` para texto de destaque sobre claro. O escuro fica como exceção.
- Visual clean e minimalista, motions suaves (ease-out longo, blur de entrada), interface
  redesenhada em HTML em vez de print de tela.
- Cores de produto (azul-marinho do Sales Coach, marca do Atlas) aparecem dentro da interface,
  não no fundo.

- **Todo conteúdo novo entra no acervo** (`site-nexa-v2/acervo`, área interna do site): salve a
  legenda num `.md` dentro da pasta do post, inclua o post em `site-nexa-v2/_gerar/acervo_catalogo.py`
  e rode `python3 acervo.py` em `site-nexa-v2/_gerar/`.

## Profundidade: tipografia entrelaçada com o objeto

Referência: post "What's stopping you?" (semáforo atravessando o título). O que faz a
peça ter profundidade não é a foto, é a **ordem das camadas**:

1. **Objeto recortado, sem fundo** (PNG com transparência). Nunca só `mix-blend-mode`
   sobre o fundo: sem recorte o objeto não consegue ficar na frente de uma letra e
   atrás de outra. Gere com fundo liso e recorte (birefnet) antes de montar.
2. **Título grande e condensado** (Anton, caixa alta, entrelinha ~0,85), em 2 ou 3 linhas
   de tamanhos diferentes, cada linha numa camada:
   - linha atrás do objeto (o objeto cobre parte dela);
   - a palavra principal em cor clara, atrás do objeto **e** repetida por cima só em
     contorno (`color: transparent; -webkit-text-stroke`), para a letra "continuar"
     desenhada por cima do objeto;
   - a última linha na frente do objeto (cobre a base dele).
   A leitura vai de trás para a frente: é isso que dá a sensação de espaço.
3. **Objeto na cor da peça** (duotone tinta → lima no caso da NEXA), com sombra
   suave (`drop-shadow`) para destacar do fundo sem sair da paleta.
4. **Um tom só**: fundo em degradê da mesma cor, título em tinta + branco/osso,
   destaque do texto corrido em branco. Sem caixas, sem ícones extras.
5. **Moldura mínima**: logo da NEXA no canto superior esquerdo com "Fábrica de soluções"
   embaixo, na largura exata do logo (letter-spacing calculado); título; texto de 2 a 3
   linhas centralizado. Sem @, hashtag, pílulas, seta ou rodapé de contato.
6. **Fundo com profundidade, nunca chapado, mas sempre sóbrio**: grade técnica fina
   (células de 54 px, tinta a ~13%) que some nas bordas, névoa clara (feTurbulence) em
   faixa horizontal, brilho atrás do objeto,
   vinheta leve nas bordas e granulado de papel. Evite linhas em leque, ondas e faixas
   coloridas (papel de parede genérico) e círculos ou arcos atrás do objeto.
   Quando o tema pede, o fundo pode carregar uma ideia: no post de segurança, um
   registro de incidentes reais (empresa, ano, tipo de ataque) em fonte mono, em fade,
   com tarjas de "censurado", forte só na faixa do título. Nunca logos de terceiros.
7. **Legibilidade antes da profundidade**: o objeto entrelaça com a palavra clara e
   grande; a linha escura que fecha o título fica sobre fundo liso (tinta sobre metal
   escuro some).

## Talita nas peças

- Foto sempre em preto e branco, expressão séria.
- Referência facial única: `post-talita-cenas/ref/rosto.jpg`. Rosto sempre com os pixels da foto; mudar só cenário ou braços (`post-talita-cenas/README.md`).
- Unhas pretas.
- Tatuagens das duas mãos conferidas pelas fotos da mesma pasta.
