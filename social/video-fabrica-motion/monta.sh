#!/bin/bash
# bash monta.sh <v 0|1> <trilha.wav> <pasta de trabalho> <prefixo de saída>
set -e; cd "$(dirname "$0")"; V=$1; T=$2; D=$3; O=$4; mkdir -p "$D" out
C=(0 97 187 262 330 400 497 600 780)   # partes parecidas em trabalho; 4 por vez
printf '%s\n' 0 1 2 3 4 5 6 7 | xargs -P4 -I{} bash -c 'C=('"${C[*]}"'); i={}; node captura.cjs trecho '"$V $D"'/q'"$V"'-$i.mp4 ${C[$i]} ${C[$((i+1))]}'
printf "file 'q$V-%d.mp4'\n" 0 1 2 3 4 5 6 7 > "$D/l$V.txt"
ffmpeg -v error -y -f concat -i "$D/l$V.txt" -i "$T" -vf "scale=in_color_matrix=bt709:in_range=pc:out_color_matrix=bt709:out_range=tv,noise=alls=2:allf=t" -c:v libx264 -preset slow -crf 15 -maxrate 22M -bufsize 30M -pix_fmt yuv420p -color_range tv -colorspace bt709 -color_primaries bt709 -color_trc bt709 -movflags +faststart -c:a aac -b:a 256k -af loudnorm=I=-14:TP=-1.2:LRA=9 -ar 48000 -t 26 "out/$O.mp4"
