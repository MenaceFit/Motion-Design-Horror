#!/bin/bash
# ./assembler.sh <slug> <video_sans_son.mp4> : pose le mixage, encode la version de publication
cd "$(dirname "$0")"; ffmpeg -v error -y -i "$2" -i histoires/$1/mix.wav -map 0:v -map 1:a -c:v libx264 -preset medium -profile:v high -crf 18 -maxrate ${3:-11M} -bufsize 22M -pix_fmt yuv420p -colorspace bt709 -color_primaries bt709 -color_trc bt709 -c:a aac -b:a 320k -ar 48000 -shortest -movflags +faststart sorties/$1.mp4
