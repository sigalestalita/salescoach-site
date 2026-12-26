# Muse · mockup de celular (conversa "repor hidratante")

Mockup de celular com a conversa do Muse, refeito a partir de uma versão em que a tela não acompanhava a
moldura. Aqui o aparelho inteiro é HTML/CSS (`celular.html`): aro de titânio, borda preta, ilha e botões, com
a tela recortada pelo mesmo raio do vidro, então o encaixe é exato.

- **`out/muse-celular.png`** (1362×2766): de frente, PNG com fundo transparente.
- **`out/muse-celular-inclinado.png`** (1215×2739): a mesma imagem com uma leve perspectiva, também transparente.
- O símbolo do Muse é o `muse-m.svg` do post das marcas, em preto. "natura" e "AVON" são texto (Comfortaa e
  Montserrat), aproximando os logotipos; para usar os logos oficiais, basta trocar por SVG nos dois cartões.
- Sem sombra, para assentar em qualquer fundo; a sombra entra na arte em que o mockup for usado.

```bash
node render.cjs   # gera os dois PNGs (3x, aparados)
```
