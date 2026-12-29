#!/bin/bash
# one command: render, join, cover in first 3 frames, mix, check sheet. usage: build.sh OUT.mp4
set -e
N=$(python3 -c "from tl import END;print(round(END*30))"); H=$((N/2)); rm -f p1.mp4 p2.mp4
python3 r.py seg 0 $H p1.mp4; python3 r.py seg $H $N p2.mp4
printf "file 'p1.mp4'\nfile 'p2.mp4'\n" > l.txt; ffmpeg -y -v error -f concat -safe 0 -i l.txt -c copy v.mp4
L=$(ffmpeg -v info -i mix.wav -af ebur128 -f null - 2>&1 | grep " I:" | tail -1 | awk '{print $2}'); G=$(python3 -c "print(round(-13.2-($L),1))")
ffmpeg -y -v error -i v.mp4 -i cover.jpg -i mix.wav -filter_complex "[0:v][1:v]overlay=enable='lt(n,3)',format=yuv420p[v];[2:a]volume=${G}dB,aresample=176400,alimiter=limit=0.74:attack=2:release=60:level=false,aresample=44100[a]" -map "[v]" -map "[a]" -c:v libx264 -preset medium -b:v 5800k -maxrate 8500k -bufsize 14000k -r 30 -c:a aac -b:a 256k -movflags +faststart $1
ffprobe -v error -count_packets -show_entries stream=codec_name,width,height,nb_read_packets,duration -of csv $1; ls -la $1; ffmpeg -v info -i $1 -af ebur128=peak=true -f null - 2>&1 | grep -E " I:|Peak:" | tail -2
ffmpeg -y -v error -i $1 -vf "fps=1/2.6,scale=230:-1,tile=11x2" -frames:v 1 chk.jpg; echo READY
