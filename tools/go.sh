cd /home/claude/v/s
for l in $*; do for p in 0 1; do python3 short.py $l full $p & done; wait
(cd out; ffmpeg -v error -y -f concat -safe 0 -i $l.txt -i $l.wav -map 0:v -map 1:a -c:v copy -af loudnorm=I=-14:TP=-1.5:LRA=11,aresample=48000 -c:a aac -b:a 192k -shortest -movflags +faststart $l.mp4 && echo "$l ok $(ffprobe -v error -show_entries format=duration,size -of csv=p=0 $l.mp4) $(date +%T)"); done; echo ALLDONE
