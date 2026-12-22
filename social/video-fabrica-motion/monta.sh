#!/bin/bash
# bash monta.sh <v 0|1> <trilha.wav> <pasta de trabalho> <prefixo de saída>
# 120 qps em 4 partes paralelas; a média dos quadros vira borrão de movimento (60 qps e 30 qps)
set -e; cd "$(dirname "$0")"; V=$1; T=$2; D=$3; O=$4; mkdir -p "$D" out
for i in 0 1 2 3; do node captura.cjs trecho $V "$D/p$V-$i.mp4" $((i*780)) $(((i+1)*780)) & done; wait
printf "file 'p$V-%d.mp4'\n" 0 1 2 3 > "$D/l$V.txt"
E1="-c:v libx264 -preset slow -crf 14 -pix_fmt yuv420p -colorspace bt709 -color_primaries bt709 -color_trc bt709 -movflags +faststart -c:a aac -b:a 256k -af loudnorm=I=-14:TP=-1.2:LRA=9 -ar 48000 -t 26"
C="scale=out_color_matrix=bt709:out_range=tv,noise=alls=2:allf=t"
ffmpeg -v error -y -f concat -i "$D/l$V.txt" -i "$T" -vf "tmix=frames=2,select='eq(mod(n\,2)\,1)',setpts=N/60/TB,$C" -r 60 $E1 "out/$O-60.mp4" &
ffmpeg -v error -y -f concat -i "$D/l$V.txt" -i "$T" -vf "tmix=frames=3,select='eq(mod(n\,4)\,2)',setpts=N/30/TB,$C" -r 30 $E1 "out/$O.mp4" & wait
