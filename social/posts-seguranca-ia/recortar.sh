#!/bin/bash
# Recorta uma foto de fundo branco (só o branco ligado às bordas, então camisa branca fica)
# e aplica o duotone NEXA (tinta -> lima claro).
# uso: ./recortar.sh foto-original.png img/saida.png
set -e
W=$(identify -format %w "$1"); H=$(identify -format %h "$1"); T=/tmp/rec-$$
SEEDS=""
for p in $EXTRA "3,3" "$((W-4)),3" "3,$((H/2))" "$((W-4)),$((H/2))" "3,$((H-4))" "$((W-4)),$((H-4))" "$((W/2)),3"; do
  L=$(convert "$1" -format "%[fx:int(100*p{$p}.intensity)]" info:)
  [ "$L" -ge 92 ] && SEEDS="$SEEDS -draw \"color $p floodfill\""
done
eval convert "$1" -fuzz ${FUZZ:-7}% -fill "'#ff00ff'" $SEEDS $T-f.png
convert $T-f.png -fill white +opaque '#ff00ff' -fill black -opaque '#ff00ff' -morphology Open Disk:1 -blur 0x1.3 $T-m.png
convert "$1" -colorspace gray -level 0%,97% +level-colors "${C1:-#10120e}","${C2:-#eefcc4}" $T-d.png
convert $T-d.png $T-m.png -alpha off -compose CopyOpacity -composite -trim +repage "$2"
rm -f $T-*.png
