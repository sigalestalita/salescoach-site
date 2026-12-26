#!/bin/bash
# Some a parte de baixo do recorte direto no PNG (o mask-image do Chromium deixava um retângulo).
# uso: ./esmaecer.sh entrada.png inicio% fim% saida.png
set -e
W=$(identify -format %w "$1"); H=$(identify -format %h "$1")
A=$(( H * $2 / 100 )); B=$(( H * $3 / 100 ))
convert -size ${W}x${A} xc:white \( -size ${W}x$((B-A)) gradient:white-black \) \( -size ${W}x$((H-B)) xc:black \) -append /tmp/g-$$.png
convert "$1" \( +clone -alpha extract /tmp/g-$$.png -compose multiply -composite \) -alpha off -compose CopyOpacity -composite "$4"
rm -f /tmp/g-$$.png
