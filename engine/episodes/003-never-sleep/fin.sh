# join, set loudness with gain + limiter (quiet moments stay quiet), compress
printf "file p1.mp4\nfile p2.mp4\n" > l.txt; O=$1
g=0; for k in 1 2 3 4;do ffmpeg -y -v error -i mix.wav -af "volume=${g}dB,aresample=176400,alimiter=limit=0.80:attack=4:release=90:level=disabled,aresample=48000" m2.wav
I=$(ffmpeg -hide_banner -i m2.wav -af ebur128 -f null - 2>&1 | grep "I:" | tail -1 | awk '{print $2}'); g=$(python3 -c "print(round($g-14-($I),2))"); echo $I $g;done
ffmpeg -y -v error -f concat -safe 0 -i l.txt -i m2.wav -map 0:v -map 1:a -vf hqdn3d=1.5:1.5:3:3 -c:v libx264 -preset medium -crf 21 -maxrate 7M -bufsize 14M -pix_fmt yuv420p -c:a aac -b:a 192k -shortest -movflags +faststart $O
