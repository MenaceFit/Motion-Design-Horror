#!/bin/bash
# ./livrer.sh maitre.mp4 sortie.mp4 [son.wav] : version de publication, 18 Mb/s au plus, grain conserve
V=(-c:v libx264 -preset medium -crf 18 -tune grain -maxrate 18M -bufsize 36M -pix_fmt yuv420p -colorspace bt709 -color_primaries bt709 -color_trc bt709 -movflags +faststart)
if [ -n "$3" ]; then ffmpeg -v error -y -i "$1" -i "$3" -map 0:v -map 1:a "${V[@]}" -c:a aac -b:a 256k -ar 48000 "$2"
else ffmpeg -v error -y -i "$1" -an "${V[@]}" "$2"; fi
