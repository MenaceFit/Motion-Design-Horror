#!/bin/bash
# ./livrer.sh maitre.mp4 sortie.mp4 : version de publication, 18 Mb/s au plus, grain conserve
ffmpeg -v error -y -i "$1" -an -c:v libx264 -preset medium -crf 18 -tune grain -maxrate 18M -bufsize 36M -pix_fmt yuv420p -colorspace bt709 -color_primaries bt709 -color_trc bt709 -movflags +faststart "$2"
