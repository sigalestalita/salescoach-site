#!/bin/bash
# Aplica o duotone NEXA num PNG que já vem sem fundo (ex.: birefnet), mantendo a transparência.
# uso: C1=#10120e C2=#f3f6e2 ./duotone.sh entrada.png saida.png
set -e
convert "$1" -alpha extract /tmp/a-$$.png
convert "$1" -alpha off -colorspace gray -level 0%,97% +level-colors "${C1:-#10120e}","${C2:-#eefcc4}" /tmp/d-$$.png
convert /tmp/d-$$.png /tmp/a-$$.png -alpha off -compose CopyOpacity -composite -trim +repage "$2"
rm -f /tmp/a-$$.png /tmp/d-$$.png
